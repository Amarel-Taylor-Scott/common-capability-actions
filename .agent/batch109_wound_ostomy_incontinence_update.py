#!/usr/bin/env python3
"""Append Batch 109 wound care, ostomy, incontinence, skin-integrity, supplies, benefits, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 109
SLICE = "wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows"
NEXT_SLICE = "rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows"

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
    ("medicare.surgical_dressing_services", "Medicare Surgical Dressing Services", "https://www.medicare.gov/coverage/surgical-dressing-services", "Medicare.gov", "Official Medicare context for surgical dressing coverage."),
    ("medicare.ostomy_supplies", "Medicare Ostomy Supplies", "https://www.medicare.gov/coverage/ostomy-supplies", "Medicare.gov", "Official Medicare context for ostomy supplies coverage."),
    ("medicare.home_health_services", "Medicare Home Health Services", "https://www.medicare.gov/coverage/home-health-services", "Medicare.gov", "Official Medicare context for home health services."),
    ("medicare.commode_chairs", "Medicare Commode Chairs", "https://www.medicare.gov/coverage/commode-chairs", "Medicare.gov", "Official Medicare context for commode chair coverage."),
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("medlineplus.pressure_sores", "MedlinePlus Pressure Sores", "https://medlineplus.gov/pressuresores.html", "National Library of Medicine", "Official MedlinePlus context for pressure sores."),
    ("medlineplus.wounds_injuries", "MedlinePlus Wounds And Injuries", "https://medlineplus.gov/woundsandinjuries.html", "National Library of Medicine", "Official MedlinePlus context for wounds and injuries."),
    ("medlineplus.diabetic_foot", "MedlinePlus Diabetic Foot", "https://medlineplus.gov/diabeticfoot.html", "National Library of Medicine", "Official MedlinePlus context for diabetic foot problems."),
    ("medlineplus.ostomy", "MedlinePlus Ostomy", "https://medlineplus.gov/ostomy.html", "National Library of Medicine", "Official MedlinePlus context for ostomy care."),
    ("medlineplus.urinary_incontinence", "MedlinePlus Urinary Incontinence", "https://medlineplus.gov/urinaryincontinence.html", "National Library of Medicine", "Official MedlinePlus context for urinary incontinence."),
    ("medlineplus.skin_conditions", "MedlinePlus Skin Conditions", "https://medlineplus.gov/skinconditions.html", "National Library of Medicine", "Official MedlinePlus context for skin conditions."),
    ("cdc.diabetes", "CDC Diabetes", "https://www.cdc.gov/diabetes/", "CDC", "Official CDC context for diabetes."),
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
        "deterministic_first_path": str(spec.get("det", "collect_wound_ostomy_incontinence_skin_supplies_benefits_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_wound_ostomy_incontinence_skin_benefits_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_wound_ostomy_incontinence_skin_supply_benefits_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_wound_supply_benefits_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_wound_ostomy_incontinence_benefits_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_wound_ostomy_incontinence_skin_benefits_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_wound_ostomy_incontinence_skin_benefits_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_wound_ostomy_incontinence_skin_supply_benefits_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_wound_ostomy_incontinence_benefits_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_wound_supply_benefits_recall_ref",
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
    {"id": "woundcare.intake_assessment_packet", "name": "Wound Care Intake Assessment Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.wounds_injuries", "medicare.surgical_dressing_services", "hhs.hipaa_privacy_rule"], "one": "Prepare wound-care intake with wound location/type, measurement scope, order source, privacy boundary, and receipt.", "problem": "Agents need source-backed wound assessment receipts before routing dressing, visit, or escalation workflows.", "receipts": ["patient_ref", "wound_ref", "assessment_scope", "privacy_status", "decision"]},
    {"id": "woundcare.pressure_injury_risk_packet", "name": "Pressure Injury Risk Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.pressure_sores", "medicare.home_health_services", "hhs.hipaa_privacy_rule"], "one": "Track pressure-injury risk with mobility/skin context, prevention plan, review status, and receipt.", "problem": "Agents need pressure-injury prevention receipts before routing turning, skin-check, or home-health tasks.", "receipts": ["patient_ref", "risk_ref", "prevention_plan", "review_status", "decision"]},
    {"id": "woundcare.dressing_order_packet", "name": "Wound Dressing Order Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.surgical_dressing_services", "medicare.dme", "medlineplus.wounds_injuries"], "one": "Prepare dressing orders with wound type, dressing/supply scope, frequency, coverage caveat, and receipt.", "problem": "Agents need dressing order and supply receipts before routing wound supply workflows.", "receipts": ["patient_ref", "wound_ref", "dressing_scope", "frequency_scope", "decision"]},
    {"id": "woundcare.negative_pressure_wound_therapy_packet", "name": "Negative Pressure Wound Therapy Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medical_devices", "fda.medical_device_recalls", "medicare.dme"], "one": "Route negative-pressure wound therapy with device/order scope, safety caveat, recall check, and clinician receipt.", "problem": "Agents need device and clinician-review receipts before routing wound therapy equipment workflows.", "receipts": ["patient_ref", "device_ref", "wound_scope", "recall_status", "decision"]},
    {"id": "woundcare.infection_escalation_packet", "name": "Wound Infection Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.wounds_injuries", "medlineplus.skin_conditions", "twilio.messaging_compliance"], "one": "Escalate wound infection concerns with symptom scope, urgency caveat, clinician contact, message boundary, and receipt.", "problem": "Agents need urgent escalation and messaging receipts before routing wound infection concerns.", "receipts": ["patient_ref", "wound_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "woundcare.debridement_referral_packet", "name": "Wound Debridement Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.wounds_injuries", "medicare.home_health_services", "hhs.hipaa_privacy_rule"], "one": "Prepare debridement or specialty-wound referrals with wound records, consent, recipient scope, and receipt.", "problem": "Agents need referral and record-sharing receipts before routing specialty wound care.", "receipts": ["patient_ref", "referral_ref", "record_scope", "recipient_status", "decision"]},
    {"id": "woundcare.diabetic_foot_ulcer_packet", "name": "Diabetic Foot Ulcer Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.diabetic_foot", "cdc.diabetes", "medicare.surgical_dressing_services"], "one": "Route diabetic foot ulcer packets with diabetes/foot source, wound scope, urgent-risk caveat, and clinician receipt.", "problem": "Agents need diabetic-foot and urgent-risk receipts before routing wound supply or referral tasks.", "receipts": ["patient_ref", "wound_ref", "diabetes_context", "review_status", "decision"]},
    {"id": "woundcare.home_health_visit_packet", "name": "Wound Care Home Health Visit Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.home_health_services", "medicare.surgical_dressing_services", "twilio.messaging_compliance"], "one": "Coordinate wound home-health visits with care-plan scope, visit schedule, authorized recipient, and message receipt.", "problem": "Agents need visit and messaging receipts before coordinating wound-care home-health appointments.", "receipts": ["patient_ref", "visit_ref", "care_plan_scope", "message_status", "decision"]},
    {"id": "woundcare.photo_measurement_boundary_packet", "name": "Wound Photo Measurement Boundary Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule", "nist.privacy_framework"], "one": "Review wound-photo and measurement capture with consent, image/storage scope, authorized recipient, and receipt.", "problem": "Agents need privacy and security receipts before requesting, storing, or sharing wound images.", "receipts": ["patient_ref", "image_ref", "consent_status", "storage_scope", "decision"]},
    {"id": "woundcare.supplies_reorder_packet", "name": "Wound Supplies Reorder Packet", "cat": "notification_alerting", "score": 48, "sources": ["medicare.surgical_dressing_services", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send wound-supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need supply and messaging receipts before sending wound-supply replenishment reminders.", "receipts": ["patient_ref", "supply_ref", "schedule_status", "message_status", "decision"]},
    {"id": "ostomy.preop_education_packet", "name": "Ostomy Preoperative Education Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.ostomy", "medicare.ostomy_supplies", "hhs.hipaa_privacy_rule"], "one": "Prepare ostomy education packets with procedure context, supply source, patient/caregiver education scope, and receipt.", "problem": "Agents need education and privacy receipts before routing ostomy teaching or planning tasks.", "receipts": ["patient_ref", "education_ref", "procedure_context", "privacy_status", "decision"]},
    {"id": "ostomy.pouching_system_fit_packet", "name": "Ostomy Pouching System Fit Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.ostomy_supplies", "medlineplus.ostomy", "hhs.hipaa_privacy_rule"], "one": "Track pouching-system fit with stoma/peristomal context, supply scope, leakage caveat, and receipt.", "problem": "Agents need fit and supply receipts before routing ostomy product or nurse follow-up workflows.", "receipts": ["patient_ref", "ostomy_ref", "supply_scope", "fit_status", "decision"]},
    {"id": "ostomy.peristomal_skin_issue_packet", "name": "Peristomal Skin Issue Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.ostomy", "medlineplus.skin_conditions", "twilio.messaging_compliance"], "one": "Route peristomal skin issues with symptom/photo boundary, clinician review, message scope, and receipt.", "problem": "Agents need skin and review receipts before routing ostomy skin concerns.", "receipts": ["patient_ref", "ostomy_ref", "skin_issue_scope", "review_status", "decision"]},
    {"id": "ostomy.supplies_reorder_packet", "name": "Ostomy Supplies Reorder Packet", "cat": "notification_alerting", "score": 49, "sources": ["medicare.ostomy_supplies", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send ostomy supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need ostomy supply and messaging receipts before sending replenishment reminders.", "receipts": ["patient_ref", "supply_ref", "schedule_status", "message_status", "decision"]},
    {"id": "ostomy.leakage_escalation_packet", "name": "Ostomy Leakage Escalation Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.ostomy", "medicare.ostomy_supplies", "twilio.messaging_compliance"], "one": "Escalate ostomy leakage issues with appliance/supply scope, urgency caveat, nurse contact, and receipt.", "problem": "Agents need leakage and escalation receipts before routing urgent ostomy support workflows.", "receipts": ["patient_ref", "ostomy_ref", "leakage_scope", "escalation_status", "decision"]},
    {"id": "incontinence.intake_assessment_packet", "name": "Incontinence Intake Assessment Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.urinary_incontinence", "hhs.hipaa_privacy_rule", "medicare.commode_chairs"], "one": "Prepare incontinence intake with symptoms, mobility/toileting context, privacy boundary, and care-plan receipt.", "problem": "Agents need sensitive-intake and care-plan receipts before routing incontinence supply workflows.", "receipts": ["patient_ref", "intake_ref", "symptom_scope", "privacy_status", "decision"]},
    {"id": "incontinence.absorbent_supplies_packet", "name": "Absorbent Supplies Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.urinary_incontinence", "medicaid.epsdt", "healthcaregov.essential_health_benefits"], "one": "Coordinate absorbent incontinence supplies with use schedule, payer/source caveat, privacy scope, and receipt.", "problem": "Agents need supply and payer receipts before routing absorbent supply orders.", "receipts": ["patient_ref", "supply_ref", "use_schedule", "coverage_status", "decision"]},
    {"id": "incontinence.catheter_supply_packet", "name": "Catheter Supply Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.dme", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare catheter supply packets with order/source scope, device safety caveat, supply schedule, and receipt.", "problem": "Agents need device and clinical-review receipts before routing catheter supply workflows.", "receipts": ["patient_ref", "device_ref", "supply_schedule", "review_status", "decision"]},
    {"id": "incontinence.skin_breakdown_prevention_packet", "name": "Incontinence Skin Breakdown Prevention Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.urinary_incontinence", "medlineplus.pressure_sores", "medlineplus.skin_conditions"], "one": "Prepare incontinence skin-breakdown prevention with moisture/skin risk scope, care instructions, and receipt.", "problem": "Agents need prevention and skin-risk receipts before routing incontinence skin-care tasks.", "receipts": ["patient_ref", "skin_risk_ref", "prevention_scope", "instruction_status", "decision"]},
    {"id": "skinintegrity.moisture_associated_skin_damage_packet", "name": "Moisture Associated Skin Damage Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.skin_conditions", "medlineplus.urinary_incontinence", "hhs.hipaa_privacy_rule"], "one": "Track moisture-associated skin damage with cause/context, skin assessment scope, privacy boundary, and receipt.", "problem": "Agents need skin-assessment receipts before routing barrier, dressing, or clinician follow-up tasks.", "receipts": ["patient_ref", "skin_ref", "assessment_scope", "privacy_status", "decision"]},
    {"id": "skinintegrity.turning_repositioning_schedule_packet", "name": "Turning Repositioning Schedule Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.pressure_sores", "medicare.home_health_services", "twilio.messaging_compliance"], "one": "Coordinate turning/repositioning schedules with pressure-injury risk, caregiver task scope, reminder boundary, and receipt.", "problem": "Agents need care-plan and messaging receipts before routing repositioning reminders.", "receipts": ["patient_ref", "schedule_ref", "care_task_scope", "message_status", "decision"]},
    {"id": "skinintegrity.barrier_cream_protocol_packet", "name": "Barrier Cream Protocol Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.skin_conditions", "medlineplus.urinary_incontinence", "medicare.surgical_dressing_services"], "one": "Prepare barrier-cream or skin-protection protocols with skin-risk scope, product caveat, and clinician receipt.", "problem": "Agents need skin-protection and clinician-review receipts before routing barrier-product workflows.", "receipts": ["patient_ref", "skin_ref", "product_scope", "review_status", "decision"]},
    {"id": "woundbenefits.medicare_dressing_coverage_packet", "name": "Medicare Wound Dressing Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.surgical_dressing_services", "medicare.dme", "medicare.home_health_services"], "one": "Summarize Medicare wound dressing coverage with wound/order scope, supply frequency, supplier caveat, and receipt.", "problem": "Agents need Medicare coverage receipts before explaining wound-dressing benefit workflows.", "receipts": ["patient_ref", "coverage_ref", "wound_scope", "supplier_scope", "decision"]},
    {"id": "woundbenefits.medicaid_supplies_packet", "name": "Medicaid Wound Ostomy Incontinence Supplies Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.epsdt", "healthcaregov.essential_health_benefits", "medlineplus.ostomy"], "one": "Summarize Medicaid supply context with EPSDT/source caveat, wound/ostomy/incontinence scope, eligibility, and receipt.", "problem": "Agents need Medicaid and service-scope receipts before explaining wound/ostomy/incontinence supply benefits.", "receipts": ["patient_ref", "payer_ref", "supply_scope", "eligibility_status", "decision"]},
    {"id": "woundrecall.device_supply_recall_notice_packet", "name": "Wound Ostomy Supply Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.medical_device_recalls", "fda.device_recall_what_to_do", "twilio.messaging_compliance"], "one": "Send wound/ostomy supply recall notices with device/supply match, FDA source, authorized recipient, opt-out, and receipt.", "problem": "Agents need recall-source and messaging receipts before contacting patients about recalled wound or ostomy supplies.", "receipts": ["patient_ref", "supply_ref", "recall_ref", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Wound intake, pressure-injury risk, dressing order, negative-pressure wound therapy, infection escalation, debridement referral, diabetic foot ulcer, home-health visit, wound photo, or supply reorder action completed without source, consent, wound/supply scope, safety/privacy boundary, and clinician receipt", "url": URLS["medicare.surgical_dressing_services"], "reason": "Wound workflows combine clinical assessment, images, dressings, device therapy, home visits, infection risk, supplies, privacy, and escalation.", "risk": "privacy", "safe_alternative": "Use wound intake, pressure risk, dressing order, NPWT, infection escalation, debridement referral, diabetic foot ulcer, home-health visit, photo boundary, and supplies reorder packets."},
    {"item": "Ostomy education, pouching fit, peristomal skin issue, supply reorder, or leakage escalation completed without ostomy/supply scope, privacy boundary, skin review, escalation path, and receipt", "url": URLS["medicare.ostomy_supplies"], "reason": "Ostomy workflows involve sensitive education, appliance fit, skin issues, leakage, supplies, and urgent nurse follow-up.", "risk": "privacy", "safe_alternative": "Use ostomy education, pouching-system fit, peristomal skin, ostomy supplies reorder, and leakage escalation packets."},
    {"item": "Incontinence intake, absorbent supply, catheter supply, skin-breakdown prevention, moisture skin damage, repositioning, or barrier protocol completed without patient consent, supply/device source, care-plan scope, privacy boundary, and reviewer receipt", "url": URLS["medlineplus.urinary_incontinence"], "reason": "Incontinence and skin-integrity workflows involve sensitive symptoms, device/supply orders, skin risk, caregiver tasks, and privacy exposure.", "risk": "privacy", "safe_alternative": "Use incontinence intake, absorbent supplies, catheter supply, skin-breakdown prevention, moisture damage, repositioning, and barrier protocol packets."},
    {"item": "Wound, ostomy, incontinence, dressing, catheter, DME, Medicare, Medicaid, or Marketplace supply benefit action completed without payer/source context, service/supply/device scope, patient financial consent, supplier documentation, and receipt", "url": URLS["healthcaregov.essential_health_benefits"], "reason": "Wound, ostomy, incontinence, dressing, and catheter benefits vary by payer, supply type, documentation, frequency, and medical necessity.", "risk": "financial", "safe_alternative": "Use Medicare dressing coverage, Medicaid supplies, dressing order, catheter supply, and ostomy supply packets."},
    {"item": "Wound, ostomy, incontinence, skin-integrity, supply reorder, home-health visit, leakage escalation, infection escalation, or recall message sent without authorized recipient, opt-out, no-sensitive-content boundary, supply/device/wound scope, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Wound, ostomy, incontinence, and skin-care messages can disclose sensitive condition, body-site, supply, image, or appointment context if message boundaries are weak.", "risk": "privacy", "safe_alternative": "Use wound supply reorder, ostomy supply reorder, repositioning, home-health visit, leakage/infection escalation, and recall notice packets."},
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
    marker = "## Batch 109 - Wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare surgical dressing services, ostomy supplies, home health, commode chairs, DME, Medicaid EPSDT, HealthCare.gov essential health benefits, FDA medical device recalls/devices, MedlinePlus pressure sores, wounds, diabetic foot, ostomy, urinary incontinence, skin conditions, CDC diabetes, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["wound intake dressing NPWT infection referral and supplies workflow", "ostomy education pouching peristomal skin leakage and supply workflow", "incontinence catheter absorbent supply and skin-breakdown workflow", "skin integrity moisture turning repositioning barrier protocol workflow", "wound ostomy supply benefits and recall message-boundary workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["wound intake packet endpoint", "ostomy supply reorder endpoint", "catheter supply packet endpoint", "skin integrity schedule endpoint", "wound ostomy recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["wound supply documentation worker", "wound photo privacy review worker", "ostomy leakage escalation worker", "skin repositioning reminder worker", "wound benefits coverage worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["wound assessment source reviewer", "ostomy leakage escalation reviewer", "incontinence privacy-boundary reviewer", "skin-integrity prevention reviewer", "wound supply recall message reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["wound intake MCP tool", "ostomy supplies MCP tool", "incontinence supplies MCP tool", "skin integrity MCP tool", "wound recall MCP tool"])
    write_json(ROOT / "catalog" / "wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-patterns.json", {"schema": "common-capability-actions.wound_care_ostomy_incontinence_skin_integrity_supplies_benefits_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-worker-actions.md").write_text(f"""# Wound Care, Ostomy, Incontinence, Skin Integrity, Supplies, Benefits, And Recall Worker Actions

