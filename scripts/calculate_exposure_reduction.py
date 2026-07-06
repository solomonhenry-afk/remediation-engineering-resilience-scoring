#!/usr/bin/env python3
"""
Calculate before-and-after exposure reduction metrics for Task 4.

Input:
    datasets/before_after_exposure_model.json

Output:
    output/exposure_reduction_summary.json
"""

import json
from pathlib import Path
from statistics import mean

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "datasets" / "before_after_exposure_model.json"
OUTPUT_FILE = BASE_DIR / "output" / "exposure_reduction_summary.json"


def percentage_reduction(baseline, post_remediation):
    if baseline == 0:
        return 0.0
    return round(((baseline - post_remediation) / baseline) * 100, 2)


def reduction_rating(value):
    if value >= 75:
        return "Major Reduction"
    if value >= 50:
        return "Strong Reduction"
    if value >= 25:
        return "Meaningful Reduction"
    if value >= 10:
        return "Limited Reduction"
    return "Minimal Reduction"


def main():
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    results = []

    for model in data["exposure_models"]:
        exposure_reduction = percentage_reduction(
            model["baseline_exposure_score"],
            model["post_remediation_exposure_score"]
        )

        residual_risk_reduction = percentage_reduction(
            model["baseline_residual_risk"],
            model["post_remediation_residual_risk"]
        )

        control_improvement = (
            model["post_remediation_control_effectiveness"]
            - model["baseline_control_effectiveness"]
        )

        results.append({
            "model_id": model["model_id"],
            "domain": model["domain"],
            "source_domain": model["source_domain"],
            "exposure_category": model["exposure_category"],
            "baseline_exposure_score": model["baseline_exposure_score"],
            "post_remediation_exposure_score": model["post_remediation_exposure_score"],
            "exposure_reduction_percentage": exposure_reduction,
            "exposure_reduction_rating": reduction_rating(exposure_reduction),
            "baseline_residual_risk": model["baseline_residual_risk"],
            "post_remediation_residual_risk": model["post_remediation_residual_risk"],
            "residual_risk_reduction_percentage": residual_risk_reduction,
            "residual_risk_reduction_rating": reduction_rating(residual_risk_reduction),
            "baseline_control_effectiveness": model["baseline_control_effectiveness"],
            "post_remediation_control_effectiveness": model["post_remediation_control_effectiveness"],
            "control_effectiveness_improvement": control_improvement,
            "validation_method": model["validation_method"],
            "evidence_required": model["evidence_required"]
        })

    summary = {
        "program": data["program"],
        "domain": data["domain"],
        "task": data["task"],
        "phase": data["phase"],
        "measurement_date": data["measurement_date"],
        "metrics": {
            "total_remediation_models": len(results),
            "average_exposure_reduction_percentage": round(
                mean(item["exposure_reduction_percentage"] for item in results), 2
            ),
            "average_residual_risk_reduction_percentage": round(
                mean(item["residual_risk_reduction_percentage"] for item in results), 2
            ),
            "average_control_effectiveness_improvement": round(
                mean(item["control_effectiveness_improvement"] for item in results), 2
            )
        },
        "results": results
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    print("[+] Exposure reduction analysis completed")
    print(f"[+] Output written to: {OUTPUT_FILE}")
    print(
        "[+] Average exposure reduction: "
        f"{summary['metrics']['average_exposure_reduction_percentage']}%"
    )
    print(
        "[+] Average residual-risk reduction: "
        f"{summary['metrics']['average_residual_risk_reduction_percentage']}%"
    )


if __name__ == "__main__":
    main()
