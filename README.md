# Remediation Engineering & Resilience Scoring

<p align="center">
  <img src="https://img.shields.io/badge/Domain%204-Enterprise%20GRC%20Intelligence-0B3D91?style=for-the-badge" alt="Domain 4">
  <img src="https://img.shields.io/badge/Task%204-Remediation%20Engineering-1F6FEB?style=for-the-badge" alt="Task 4">
  <img src="https://img.shields.io/badge/Status-Complete-2EA043?style=for-the-badge" alt="Status Complete">
</p>

<p align="center">
  <strong>Measuring whether remediation actions actually reduce enterprise exposure, residual risk, and attack-path opportunity.</strong>
</p>

<p align="center">
  <a href="#-executive-summary">Executive Summary</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-engineering-phases">Engineering Phases</a> •
  <a href="#-resilience-scoring-model">Resilience Model</a> •
  <a href="#-evidence-and-governance">Evidence</a> •
  <a href="#-author">Author</a>
</p>

---

## Executive Summary

Most remediation programs stop at implementation:

> A firewall rule was changed.
> A privileged group was cleaned up.
> A detection rule was added.
> A compliance ticket was marked closed.

That is not proof of improved security.

This project operationalizes **remediation engineering** as a measurable lifecycle. It establishes a before-and-after exposure model, validates remediation outcomes, calculates enterprise resilience, prioritizes remaining risk, and maintains evidence integrity for governance and executive reporting.

The result is a portfolio-grade GRC engineering project that answers the questions security leaders, auditors, and hiring teams should expect a modern security practitioner to answer:

* Did the remediation actually reduce exposure?
* Did residual risk decrease?
* Did control effectiveness improve?
* Can the organization prove the result with evidence?
* Which remaining remediation item should be prioritized first?
* Did the enterprise become more resilient?

---

## Why This Project Matters

Modern GRC teams cannot rely on annual attestations, static spreadsheets, manually collected screenshots, or remediation tickets that claim closure without validation.

Enterprise security now requires:

* continuous evidence generation,
* measurable control effectiveness,
* remediation validation,
* attack-surface reduction tracking,
* residual-risk measurement,
* risk-based remediation prioritization,
* executive cyber-resilience reporting,
* traceable governance evidence.

Task 4 turns remediation from a compliance activity into an engineering discipline.

```text
Finding Identified
      ↓
Baseline Exposure Measured
      ↓
Remediation Action Implemented
      ↓
Post-Remediation State Measured
      ↓
Validation Test Executed
      ↓
Residual Risk Recalculated
      ↓
Evidence Integrity Verified
      ↓
Resilience Score Updated
      ↓
Executive Remediation Decision
```

---

## Strategic Objectives

| Objective                         | Outcome                                                                   |
| --------------------------------- | ------------------------------------------------------------------------- |
| Measure remediation effectiveness | Validate whether controls reduce real exposure                            |
| Quantify residual risk            | Show what risk remains after remediation                                  |
| Score enterprise resilience       | Convert technical outcomes into executive indicators                      |
| Prioritize remediation            | Rank work using exposure, risk, validation, control, evidence, and impact |
| Preserve evidence integrity       | Maintain traceability from executive reports to technical proof           |
| Support continuous assurance      | Enable recurring validation and drift monitoring                          |

---

## Architecture

