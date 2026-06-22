#!/usr/bin/env python3
"""Append Batch 107 DME, prosthetics, orthotics, mobility, benefits, repair, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 107
SLICE = "durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows"
NEXT_SLICE = "home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows"

SCORE_FIELDS = [
    "frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability",
    "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
    ("medicare.wheelchairs_scooters", "Medicare Wheelchairs And Scooters", "https://www.medicare.gov/coverage/wheelchairs-scooters", "Medicare.gov", "Official Medicare context for wheelchairs and scooters."),
    ("medicare.walkers", "Medicare Walkers", "https://www.medicare.gov/coverage/walkers", "Medicare.gov", "Official Medicare context for walker coverage."),
    ("medicare.canes", "Medicare Canes", "https://www.medicare.gov/coverage/canes", "Medicare.gov", "Official Medicare context for cane coverage."),
    ("medicare.hospital_beds", "Medicare Hospital Beds", "https://www.medicare.gov/coverage/hospital-beds", "Medicare.gov", "Official Medicare context for hospital bed coverage."),
    ("medicare.cpap", "Medicare CPAP Coverage", "https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy", "Medicare.gov", "Official Medicare context for CPAP therapy coverage."),
    ("medicare.prosthetic_devices", "Medicare Prosthetic Devices", "https://www.medicare.gov/coverage/prosthetic-devices", "Medicare.gov", "Official Medicare context for prosthetic device coverage."),
    ("medicare.therapeutic_shoes", "Medicare Therapeutic Shoes And Inserts", "https://www.medicare.gov/coverage/therapeutic-shoes-inserts", "Medicare.gov", "Official Medicare context for therapeutic shoes and inserts."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("medlineplus.mobility_aids", "MedlinePlus Mobility Aids", "https://medlineplus.gov/mobilityaids.html", "National Library of Medicine", "Official MedlinePlus context for mobility aids."),
    ("medlineplus.assistive_devices", "MedlinePlus Assistive Devices", "https://medlineplus.gov/assistivedevices.html", "National Library of Medicine", "Official MedlinePlus context for assistive devices."),
    ("medlineplus.artificial_limbs", "MedlinePlus Artificial Limbs", "https://medlineplus.gov/artificiallimbs.html", "National Library of Medicine", "Official MedlinePlus context for artificial limbs."),
    ("medlineplus.sleep_apnea", "MedlinePlus Sleep Apnea", "https://medlineplus.gov/sleepapnea.html", "National Library of Medicine", "Official MedlinePlus context for sleep apnea and CPAP context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_or_primary_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_dme_prosthetics_orthotics_mobility_benefits_repair_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_dme_prosthetics_orthotics_mobility_benefits_repair_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_device_order_benefits_repair_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_device_order_benefits_repair_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_dme_benefits_repair_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_dme_prosthetics_orthotics_mobility_benefits_repair_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_dme_prosthetics_orthotics_mobility_benefits_repair_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_dme_device_order_benefits_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_dme_order_device_benefits_repair_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_device_order_benefits_repair_recall_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "dme.intake_medical_necessity_packet", "name": "DME Intake Medical Necessity Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.dme", "hhs.hipaa_privacy_rule", "medlineplus.assistive_devices"], "one": "Prepare DME intake with diagnosis/order scope, medical-necessity source, patient consent, privacy boundary, and receipt.", "problem": "Agents need order and medical-necessity receipts before routing DME supplier or benefits workflows.", "receipts": ["patient_ref", "order_ref", "medical_necessity_scope", "privacy_status", "decision"]},
    {"id": "dme.priorauth_order_packet", "name": "DME Prior Authorization Order Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.dme", "healthcaregov.essential_health_benefits", "hhs.hipaa_privacy_rule"], "one": "Assemble DME prior-auth packets with provider order, payer source, documentation checklist, consent, and receipt.", "problem": "Agents need payer and documentation receipts before submitting DME authorization or order packets.", "receipts": ["patient_ref", "order_ref", "payer_ref", "documentation_status", "decision"]},
    {"id": "dme.wheelchair_mobility_assessment_packet", "name": "Wheelchair Mobility Assessment Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.wheelchairs_scooters", "medlineplus.mobility_aids", "hhs.hipaa_privacy_rule"], "one": "Route wheelchair mobility assessments with functional limitation, home-use scope, clinician review, and receipt.", "problem": "Agents need functional and clinician-review receipts before routing wheelchair order workflows.", "receipts": ["patient_ref", "assessment_ref", "mobility_scope", "review_status", "decision"]},
    {"id": "dme.walker_cane_fit_packet", "name": "Walker Cane Fit Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medicare.walkers", "medicare.canes", "medlineplus.mobility_aids"], "one": "Prepare walker/cane fit packets with device type, functional goal, safety caveat, delivery/fitting state, and receipt.", "problem": "Agents need device-fit and safety receipts before routing walker or cane orders.", "receipts": ["patient_ref", "device_ref", "fit_status", "safety_caveat", "decision"]},
    {"id": "dme.hospital_bed_order_packet", "name": "Hospital Bed Order Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.hospital_beds", "medicare.dme", "hhs.hipaa_privacy_rule"], "one": "Prepare hospital-bed orders with medical-necessity source, home setup scope, supplier delivery, and receipt.", "problem": "Agents need order and home-setup receipts before coordinating hospital-bed delivery.", "receipts": ["patient_ref", "order_ref", "home_setup_scope", "delivery_status", "decision"]},
    {"id": "dme.oxygen_equipment_order_packet", "name": "Oxygen Equipment Order Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.dme", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Route oxygen-equipment orders with prescription/order scope, device source, safety caveat, delivery state, and receipt.", "problem": "Agents need prescription, device, and safety receipts before routing oxygen-equipment workflows.", "receipts": ["patient_ref", "order_ref", "device_scope", "delivery_status", "decision"]},
    {"id": "dme.cpap_device_order_packet", "name": "CPAP Device Order Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.cpap", "medlineplus.sleep_apnea", "fda.medical_devices"], "one": "Prepare CPAP order packets with sleep-therapy source, device setup scope, adherence/follow-up caveat, and receipt.", "problem": "Agents need sleep-therapy and device receipts before routing CPAP setup or follow-up tasks.", "receipts": ["patient_ref", "device_ref", "setup_scope", "followup_status", "decision"]},
    {"id": "dme.enteral_nutrition_supplies_packet", "name": "Enteral Nutrition Supplies Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medicare.dme", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare enteral nutrition supply packets with order scope, supply schedule, device safety caveat, and receipt.", "problem": "Agents need order and supply-schedule receipts before routing enteral supply workflows.", "receipts": ["patient_ref", "order_ref", "supply_schedule", "safety_caveat", "decision"]},
    {"id": "dme.home_delivery_setup_packet", "name": "DME Home Delivery Setup Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.dme", "medlineplus.assistive_devices", "hhs.hipaa_privacy_rule"], "one": "Coordinate DME delivery/setup with authorized address, caregiver contact, setup instructions, privacy boundary, and receipt.", "problem": "Agents need delivery and authorized-recipient receipts before coordinating home equipment setup.", "receipts": ["patient_ref", "device_ref", "delivery_scope", "recipient_status", "decision"]},
    {"id": "dme.repair_maintenance_ticket_packet", "name": "DME Repair Maintenance Ticket Packet", "cat": "customer_support", "score": 49, "sources": ["medicare.dme", "fda.medical_device_recalls", "hhs.hipaa_privacy_rule"], "one": "Open DME repair/maintenance tickets with device identity, safety issue scope, warranty/benefit caveat, and receipt.", "problem": "Agents need device and safety receipts before opening repair or replacement workflows.", "receipts": ["patient_ref", "device_ref", "repair_ref", "safety_status", "decision"]},
    {"id": "dme.rental_capped_monthly_packet", "name": "DME Rental Capped Monthly Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.dme", "healthcaregov.essential_health_benefits", "hhs.hipaa_privacy_rule"], "one": "Track DME rental periods with payer source, capped-rental caveat, continued-use status, and receipt.", "problem": "Agents need billing-period and continued-need receipts before routing DME rental workflows.", "receipts": ["patient_ref", "device_ref", "rental_period", "continued_use_status", "decision"]},
    {"id": "dme.recall_safety_notice_packet", "name": "DME Recall Safety Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.medical_device_recalls", "fda.device_recall_what_to_do", "twilio.messaging_compliance"], "one": "Send DME recall/safety notices with device match, FDA source, authorized recipient, opt-out boundary, and receipt.", "problem": "Agents need recall-source and messaging receipts before contacting patients about recalled devices.", "receipts": ["patient_ref", "device_ref", "recall_ref", "message_status", "decision"]},
    {"id": "prosthetics.limb_prosthesis_eval_packet", "name": "Limb Prosthesis Evaluation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.prosthetic_devices", "medlineplus.artificial_limbs", "hhs.hipaa_privacy_rule"], "one": "Prepare limb-prosthesis evaluations with functional goal, limb/socket context, clinician review, and receipt.", "problem": "Agents need functional and prosthetist-review receipts before routing prosthesis authorization or fabrication tasks.", "receipts": ["patient_ref", "evaluation_ref", "functional_goal", "review_status", "decision"]},
    {"id": "prosthetics.fit_delivery_followup_packet", "name": "Prosthetics Fit Delivery Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.prosthetic_devices", "medlineplus.artificial_limbs", "twilio.messaging_compliance"], "one": "Track prosthetic fitting/delivery follow-up with fit issue scope, appointment/message boundary, and receipt.", "problem": "Agents need fit and messaging receipts before routing prosthetic follow-up workflows.", "receipts": ["patient_ref", "prosthesis_ref", "fit_status", "message_status", "decision"]},
    {"id": "prosthetics.repair_replacement_packet", "name": "Prosthetics Repair Replacement Packet", "cat": "customer_support", "score": 49, "sources": ["medicare.prosthetic_devices", "medlineplus.artificial_limbs", "hhs.hipaa_privacy_rule"], "one": "Coordinate prosthetic repair/replacement with device identity, functional impact, benefit caveat, privacy scope, and receipt.", "problem": "Agents need prosthetic-device and repair receipts before opening replacement or adjustment workflows.", "receipts": ["patient_ref", "prosthesis_ref", "repair_ref", "functional_impact", "decision"]},
    {"id": "orthotics.brace_medical_necessity_packet", "name": "Orthotic Brace Medical Necessity Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.dme", "medlineplus.assistive_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare orthotic brace orders with diagnosis/function scope, medical-necessity source, fitting caveat, and receipt.", "problem": "Agents need order and fitting receipts before routing orthotic brace workflows.", "receipts": ["patient_ref", "order_ref", "brace_scope", "fit_status", "decision"]},
    {"id": "orthotics.spinal_orthosis_fit_packet", "name": "Spinal Orthosis Fit Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.dme", "medlineplus.assistive_devices", "hhs.hipaa_privacy_rule"], "one": "Route spinal orthosis fitting with device type, clinical goal, safety/caregiver instructions, and receipt.", "problem": "Agents need spinal-device fit and clinician-review receipts before routing orthosis delivery.", "receipts": ["patient_ref", "orthosis_ref", "clinical_goal", "instruction_status", "decision"]},
    {"id": "orthotics.diabetic_shoes_packet", "name": "Diabetic Therapeutic Shoes Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.therapeutic_shoes", "medicare.dme", "healthcaregov.essential_health_benefits"], "one": "Prepare therapeutic-shoe packets with diabetes/foot-risk source, prescriber/certifier scope, coverage caveat, and receipt.", "problem": "Agents need coverage and documentation receipts before routing therapeutic-shoe orders.", "receipts": ["patient_ref", "order_ref", "certifier_scope", "coverage_status", "decision"]},
    {"id": "mobility.power_mobility_device_packet", "name": "Power Mobility Device Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.wheelchairs_scooters", "medlineplus.mobility_aids", "hhs.hipaa_privacy_rule"], "one": "Route power-mobility device requests with functional limitation, home-use scope, clinician evaluation, and receipt.", "problem": "Agents need functional and clinical receipts before routing power wheelchair or scooter workflows.", "receipts": ["patient_ref", "device_ref", "mobility_scope", "evaluation_status", "decision"]},
    {"id": "mobility.seating_positioning_packet", "name": "Seating Positioning Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.mobility_aids", "medicare.wheelchairs_scooters", "hhs.hipaa_privacy_rule"], "one": "Prepare seating/positioning packets with pressure-risk or posture goals, device scope, fitting status, and receipt.", "problem": "Agents need seating-goal and fitting receipts before routing mobility-accessory orders.", "receipts": ["patient_ref", "accessory_ref", "goal_scope", "fit_status", "decision"]},
    {"id": "mobility.scooter_benefits_packet", "name": "Scooter Benefits Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.wheelchairs_scooters", "healthcaregov.essential_health_benefits", "hhs.hipaa_privacy_rule"], "one": "Prepare scooter benefit packets with mobility assessment scope, payer source, coverage caveat, and receipt.", "problem": "Agents need benefit and assessment receipts before explaining or routing scooter coverage workflows.", "receipts": ["patient_ref", "device_ref", "payer_ref", "coverage_status", "decision"]},
    {"id": "dmebenefits.medicare_coverage_packet", "name": "Medicare DME Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.dme", "medicare.wheelchairs_scooters", "medicare.prosthetic_devices"], "one": "Summarize Medicare DME/prosthetic coverage with device/service scope, supplier caveat, and receipt.", "problem": "Agents need Medicare coverage receipts before explaining DME, prosthetic, orthotic, or mobility benefits.", "receipts": ["patient_ref", "coverage_ref", "device_scope", "supplier_scope", "decision"]},
    {"id": "dmebenefits.medicaid_coverage_packet", "name": "Medicaid DME Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.epsdt", "medicare.dme", "medlineplus.assistive_devices"], "one": "Summarize Medicaid DME context with EPSDT/source caveat, device/service scope, eligibility status, and receipt.", "problem": "Agents need Medicaid and service-scope receipts before explaining DME benefit options.", "receipts": ["patient_ref", "payer_ref", "device_scope", "eligibility_status", "decision"]},
    {"id": "dmebenefits.marketplace_coverage_packet", "name": "Marketplace DME Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.essential_health_benefits", "medicare.dme", "medlineplus.assistive_devices"], "one": "Prepare Marketplace DME coverage packets with essential-benefit source, plan/device caveat, service scope, and receipt.", "problem": "Agents need plan and service-scope receipts before explaining Marketplace DME coverage.", "receipts": ["patient_ref", "plan_ref", "device_scope", "coverage_caveat", "decision"]},
    {"id": "dmerecall.supply_reorder_packet", "name": "DME Supply Reorder Packet", "cat": "notification_alerting", "score": 48, "sources": ["medicare.dme", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send DME supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need supply and messaging receipts before sending DME replenishment reminders.", "receipts": ["patient_ref", "supply_ref", "schedule_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "DME intake, prior authorization, wheelchair, walker/cane, hospital bed, oxygen, CPAP, enteral supply, delivery, rental, repair, or recall action completed without order/source scope, patient consent, medical necessity, device safety, supplier/benefit caveat, and reviewer receipt", "url": URLS["medicare.dme"], "reason": "DME workflows combine medical necessity, supplier documentation, delivery/setup, device safety, benefit rules, and patient privacy.", "risk": "privacy", "safe_alternative": "Use DME intake, prior-auth, wheelchair, walker/cane, hospital bed, oxygen, CPAP, enteral supply, delivery, rental, repair, and recall packets."},
    {"item": "Prosthetic evaluation, fitting, delivery, repair, replacement, or follow-up completed without functional goal, device identity, clinician/prosthetist review, payer caveat, privacy boundary, and receipt", "url": URLS["medicare.prosthetic_devices"], "reason": "Prosthetic workflows affect mobility, device fit, repairs, replacement, benefits, and sensitive health information.", "risk": "unsafe", "safe_alternative": "Use limb prosthesis evaluation, prosthetic fit/delivery follow-up, and prosthetic repair/replacement packets."},
    {"item": "Orthotic brace, spinal orthosis, therapeutic shoe, seating/positioning, or mobility accessory action completed without diagnosis/function scope, fitting caveat, prescriber/certifier scope, safety instructions, and receipt", "url": URLS["medicare.therapeutic_shoes"], "reason": "Orthotic and therapeutic-shoe workflows need medical-necessity, fitting, clinical instruction, and benefits receipts.", "risk": "unsafe", "safe_alternative": "Use orthotic brace, spinal orthosis, diabetic therapeutic shoe, and seating/positioning packets."},
    {"item": "DME Medicare, Medicaid, Marketplace, mobility scooter, rental, prior-auth, or repair/replace benefit action completed without payer/source context, service/device scope, supplier documentation, patient financial consent, and receipt", "url": URLS["healthcaregov.essential_health_benefits"], "reason": "DME and mobility benefits vary by payer, device type, supplier, medical-necessity documentation, rental period, and plan.", "risk": "financial", "safe_alternative": "Use Medicare DME, Medicaid DME, Marketplace DME, scooter benefits, rental, prior-auth, and repair/replacement packets."},
    {"item": "DME supply reorder, delivery, repair, maintenance, recall, safety notice, or appointment message sent without authorized recipient, opt-out, no-sensitive-content boundary, device/order scope, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "DME reminders and safety notices can disclose sensitive health, device, delivery, or supplier context if message boundaries are weak.", "risk": "privacy", "safe_alternative": "Use DME supply reorder, delivery/setup, repair/maintenance, recall safety notice, and privacy-safe message packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")
    missing_sources = sorted({source for spec in SPECS for source in spec["sources"] if source not in URLS})
    if missing_sources:
        raise SystemExit(f"missing source definitions: {missing_sources}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 107 - Durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare DME, wheelchairs/scooters, walkers, canes, hospital beds, CPAP, prosthetic devices, therapeutic shoes/inserts; Medicaid EPSDT; HealthCare.gov essential health benefits; FDA medical device recalls and medical devices; MedlinePlus mobility aids, assistive devices, artificial limbs, and sleep apnea; HHS HIPAA privacy/security; NIST privacy; and Twilio messaging contexts.\n\n{rows}\n")
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["DME intake prior-auth delivery rental repair and recall workflow", "prosthetic evaluation fitting repair and replacement workflow", "orthotic brace spinal orthosis and therapeutic-shoe workflow", "power mobility seating positioning and scooter benefit workflow", "DME supply reorder and message-boundary workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["DME intake packet endpoint", "DME prior authorization endpoint", "medical device recall notice endpoint", "prosthetics repair ticket endpoint", "DME supply reorder endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["DME documentation reconciliation worker", "mobility assessment routing worker", "medical device recall matching worker", "prosthetics repair replacement worker", "DME benefits coverage worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["DME medical necessity reviewer", "prosthetic functional-goal reviewer", "orthotic fitting caveat reviewer", "DME benefits coverage caveat reviewer", "device recall message privacy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["DME intake MCP tool", "mobility assessment MCP tool", "prosthetics repair MCP tool", "DME benefits MCP tool", "device recall MCP tool"])
    write_json(ROOT / "catalog" / "durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-patterns.json", {"schema": "common-capability-actions.durable_medical_equipment_prosthetics_orthotics_mobility_aids_benefits_repair_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-worker-actions.md").write_text(f"""# Durable Medical Equipment, Prosthetics, Orthotics, Mobility Aids, Benefits, Repair, And Recall Worker Actions

