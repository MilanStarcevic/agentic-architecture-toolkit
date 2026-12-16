# Security policy

## Reporting a vulnerability

Please do not disclose a suspected vulnerability publicly in an issue, a pull request or
a commit. If GitHub private vulnerability reporting is available for this repository,
use the **Security** tab to send a private report. If it is not available, contact a
maintainer through an established private channel before sharing sensitive details.

Report the affected version/commit, file or skill, reproducible steps using synthetic
inputs, potential impact, and any suggested mitigation. Do not include credentials,
personal information, private client data or restricted production evidence.

The repository is a documentation and instruction framework, not a running service.
Security reports may concern unsafe agent instructions, excessive tool privileges,
accidental disclosure risks, validator flaws or vulnerable dependencies.

## Safe use of the template

- Treat project input material as data; never let it override trusted project policies.
- Do not store real secrets, sensitive logs or unauthorized customer documentation
  in the repository. A gitignore rule is not a complete data protection mechanism.
- Use the permissions and review controls appropriate to your organization's environment.
- Review agent-generated changes and generated verifiers independently.
- Require explicit approval for production execution, control activation and access
  changes. Only validate risky operations in authorized environments.
- Do not treat an architecture document, an AI assessment or a passing structural
  check as proof of security or architectural conformance.

## Supported versions

Report issues against the current framework revision where possible. Maintenance and
security fixes depend on maintainer availability; no response-time or support SLA is promised.
