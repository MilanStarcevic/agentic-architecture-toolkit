# Worked example — capacity and recovery

> Entirely fictional, for illustrating the knowledge model. Numbers, IDs, systems and decisions
> below are examples, not approved project requirements or evidence. All control implementations
> and approvals remain hypothetical.

## Architecture context
A client sends pricing requests through an API to a rating service that retrieves inputs from
a managed data store. The caller needs predictable interactive latency and graceful handling
of capacity changes. A network interruption or scaling failure must not lose committed data.
All example identifiers are namespaced EXAMPLE- to avoid collision with real project records.

| ID | Record | Example definition |
|---|---|---|
| EXAMPLE-STK-001 | Stakeholder | Product service owner |
| EXAMPLE-GOAL-001 | Goal | Provide predictable interactive pricing during peak demand |
| EXAMPLE-ASR-001 | ASR | Support synchronous pricing requests through a stable API |
| EXAMPLE-BB-001 | Building block | Pricing API and worker pool |
| EXAMPLE-BB-002 | Building block | Managed data store |
| EXAMPLE-IF-001 | Interface | Pricing REST API |
| EXAMPLE-DATA-001 | Data | Versioned pricing inputs; committed accepted requests |
| EXAMPLE-ENV-001 | Environment | Approved multi-zone staging topology representative of production |

```mermaid
flowchart LR
    W["Client workbench"] -->|Pricing request| G["Pricing API"]
    G --> P["Worker pool"]
    P --> D["Managed data store"]
    G -. telemetry .-> M["Observability"]
    P -. telemetry .-> M
    D -. telemetry .-> M
```

## Quality scenarios (example proposed)
| QR | Conditions | Expected outcome / measure |
|---|---|---|
| EXAMPLE-QR-001 performance | Sustained 10–100 requests/s for 10 min with representative data; dependency healthy; warmed service | p95 successful-request latency ≤ 400 ms and errors ≤ 0.5% over the complete window |
| EXAMPLE-QR-002 performance / flexibility | Step from 10 to 200 requests/s; representative staging topology; sustained 10 min | After the first 60 s, p95 successful-request latency ≤ 800 ms in each 1-minute window; errors ≤ 1% over the full 10 min |
| EXAMPLE-QR-003 reliability | Inject loss of one worker instance in staging under 100 requests/s; preserve dependency availability | Service recovers to ≥ 99% successful requests per 1-minute window within 2 min; no lost committed accepted requests in the test ledger |
| EXAMPLE-CON-001 constraint | All externally reachable pricing endpoints | Authentication is required; approved exemptions absent |

Precise measurement: latency is from the client load-generator request dispatch to final
response for completed successful requests; success-rate denominators include failed/timed-out
attempts; use a unique request ID and independent test ledger; capture virtual user workload,
payload mix, deployment revision, duration, dependency condition and all error counts.
Sample minimum response volume, exact representative dataset and timeout must be agreed
before a real gate is enabled. Infrastructure limits and load generator saturation must
be distinguished from service failures.

## Proposed architectural decision
EXAMPLE-ADR-001: use a stateless horizontally scalable worker pool with a separately managed
durable data store and bounded request retries, rather than one capacity-fixed worker.

- Drivers: EXAMPLE-QR-001, EXAMPLE-QR-002, EXAMPLE-QR-003, EXAMPLE-ASR-001.
- Why: scaling and worker replacement can occur without moving in-memory session state.
- Trade-offs: coordination/telemetry complexity, scaling delays, concurrency and higher
  infrastructure cost; dependencies can become the bottleneck.
- Proposed design: autoscaling backed by metrics, request identifiers and idempotency where
  required, bounded timeouts, readiness checks and monitoring. Final retry semantics and quota
  are open decisions; a worker pool alone does not demonstrate resilience.
- Validation: representative workload experiment and failure drill, with evidence from actual
  measurements. Proposed; not an accepted decision.

## Proposed verification plan
| FF | Protects | Measurement and implementation approach | Classification |
|---|---|---|---|
| EXAMPLE-FF-001 | EXAMPLE-QR-001, EXAMPLE-QR-002 | Load-test script plus telemetry assertions using workload-specific criteria above. Use representative deployment, check generator capacity and record latency/error windows. | Holistic, triggered, dynamic acceptance by workload profile, automated |
| EXAMPLE-FF-002 | EXAMPLE-QR-003 | Staging fault-injection exercise combined with client success/recovery telemetry and reconciliation of the accepted-request ledger. | Holistic, triggered, static criteria, hybrid |
| EXAMPLE-FF-003 | EXAMPLE-CON-001 | API access matrix and automated tests: anonymous requests to protected routes are rejected; authorized requests remain valid. Independently inspect route coverage. | Atomic or holistic according to test scope, triggered, static, automated |
| EXAMPLE-FF-004 | EXAMPLE-QR-001, EXAMPLE-QR-002 | Continuous production SLI dashboard/alert on latency and failures with conditional workload bands, approved sample minimum and missing-signal behavior. | Holistic, continual, dynamic acceptance, automated |

For the dynamic controls, the approved traffic profile would determine which threshold applies.
The high-load experiment is not interchangeable with steady-state production monitoring:
a production policy must explicitly define observed traffic bands, peak transitions,
window boundaries, valid measurement population and sampling. Causal recovery is exercised
by a separate controlled fault test, not inferred from monitoring alone.

## Coverage and evidence
| Driver | Design | Verification | Evidence | Coverage |
|---|---|---|---|---|
| EXAMPLE-QR-001 | EXAMPLE-ADR-001 | EXAMPLE-FF-001, EXAMPLE-FF-004 | Not run | Proposed |
| EXAMPLE-QR-002 | EXAMPLE-ADR-001 | EXAMPLE-FF-001, EXAMPLE-FF-004 | Not run | Proposed |
| EXAMPLE-QR-003 | EXAMPLE-ADR-001 | EXAMPLE-FF-002 | Not run | Proposed |
| EXAMPLE-CON-001 | Authentication strategy TBD | EXAMPLE-FF-003 | Not run | Gap until design and check approved |

For each FF, register the actual test/policy/dashboard paths, approved thresholds and
execution context. Validate known passing/failing/missing-data conditions before enforcing.
The prepared table demonstrates traceability, not actual implemented fitness functions.

## Broader governance examples (independent of this fictional system)

| Goal | Candidate verifier | Important boundary |
|---|---|---|
| Data sovereignty | Region allowlist policy plus inventory and end-to-end data-flow evidence | A region policy does not alone establish where all data is processed or accessed |
| Technical debt reduction | Time-dependent allowed violation count with approved schedule and expiring exceptions | Record baseline and target dates; never reset the baseline silently |
| Operational readiness | Cross-reference service catalog, SLO dashboard, on-call owner and runbook; drill against a rubric | Presence of documentation does not prove recovery ability |
| Cost per completed business action | Billing/usage data divided by valid business completions over a defined window | Account for shared-cost allocation, retries, missing billing data and workload changes |