Batch 109 completed: `{NOW}`

This slice adds wound intake, pressure injury risk, dressing orders,
negative-pressure wound therapy, wound infection escalation, debridement
referrals, diabetic foot ulcer packets, wound home-health visits, wound photo
measurement boundaries, wound supply reorders, ostomy preoperative education,
pouching system fit, peristomal skin issues, ostomy supply reorders, leakage
escalation, incontinence intake, absorbent supplies, catheter supplies,
skin-breakdown prevention, moisture-associated skin damage, turning and
repositioning schedules, barrier-cream protocols, Medicare dressing coverage,
Medicaid wound/ostomy/incontinence supply packets, and supply recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Wound workflows need assessment, measurement, photo, dressing, device therapy,
  infection, referral, home-health, supply, and clinician review receipts.
- Ostomy workflows need education, pouching fit, peristomal skin, leakage,
  supply schedule, privacy, and escalation receipts.
- Incontinence and skin-integrity workflows need sensitive intake, device/supply,
  moisture, pressure-risk, repositioning, barrier-product, caregiver, and
  privacy receipts.
- Benefits and recall workflows need payer/source, wound/supply/device scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no Medicare, Medicaid, HealthCare.gov, FDA,
  MedlinePlus, CDC, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, wound-care system, ostomy supplier, catheter supplier,
  DME supplier, EHR, home-health agency system, payer portal, benefits platform,
  medical-device recall feed, messaging system, or production wound/ostomy/
  incontinence system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any wound, ostomy, incontinence,
  skin-integrity, benefits, recall, messaging, payer, supplier, or production
  care integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall.md"
    marker = "## Batch 109 Expansion"
    text = path.read_text() if path.exists() else "# Wound Care / Ostomy / Incontinence / Skin Integrity / Supplies / Benefits / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Wound care: intake, pressure injury risk, dressing orders, negative-pressure
  therapy, infection escalation, debridement referrals, diabetic foot ulcers,
  home-health visits, photo boundaries, and supply reorders.
