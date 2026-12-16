#!/usr/bin/env python3
"""Validate the framework's file structure and metadata without a CI/CD dependency."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

SECTIONS = (
    "00-conventions", "01-purpose-and-scope", "02-drivers-and-constraints",
    "03-quality-attributes", "04-solution-strategy", "05-context-and-interfaces",
    "06-building-blocks", "07-runtime-behavior", "08-data-and-information",
    "09-deployment-infrastructure", "10-crosscutting-concepts",
    "11-development-delivery", "12-operations-support", "13-decisions",
    "14-governance", "15-risks-evolution", "16-glossary",
    "17-claude-workflow", "99-foundations",
)
SKILLS = (
    "architecture-discovery", "architecture-design", "architecture-decision",
    "architecture-review", "fitness-function-design",
    "fitness-function-implementation",
)
TEMPLATES = (
    "README", "adr", "building-block", "driver", "evidence", "exception",
    "fitness-function", "interface", "quality-scenario", "runtime-scenario",
)
GITHUB = (
    ".github/CODEOWNERS", ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    ".github/ISSUE_TEMPLATE/skill_feedback.md",
    ".github/ISSUE_TEMPLATE/config.yml",
)
REQUIRED = {
    "README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "CHANGELOG.md",
    "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", ".gitignore",
    ".gitattributes", ".editorconfig", "docs/input/README.md",
    "docs/architecture/README.md",
    "docs/architecture/examples/01-capacity-and-recovery.md",
    "scripts/requirements.txt", "scripts/validate_template.py",
    "scripts/tests/test_validate_template.py", *GITHUB,
    *(f"docs/architecture/{s}.md" for s in SECTIONS),
    *(f"docs/architecture/templates/{t}.md" for t in TEMPLATES),
    *(f".claude/skills/{s}/SKILL.md" for s in SKILLS),
}
# A deliberately limited inline-link check, not a full CommonMark parser.
INLINE_LINK = re.compile(r"\[[^\]\n]+\]\(\s*(?:<([^>\n]+)>|([^\s()]+))(?:\s+\"[^\"]*\")?\s*\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


class UniqueKeyLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys rather than silently replacing their values."""


def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            if key in result:
                raise yaml.YAMLError(f"duplicate mapping key: {key}")
            result[key] = loader.construct_object(value_node, deep=deep)
        except TypeError as exc:
            raise yaml.YAMLError("unhashable mapping key") from exc
    return result


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping
)


def read_mapping(raw: str):
    value = yaml.load(raw, Loader=UniqueKeyLoader)
    if not isinstance(value, dict):
        raise yaml.YAMLError("expected a YAML mapping")
    return value


def frontmatter(content: str, required: bool):
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        if required:
            raise ValueError("missing YAML frontmatter")
        return {}, lines
    for i in range(1, len(lines)):
        if lines[i] == "---":
            return read_mapping("\n".join(lines[1:i])), lines[i + 1:]
    raise ValueError("unclosed YAML frontmatter")


def markdown_body(lines: list[str]):
    """Exclude fenced examples from relative-link checks."""
    fence = None
    for line in lines:
        match = FENCE.match(line)
        if fence:
            if (
                match and match[1][0] == fence[0]
                and len(match[1]) >= len(fence) and not match[2].strip()
            ):
                fence = None
            continue
        if match:
            fence = match[1]
            continue
        yield line
    if fence:
        raise ValueError("unclosed Markdown code fence")


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for name in sorted(REQUIRED):
        if not (root / name).is_file():
            errors.append(f"{name}: required file missing")

    names = {name for name in REQUIRED if name.endswith(".md")}
    architecture = root / "docs/architecture"
    if architecture.is_dir():
        names.update(p.relative_to(root).as_posix() for p in architecture.rglob("*.md"))

    for name in sorted(names):
        path = root / name
        if not path.is_file():
            continue
        skill = name.startswith(".claude/skills/") and name.endswith("/SKILL.md")
        issue = name.startswith(".github/ISSUE_TEMPLATE/")
        required_metadata = skill or issue or name in {
            f"docs/architecture/{s}.md" for s in SECTIONS[:17]
        } or name in {
            f"docs/architecture/templates/{t}.md" for t in TEMPLATES if t != "README"
        }
        try:
            content = path.read_text(encoding="utf-8")
            meta, lines = frontmatter(content, required_metadata)
            if skill:
                if meta.get("name") != path.parent.name:
                    errors.append(f"{name}: skill name must match its folder")
                if not isinstance(meta.get("description"), str) or not meta["description"].strip():
                    errors.append(f"{name}: skill description is missing")
                if meta.get("disable-model-invocation") is not True:
                    errors.append(f"{name}: skill must be explicitly human-invoked")
                if "allowed-tools" in meta:
                    errors.append(f"{name}: framework skills must not grant tool access")
                if "$ARGUMENTS" not in "\n".join(lines):
                    errors.append(f"{name}: missing invocation argument placeholder")
            if issue:
                for field in ("name", "about"):
                    if not isinstance(meta.get(field), str) or not meta[field].strip():
                        errors.append(f"{name}: issue template lacks {field}")
            for line in markdown_body(lines):
                for match in INLINE_LINK.finditer(line):
                    target = match[1] or match[2]
                    # Ignore external, fragment-only and site-root links.
                    parts = urlsplit(target)
                    if parts.scheme or parts.netloc or not parts.path or parts.path.startswith("/"):
                        continue
                    if not (path.parent / unquote(parts.path)).exists():
                        errors.append(f"{name}: broken local link: {target}")
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{name}: {exc}")

    config = root / ".github/ISSUE_TEMPLATE/config.yml"
    if config.is_file():
        try:
            data = read_mapping(config.read_text(encoding="utf-8"))
            if not isinstance(data.get("blank_issues_enabled"), bool):
                raise ValueError("blank_issues_enabled must be a boolean")
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{config.relative_to(root)}: {exc}")

    for name in ("README.md", "CLAUDE.md", "docs/architecture/17-claude-workflow.md"):
        path = root / name
        if path.is_file():
            try:
                content = path.read_text(encoding="utf-8")
                for skill_name in SKILLS:
                    if f"/{skill_name}" not in content:
                        errors.append(f"{name}: missing /{skill_name} reference")
            except (OSError, UnicodeError) as exc:
                errors.append(f"{name}: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        for error in errors:
            print(error)
        print(f"FAILED: {len(errors)} structural issue(s).")
        return 1
    print("PASS: framework files, metadata, skill definitions and inline relative links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
