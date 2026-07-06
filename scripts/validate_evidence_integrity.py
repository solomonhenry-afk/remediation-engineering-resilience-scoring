#!/usr/bin/env python3
"""
Validate evidence integrity across Task 4 remediation outputs.

Inputs:
    output/remediation_validation_results.json
    output/remediation_intelligence_register.json

Output:
    output/evidence_integrity_register.json
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

VALIDATION_FILE = BASE_DIR / "output" / "remediation_validation_results.json"
INTELLIGENCE_FILE = BASE_DIR / "output" / "remediation_intelligence_register.json"
OUTPUT_FILE = BASE_DIR / "output" / "evidence_integrity_register.json"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    validation_data = load_json(VALIDATION_FILE)
    intelligence_data = load_json(INTELLIGENCE_FILE)

    validation_lookup = {
        item["model_id"]: item
        for item in validation_data["validation_results"]
    }

    integrity_results = []

    for item in intelligence_data["remediation_register"]:
        model_id = item["model_id"]
        validation = validation_lookup.get(model_id, {})

        checks = {
            "remediation_id_present": bool(item.get("remediation_id")),
            "model_id_present": bool(model_id),
            "validation_status_present": bool(item.get("validation_status")),
            "owner_assigned": bool(item.get("owner_role")),
            "target_date_present": bool(item.get("target_remediation_date")),
            "priority_score_present": item.get("priority_score") is not None,
            "treatment_recommendation_present": bool(
                item.get("treatment_recommendation")
            ),
            "evidence_requirements_present": bool(
                item.get("evidence_required")
            ),
            "validation_method_present": bool(
                validation.get("validation_method")
            ),
            "evidence_requirements_complete": bool(
                validation.get("evidence_requirements_complete")
            )
        }

        passed_checks = sum(checks.values())
        total_checks = len(checks)
        integrity_score = round((passed_checks / total_checks) * 100, 2)

        if integrity_score == 100:
            integrity_status = "Complete"
        elif integrity_score >= 80:
            integrity_status = "Acceptable"
        else:
            integrity_status = "Incomplete"

        integrity_results.append({
            "remediation_id": item["remediation_id"],
            "model_id": model_id,
            "exposure_category": item["exposure_category"],
            "integrity_score": integrity_score,
            "integrity_status": integrity_status,
            "checks": checks,
            "missing_requirements": [
                check_name
                for check_name, passed in checks.items()
                if not passed
            ]
        })

    total_items = len(integrity_results)
    complete_items = sum(
        1 for item in integrity_results
        if item["integrity_status"] == "Complete"
    )
    acceptable_items = sum(
        1 for item in integrity_results
        if item["integrity_status"] == "Acceptable"
    )
    incomplete_items = sum(
        1 for item in integrity_results
        if item["integrity_status"] == "Incomplete"
    )

    overall_score = round(
        sum(item["integrity_score"] for item in integrity_results) / total_items,
        2
    ) if total_items else 0.0

    output = {
        "program": "Lighthouse Technology Enterprise Security Evolution",
        "domain": "Domain 4",
        "task": "Task 4 - Remediation Engineering & Resilience Scoring",
        "phase": "Phase F - Evidence Integrity, Executive Reporting, and Portfolio Packaging",
        "evidence_integrity_metrics": {
            "total_remediation_items": total_items,
            "complete_items": complete_items,
            "acceptable_items": acceptable_items,
            "incomplete_items": incomplete_items,
            "overall_evidence_integrity_score": overall_score
        },
        "evidence_integrity_register": integrity_results
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=2)

    print("[+] Evidence integrity validation completed")
    print(f"[+] Overall evidence integrity score: {overall_score}/100")
    print(f"[+] Complete: {complete_items} | Acceptable: {acceptable_items} | Incomplete: {incomplete_items}")
    print(f"[+] Output written to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
