#!/usr/bin/env python3
"""
Generate correlated remediation intelligence for Task 4.

Inputs:
    output/exposure_reduction_summary.json
    output/remediation_validation_results.json
    output/enterprise_resilience_scorecard.json
    datasets/remediation_priority_inputs.json

Output:
    output/remediation_intelligence_register.json
"""

import json
from datetime import date, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

EXPOSURE_FILE = BASE_DIR / "output" / "exposure_reduction_summary.json"
VALIDATION_FILE = BASE_DIR / "output" / "remediation_validation_results.json"
RESILIENCE_FILE = BASE_DIR / "output" / "enterprise_resilience_scorecard.json"
PRIORITY_INPUT_FILE = BASE_DIR / "datasets" / "remediation_priority_inputs.json"
OUTPUT_FILE = BASE_DIR / "output" / "remediation_intelligence_register.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def normalize_score(value, maximum):
    if maximum == 0:
        return 0.0
    return round((value / maximum) * 100, 2)


def validation_penalty(status):
    penalties = {
        "Pass": 10,
        "Partial Pass": 55,
        "Fail": 100,
        "Review Required": 80
    }
    return penalties.get(status, 80)


def priority_band(score):
    if score >= 80:
        return "Critical"
    if score >= 60:
        return "High"
    if score >= 40:
        return "Medium"
    if score >= 20:
        return "Low"
    return "Informational"


def treatment_recommendation(priority, validation_status):
    if priority == "Critical":
        return (
            "Immediate remediation required. Assign executive visibility, "
            "confirm accountable owner, and retest within the accelerated window."
        )

    if priority == "High":
        return (
            "Prioritize remediation. Assign owner and due date, "
            "track progress weekly, and require validation evidence before closure."
        )

    if priority == "Medium":
        return (
            "Schedule remediation in the next treatment cycle and "
            "maintain recurring validation until the target condition is achieved."
        )

    if validation_status == "Pass":
        return (
            "Maintain continuous validation and monitor for drift. "
            "No immediate remediation action is required."
        )

    return (
        "Monitor the condition, retain evidence, and reassess after "
        "material infrastructure or control changes."
    )


def main():
    exposure_data = load_json(EXPOSURE_FILE)
    validation_data = load_json(VALIDATION_FILE)
    resilience_data = load_json(RESILIENCE_FILE)
    priority_inputs = load_json(PRIORITY_INPUT_FILE)

    exposure_lookup = {
        item["model_id"]: item
        for item in exposure_data["results"]
    }

    weights = priority_inputs["priority_scoring_method"]
    impact_scores = priority_inputs["business_impact_scores"]
    ownership = priority_inputs["remediation_ownership"]

    register = []

    for validation in validation_data["validation_results"]:
        model_id = validation["model_id"]
        exposure = exposure_lookup.get(model_id)

        if not exposure:
            continue

        category = validation["exposure_category"]

        residual_risk_component = normalize_score(
            validation["post_remediation_residual_risk"], 25
        )

        exposure_component = normalize_score(
            validation["post_remediation_exposure_score"], 25
        )

        validation_component = validation_penalty(
            validation["validation_status"]
        )

        control_weakness_component = round(
            ((5 - validation["post_remediation_control_effectiveness"]) / 5) * 100,
            2
        )

        evidence_gap_component = (
            0 if validation["evidence_requirements_complete"] else 100
        )

        business_impact_component = impact_scores.get(category, 70)

        priority_score = round(
            (residual_risk_component * weights["residual_risk_weight"])
            + (exposure_component * weights["exposure_severity_weight"])
            + (validation_component * weights["validation_penalty_weight"])
            + (control_weakness_component * weights["control_weakness_weight"])
            + (evidence_gap_component * weights["evidence_gap_weight"])
            + (business_impact_component * weights["business_impact_weight"]),
            2
        )

        priority = priority_band(priority_score)

        owner_data = ownership.get(category, {
            "owner_role": "Security Governance Owner",
            "target_days": 30
        })

        target_date = (
            date.today() + timedelta(days=owner_data["target_days"])
        ).isoformat()

        register.append({
            "remediation_id": f"RI-{model_id.replace('BA-', '')}",
            "model_id": model_id,
            "domain": validation["domain"],
            "source_domain": validation["source_domain"],
            "exposure_category": category,
            "validation_status": validation["validation_status"],
            "post_remediation_exposure_score": validation[
                "post_remediation_exposure_score"
            ],
            "post_remediation_residual_risk": validation[
                "post_remediation_residual_risk"
            ],
            "control_effectiveness": validation[
                "post_remediation_control_effectiveness"
            ],
            "exposure_reduction_percentage": exposure[
                "exposure_reduction_percentage"
            ],
            "residual_risk_reduction_percentage": exposure[
                "residual_risk_reduction_percentage"
            ],
            "priority_score": priority_score,
            "priority": priority,
            "owner_role": owner_data["owner_role"],
            "target_remediation_date": target_date,
            "treatment_recommendation": treatment_recommendation(
                priority,
                validation["validation_status"]
            ),
            "evidence_required": validation["evidence_required"]
        })

    register.sort(
        key=lambda item: item["priority_score"],
        reverse=True
    )

    summary = {
        "program": priority_inputs["program"],
        "domain": priority_inputs["domain"],
        "task": priority_inputs["task"],
        "phase": priority_inputs["phase"],
        "enterprise_resilience_score": resilience_data[
            "enterprise_resilience_score"
        ],
        "resilience_level": resilience_data["resilience_level"],
        "remediation_metrics": {
            "total_items": len(register),
            "critical_items": sum(
                1 for item in register if item["priority"] == "Critical"
            ),
            "high_items": sum(
                1 for item in register if item["priority"] == "High"
            ),
            "medium_items": sum(
                1 for item in register if item["priority"] == "Medium"
            ),
            "low_items": sum(
                1 for item in register if item["priority"] == "Low"
            )
        },
        "remediation_register": register
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    print("[+] Remediation intelligence register generated")
    print(f"[+] Output written to: {OUTPUT_FILE}")
    print(
        f"[+] Critical: {summary['remediation_metrics']['critical_items']} | "
        f"High: {summary['remediation_metrics']['high_items']} | "
        f"Medium: {summary['remediation_metrics']['medium_items']}"
    )


if __name__ == "__main__":
    main()