```text
┌─────────────────────────────────────────────────────────────────────┐
│                   ENTERPRISE SECURITY TELEMETRY                     │
│                                                                     │
│  Active Directory • pfSense • Splunk • Sysmon • Suricata • Linux   │
│  Firewall Rules • IAM Reviews • Attack-Path Data • Control Tests    │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    BASELINE EXPOSURE MODELING                       │
│                                                                     │
│  Network Exposure • Identity Exposure • Detection Gaps              │
│  Service-Account Risk • Control Drift • Attack-Path Opportunity     │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   REMEDIATION VALIDATION ENGINE                     │
│                                                                     │
│  Exposure Target Checks • Residual-Risk Checks                       │
│  Control-Effectiveness Checks • Evidence Completeness Checks         │
│  Pass • Partial Pass • Fail • Review Required                        │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                  RESILIENCE SCORING AND CORRELATION                 │
│                                                                     │
│  Attack-Surface Reduction • Residual-Risk Reduction                 │
│  Detection Visibility • Remediation Timeliness                      │
│  Evidence Integrity • Control Effectiveness                         │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│               EXECUTIVE REMEDIATION INTELLIGENCE                    │
│                                                                     │
│  Priority Queue • Accountable Owner • Target Date                   │
│  Treatment Recommendation • Evidence Register                       │
│  Enterprise Resilience Scorecard • Executive Reports                │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Engineering Phases

| Phase   | Focus                                           | Core Deliverables                                                               |
| ------- | ----------------------------------------------- | ------------------------------------------------------------------------------- |
| Phase A | Remediation baseline design                     | Exposure categories, target-state requirements, remediation dataset             |
| Phase B | Before-and-after exposure modeling              | Exposure reduction, residual-risk reduction, control-effectiveness comparison   |
| Phase C | Remediation validation engineering              | Automated pass/fail validation, evidence requirements, validation summary       |
| Phase D | Resilience scoring and trend analysis           | Enterprise resilience score, resilience dimensions, trend baseline              |
| Phase E | Risk correlation and remediation prioritization | Priority scoring, ownership, treatment recommendations, executive queue         |
| Phase F | Evidence integrity and portfolio packaging      | Evidence-integrity register, consolidated executive report, screenshot register |

---

## Exposure Domains

| Domain                         | Exposure Measured                                                         | Example Remediation                                               |
| ------------------------------ | ------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| Network Security               | Firewall exposure, unnecessary service access, east-west reachability     | Rule reduction, segmentation enforcement, trust-boundary controls |
| Detection Engineering          | Missing visibility, weak alert coverage, delayed investigation capability | Detection tuning, logging expansion, SIEM correlation             |
| Identity and Access Management | Privileged group exposure, attack paths, dormant administrative access    | Privilege reduction, MFA enforcement, account governance          |
| Service Account Governance     | Unowned accounts, excessive permissions, lifecycle gaps                   | Ownership assignment, scope reduction, rotation validation        |
| GRC Control Validation         | Control drift, incomplete evidence, unverified control operation          | Automated validation, evidence generation, recurring assurance    |

---

## Remediation Validation Model

A remediation is not considered complete merely because an implementation task is closed.

A remediation is complete only when it can demonstrate:

1. a documented baseline exposure,
2. a defined remediation action,
3. a measurable post-remediation state,
4. a repeatable validation test,
5. retained technical evidence,
6. recalculated residual risk,
7. a governance decision on whether the remaining risk is acceptable.

| Validation Area         | Question                                                           |
| ----------------------- | ------------------------------------------------------------------ |
| Exposure Reduction      | Did the post-remediation exposure meet the target state?           |
| Residual-Risk Reduction | Did remaining risk decrease to the expected threshold?             |
| Control Effectiveness   | Did the control improve enough to support the risk claim?          |
| Evidence Completeness   | Is the technical proof sufficient for audit and governance review? |

### Validation Status

| Status          | Meaning                                                              |
| --------------- | -------------------------------------------------------------------- |
| Pass            | All remediation targets and evidence requirements were met           |
| Partial Pass    | Improvement occurred, but one or more target conditions remain unmet |
| Fail            | Required reduction was not achieved                                  |
| Review Required | Evidence or data is insufficient to support a conclusion             |

---

## Resilience Scoring Model

The enterprise resilience score translates validated remediation outcomes into a 0–100 executive metric.

```text
Enterprise Resilience Score =
(Attack-Surface Reduction × 25%)
+ (Residual-Risk Reduction × 25%)
+ (Control Effectiveness × 20%)
+ (Detection Visibility × 15%)
+ (Remediation Timeliness × 10%)
+ (Evidence Integrity × 5%)
```

| Dimension                | Weight | What It Measures                                                |
| ------------------------ | -----: | --------------------------------------------------------------- |
| Attack-Surface Reduction |    25% | Reduction in network, identity, detection, and control exposure |
| Residual-Risk Reduction  |    25% | Remaining risk after remediation                                |
| Control Effectiveness    |    20% | Strength and validated operation of implemented controls        |
| Detection Visibility     |    15% | Ability to observe, detect, and investigate relevant activity   |
| Remediation Timeliness   |    10% | Speed from finding identification to validated remediation      |
| Evidence Integrity       |     5% | Completeness, traceability, and quality of retained evidence    |

### Resilience Interpretation

|  Score | Level      | Interpretation                                              |
| -----: | ---------- | ----------------------------------------------------------- |
| 90–100 | Optimized  | Strong, measurable resilience with sustained validation     |
|  75–89 | Managed    | Effective controls with limited remaining improvement areas |
|  60–74 | Developing | Measurable progress, but material gaps remain               |
|  40–59 | At Risk    | Inconsistent control performance or unresolved exposure     |
|   0–39 | Critical   | Significant exposure or insufficient assurance              |

---

## Remediation Priority Model

Task 4 does not treat every finding as equally urgent.

```text
Remediation Priority Score =
Residual Risk
+ Exposure Severity
+ Validation Penalty
+ Control Weakness
+ Evidence Gap
+ Business Impact
```

| Priority      |  Score | Required Action                                                   |
| ------------- | -----: | ----------------------------------------------------------------- |
| Critical      | 80–100 | Immediate ownership, executive escalation, accelerated validation |
| High          |  60–79 | Named owner, target date, recurring validation, tracked treatment |
| Medium        |  40–59 | Planned remediation with validation milestone                     |
| Low           |  20–39 | Monitor and reassess on control change                            |
| Informational |   0–19 | Retain evidence and continue monitoring                           |

---

## Repository Structure

```text
Task-4-Remediation-Engineering-Resilience-Scoring/
├── datasets/
│   ├── remediation_baseline.json
│   ├── remediation_priority_inputs.json
│   └── resilience_scoring_inputs.json
├── docs/
│   ├── PHASE-A-...
│   ├── PHASE-B-...
│   ├── PHASE-C-REMEDIATION-VALIDATION-ENGINEERING.md
│   ├── PHASE-D-RESILIENCE-SCORING-AND-TREND-ANALYSIS.md
│   ├── PHASE-E-RISK-CORRELATION-REMEDIATION-PRIORITIZATION.md
│   └── PHASE-F-EVIDENCE-INTEGRITY-REPORTING-PORTFOLIO-PACKAGING.md
├── output/
│   ├── enterprise_resilience_scorecard.json
│   ├── evidence_integrity_register.json
│   ├── exposure_reduction_summary.json
│   ├── remediation_intelligence_register.json
│   └── remediation_validation_results.json
├── reports/
│   ├── TASK-4-CONSOLIDATED-EXECUTIVE-REPORT.md
│   ├── TASK-4-ENTERPRISE-RESILIENCE-SCORECARD.md
│   ├── TASK-4-EXECUTIVE-REMEDIATION-INTELLIGENCE.md
│   └── TASK-4-REMEDIATION-VALIDATION-SUMMARY.md
├── screenshots/
│   └── SCREENSHOT-REGISTER.md
├── scripts/
│   ├── calculate_resilience_score.py
│   ├── generate_executive_remediation_report.py
│   ├── generate_remediation_intelligence.py
│   ├── generate_resilience_scorecard_report.py
│   ├── generate_task4_executive_report.py
│   ├── generate_validation_summary.py
│   ├── validate_evidence_integrity.py
│   └── validate_remediation_effectiveness.py
└── README.md
```

---

## Execution Workflow

Run the scripts in this order:

```bash
python3 scripts/validate_remediation_effectiveness.py
python3 scripts/generate_validation_summary.py

