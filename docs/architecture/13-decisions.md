---
document: 13-decisions
status: draft
owner: TBD
last_reviewed: TBD
---

# Architecture decision register

Maintain architecture-significant decisions and why they were made.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Decision register
| ADR ID | Decision | Status | Owner / decision authority | Affected ASR/QR/CON | Record |
|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD |

Use [ADR template](templates/adr.md). Store independent decisions as Markdown files in
a project-chosen directory (default `decisions/`) or in individual stable-ID
sections of this document. Use `/architecture-decision` in Claude Code to propose
or record an explicitly approved decision, then trace affected views and controls;
see the [workflow guide](17-claude-workflow.md).

## When to record an ADR
Capture choices that affect important qualities, boundaries, contracts, data, platform,
security, cost, nontrivial dependencies or changeability. Record material trade-offs and
rejected options. Avoid documenting every local implementation decision.

## Lifecycle
Propose before irreversible decisions; identify decision authority and consulted stakeholders.
Accept only with authorized approval and evidence/validation plan; record date and scope.
Do not rewrite accepted decision history to match current implementation: create a
superseding record and update current authority references. Document unresolved implications,
known risks, assumptions, required fitness functions and review triggers.