Batch 107 completed: `{NOW}`

This slice adds DME intake, prior authorization, wheelchair mobility
assessment, walker/cane fitting, hospital bed orders, oxygen equipment orders,
CPAP orders, enteral nutrition supply packets, home delivery/setup,
repair/maintenance tickets, rental tracking, recall/safety notices, limb
prosthesis evaluation, prosthetic fitting/delivery follow-up, prosthetic
repair/replacement, orthotic brace medical necessity, spinal orthosis fitting,
diabetic therapeutic shoes, power mobility devices, seating/positioning,
scooter benefits, Medicare/Medicaid/Marketplace DME benefits, and DME supply
reorder packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- DME workflows need order, medical necessity, documentation, supplier,
  delivery, setup, safety, rental, repair, recall, and patient privacy receipts.
- Prosthetic workflows need functional goals, prosthetist review, fit/delivery,
  repair/replacement, device identity, and benefit receipts.
- Orthotic and mobility workflows need diagnosis/function scope, fitting,
  prescriber/certifier scope, home-use, safety, and clinician review receipts.
- Benefits and recall workflows need payer/source, device/service scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no Medicare, Medicaid, HealthCare.gov, FDA,
  MedlinePlus, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, DME supplier system, EHR, prosthetics lab, orthotics lab, payer
  portal, benefits platform, device recall feed, logistics system, messaging
  system, or production DME/prosthetics/orthotics/mobility system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any DME, prosthetics, orthotics,
  mobility, benefits, recall, messaging, payer, supplier, or production care
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall.md"
    marker = "## Batch 107 Expansion"
    text = path.read_text() if path.exists() else "# DME / Prosthetics / Orthotics / Mobility Aids / Benefits / Repair / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- DME: intake, prior authorization, wheelchair/mobility assessment, walker/cane
  fit, hospital bed orders, oxygen equipment, CPAP, enteral supplies, delivery,
  repair, rental, recall, and supply reorders.
