# Architecture — system index

> Fill this file first. This is the entry point for readers and agents, not the entire architecture.

| Field | Value |
|---|---|
| System / product | TBD |
| Architecture scope (system, subsystem or platform) | TBD |
| Business and technical owner | TBD |
| Architecture approval authority | TBD |
| Lifecycle / environment | TBD |
| Intended architecture baseline / revision | TBD |
| Observed architecture evidence / snapshot date | TBD |
| Key repositories and external sources | TBD |
| Last review / next review | TBD |

## Executive summary
TBD: one paragraph explaining purpose, main architectural approach, key quality drivers,
critical constraints and highest-impact unresolved risks.

## Navigation and progressive disclosure

| Document | Use it when… |
|---|---|
| [00 Conventions](00-conventions.md) | Writing records, resolving conflicting evidence, interpreting IDs and statuses |
| [01 Purpose, stakeholders and scope](01-purpose-and-scope.md) | Understanding business context, stakeholders, goals and boundaries |
| [02 Requirements, constraints and principles](02-drivers-and-constraints.md) | Establishing governing requirements and non-negotiables |
| [03 Quality attributes and scenarios](03-quality-attributes.md) | Designing for measurable quality and establishing acceptance |
| [04 Solution strategy](04-solution-strategy.md) | Understanding or changing the architecture direction |
| [05 Context and interfaces](05-context-and-interfaces.md) | Integrating systems, identity boundaries and contracts |
| [06 Building blocks and ownership](06-building-blocks.md) | Changing components, dependencies, modules or responsibility |
| [07 Runtime and behavior](07-runtime-behavior.md) | Implementing flows, concurrency, degraded modes and error handling |
| [08 Data and information](08-data-and-information.md) | Modeling, storing, moving, securing or deleting data |
| [09 Deployment and infrastructure](09-deployment-infrastructure.md) | Provisioning or deploying environments and network topology |
| [10 Cross-cutting design concepts](10-crosscutting-concepts.md) | Applying common patterns for security, integration, observability etc. |
| [11 Development and delivery](11-development-delivery.md) | Changing build, test, release, pipeline or engineering practices |
| [12 Operations and support](12-operations-support.md) | Running, recovering, maintaining or monitoring the system |
| [13 Decision register](13-decisions.md) | Evaluating options, deciding or tracing rationale |
| [14 Governance and fitness functions](14-governance.md) | Proposing, implementing, scheduling or evaluating architectural controls |
| [15 Risks, assumptions and evolution](15-risks-evolution.md) | Managing uncertainty, technical debt, exceptions and roadmap |
| [16 Glossary and domain language](16-glossary.md) | Resolving ambiguous business or technical terminology |
| [17 Claude Code workflow](17-claude-workflow.md) | Invoking architecture and governance skills with human approval checkpoints |
| [Templates](templates/README.md) | Creating structured architecture records |
| [Illustrative example](examples/01-capacity-and-recovery.md) | Understanding end-to-end traceability (not project policy) |
| [Foundations and coverage mapping](99-foundations.md) | Understanding standards and original extensions |

## Fast routing for change tasks
- New feature: 01 → 02 → relevant 03, 05–08, 10 and applicable decisions/checks.
- Security/privacy/compliance: 02 → 03 → 05, 08–10 → 11, 14–15.
- Availability/performance/cost: 03 → 04, 07, 09, 12 → 14–15.
- Architecture change: 02–04 → affected views in 05–12 → 13 → 14–15.
- Review / recovery: 14 → evidence locations and affected records → affected views → 15.

## Artifact registry
Populate this table, or maintain an equivalent generated index. Keep record IDs stable.
Individual records may reside in separate files or named sections of the relevant document.
Use real Markdown links; IDs alone are not file paths.

| ID | Type | Title | Status | Canonical file/section | Owner |
|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD |

## Current priorities and open decisions
- Prioritized quality goals: TBD (links to QR IDs).
- Key accepted decisions: TBD (links to ADR IDs).
- Top governance gaps: TBD (links to QR/CON/FF/RISK IDs).
- Open decisions and assumptions: TBD.
