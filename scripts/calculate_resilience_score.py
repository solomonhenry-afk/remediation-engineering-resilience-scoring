#!/usr/bin/env python3
"""
Calculate the Task 4 enterprise resilience score.

Inputs:
    output/exposure_reduction_summary.json
    output/remediation_validation_results.json
    datasets/resilience_scoring_inputs.json

Output:
    output/enterprise_resilience_scorecard.json
"""

import json
from pathlib import Path
from statistics import mean

BASE_DIR = Path(__file__).resolve().parent.parent

EXPOSURE_FILE = BASE_DIR / "output" / "exposure_reduction_summary.json"
VALIDATION_FILE = BASE_DIR / "output" / "remediation_validation_results.json"
INPUT_FILE = BASE_DIR / "datasets" / "resilience_scoring_inputs.json"
OUTPUT_FILE = BASE_DIR / "output" / "enterprise_resilience_scorecard.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def resilience_level(score):
    if score >= 90:
        return "Optimized"
    if score >= 75:
        return "Managed"
    if score >= 60:
        return "Developing"
    if score >= 40:
        return "At Risk"
    return "Critical"


def normalize_control_effectiveness(results):
    scores = [
        item["post_remediation_control_effectiveness"]
        for item in results
        if "post_remediation_control_effectiveness" in item
    ]

    if not scores:
        return 0.0

    return round((mean(scores) / 5) * 100, 2)


def calculate_validation_assurance(validation_results):
    if not validation_results:
        return 0.0

    score_map = {
        "Pass": 100,
        "Partial Pass": 65,
        "Fail": 20,
        "Review Required": 0
    }

    scores = [
        score_map.get(item["validation_status"], 0)
        for item in validation_results
    ]

    return round(mean(scores), 2)


def main():
    exposure_data = load_json(EXPOSURE_FILE)
    validation_data = load_json(VALIDATION_FILE)
    resilience_inputs = load_json(INPUT_FILE)

    weights = resilience_inputs["weights"]
    operational = resilience_inputs["operational_metrics"]
    trend_baseline = resilience_inputs["trend_baseline"]

    attack_surface_reduction = exposure_data["metrics"][
        "average_exposure_reduction_percentage"
    ]

    residual_risk_reduction = exposure_data["metrics"][
        "average_residual_risk_reduction_percentage"
    ]

    control_effectiveness_score = normalize_control_effectiveness(
        exposure_data["results"]
    )

    validation_assurance_score = calculate_validation_assurance(
        validation_data["validation_results"]
    )

    detection_visibility_score = operational["detection_visibility_score"]
    remediation_timeliness_score = operational["remediation_timeliness_score"]
    evidence_integrity_score = operational["evidence_integrity_score"]

    enterprise_resilience_score = round(
        (attack_surface_reduction * weights["attack_surface_reduction"])
        + (residual_risk_reduction * weights["residual_risk_reduction"])
        + (control_effectiveness_score * weights["control_effectiveness"])
        + (detection_visibility_score * weights["detection_visibility"])
        + (remediation_timeliness_score * weights["remediation_timeliness"])
        + (evidence_integrity_score * weights["evidence_integrity"]),
        2
    )

    baseline_score = trend_baseline["baseline_resilience_score"]
    score_improvement = round(
        enterprise_resilience_score - baseline_score,
        2
    )

    scorecard = {
        "program": resilience_inputs["program"],
        "domain": resilience_inputs["domain"],
        "task": resilience_inputs["task"],
        "phase": resilience_inputs["phase"],
        "measurement_date": resilience_inputs["measurement_date"],
        "enterprise_resilience_score": enterprise_resilience_score,
        "resilience_level": resilience_level(enterprise_resilience_score),
        "validation_assurance_score": validation_assurance_score,
        "trend": {
            "baseline_resilience_score": baseline_score,
            "current_resilience_score": enterprise_resilience_score,
            "score_improvement": score_improvement,
            "baseline_label": trend_baseline["previous_assessment_label"],
            "current_label": trend_baseline["current_assessment_label"]
        },
        "dimension_scores": {
            "attack_surface_reduction": {
                "score": attack_surface_reduction,
                "weight": weights["attack_surface_reduction"]
            },
            "residual_risk_reduction": {
                "score": residual_risk_reduction,
                "weight": weights["residual_risk_reduction"]
            },
            "control_effectiveness": {
                "score": control_effectiveness_score,
                "weight": weights["control_effectiveness"]
            },
            "detection_visibility": {
                "score": detection_visibility_score,
                "weight": weights["detection_visibility"]
            },
            "remediation_timeliness": {
                "score": remediation_timeliness_score,
                "weight": weights["remediation_timeliness"]
            },
            "evidence_integrity": {
                "score": evidence_integrity_score,
                "weight": weights["evidence_integrity"]
            }
        },
        "recommended_focus_areas": [
            "Continue scheduled validation of firewall and segmentation controls.",
            "Monitor privileged identity paths and service-account lifecycle evidence.",
            "Maintain detection coverage validation against high-risk attack scenarios.",
            "Recalculate resilience scores when control drift or new attack paths are identified.",
            "Use validation results to prioritize remediation work by residual-risk reduction."
        ]
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(scorecard, file, indent=2)

    print("[+] Enterprise resilience score calculated")
    print(f"[+] Score: {enterprise_resilience_score}/100")
    print(f"[+] Resilience level: {scorecard['resilience_level']}")
    print(f"[+] Improvement from baseline: {score_improvement} points")
    print(f"[+] Output written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
