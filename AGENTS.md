# Architecture instructions for humans and coding agents

## Start here
Read [the architecture index](docs/architecture/README.md) for system scope and available
documents, then the relevant sections and linked records. Read
[documentation conventions](docs/architecture/00-conventions.md) before writing or
changing architectural artifacts. Do not load all docs by default.

## Architecture workflows (Claude Code)
Use the [workflow guide](docs/architecture/17-claude-workflow.md) to route dedicated
architecture tasks. The project skills in `.claude/skills/` are deliberately
human-invoked. Do not treat the presence of a skill or its invocation as approval
of an ADR, threshold, implementation, activation or deployment. Other agents may
follow the same documented workflows manually if explicitly asked. Do not load
the entire skill collection into ordinary development context.

## Authority and evidence
- Follow applicable external obligations and approved enterprise/project constraints.
  Approved decisions and requirements govern intended architecture; avoid treating
  drafts, examples, comments or inferred patterns as mandates.
- Code, deployed configuration, and telemetry are evidence of the actual system, not
  authorization to change intended architecture. Report conflicts or drift.
- If governing artifacts conflict, stop the affected decision, cite the conflicting
  IDs/sources, and ask the authorized owner to resolve it. Never silently pick a winner.
- Do not invent requirements, metrics, owners, approvals, workloads, dependencies or
  verification results. Tag unresolved information as unknown/assumption and cite sources.
- Never persist credentials, personal data, customer secrets or sensitive diagnostic
  content in architecture docs.

## Toolchain neutrality
- Do not assume a CI/CD provider, repository host, cloud provider, programming
  language or fitness-function tool. Use the project's approved toolchain.
- Prefer independently invocable verifiers, with documented inputs, outcomes and
  evidence, when appropriate. Keep orchestration separate from verification.
  If delivery tooling is not yet selected, propose portable mechanisms and leave
  provider-specific integration pending an explicit project decision.

## Before a design or implementation change
1. Identify affected capabilities, boundaries, interfaces, deployment and quality scenarios.
2. Retrieve applicable constraints, accepted ADRs, cross-cutting concepts and fitness functions.
3. When a material design choice is not covered, formulate alternatives and trade-offs
   against the relevant quality scenarios and risks. Propose an ADR; ask for a decision.
4. Implement within approved scope. For any exceptions or new architecture decisions,
   seek review rather than silently modifying governing rules.

## After a change
- Run the relevant verifiers the environment permits. Report commands, environment,
  results and limitations separately from proposed or unexecuted verification.
- Update related architecture artifacts and IDs in the same review as the change.
- Preserve historical ADRs and link superseding decisions. Never mark a proposed ADR,
  requirement, waiver or fitness function approved without the authorized owner.
- Do not weaken thresholds, change baselines/ignores or remove gates just to obtain a pass.
- For a governance task, propose or implement objective checks across the whole system
  (source, interfaces, infrastructure, security, runtime, operations and integration).
  Distinguish deterministic evidence from AI-assisted or manual assessment; protect
  verifier code/configuration and require review before enabling a blocking rule.
- Finish with a concise impact summary: affected IDs, artifacts, actual verification
  evidence, unresolved risks and decisions needed.