python3 scripts/calculate_resilience_score.py
python3 scripts/generate_resilience_scorecard_report.py

python3 scripts/generate_remediation_intelligence.py
python3 scripts/generate_executive_remediation_report.py

python3 scripts/validate_evidence_integrity.py
python3 scripts/generate_task4_executive_report.py
```

Validate generated JSON:

```bash
python3 -m json.tool output/remediation_validation_results.json
python3 -m json.tool output/enterprise_resilience_scorecard.json
python3 -m json.tool output/remediation_intelligence_register.json
python3 -m json.tool output/evidence_integrity_register.json
```

---

## Evidence and Governance

Task 4 creates a traceable evidence chain:

```text
Executive Report
      ↓
Remediation Intelligence Register
      ↓
Validation Result
      ↓
Exposure-Reduction Model
      ↓
Evidence Requirement
      ↓
Technical Artifact, Screenshot, Search, Rule, Alert, or Control Test
```

Each remediation record includes:

* remediation identifier,
* baseline model identifier,
* exposure category,
* validation status,
* post-remediation exposure score,
* post-remediation residual-risk score,
* control-effectiveness result,
* priority score,
* accountable owner role,
* target remediation date,
* treatment recommendation,
* evidence requirements.

---

## Screenshots

The screenshot register is maintained in:

```text
screenshots/SCREENSHOT-REGISTER.md
```

Recommended evidence captures include:

| Screenshot                    | Purpose                                              |
| ----------------------------- | ---------------------------------------------------- |
| Exposure reduction output     | Shows before-and-after remediation measurements      |
| Validation execution          | Shows automated remediation validation               |
| Validation summary            | Shows pass, partial pass, fail, and review decisions |
| Resilience score calculation  | Shows enterprise resilience scoring                  |
| Remediation priority register | Shows risk-based remediation sequencing              |
| Evidence integrity register   | Shows auditability and traceability validation       |
| Consolidated executive report | Shows board-level remediation and resilience output  |

---

## Tech Stack

| Technology                          | Purpose                                                   |
| ----------------------------------- | --------------------------------------------------------- |
| Python 3                            | Automation, validation, scoring, reporting                |
| JSON                                | Canonical remediation, scoring, and evidence datasets     |
| Markdown                            | Governance documentation and executive reports            |
| Git and GitHub                      | Version control, portfolio packaging, evidence history    |
| Splunk                              | Security telemetry, detection evidence, search validation |
| pfSense                             | Firewall governance and segmentation evidence             |
| Suricata                            | Network detection and alert evidence                      |
| Active Directory                    | Identity, privilege, and access-governance evidence       |
| Sysmon                              | Endpoint telemetry and investigation context              |
| MITRE ATT&CK                        | Threat and attack-path correlation                        |
| NIST CSF / ISO 27001 / CIS Controls | Governance and control correlation                        |

---

## Enterprise Security Evolution

This project is part of the **Lighthouse Technology Enterprise Security Evolution** portfolio.

| Domain   | Focus                                                                         |
| -------- | ----------------------------------------------------------------------------- |
| Domain 1 | Enterprise Identity, Active Directory, and Windows Security Engineering       |
| Domain 2 | SOC Operations, Detection Engineering, Threat Hunting, and Incident Response  |
| Domain 3 | Network Security and Infrastructure Engineering                               |
| Domain 4 | Enterprise GRC Intelligence, Risk Analytics, and Cyber Resilience Engineering |

Task 4 connects the prior domains into a measurable remediation lifecycle:

* **Domain 1** provides identity governance, privileged-access, and Active Directory evidence.
* **Domain 2** provides detection coverage, investigation evidence, and adversary-simulation context.
* **Domain 3** provides firewall, segmentation, Suricata, and network exposure evidence.
* **Domain 4** converts those technical outcomes into risk, control, remediation, resilience, and executive governance intelligence.

---

## GitHub Analytics

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=solomonhenry-afk&show_icons=true&theme=transparent&hide_border=true" alt="GitHub Stats">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=solomonhenry-afk&theme=transparent&hide_border=true" alt="GitHub Streak">
</p>

---

## Repository Visitors

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=solomonhenry-afk&label=Repository%20Views&color=0B3D91&style=flat" alt="Repository Views">
</p>

---

## Author

**Solomon Henry**
Cybersecurity Engineer | GRC Engineering | Security Automation | Detection Engineering | IAM Governance | Enterprise Risk Analytics

> **Security is not measured by preventing every attack. It is measured by understanding systems deeply enough to detect, investigate, validate, and continuously improve against evolving threats.**

---

## Personal Philosophy

I build security projects around a simple principle:

> Security work should create evidence, not just activity.

A completed remediation ticket is not proof.
A policy statement is not proof.
A spreadsheet risk rating is not proof.

Proof comes from measurable exposure reduction, validated controls, retained evidence, accountable ownership, and the ability to explain the resulting risk to both engineers and executives.

---

## Connect With Me

* GitHub: `https://github.com/solomonhenry-afk`
* LinkedIn:: `https://www.linkedin.com/in/bassey-solomon-henry`
* Portfolio: Lighthouse Technology Enterprise Security Evolution

---

## License

This repository is provided for educational, portfolio, and authorized security engineering demonstration purposes.

---

<p align="center">   <strong>Lighthouse Technology — Building measurable enterprise security, governance intelligence, and cyber resilience.</strong>
</p>

<p align="center">
  © 2026 Solomon Henry. All rights reserved.
</p>
