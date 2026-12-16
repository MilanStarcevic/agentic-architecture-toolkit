# Claude Code project instructions

@AGENTS.md

Use the architecture index linked in AGENTS.md as the entry point. Load only relevant
architecture documents and records on demand; do not import the entire documentation tree
into startup context. Preserve existing repository-specific instructions when integrating.

Six project skills are available under `.claude/skills/`; see the
[workflow guide](docs/architecture/17-claude-workflow.md). Invoke them using
`/architecture-discovery`, `/architecture-design`, `/architecture-decision`,
`/architecture-review`, `/fitness-function-design`, or
`/fitness-function-implementation`. They are explicit human-triggered workflows,
not background orchestration. Do not import each SKILL.md here; Claude loads the
selected skill on invocation. Project and organization permission settings still apply.
