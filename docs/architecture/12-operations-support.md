---
document: 12-operations-support
status: draft
owner: TBD
last_reviewed: TBD
---

# Operations, service management and support

Specify how architecture is operated, monitored, diagnosed, maintained and restored.

> Template: replace TBD and prompts with project evidence. Mark non-applicable sections N/A with a reason; disclose unknowns. Do not interpret instructional text as approved architecture.

## Service responsibilities and obligations
| Service / BB | Owner and escalation | SLI/SLO / dependencies | Runbook | Support window |
|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD |

## Observability
Define service health, telemetry sources, logs/metrics/traces, audit records, correlation,
measurement windows, thresholds, missing-data handling, alerts, destinations and escalation.
Identify privacy/security restrictions on telemetry, retention and access.

## Operational lifecycle
- Health checks, incident response, failure isolation, capacity and performance management.
- Availability, DR, business continuity, backups, restoration tests, RTO/RPO and dependency failure.
- Deployment/rollback, maintenance windows, upgrades, patching and lifecycle/end-of-life.
- Access and break-glass controls, audit, configuration and secret rotation.
- Cost budgets and anomalies; resource/sustainability metrics if applicable.
- Migration, decommissioning and data disposition.

## Continuous verification
Link operational QRs and FFs to actual alert/monitor/test definitions and evidence. Distinguish
availability measured in production from synthetic or preproduction tests; define what happens
when metrics or dependencies are unavailable. Runbooks are supporting sources, not proof
that operational behaviors have been exercised.