- Prosthetics: limb prosthesis evaluation, fit/delivery follow-up, and repair
  or replacement.
- Orthotics and mobility: brace medical necessity, spinal orthosis fitting,
  therapeutic shoes, power mobility devices, seating/positioning, and scooter
  benefits.
- Benefits and recall: Medicare, Medicaid, Marketplace coverage, device recall
  notices, privacy-safe messages, and reorder reminders.

Representative Batch 107 action IDs:

{action_ids}

Primary Batch 107 report:

```text
/home/username/code_projects/common-capability-actions/reports/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 107 added durable medical equipment, prosthetics, orthotics, mobility
aids, benefits, repair, and recall workflow actions. High-fit additions include
DME intake, prior authorization, wheelchair mobility assessment, walker/cane
fit, hospital bed orders, oxygen equipment orders, CPAP orders, enteral
supplies, home delivery/setup, repair/maintenance, rental tracking, recall
notices, prosthesis evaluation, prosthetic fit/delivery, prosthetic repair,
orthotic brace orders, spinal orthosis fitting, therapeutic shoes, power
mobility, seating/positioning, scooter benefits, Medicare/Medicaid/Marketplace
DME coverage, and supply reorders.

Strategic finding:

Teleon should treat DME and mobility work as order, medical-necessity,
documentation, supplier, device, fitting, delivery, repair, rental, recall,
payer, financial consent, and message-boundary work. Agents need patient,
device, order, supplier, benefit, appointment, recipient, source, review, and
message receipts before summarizing, messaging, estimating, ordering, fitting,
repairing, replacing, delivering, or closing these workflows.

No packages were installed. No Medicare, Medicaid, HealthCare.gov, FDA,
MedlinePlus, HHS, NIST, Twilio, cloud, paid API, secret, browser, container,
DME supplier system, EHR, prosthetics lab, orthotics lab, payer portal, benefits
platform, device recall feed, logistics system, messaging system, or production
DME/prosthetics/orthotics/mobility system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "Medicare DME, wheelchairs/scooters, walkers, canes, hospital beds, CPAP, prosthetic devices, therapeutic shoes/inserts; Medicaid EPSDT; HealthCare.gov essential health benefits; FDA medical device recalls and medical devices; MedlinePlus mobility aids, assistive devices, artificial limbs, and sleep apnea; HHS HIPAA privacy/security; NIST privacy; and Twilio messaging sources",
        "DME workflows covering intake, prior authorization, wheelchair assessment, walker/cane fit, hospital bed orders, oxygen equipment, CPAP, enteral supplies, home delivery/setup, repair, rental, recall, and supply reorder",
        "Prosthetics, orthotics, mobility, benefits, and repair workflows covering limb prosthesis evaluation, prosthetic fitting, prosthetic repair, orthotic brace, spinal orthosis, therapeutic shoes, power mobility, seating/positioning, scooter benefits, and coverage packets",
    ]
    state["batch_107"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_107"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 107 - Durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-worker-actions.md`.
