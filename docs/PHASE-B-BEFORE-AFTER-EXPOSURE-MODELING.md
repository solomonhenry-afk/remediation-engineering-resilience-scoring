# Phase B — Before/After Exposure Modeling

## Objective

Build a measurable before-and-after exposure model that demonstrates whether remediation actions reduce enterprise security risk across identity, network, detection, and governance-control domains.

This phase converts remediation claims into measurable evidence.

```text
Baseline Exposure
      ↓
Remediation Action
      ↓
Post-Remediation Exposure
      ↓
Reduction Percentage
      ↓
Residual-Risk Recalculation
      ↓
Resilience Measurement
```

## Engineering Principle

A remediation action is not considered successful merely because it was implemented.

It must demonstrate:

1. a documented baseline condition,
2. a defined remediation action,
3. a post-remediation measurement,
4. a measurable exposure reduction,
5. a validation method,
6. evidence supporting the result,
7. an updated residual-risk position.

## Exposure Domains

| Domain                 | Exposure Measured                                                                              | Example Remediation Outcome                          |
| ---------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| Network Security       | Broad firewall rules, unnecessary east-west paths, exposed trust boundaries                    | Reduced reachable paths and tighter policy scope     |
| Detection Engineering  | Missing telemetry, unvalidated detections, incomplete alert coverage                           | Higher visibility and validated detection coverage   |
| IAM Governance         | Dormant administrators, excessive privilege, service-account ownership gaps, toxic permissions | Reduced privileged exposure and blast radius         |
| GRC Control Validation | Failed controls, drift conditions, missing evidence, unowned remediation                       | Improved control pass rate and evidence completeness |

## Calculation Methodology

```text
Exposure Reduction % =
((Baseline Exposure Score - Post-Remediation Exposure Score)
 / Baseline Exposure Score) × 100
```

```text
Residual-Risk Reduction % =
((Baseline Residual Risk - Post-Remediation Residual Risk)
 / Baseline Residual Risk) × 100
```

```text
Control Improvement % =
Post-Remediation Control Effectiveness
- Baseline Control Effectiveness
```

## Measurement Interpretation

| Reduction Range | Interpretation                                               |
| --------------: | ------------------------------------------------------------ |
|            0–9% | Minimal improvement; reassess remediation effectiveness      |
|          10–24% | Limited improvement; additional treatment likely required    |
|          25–49% | Meaningful reduction; continue validation and monitoring     |
|          50–74% | Strong reduction; maintain control validation                |
|         75–100% | Major reduction; confirm no compensating risk was introduced |

## Phase B Deliverables

* Cross-domain before-and-after exposure dataset
* Exposure reduction calculations
* Residual-risk reduction calculations
* Control-effectiveness improvement tracking
* Validation method references
* Evidence reference requirements
* Exposure-reduction summary output
