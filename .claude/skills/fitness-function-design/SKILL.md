---
name: fitness-function-design
description: Design objective architectural fitness functions from approved quality scenarios, constraints and decisions,
  across code, data, APIs, infrastructure, security, performance, resilience, runtime, cost and operations. Create reviewable
  proposals and coverage mapping, not executable controls.
disable-model-invocation: true
argument-hint: '[QR/CON/ADR IDs, quality area, or all approved drivers]'
---

# Design architectural fitness functions

**Task / scope:** $ARGUMENTS

## Toolchain neutrality
Do not assume any pipeline provider or repository host. Identify appropriate execution
contexts (local, build, release, deployment, scheduled, continual or manual).
Prefer independently invocable verifiers and defer provider-specific integration
until the project toolchain is known and approved.

## Read and scope
1. Read `AGENTS.md`, the architecture index/conventions, sections 02, 03, 13–15,
   the referenced approved drivers, relevant views in 04–12, and
   `docs/architecture/templates/fitness-function.md`. Read existing FF and EVD records.
2. Check Git status and preserve unrelated changes. Identify the protected scope,
   decision authority, environments, architecture maturity and existing tests,
   tools, pipelines, platform policies, metrics, runbooks and evidence. Inspect
   their actual definitions when available; do not assume the stack or toolchain.
3. If a driver is ambiguous, unapproved or not measurable, propose a concrete quality
   scenario and ask the owner to clarify. A speculative verifier may be a proposal
   but never an approved requirement or blocking gate.

## Evaluate coverage and design candidates
For all scoped approved drivers, determine whether verification is missing, partial,
covered by a suitable existing mechanism, or N/A with rationale. Do not generate
duplicate checks when existing evidence is adequate. Prioritize impact and feasibility.

Consider the full applicable quality model from section 03 and mechanism lenses from
section 14. Evaluate source-level, integration, deployed configuration, real runtime,
data-driven and operational evidence; not every architectural quality is statically
observable. Identify safety constraints and cross-team/external dependencies.

Choose the appropriate mechanism from the actual project context (e.g. language-native
architecture tests, contract checks, dependency/security scanners, IaC/cloud policy,
controlled load or fault tests, telemetry queries, restore drills, cost/usage
measurements, reproducible manual rubrics). Consider build-time, deployment-time,
periodic and continuous signals. A linter cannot establish true availability; cloud
region policy cannot alone establish data sovereignty.

For each proposed check:
- Specify exact protected QR/CON/ADR IDs, failure mode, scope, owner, evidence source,
  limitations and uncovered aspects. Link to real sources; if none exist, say TBD.
- Define metric/property, measurement population, units, statistic, interval, workload,
  environment, tolerance, expected boundary behavior, missing/stale/empty data behavior,
  and acceptance threshold derived from approved intent. If no threshold is approved,
  label the proposed value as unapproved and do not invent approval.
- Classify all dimensions: atomic/holistic; triggered/continual; static/dynamic criterion;
  automated/manual/hybrid; time-invariant/time-evolving; generic/domain-specific.
  For dynamic or temporal checks, explicitly specify inputs, formula/schedule,
  versioned baselines and evaluation time. Continuous monitoring does not imply a dynamic
  criterion. Validate domain-specific meanings rather than assuming them.
- Compare plausible mechanisms, choose an approach with rationale, specify trigger and
  cadence, proposed output and evidence retention, enforcement and escalation.
  Use warn/report-only rollout as appropriate; state the criteria for making a gate blocking.
- Define verifier test cases: known conformant, known violating, exact boundary,
  missing/stale/empty coverage, measurement noise and false-positive/negative risks.
  Specify non-disruptive test environment, permissions, and operational and cost limits.
- For manual/hybrid controls, specify repeatable rubric, required evidence, assessor,
  frequency and approval process. LLM-generated judgment may support review but is not
  deterministic conformance; specify how human or computational evidence determines outcome.

## Materialize the proposals
Create or update `docs/architecture/fitness-functions/FF-NNN-slug.md` using the template,
or use the established canonical location. Allocate stable unused IDs, populate
`measures`/`enforces` relationships as applicable, and set status to proposed.
Preserve existing active controls and approved thresholds. Propose revisions to them
separately; never silently downgrade an existing active check.

Update section 14 coverage inventory and traceability links, artifact registry and relevant
owned gaps/risks. Record existing valid evidence separately from proposed and not-run
controls. Include an implementation authorization request listing exact FF IDs,
specification revision, criteria, environment, limit, intended integration, risk and owner.

## Return
- Coverage before/after proposal (not after implementation), gaps and priorities.
- FF proposal IDs/files, mechanism choice, trigger and classification.
- Proposed threshold/measurement questions, required access and approval requests.
- Exact next command for approved scope: `/fitness-function-implementation FF-NNN`.

Do not implement code, modify CI/CD or monitoring configuration, run cloud or load
tests, enable enforcement, mark controls validated, or approve your own proposals.
