---
name: fitness-function-implementation
description: Implement, integrate and validate explicitly authorized fitness function specifications using repository-native
  tests, policies, pipelines, monitoring definitions or manual rubrics. Record real evidence and protect approved quality
  criteria. Use after approval of specific fitness function IDs; never deploy or activate blocking controls without separate
  authorization.
disable-model-invocation: true
argument-hint: '[approved FF IDs; optional plan-only]'
---

# Implement and verify approved fitness functions

**Task / scope:** $ARGUMENTS

## Gate on explicit authorization
1. Read `AGENTS.md`, the architecture index/conventions, section 14, the requested
   canonical FF records, their protected QR/CON/ADR records, and relevant views/tools.
   Read the fitness-function and evidence templates. Inspect Git status, protect
   uncommitted unrelated work, and inspect existing verifier and pipeline patterns.
2. Require specific FF IDs and the recorded approval of the exact specification revision,
   scope, criteria, environment and authorized owner. Approval of an architecture
   decision is not approval of its proposed verifier or production execution. A slash
   command alone is insufficient. If references, owner, metric, threshold, safety or
   approval are ambiguous, stop the affected work and ask. For `plan-only`, create no files,
   execute no tests and supply the plan including missing prerequisites.
3. Check for conflicts with protected architecture rules, exceptions and existing
   controls. Do not change the approved definition to make implementation easier.
   If not implementable as written, explain the gap and request revised authorization.

## Develop an implementation plan and execute within scope
- Map each specification to repository-standard mechanisms. Prefer existing native
  toolchain and CI/monitoring patterns over new dependencies. Identify files to
  change, dependency/tool prerequisites, permissions, execution cost and test safety.
  Review any proposed new material dependency or nonlocal action with the owner.
- Implement only authorized controls. Use established directories for actual tests,
  IaC policies, monitoring queries, dashboards/alerts, workflow jobs or manual rubrics.
  If none exist, propose paths suitable to the stack, not fictitious universal tool support.
  Keep executable code/configuration separate from FF documentation; link the exact
  fully implemented artifacts and invocation.
- Keep CI/CD orchestration separate from verifier logic where practical. Document
  standalone invocation (command/API or manual procedure), prerequisites, inputs,
  result semantics and evidence output. If CI/CD tooling is unspecified, implement
  only the authorized provider-neutral verifier and propose integration options;
  do not introduce a pipeline provider or create speculative provider-specific files.
- Implement required thresholds, dynamic formulas and temporal schedules faithfully;
  validate input/measurement scope, units, sampling, boundary/empty/stale behavior,
  failure/unknown exits and remediation message including protected IDs. Avoid
  vacuous success when a selector matches no objects or telemetry is missing.
- Ensure safety: no production load/fault tests, deployments, policy assignments,
  external publication, secret access, costly remote runs or live service changes
  without separate explicit authorization. Prefer fixtures, mocks, policy dry-runs,
  test environments, recorded telemetry and local static analysis. Honor tool
  permissions and enterprise constraints; do not auto-escalate.
- Integrate into the intended lifecycle using normal repository mechanisms. Default
  new gates to non-blocking/report-only until activation approval is recorded; do
  not alter existing gate dispositions. For deployment/runtime checks, generate
  versioned configuration and instructions; do not apply it to live systems.
  Non-blocking reporting is not conformance or enforcement.
- For manual controls, produce the approved rubric and durable evidence form;
  don't treat the existence of a checklist as successful assessment.

## Validate the verifier itself
1. Exercise known pass and fail inputs, boundary conditions and missing/stale data or
   empty selection cases as appropriate. Validate coverage and ensure nonconformance
   yields the intended failure/alert/report. Use deterministic fixtures where possible.
2. Run available safe local/test-environment commands only within authorization;
   record commands, inputs, environment, revision, timestamp and results.
   If a tool, data source, external service or required workload is unavailable, report
   not-run/inconclusive and what is required. A compile/lint success alone does not
   validate a runtime FF; passing fixtures alone do not establish production compliance.
3. On failures of the system under test, keep criteria intact. Report actual violations
   and propose appropriate remediation; do not automatically rewrite unrelated
   production code, adjust baselines, skip tests or add waivers to produce a pass.
4. Inspect verifier code/configuration against the approved specification, false
   negative/positive cases, cost and permissions. Request independent owner review
   before activation; do not self-approve or turn on an unapproved blocking control.

## Record evidence and lifecycle accurately
- Update FF records with exact implementation paths, integration, invocation, actual
  validation, known limitations and evidence links; add EVD records using
  `docs/architecture/evidence/EVD-NNN-slug.md` or existing evidence storage conventions.
  Record only sanitized summaries and protected references, not sensitive raw data.
- Mark implemented only when the specified artifact exists; validated only when the
  required verifier validation was actually performed successfully for the stated
  scope; mark active only when separately approved and activation is evidenced.
  If full implementation/validation is blocked, preserve the prior status and
  report partial progress. Record activation approval separately from implementation.
- Update section 14 register and traceability, relevant links, risks and artifact index.
  A validated verifier may still detect a violation; distinguish control validation
  from system compliance. Do not assert “passed in production” from local evidence.

## Return
1. Scope/approval, FF IDs and changed files.
2. Exact commands run and pass/fail/inconclusive/not-run results with evidence.
3. Limitations, actual system violations, remaining prerequisites and needed decisions.
4. Proposed rollout/activation plan and review checklist.

Do not commit, push, deploy, roll back or activate production resources unless
separately requested and authorized under the repository's established procedure.
