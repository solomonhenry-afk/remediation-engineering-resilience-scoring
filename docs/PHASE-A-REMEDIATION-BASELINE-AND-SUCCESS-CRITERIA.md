# Phase A — Remediation Baseline and Success Criteria

## Objective

Establish the baseline security exposure, remediation objectives, validation requirements, and resilience success criteria for Lighthouse Technology.

Task 4 measures whether remediation work produces measurable improvement across enterprise security architecture, detection engineering, network security infrastructure, GRC control validation, and IAM governance.

## Remediation Inputs from Previous Domains

| Domain | Existing Evidence | Remediation Relevance |
|---|---|---|
| Domain 1 | Threat models, asset classification, control architecture | Defines high-value assets, attack scenarios, and required control objectives |
| Domain 2 | SIEM detections, Sysmon telemetry, Splunk investigations, incident workflows | Measures detection coverage, alert quality, investigation readiness, and response evidence |
| Domain 3 | VLAN design, firewall policy engineering, Suricata IDS/IPS, east-west traffic analysis | Measures segmentation effectiveness, policy reduction, network exposure, and traffic control validation |
| Domain 4 Task 1 | Risk telemetry pipeline and normalized risk events | Supplies governance-grade telemetry and evidence correlation |
| Domain 4 Task 2 | Automated control validation and drift detection | Supplies continuous control test results and remediation verification |
| Domain 4 Task 3 | IAM attack-surface and privilege graph analytics | Supplies identity exposure, blast radius, toxic-permission findings, and IAM remediation priorities |

## Baseline Security Exposure Categories

| Exposure Category | Baseline Condition | Desired Remediation Outcome |
|---|---|---|
| Firewall policy exposure | Excessive, duplicate, broad, or undocumented rules | Reduced rule count, documented business purpose, least-privilege traffic flow |
| Network segmentation | Unnecessary east-west reachability | Restricted lateral movement and validated trust boundaries |
| IDS/IPS coverage | Incomplete visibility or unvalidated alerting | Verified detection coverage for critical traffic and attack behaviors |
| Identity privilege exposure | Dormant admins, toxic permissions, excessive group membership | Reduced privilege paths and lower identity blast radius |
| Service-account governance | Missing ownership, excessive access, weak review process | Accountable ownership, scoped privilege, validated lifecycle controls |
| Logging and telemetry coverage | Missing, inconsistent, or uncorrelated security events | Increased evidence quality, detection coverage, and governance traceability |
| Control drift | Controls degrade after remediation | Continuous validation and drift detection |

## Resilience Success Criteria

A remediation action is considered effective only when it produces evidence of improvement.

| Metric | Measurement | Success Indicator |
|---|---|---|
| Attack-surface reduction | Reduction in reachable assets, open paths, broad rules, or privilege relationships | Lower exposure score |
| Residual-risk reduction | Baseline residual risk compared with post-remediation residual risk | Measurable decrease |
| Control effectiveness | Validation test pass rate and drift status | Control remains effective |
| Detection coverage | Percentage of critical assets and attack scenarios producing telemetry | Increased coverage |
| Identity blast-radius reduction | Reduction in critical assets reachable through privileged identities | Lower blast-radius score |
| Remediation timeliness | Time from finding creation to validated closure | Reduced MTTR |
| Evidence integrity | Evidence artifacts hashed, traceable, and validated | Complete audit trail |

## Task 4 Engineering Principle

Remediation is not complete when a ticket is closed.

Remediation is complete when the enterprise can demonstrate:

1. the exposure existed,
2. the remediation action was implemented,
3. the control was validated,
4. the risk score was recalculated,
5. the evidence was preserved,
6. the improvement was reported to stakeholders.

## Phase A Deliverables

- Remediation baseline model
- Cross-domain remediation inventory
- Resilience success criteria
- Measurement framework
- Validation requirements
- Evidence requirements
