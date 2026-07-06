#!/usr/bin/env python3
"""
Validate remediation effectiveness for Task 4.

The script compares Phase B before-and-after metrics against the
approved remediation targets from the Task 4 baseline dataset.

Inputs:
    datasets/remediation_baseline.json
    output/exposure_reduction_summary.json

Output:
    output/remediation_validation_results.json
"""

import json
from pathlib import Path
from statistics import mean

BASE_DIR = Path(__file__).resolve().parent.parent

BASELINE_FILE = BASE_DIR / "datasets" / "remediation_baseline.json"
EXPOSURE_SUMMARY_FILE = BASE_DIR / "output" / "exposure_reduction_summary.json"
OUTPUT_FILE = BASE_DIR / "output" / "remediation_validation_results.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validation_status(exposure_pass, residual_risk_pass, control_pass, evidence_pass):
    passed = sum([exposure_pass, residual_risk_pass, control_pass, evidence_pass])

    if passed == 4:
        return "Pass"
    if passed in (2, 3):
        return "Partial Pass"
    if passed <= 1:
        return "Fail"

    return "Review Required"


def main():
    baseline_data = load_json(BASELINE_FILE)
    exposure_data = load_json(EXPOSURE_SUMMARY_FILE)

    baseline_lookup = {
        item["category"]: item
        for item in baseline_data["remediation_categories"]
    }

    validation_results = []

    for result in exposure_data["results"]:
        category = result["exposure_category"]
        baseline = baseline_lookup.get(category)

        if not baseline:
            validation_results.append({
                "model_id": result["model_id"],
                "exposure_category": category,
                "validation_status": "Review Required",
                "reason": "No matching baseline remediation category was found."
            })
            continue

        exposure_pass = (
            result["post_remediation_exposure_score"]
            <= baseline["target_exposure_score"]
        )

        residual_risk_pass = (
            result["post_remediation_residual_risk"]
            <= baseline["target_residual_risk"]
        )

        control_pass = (
            result["post_remediation_control_effectiveness"]
            >= 4
        )

        evidence_pass = bool(
            result.get("validation_method")
            and result.get("evidence_required")
            and len(result["evidence_required"]) >= 3
        )

        status = validation_status(
            exposure_pass,
            residual_risk_pass,
            control_pass,
            evidence_pass
        )

        validation_results.append({
            "model_id": result["model_id"],
            "domain": result["domain"],
            "source_domain": result["source_domain"],
            "exposure_category": category,
            "validation_status": status,
            "target_exposure_score": baseline["target_exposure_score"],
            "post_remediation_exposure_score": result["post_remediation_exposure_score"],
            "exposure_target_met": exposure_pass,
            "target_residual_risk": baseline["target_residual_risk"],
            "post_remediation_residual_risk": result["post_remediation_residual_risk"],
            "residual_risk_target_met": residual_risk_pass,
            "post_remediation_control_effectiveness": result[
                "post_remediation_control_effectiveness"
            ],
            "control_effectiveness_target_met": control_pass,
            "evidence_requirements_complete": evidence_pass,
            "validation_method": result["validation_method"],
            "evidence_required": result["evidence_required"],
            "recommended_next_action": (
                "Maintain continuous validation and monitor for control drift."
                if status == "Pass"
                else "Review remediation scope, address failed validation criteria, and retest."
            )
        })

    total = len(validation_results)
    passed = sum(
        1 for item in validation_results
        if item["validation_status"] == "Pass"
    )
    partial = sum(
        1 for item in validation_results
        if item["validation_status"] == "Partial Pass"
    )
    failed = sum(
        1 for item in validation_results
        if item["validation_status"] == "Fail"
    )
    review_required = sum(
        1 for item in validation_results
        if item["validation_status"] == "Review Required"
    )

    validation_summary = {
        "program": baseline_data["program"],
        "domain": baseline_data["domain"],
        "task": baseline_data["task"],
        "phase": "Phase C - Remediation Validation Engineering",
        "validation_metrics": {
            "total_models_validated": total,
            "passed": passed,
            "partial_pass": partial,
            "failed": failed,
            "review_required": review_required,
            "validation_pass_rate_percentage": round(
                (passed / total) * 100, 2
            ) if total else 0.0,
            "average_exposure_reduction_percentage": exposure_data["metrics"][
                "average_exposure_reduction_percentage"
            ],
            "average_residual_risk_reduction_percentage": exposure_data["metrics"][
                "average_residual_risk_reduction_percentage"
            ],
            "average_control_effectiveness_improvement": exposure_data["metrics"][
                "average_control_effectiveness_improvement"
            ]
        },
        "validation_results": validation_results
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(validation_summary, file, indent=2)

    print("[+] Remediation validation completed")
    print(f"[+] Output written to: {OUTPUT_FILE}")
    print(
        "[+] Validation pass rate: "
        f"{validation_summary['validation_metrics']['validation_pass_rate_percentage']}%"
    )
    print(f"[+] Passed: {passed} | Partial: {partial} | Failed: {failed}")


if __name__ == "__main__":
    main()
