---
name: architecture-design
description: Compare architecturally meaningful solution options against documented drivers and quality scenarios. Propose
  a target design, architecture views, trade-offs and risks; prepare proposed ADRs without approving a choice. Use for new
  designs or material architecture changes.
disable-model-invocation: true
argument-hint: '[problem, scope, or driver IDs]'
---

# Design architecture collaboratively

**Task / scope:** $ARGUMENTS

## Read context and establish decision scope
1. Read `AGENTS.md`, the architecture index, conventions, and relevant sections 01–04.
   Retrieve the exact ASR/CON/QR records, accepted ADRs and affected views in sections
   05–12. Examine section 15 for assumptions and risks and existing controls in 14.
2. Determine whether this is greenfield or a change to an existing architecture.
   Inspect available implementation evidence only as needed; distinguish current,
   target and candidate structures. Check Git status and preserve unrelated work.
3. Identify required drivers, priorities, boundaries, obligations, dependencies and
   decision authority. If a material driver is undefined, ask a focused question or
   describe a bounded assumption; do not invent a threshold.
4. Stop affected choices that conflict with approved constraints or decisions. Present
   conflicts and escalation instead of silently treating a proposed choice as a waiver.

## Produce credible alternatives
- Frame the problem and decision boundary. Identify at least two substantively different
  options if feasible, including reuse/current-state/no-change when relevant. If only one
  option is feasible, explain the hard constraints that eliminate alternatives.
- For each option, describe structure, runtime interactions and failures, interfaces,
  data ownership, deployment/operations and cost/security implications as applicable.
  Keep views comparable in scope and level of detail.
- Evaluate options against the actual QR/ASR/CON IDs. For each dimension record
  supports / partial / violates / unknown with rationale, trade-offs and relevant evidence.
  Quantify only when defensible; cite assumptions, measurement gaps or experiments.
  Eliminate options violating hard constraints unless a separately approved exception exists.
- Consider whole-system impacts rather than only code structure: availability, capacity,
  recovery, privacy, security, compatibility, integration, operability, flexibility,
  maintainability, safety, cost and domain concerns. Identify tensions between qualities.
- Recommend one option when evidence supports it, but label it a recommendation. Avoid
  fabricated scores, benchmark values or operational commitments. For material uncertainty,
  propose a scoped spike/prototype/experiment and objective success criteria.

## Document candidates and request decisions
Use `docs/architecture/templates/adr.md` for proposed decisions. Create separate proposed
ADRs only where a real choice is needed; use default `docs/architecture/decisions/` if
none exists. Give new records stable IDs, cross-links, clear proposed status, and
decision owners or TBD. Do not overwrite accepted records.

Update draft/candidate content in `04-solution-strategy.md` and relevant sections 05–12
as appropriate. Clearly label candidate views; preserve approved target and actual views.
Use Mermaid or another existing text-based model with explicit scope, direction and legend.
Keep a concise textual description for AI clients. Update decision/register, index and
risks under 13/15. Identify candidate confirmation mechanisms but defer executable control
design to the fitness-function skill.

Ask the architect to choose the option(s), request revisions or authorize more evidence.
Do not mark any option accepted. Do not implement application code, alter infrastructure,
introduce dependencies or enable quality gates as part of design.

## Return
- Decision question, candidate ADR IDs, comparative trade-off matrix, recommendation
  and uncertainty/experiments.
- Files changed and views still needing confirmation.
- Exact choices and approval authority needed.

Next: `/architecture-decision <ADR IDs and explicit decision/approval>`.
