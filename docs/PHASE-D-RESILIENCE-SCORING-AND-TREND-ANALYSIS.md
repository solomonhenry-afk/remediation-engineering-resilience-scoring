# Phase D — Resilience Scoring and Trend Analysis

## Objective

Translate validated remediation outcomes into measurable cyber-resilience indicators.

This phase answers a higher-level question than whether an individual control passed:

> Did the enterprise become more resilient after remediation?

## Resilience Measurement Model

```text
Exposure Reduction
      +
Residual-Risk Reduction
      +
Control Effectiveness
      +
Detection Visibility
      +
Remediation Timeliness
      +
Evidence Integrity
      ↓
Enterprise Resilience Score
```

## Resilience Dimensions

| Dimension                | What It Measures                                                                                               | Weight |
| ------------------------ | -------------------------------------------------------------------------------------------------------------- | -----: |
| Attack-Surface Reduction | Reduction in firewall exposure, lateral movement paths, privileged identity exposure, and service-account risk |    25% |
| Residual-Risk Reduction  | Reduction in post-remediation residual risk across validated remediation models                                |    25% |
| Control Effectiveness    | Strength and sustained validation of implemented controls                                                      |    20% |
| Detection Visibility     | Ability to observe, detect, investigate, and correlate critical security activity                              |    15% |
| Remediation Timeliness   | Time taken to move findings from identification to validated closure                                           |    10% |
| Evidence Integrity       | Completeness, traceability, and validation quality of retained evidence                                        |     5% |

## Enterprise Resilience Score

The resilience score is calculated on a 0–100 scale.

```text
Enterprise Resilience Score =
(Attack-Surface Reduction × 0.25)
+ (Residual-Risk Reduction × 0.25)
+ (Control Effectiveness Score × 0.20)
+ (Detection Visibility Score × 0.15)
+ (Remediation Timeliness Score × 0.10)
+ (Evidence Integrity Score × 0.05)
```

## Score Interpretation

|  Score | Resilience Level | Interpretation                                                 |
| -----: | ---------------- | -------------------------------------------------------------- |
| 90–100 | Optimized        | Strong, measurable resilience with sustained validation        |
|  75–89 | Managed          | Effective controls with limited remaining improvement areas    |
|  60–74 | Developing       | Measurable improvement, but material gaps remain               |
|  40–59 | At Risk          | Inconsistent control performance or unresolved exposure        |
|   0–39 | Critical         | Significant exposure, weak assurance, or insufficient evidence |

## Trend Analysis Principle

A resilience score is not a one-time compliance score.

It is a trend indicator that must be recalculated whenever:

* a control drifts,
* a new attack path is discovered,
* a remediation action is validated,
* a privileged identity changes,
* a firewall rule is introduced or removed,
* telemetry coverage changes,
* evidence quality degrades.

## Phase D Deliverables

* Resilience scoring dataset
* Weighted enterprise resilience calculation
* Domain-level resilience indicators
* Resilience trend baseline
* Executive resilience scorecard
* Improvement recommendations