- Ostomy: education, pouching fit, peristomal skin, supply reorders, and leakage
  escalation.
- Incontinence and skin integrity: sensitive intake, absorbent supplies,
  catheter supplies, skin-breakdown prevention, moisture damage, repositioning,
  and barrier protocols.
- Benefits and recall: Medicare dressing coverage, Medicaid supplies, and
  wound/ostomy supply recall notices.

Representative Batch 109 action IDs:

{action_ids}

Primary Batch 109 report:

```text
/home/username/code_projects/common-capability-actions/reports/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 109 added wound care, ostomy, incontinence, skin-integrity, supplies,
benefits, and recall workflow actions. High-fit additions include wound intake,
pressure-injury risk, dressing orders, negative-pressure wound therapy,
infection escalation, debridement referrals, diabetic foot ulcer packets,
home-health visits, wound photo boundaries, wound supply reorders, ostomy
education, pouching-system fit, peristomal skin issue routing, ostomy supply
reorders, leakage escalation, incontinence intake, absorbent supplies, catheter
supplies, skin-breakdown prevention, moisture-associated skin damage, turning
and repositioning schedules, barrier protocols, Medicare dressing coverage,
Medicaid supplies, and supply recall notices.

Strategic finding:

Teleon should treat wound, ostomy, incontinence, and skin-integrity work as
assessment, image, device, supply, dressing, skin-risk, caregiver task, payer,
financial consent, recall, and message-boundary work. Agents need patient,
wound, supply, device, image, visit, benefit, appointment, recipient, source,
review, and message receipts before summarizing, messaging, ordering, refilling,
escalating, sharing, or closing these workflows.

No packages were installed. No Medicare, Medicaid, HealthCare.gov, FDA,
MedlinePlus, CDC, HHS, NIST, Twilio, cloud, paid API, secret, browser,
container, wound-care system, ostomy supplier, catheter supplier, DME supplier,
EHR, home-health agency system, payer portal, benefits platform, medical-device
recall feed, messaging system, or production wound/ostomy/incontinence system
was used by this batch.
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
        "Medicare surgical dressing services, ostomy supplies, home health, commode chairs, DME, Medicaid EPSDT, HealthCare.gov essential health benefits, FDA medical device recalls/devices, MedlinePlus pressure sores, wounds, diabetic foot, ostomy, urinary incontinence, skin conditions, CDC diabetes, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging sources",
        "Wound-care workflows covering intake, pressure injury risk, dressing orders, negative-pressure wound therapy, infection escalation, debridement referrals, diabetic foot ulcers, home-health visits, wound photos, and supplies",
        "Ostomy, incontinence, skin-integrity, benefits, and recall workflows covering education, pouch fit, peristomal skin, supply reorder, leakage escalation, incontinence intake, absorbent supplies, catheter supplies, skin breakdown, moisture damage, repositioning, barrier protocols, coverage packets, and recall notices",
    ]
    state["batch_109"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_109"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 109 - Wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows"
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
- Added `catalog/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-worker-actions.md`.
- Added `use-cases/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Wound workflows need assessment, measurement, photo, dressing, device therapy,
  infection, referral, home-health, supply, and clinician review receipts.
