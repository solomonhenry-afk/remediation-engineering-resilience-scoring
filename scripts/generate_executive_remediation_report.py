#!/usr/bin/env python3
"""
Generate an executive remediation intelligence report for Task 4.
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "output" / "remediation_intelligence_register.json"
OUTPUT_FILE = BASE_DIR / "reports" / "TASK-4-EXECUTIVE-REMEDIATION-INTELLIGENCE.md"


def main():
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    metrics = data["remediation_metrics"]
    register = data["remediation_register"]

    lines = [
        "# Task 4 — Executive Remediation Intelligence",
        "",
        "## Executive Context",
        "",
        f"- **Enterprise Resilience Score:** {data['enterprise_resilience_score']}/100",
        f"- **Resilience Level:** {data['resilience_level']}",
        f"- **Total Remediation Items:** {metrics['total_items']}",
        f"- **Critical Priority Items:** {metrics['critical_items']}",
        f"- **High Priority Items:** {metrics['high_items']}",
        f"- **Medium Priority Items:** {metrics['medium_items']}",
        f"- **Low Priority Items:** {metrics['low_items']}",
        "",
        "## Prioritized Remediation Queue",
        "",
        "| Priority | Category | Score | Validation | Owner | Target Date |",
        "|---|---|---:|---|---|---|"
    ]

    for item in register:
        lines.append(
            f"| {item['priority']} | {item['exposure_category']} | "
            f"{item['priority_score']} | {item['validation_status']} | "
            f"{item['owner_role']} | {item['target_remediation_date']} |"
        )

    lines.extend([
        "",
        "## Treatment Recommendations",
        ""
    ])

    for item in register:
        lines.extend([
            f"### {item['remediation_id']} — {item['exposure_category']}",
            "",
            f"- **Priority:** {item['priority']} ({item['priority_score']}/100)",
            f"- **Owner:** {item['owner_role']}",
            f"- **Target Date:** {item['target_remediation_date']}",
            f"- **Recommendation:** {item['treatment_recommendation']}",
            ""
        ])

    lines.extend([
        "## Governance Statement",
        "",
        "This report prioritizes remediation through correlated technical and governance evidence.",
        "Priority is driven by remaining exposure, residual risk, validation status, control effectiveness,",
        "evidence completeness, and business impact rather than by static spreadsheet severity alone.",
        ""
    ])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")

    print("[+] Executive remediation intelligence report generated")
    print(f"[+] Report written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
