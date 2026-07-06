#!/usr/bin/env python3
"""
Generate the consolidated Task 4 executive report.
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RESILIENCE_FILE = BASE_DIR / "output" / "enterprise_resilience_scorecard.json"
INTELLIGENCE_FILE = BASE_DIR / "output" / "remediation_intelligence_register.json"
INTEGRITY_FILE = BASE_DIR / "output" / "evidence_integrity_register.json"
OUTPUT_FILE = BASE_DIR / "reports" / "TASK-4-CONSOLIDATED-EXECUTIVE-REPORT.md"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    resilience = load_json(RESILIENCE_FILE)
    intelligence = load_json(INTELLIGENCE_FILE)
    integrity = load_json(INTEGRITY_FILE)

    remediation_metrics = intelligence["remediation_metrics"]
    integrity_metrics = integrity["evidence_integrity_metrics"]

    lines = [
        "# Task 4 — Consolidated Executive Report",
        "",
        "## Executive Summary",
        "",
        "Task 4 operationalizes remediation engineering by proving whether security improvements",
        "reduced exposure, lowered residual risk, improved control effectiveness, and produced",
        "auditable evidence for governance decision-making.",
        "",
        f"- **Enterprise Resilience Score:** {resilience['enterprise_resilience_score']}/100",
        f"- **Resilience Level:** {resilience['resilience_level']}",
        f"- **Validation Assurance Score:** {resilience['validation_assurance_score']}/100",
        f"- **Resilience Improvement:** {resilience['trend']['score_improvement']} points",
        f"- **Evidence Integrity Score:** {integrity_metrics['overall_evidence_integrity_score']}/100",
        f"- **Critical Remediation Items:** {remediation_metrics['critical_items']}",
        f"- **High Remediation Items:** {remediation_metrics['high_items']}",
        "",
        "## Resilience Dimensions",
        "",
        "| Dimension | Score |",
        "|---|---:|"
    ]

    dimension_labels = {
        "attack_surface_reduction": "Attack-Surface Reduction",
        "residual_risk_reduction": "Residual-Risk Reduction",
        "control_effectiveness": "Control Effectiveness",
        "detection_visibility": "Detection Visibility",
        "remediation_timeliness": "Remediation Timeliness",
        "evidence_integrity": "Evidence Integrity"
    }

    for key, value in resilience["dimension_scores"].items():
        lines.append(f"| {dimension_labels[key]} | {value['score']} |")

    lines.extend([
        "",
        "## Prioritized Remediation Actions",
        "",
        "| Priority | Category | Score | Owner | Target Date |",
        "|---|---|---:|---|---|"
    ])

    for item in intelligence["remediation_register"]:
        lines.append(
            f"| {item['priority']} | {item['exposure_category']} | "
            f"{item['priority_score']} | {item['owner_role']} | "
            f"{item['target_remediation_date']} |"
        )

    lines.extend([
        "",
        "## Evidence Integrity Summary",
        "",
        f"- **Total Remediation Items:** {integrity_metrics['total_remediation_items']}",
        f"- **Complete Evidence Records:** {integrity_metrics['complete_items']}",
        f"- **Acceptable Evidence Records:** {integrity_metrics['acceptable_items']}",
        f"- **Incomplete Evidence Records:** {integrity_metrics['incomplete_items']}",
        "",
        "## Governance Conclusion",
        "",
        "Task 4 demonstrates that remediation is not treated as a closed ticket or a compliance statement.",
        "Each remediation action is measured against baseline exposure, validated after implementation,",
        "scored for resilience impact, prioritized by residual risk, assigned to an accountable owner,",
        "and linked to retained evidence.",
        "",
        "This creates a measurable remediation-to-resilience lifecycle suitable for enterprise GRC,",
        "security engineering, audit readiness, and executive cyber-risk reporting.",
        ""
    ])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")

    print("[+] Consolidated Task 4 executive report generated")
    print(f"[+] Report written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