- Ostomy workflows need education, pouching fit, peristomal skin, leakage,
  supply schedule, privacy, and escalation receipts.
- Incontinence and skin-integrity workflows need sensitive intake, device/supply,
  moisture, pressure-risk, repositioning, barrier-product, caregiver, and
  privacy receipts.
- Benefits and recall workflows need payer/source, wound/supply/device scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, Medicaid, HealthCare.gov, FDA, MedlinePlus, CDC, HHS, NIST,
  Twilio, cloud resource, paid API, secret, browser, container, wound-care
  system, ostomy supplier, catheter supplier, DME supplier, EHR, home-health
  agency system, payer portal, benefits platform, medical-device recall feed,
  messaging system, or production wound/ostomy/incontinence system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 109" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 109

Completed wound care, ostomy, incontinence, skin integrity, supplies, benefits,
and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-worker-actions.md
```

New high-fit wound, ostomy, incontinence, skin-integrity, benefits, and recall
candidates:

- `woundcare.intake_assessment_packet`
- `woundcare.pressure_injury_risk_packet`
- `woundcare.negative_pressure_wound_therapy_packet`
- `woundcare.infection_escalation_packet`
- `woundcare.diabetic_foot_ulcer_packet`
- `woundcare.photo_measurement_boundary_packet`
- `ostomy.peristomal_skin_issue_packet`
- `incontinence.catheter_supply_packet`
- `woundbenefits.medicare_dressing_coverage_packet`
- `woundrecall.device_supply_recall_notice_packet`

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
