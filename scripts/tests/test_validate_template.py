"""Tests for the portable validator using isolated copies of the framework."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from validate_template import validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        shutil.copytree(
            SCRIPTS.parent, self.root,
            ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "private"),
        )
        self.skill = self.root / ".claude/skills/architecture-discovery/SKILL.md"

    def test_complete_template(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_skill(self):
        self.skill.unlink()
        self.assertTrue(any("required file missing" in e for e in validate(self.root)))

    def test_malformed_yaml(self):
        self.skill.write_text(self.skill.read_text().replace(
            "disable-model-invocation: true", "disable-model-invocation: [true"
        ))
        self.assertTrue(any("architecture-discovery/SKILL.md:" in e for e in validate(self.root)))

    def test_duplicate_yaml_key(self):
        self.skill.write_text(self.skill.read_text().replace(
            "disable-model-invocation: true",
            "disable-model-invocation: true\ndisable-model-invocation: true"
        ))
        self.assertTrue(any("duplicate mapping key" in e for e in validate(self.root)))

    def test_skill_invocation_boundary(self):
        self.skill.write_text(self.skill.read_text().replace(
            "disable-model-invocation: true", "disable-model-invocation: false"
        ))
        self.assertTrue(any("human-invoked" in e for e in validate(self.root)))

    def test_broken_local_link(self):
        path = self.root / "README.md"
        path.write_text(path.read_text() + "\n[Missing](not-a-real-file.md)\n")
        self.assertTrue(any("broken local link" in e for e in validate(self.root)))

    def test_fenced_example_not_checked(self):
        path = self.root / "README.md"
        path.write_text(path.read_text() + "\n```markdown\n[Example](not-a-real-file.md)\n```\n")
        self.assertEqual(validate(self.root), [])


if __name__ == "__main__":
    unittest.main()
