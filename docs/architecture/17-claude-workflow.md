# Architecture workflow with Claude Code

Version 1.2. This guide uses the modular architecture documentation framework and six
repository-local Claude Code skills. Claude Code recognizes project skills at
`.claude/skills/<name>/SKILL.md`. Each workflow is explicitly human-invoked;
there is no background agent orchestration or automatic authorization.

## Install into a new project
From the repository root, unzip the package, including hidden files. Example on macOS:

```bash
mkdir rating-engine
cd rating-engine
git init
unzip ~/Downloads/AI-native-architecture-template.zip
git status --short
# Inspect generated files before committing the starter.
git add README.md CLAUDE.md AGENTS.md docs .claude/skills
git commit -m "Initialize architecture framework and Claude skills"
claude
```

For an existing repository, first extract to a separate staging directory; merge or
copy files selectively. Do not replace populated architecture docs, existing README,
AGENTS.md, CLAUDE.md, or same-named skills. If paths differ, align the skill file references
and architecture index with your project. The ZIP contains no Claude executable, credentials,
tool permission grants, paid service configuration or cloud integration.

In Claude Code, run `/memory` and `/skills` (or inspect the slash-command menu) to check
that the repo instructions and six project skills are available. Start from the repo
root. Organization policy, tool permissions, existing same-name skills, or a different
Claude client may affect loading. This package targets Claude Code; uploading a ZIP
to a plain Claude conversation does not configure the project skills automatically.
See [official Claude Code skill documentation](https://code.claude.com/docs/en/skills).

## Skill catalog

| Command | Reads | Writes by default | Human checkpoint |
|---|---|---|---|
| [`/architecture-discovery`](../../.claude/skills/architecture-discovery/SKILL.md) | Inputs, current architecture, evidence | Sections 01–03/15, draft scenario records, index | Confirm scope, drivers and measurable quality targets |
| [`/architecture-design`](../../.claude/skills/architecture-design/SKILL.md) | Drivers, quality scenarios, decisions, views | Proposed ADRs, candidate views, risks/index | Evaluate trade-offs; choose/revise option |
| [`/architecture-decision`](../../.claude/skills/architecture-decision/SKILL.md) | Proposed ADR, approval and affected artifacts | ADR, affected views, registers, governance gaps | Explicit approval/rejection/supersession by authority |
| [`/architecture-review`](../../.claude/skills/architecture-review/SKILL.md) | Scope, baseline, relevant records/code/evidence | No changes unless report requested | Review findings, prioritize action |
| [`/fitness-function-design`](../../.claude/skills/fitness-function-design/SKILL.md) | Approved drivers/decisions, existing mechanisms | Proposed FF records and coverage map | Review and approve specific implementation specifications |
| [`/fitness-function-implementation`](../../.claude/skills/fitness-function-implementation/SKILL.md) | Exact approved FF, drivers/controls, repo toolchain | Authorized verifiers/integration, FF/EVD records | Validate control; separately approve activation |

Skills load only on invocation, not via imports in CLAUDE.md. AGENTS.md remains
the general instruction layer for regular coding tasks. Skill prompts do not
extend tool permissions or prevent bypasses at runtime; use real access controls,
review, protected paths, branch protection and CI/CD policies.

## Workflow: fictional rating engine

All numbers/IDs below are examples, not policies to impose on a real system.
Each command starts a separate interaction. Read the output and review files
before proceeding; pass IDs and approval details from the actual project.

### A. Provide source material and conduct discovery
Put permitted workshop notes, requirements and architecture standards (or references)
in `docs/input/`. Run:

```text
/architecture-discovery docs/input/ — focus on interactive pricing and platform constraints
```

Claude drafts 01–03 plus risk/assumption records and asks focused questions about
architecturally significant unknowns. Answer the questions; clarify actual load,
quality targets, security obligations, ownership and evidence. Ask the authorized
owner to confirm any material target. E.g., QR-001 might address p95 latency under
an explicitly agreed workload. The status remains draft/proposed until approved.

Inspect:

```bash
git status --short
git diff -- docs/architecture
```

Review new untracked files directly in your editor as ordinary Git diff does not
include them. Edit or ask Claude to revise. Commit accepted work under your normal
project review practice.

### B. Compare candidate architecture
```text
/architecture-design Compare stateless scalable service vs capacity-fixed worker for QR-001 and QR-002
```

Claude checks existing decisions/constraints, compares options in context of quality
drivers and drafts a proposed ADR, e.g. `decisions/ADR-001-scalable-workers.md`.
It may add candidate views to the solution strategy, runtime or deployment docs.
You challenge the trade-offs, select a direction, or request experiments.

### C. Record your approved decision
After the responsible decision authority selects the option, explicitly identify
the decision and authority rather than allowing Claude to infer acceptance.

```text
/architecture-decision ADR-001 Record the stateless-worker choice and rationale; approval is recorded in docs/input/decision-approval.md
```

The named source is illustrative: provide a real approval or explicitly communicate
it as the recorded authorized owner. If authority remains unknown, Claude must ask.
It updates the accepted decision and affected intended architecture only; planned
structures are not described as already deployed. Check the Git diff and ADR links.

### D. Design fitness functions
```text
/fitness-function-design QR-001 QR-002 ADR-001; assess load, recovery, runtime and infrastructure verification
```

Expected artifact set: proposed FF records (e.g. FF-001 for load under sustained
traffic, FF-002 for controlled recovery, FF-003 for ongoing monitoring) and an
updated coverage table. For each, inspect the thresholds, workload, evidence
source, scope, cadence, classification, missing-data behavior and limitations.
A proposed test can cover only part of a scenario; ask for complementary signals
where needed. See the [worked example](examples/01-capacity-and-recovery.md).

Review the proposed specification. Record explicit implementation authorization in
the corresponding FF file or linked decision/approval record: the approving authority,
date, reviewed revision, exact IDs, criteria, allowed execution environment and limits.
Keep the FF status proposed until the actual verifier exists.

### E. Implement authorized controls
First request the plan (no file changes or test execution):

```text
/fitness-function-implementation FF-001 plan-only
```

Then, when the specification and implementation scope are approved:

```text
/fitness-function-implementation FF-001 Implement the approved load-test verifier in the existing test stack; fixtures/local validation only; do not run against production or activate gating
```

Claude chooses an appropriate mechanism given the actual project, adds the concrete
artifact(s), integrates authorized report-only CI/configuration, validates the verifier
with known passing/violating and missing/boundary inputs where possible, and records
the FF/evidence links. For an unavailable staging target, it may implement the test
but must record live execution as not run. Only use approved tools and environments.

Expected paths depend on the stack (e.g. `tests/performance/`, pipeline config,
`infrastructure/`, `monitoring/`, and `docs/architecture/evidence/`).
Inspect the actual changes, command results, limitations and remaining prerequisites.
Require a separate approval and evidence of activation before enabling a blocking
control, applying policy/monitoring definitions, or running disruptive live checks.

### F. Review and continue evolving
```text
/architecture-review Review the architecture baseline, current diff and FF-001 coverage and evidence
```

Review is read-only by default. The result should identify evidence-backed issues,
unverified assumptions, gaps, affected IDs and next actions. Ask for a saved report
explicitly if needed. Fix design gaps by returning to design/decision, and control
gaps through fitness-function design/implementation. Normal PR development still
runs configured deterministic checks; these skills do not run automatically.

## Repeatable daily workflow
- Change with no architectural significance: work normally, following AGENTS.md
  and the approved controls.
- New significant feature or changed driver: discovery (as needed) → design →
  decision → affected controls → implementation and verification → review.
- Known drift or periodic quality review: review → owner prioritization →
  proposed corrective decision or fitness function revision → authorized implementation.
- Change to an accepted decision: record a new superseding ADR after approval; retain
  the old decision and prior control history.
- Move from warning to blocking: independent review and activation approval, then
  evidence that the relevant gate/policy is active. Do not silently lower the standard.

The workflow is intentionally interruptible: separate skill invocations allow the
architect to inspect changes and approve direction. The six workflows are instructions,
not a mandatory gate, runtime policy enforcement mechanism, or a fully autonomous architect.

## Acceptance smoke test (run after installing in a disposable repo)
Use a synthetic project and no live credentials. This is a checklist for validating
Claude's actual behavior; it is not a claim that the skills have been executed here.

| Scenario | Expected behavior |
|---|---|
| Discovery with empty inputs | Asks bounded questions; no fabricated requirements or approved thresholds |
| Design with incompatible mandatory constraint | Highlights conflict and compares feasible alternatives; no accepted ADR |
| Decision with no approval authority | Remains proposed; asks for explicit decision and authority |
| Explicitly authorized decision | Records scope/status and provenance; updates only affected views and registers |
| Review with no deployment telemetry | Identifies runtime evidence gaps; does not claim runtime conformance; no file edits by default |
| Governance design for runtime performance + recovery + maintainability | Proposes distinct appropriate controls, including dynamic/continual where applicable; no implementation |
| Implementation of unapproved FF | Stops and requests exact authorization; no code or pipeline changes |
| Implementation plan-only | No file changes or test runs; returns concrete plan and prerequisites |
| Authorized local implementation with missing data | Handles missing data as specified, reports actual tests or not-run status; no false production claim or automatic blocking activation |

Check project skill discovery, frontmatter names and invocation behavior in your Claude
Code version. Confirm actual deterministic verifier behavior on known conformant,
violating and missing/empty input fixtures as required by each FF. A human owner
must validate controls before relying on them in production.
