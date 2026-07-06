#!/usr/bin/env python3
"""
Generate a Markdown executive resilience scorecard report.
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "output" / "enterprise_resilience_scorecard.json"
OUTPUT_FILE = BASE_DIR / "reports" / "TASK-4-ENTERPRISE-RESILIENCE-SCORECARD.md"


def main():
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    trend = data["trend"]
    dimensions = data["dimension_scores"]

    lines = [
        "# Task 4 — Enterprise Resilience Scorecard",
        "",
        "## Executive Summary",
        "",
        f"- **Enterprise Resilience Score:** {data['enterprise_resilience_score']}/100",
        f"- **Resilience Level:** {data['resilience_level']}",
        f"- **Validation Assurance Score:** {data['validation_assurance_score']}/100",
        f"- **Baseline Score:** {trend['baseline_resilience_score']}/100",
        f"- **Current Score:** {trend['current_resilience_score']}/100",
        f"- **Improvement:** {trend['score_improvement']} points",
        "",
        "## Resilience Dimensions",
        "",
        "| Dimension | Score | Weight |",
        "|---|---:|---:|"
    ]

    labels = {
        "attack_surface_reduction": "Attack-Surface Reduction",
        "residual_risk_reduction": "Residual-Risk Reduction",
        "control_effectiveness": "Control Effectiveness",
        "detection_visibility": "Detection Visibility",
        "remediation_timeliness": "Remediation Timeliness",
        "evidence_integrity": "Evidence Integrity"
    }

    for key, value in dimensions.items():
        lines.append(
            f"| {labels[key]} | {value['score']} | {int(value['weight'] * 100)}% |"
        )

    lines.extend([
        "",
        "## Recommended Focus Areas",
        ""
    ])

    for item in data["recommended_focus_areas"]:
        lines.append(f"- {item}")

    lines.extend([
        "",
        "## Governance Statement",
        "",
        "This scorecard represents a validated post-remediation assessment.",
        "It is intended to be recalculated continuously as telemetry, control tests,",
        "identity exposure, network segmentation, detection coverage, and remediation evidence change.",
        ""
    ])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")

    print("[+] Executive resilience scorecard report generated")
    print(f"[+] Report written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
