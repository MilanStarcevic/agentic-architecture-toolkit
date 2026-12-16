---
document: 14-governance
status: draft
owner: TBD
last_reviewed: TBD
---

# Architecture governance and fitness functions

Translate intended architecture into risk-proportionate verification and keep evidence linked to architectural intent.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Governance operating model
- Mandates, architecture owners, decision rights, review responsibilities and escalation: TBD.
- Trigger events (feature, ADR, scope, platform change, release, incident, periodic review): TBD.
- Waiver process and expiry tracking: TBD; see [exception template](templates/exception.md).
- Scope: application code, API, data, infrastructure, security, runtime, integration,
  operations, cost, external obligations and organization-dependent processes.
- For agents, approved decisions/quality scenarios are input; generated checks remain
  candidates until reviewed, tested and registered. The architect approves material
  thresholds and acceptance criteria; do not confuse a generated test with an approved control.

## Coverage inventory
| FF ID | Protects (QR/CON/ADR) | Scope | Signal / success criteria | Mechanism | Trigger | Owner | Enforcement | Status / evidence |
|---|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

For each material control, use [fitness function template](templates/fitness-function.md).
The default individual FF record location is `fitness-functions/`. Use
`/fitness-function-design` and `/fitness-function-implementation` as separate
reviewable workflows; see the [workflow guide](17-claude-workflow.md).
Record human authorization of the exact FF specification before implementation;
record separate activation approval before enabling blocking/enforced checks.
Keep executable implementations in existing test, policy, workflow, observability or cloud
configuration locations; reference implementation and version rather than duplicating code here.
If evidence need is manual, define a repeatable rubric, evidence and sign-off.
The governance model is CI/CD-agnostic. Choose execution contexts and tools based on
fitness-function semantics and the project's approved toolchain. Keep verifier logic
independent of orchestration when feasible; document invocation, inputs, outputs and
evidence. Leave provider-specific integration open if the project has not selected it.

## Fitness function proposal and implementation workflow
1. Identify the exact approved goal, decision or constraint to protect. If ambiguous, propose a
   measurable quality scenario and obtain agreement before creating a blocking check.
2. Inspect actual architecture, deployment footprint, telemetry and existing verifiers.
3. Identify failure modes and select the observable property or evidence needed. Decide whether
   the check should be local (atomic), cross-system (holistic), static, dynamic, triggered,
   continual, temporal, automated or manual; consider domain specificity.
4. Propose the measure, units, threshold, workload/environment, scope, exclusions, sampling,
   trigger/cadence, evaluation and missing-data behavior; compare candidate mechanisms, costs and coverage.
5. Select appropriate technology (not always an architecture-test library). Implement
   verifiers, monitoring, policies or review rubrics and integrate into the appropriate lifecycle.
6. Validate the verifier itself: known conformant and violating examples, insufficient/absent
   data, boundary conditions, false positives/negatives, runtime and operating cost.
7. Baseline existing violations only with approved scope and remediation plan. Start with report
   mode when risk/measurement is uncertain; enable blocking only after authorized review.
8. Record evidence, owner, limitations, approval and remediation process. Re-evaluate at
   agreed intervals and when protected requirements or implementation change.

## Coverage lens (illustrative examples, not project mandates)
| Architectural concern | Possible objective evidence / mechanism | Where it runs |
|---|---|---|
| Functional suitability | Domain invariant/critical-path scenario test | Integration, release |
| Performance and capacity | Load test, p95 latency budget, scaling and saturation metrics | Release, scheduled, continual |
| Compatibility | Contract tests, schema evolution and version compatibility | PR/CI, integration |
| Interaction capability | Accessibility tooling plus manual user evaluation against rubric | CI/release |
| Reliability | Restore/recovery exercise, fault-injection experiment, availability SLI | Staging, scheduled, production SLO |
| Security | Static/dependency/security checks, authorization tests, configuration and audit policy | CI, deployment, continual |
| Maintainability | Dependency and coupling rules, complexity or trend measurements | PR/CI, periodic |
| Flexibility | Migration/upgrade, scale or environment portability test | Scheduled/release |
| Safety | Hazard scenario, fail-safe test, authorized assessment with evidence | Pre-release, periodic |
| Privacy/data residency | Regional IaC/cloud policy plus inventory and data-flow evidence | CI, deploy, continual |
| Operability | Service ownership, telemetry correlation, alert/runbook drill | Release, scheduled |
| Cost/sustainability | Cost per business transaction, resource budget, anomaly monitoring | Continual/periodic |
| Temporal risk/debt | Approved trend/threshold schedule, expiring exception and baseline review | Scheduled |

These examples are options, not requirements. Select controls using impact, risk and feasibility.
Automated reviews by an LLM are useful to surface issues; their probabilistic output is not itself
equivalent to deterministic evidence. Manual/interpretive assessment must have an explicit rubric
and an accountable human reviewer.

## Classification dimensions
Classify each FF independently: scope (atomic/holistic), invocation (triggered/continual),
criterion (static/dynamic: fixed versus context-dependent acceptance), execution
(automated/manual/hybrid), temporal behavior (time-invariant/time-evolving), domain specificity
(generic/domain-specific). A continually monitored metric may still use a static threshold.
Timing is separate from whether acceptance criteria vary with workload or time.

## Evidence and enforcement
Record source, timestamp, scope, artifact revision/environment, measurement or result,
and limitations; pass/fail/inconclusive/not-run are distinct. A missing or stale required signal
must not silently pass. Define whether fail blocks PR/release, denies provisioning,
raises an operational alert, or requests manual review. Do not create production tests that
disrupt users without explicit approval and controls.

Protect verifier source, thresholds, workflow, exemptions and baselines by review/permissions.
An agent can propose changes but must not self-approve or weaken evidence requirements.
Record actual evidence and retain it according to approved policy; do not copy sensitive logs.

## Traceability and coverage review
| Driver ID | Accepted ADR / design | FF ID / manual review | Evidence link / date | Coverage (covered/partial/gap/N/A) | Owner / next action |
|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD |

Coverage is not the same as compliance: a control may exist but fail, be inconclusive,
or only cover part of a constraint. Track coverage and verification results separately.
Check that each material QR/CON connects to appropriate evidence or an explicit,
owned gap; accepted ADRs with enforceable properties are covered where proportionate.
Review conflicts, cross-view consistency, orphaned records and test/evidence staleness.
