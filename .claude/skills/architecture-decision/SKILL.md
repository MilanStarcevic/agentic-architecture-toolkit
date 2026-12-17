---
name: architecture-decision
description: Capture an architecture decision, prepare or revise a proposed ADR, or record a verified human approval and update
  affected architecture documentation and traceability. Use only for recording explicit decisions or proposing ADRs; never
  self-approve.
disable-model-invocation: true
argument-hint: '[ADR ID or decision and approval details]'
---

# Record architecture decisions

**Task / scope:** $ARGUMENTS

## Identify the decision and authority
1. Read `AGENTS.md`, the index, conventions, section 13, and the ADR template at
   `docs/architecture/templates/adr.md`. Locate the existing ADR if an ID is given;
   otherwise inspect relevant ASR/QR/CON records and architecture views.
2. Inspect Git status and existing ADR IDs; preserve unrelated work. Clarify whether the
   request is to propose, revise, accept, reject or supersede a decision.
3. Look up the project's architecture approval authority and applicable delegated scope.
   A slash-command invocation, a recommendation, a vague “looks good”, or an inferred
   implementation choice does not by itself authorize acceptance.
4. For acceptance, rejection or supersession, require an explicit choice and approval
   by the recorded authorized owner or a durable referenced approval. If authority,
   decision scope, mandatory constraint conflict or consequential unresolved trade-off
   is unclear, ask. Do not infer identity from a username or fabricate approval.

## Write or update the ADR
- Use the canonical existing record if present. Otherwise instantiate the ADR template
  at `docs/architecture/decisions/ADR-NNN-slug.md` or the project's established location.
- Record context, decision drivers (IDs), viable options and their actual trade-offs,
  selected or proposed option, consequences, risks, confirmation plan, review triggers,
  owner, status and provenance. Preserve user rationale and distinguish assumptions.
- For an explicitly approved choice, capture approving authority, date/source and
  decision scope; set status to accepted (or rejected as explicitly directed).
  A draft without approval stays proposed. Record a human rejection accurately.
- Do not overwrite history of an accepted decision with a materially different choice.
  Create a new proposed/accepted ADR with a supersedes relation; mark the predecessor
  superseded only when the replacement is actually accepted, and update authority links.
- Do not waive an external obligation or create unapproved exceptions. Use the documented
  exception process, or report an owned open issue.

## Propagate within scope
1. Trace direct and indirect impacts across strategy, context/interfaces, building blocks,
   runtime, data, deployment, cross-cutting concepts, engineering and operations.
2. Update only affected intended-design sections consistent with the recorded status.
   Do not present candidate or planned artifacts as implemented; preserve actual-state evidence.
3. Update section 13 decision register, the artifact registry, related risks and link
   typed relationships according to section 00. Add/adjust traceability links using
   exact IDs and relative paths; avoid copying the full rationale to each page.
4. Identify affected existing fitness functions, criteria and evidence, including newly
   uncovered requirements. Record gaps or a proposed change in section 14; do not
   weaken, disable, or implement verifiers here.

## Return
- ADR ID, action, lifecycle status and recorded decision authority/provenance.
- Changed files, related requirements and governance implications.
- Conflicts, pending approvals and any further design or verification work.

Next: `/fitness-function-design <accepted ADR ID or approved driver IDs>` for changes
that need verification. No application, pipeline or deployment changes in this skill.
