---
name: architecture-review
description: Review architecture documentation and approved intent for completeness, traceability, cross-view consistency,
  trade-offs, governance coverage and implementation drift. Produce evidence-backed findings; optionally save a report if
  requested. Use for design reviews, changes and periodic governance assessments.
disable-model-invocation: true
argument-hint: '[scope, ADR IDs, PR/diff, or write-report]'
---

# Review architecture and conformance

**Task / scope:** $ARGUMENTS

Default to read-only. Create a report file only if the human explicitly asks to save one;
do not modify architecture, code, tests, statuses or governance controls during review.

## Establish review scope and sources
1. Read `AGENTS.md`, the architecture index/conventions and the review checklist in
   `docs/architecture/99-foundations.md`. Retrieve the documents, records, and approved
   baseline relevant to the requested scope. For a changed scope, inspect Git
   status/diff, including untracked relevant files; do not modify the worktree.
2. Identify whether this is documentation/design review, as-built comparison, or
   governance evidence review. State which code, IaC, contracts, deployments, metrics,
   test reports, environments and revisions are actually accessible.
3. Distinguish approved requirements/decisions from proposals and observed state.
   Missing sources, unapproved design, unavailable environments and stale evidence are
   review limitations, not evidence of architectural compliance.

## Review systematically
- **Completeness:** confirm stakeholder concerns, goals, applicable constraints, quality
  characteristics, relevant architectural views, decision rationale and risks. For
  each quality characteristic, look for a required measurable scenario or explicit
  N/A/unknown rationale. Prefer risk-proportionate findings; avoid penalizing lean docs.
- **Consistency:** check context boundaries against building blocks and interfaces;
  runtime flows against interfaces, concurrency and data ownership; deployment mappings
  against runtime and logical views; operations and delivery against system topology;
  strategy and cross-cutting concepts against decisions/quality requirements.
- **Traceability:** check stable IDs, duplicated canonical definitions, missing targets,
  broken links, lifecycle status, ownership and authority; check supersession,
  exclusions and expiry of exceptions. Check evidence provenance and freshness.
- **Architecture decisions:** check real alternatives, rationale, impact on major
  qualities, negative consequences, risks and confirmation plans. Identify
  contradictions with mandatory obligations or accepted decisions.
- **Governance coverage:** for each applicable approved driver/decision, assess
  whether the control objectively measures/enforces it, partial coverage,
  trigger/environment, approved thresholds, missing-data behavior, results, owner
  and gap. Distinguish control existence, implementation, validation, activation and
  actual compliance. Look beyond source/API checks into infrastructure, security,
  runtime, cost, resilience and operations. An AI assessment is not deterministic evidence.
- **Drift:** where actual evidence is available, compare observed implementation with
  accepted intent. Cite source path/revision/line, metric/report timestamp and scope.
  Do not promote as-built patterns to accepted architecture automatically.

If configured safe read-only verifiers exist and the user requests execution, inspect
their commands and run only those within allowed permissions and scope. A potentially
disruptive benchmark, deployment, fault experiment or live policy mutation needs
separate approval and is not part of this review. Mark any unexecuted checks not run.

## Deliver actionable findings
| Severity | Finding and ID | Expected intent / evidence | Actual evidence / limitation | Recommendation / owner |
|---|---|---|---|---|

Use critical/high/medium/low or informational with rationale; distinguish
confirmed violation, suspected issue, gap, and suggestion. Include file paths and
record IDs, avoid invented evidence and speculative assertions about compliance.
Group duplicate findings. List scope, evidence inspected, remaining unknowns,
unexecuted checks and top recommended actions.

If requested to save a report, place a dated draft in
`docs/architecture/reviews/` (or established location) with status and evidence links;
do not update the approved baseline. Propose the appropriate next command(s),
e.g. `/architecture-design`, `/architecture-decision` or `/fitness-function-design`.
Never approve your own findings or automatically remediate.