- Added `use-cases/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- DME workflows need order, medical necessity, documentation, supplier,
  delivery, setup, safety, rental, repair, recall, and privacy receipts.
- Prosthetic workflows need functional goals, prosthetist review, fit/delivery,
  repair/replacement, device identity, and benefit receipts.
- Orthotic and mobility workflows need diagnosis/function scope, fitting,
  prescriber/certifier scope, home-use, safety, and clinician review receipts.
- Benefits and recall workflows need payer/source, device/service scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, Medicaid, HealthCare.gov, FDA, MedlinePlus, HHS, NIST, Twilio,
  cloud resource, paid API, secret, browser, container, DME supplier system,
  EHR, prosthetics lab, orthotics lab, payer portal, benefits platform, device
  recall feed, logistics system, messaging system, or production
  DME/prosthetics/orthotics/mobility system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 107" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 107

Completed durable medical equipment, prosthetics, orthotics, mobility aids,
benefits, repair, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-worker-actions.md
```

New high-fit DME, prosthetics, orthotics, mobility, benefits, repair, and recall
candidates:

- `dme.intake_medical_necessity_packet`
- `dme.wheelchair_mobility_assessment_packet`
- `dme.recall_safety_notice_packet`
- `prosthetics.limb_prosthesis_eval_packet`
- `orthotics.diabetic_shoes_packet`
- `mobility.power_mobility_device_packet`
- `dmebenefits.medicare_coverage_packet`
- `dmerecall.supply_reorder_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
