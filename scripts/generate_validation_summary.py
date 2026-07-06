#!/usr/bin/env python3
"""
Generate a Markdown remediation validation summary for Task 4.
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "output" / "remediation_validation_results.json"
OUTPUT_FILE = BASE_DIR / "reports" / "TASK-4-REMEDIATION-VALIDATION-SUMMARY.md"


def main():
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    metrics = data["validation_metrics"]

    lines = [
        "# Task 4 — Remediation Validation Summary",
        "",
        "## Validation Overview",
        "",
        f"- **Total Models Validated:** {metrics['total_models_validated']}",
        f"- **Passed:** {metrics['passed']}",
        f"- **Partial Pass:** {metrics['partial_pass']}",
        f"- **Failed:** {metrics['failed']}",
        f"- **Review Required:** {metrics['review_required']}",
        f"- **Validation Pass Rate:** {metrics['validation_pass_rate_percentage']}%",
        f"- **Average Exposure Reduction:** {metrics['average_exposure_reduction_percentage']}%",
        f"- **Average Residual-Risk Reduction:** {metrics['average_residual_risk_reduction_percentage']}%",
        f"- **Average Control-Effectiveness Improvement:** {metrics['average_control_effectiveness_improvement']}",
        "",
        "## Validation Results",
        "",
        "| Model | Domain | Exposure Category | Status | Exposure Target | Residual-Risk Target | Control Target |",
        "|---|---|---|---|---|---|---|"
    ]

    for result in data["validation_results"]:
        lines.append(
            "| {model} | {domain} | {category} | {status} | {exposure} | {risk} | {control} |".format(
                model=result["model_id"],
                domain=result["domain"],
                category=result["exposure_category"],
                status=result["validation_status"],
                exposure="Pass" if result.get("exposure_target_met") else "Fail",
                risk="Pass" if result.get("residual_risk_target_met") else "Fail",
                control="Pass" if result.get("control_effectiveness_target_met") else "Fail"
            )
        )

    lines.extend([
        "",
        "## Assurance Statement",
        "",
        "Task 4 remediation actions are evaluated against defined baseline targets,",
        "post-remediation exposure measurements, residual-risk thresholds, control-effectiveness requirements,",
        "and evidence completeness criteria. A remediation is only considered effective when these conditions",
        "can be demonstrated and retained as governance evidence.",
        ""
    ])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")

    print("[+] Validation summary generated")
    print(f"[+] Report written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
