#!/usr/bin/env python3
"""Append Batch 108 home infusion, oxygen, respiratory therapy, sleep therapy, benefits, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 108
SLICE = "home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows"
NEXT_SLICE = "wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows"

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
    ("cms.home_infusion_therapy", "CMS Home Infusion Therapy Services", "https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy", "Centers for Medicare & Medicaid Services", "Official CMS context for home infusion therapy services."),
    ("medicare.home_infusion", "Medicare Home Infusion Therapy Services And Supplies", "https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies", "Medicare.gov", "Official Medicare context for home infusion therapy services and supplies."),
    ("medicare.oxygen", "Medicare Oxygen Equipment And Supplies", "https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies", "Medicare.gov", "Official Medicare context for oxygen equipment and supplies."),
    ("medicare.cpap", "Medicare CPAP Coverage", "https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy", "Medicare.gov", "Official Medicare context for CPAP therapy coverage."),
    ("medicare.nebulizers", "Medicare Nebulizers And Nebulizer Medications", "https://www.medicare.gov/coverage/nebulizers-nebulizer-medications", "Medicare.gov", "Official Medicare context for nebulizers and nebulizer medications."),
    ("medicare.ventilators", "Medicare Ventilators", "https://www.medicare.gov/coverage/ventilators", "Medicare.gov", "Official Medicare context for ventilator coverage."),
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("fda.home_use_devices", "FDA Home Use Devices", "https://www.fda.gov/medical-devices/home-use-devices", "FDA", "Official FDA context for home-use medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("cdc.copd", "CDC COPD", "https://www.cdc.gov/copd/", "CDC", "Official CDC context for chronic obstructive pulmonary disease."),
    ("cdc.asthma", "CDC Asthma", "https://www.cdc.gov/asthma/", "CDC", "Official CDC context for asthma."),
    ("medlineplus.oxygen_therapy", "MedlinePlus Oxygen Therapy", "https://medlineplus.gov/oxygentherapy.html", "National Library of Medicine", "Official MedlinePlus context for oxygen therapy."),
    ("medlineplus.sleep_apnea", "MedlinePlus Sleep Apnea", "https://medlineplus.gov/sleepapnea.html", "National Library of Medicine", "Official MedlinePlus context for sleep apnea."),
    ("medlineplus.tracheostomy", "MedlinePlus Tracheostomy", "https://medlineplus.gov/tracheostomy.html", "National Library of Medicine", "Official MedlinePlus context for tracheostomy."),
    ("medlineplus.copd", "MedlinePlus COPD", "https://medlineplus.gov/copd.html", "National Library of Medicine", "Official MedlinePlus context for COPD."),
    ("medlineplus.asthma", "MedlinePlus Asthma", "https://medlineplus.gov/asthma.html", "National Library of Medicine", "Official MedlinePlus context for asthma."),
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
        "deterministic_first_path": str(spec.get("det", "collect_home_infusion_oxygen_respiratory_sleep_supplies_benefits_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_home_infusion_oxygen_respiratory_sleep_benefits_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_therapy_device_supply_benefits_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_therapy_device_supply_benefits_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_home_infusion_respiratory_benefits_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_home_infusion_oxygen_respiratory_sleep_benefits_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_home_infusion_oxygen_respiratory_sleep_benefits_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_infusion_respiratory_device_benefits_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_home_infusion_respiratory_device_benefits_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_therapy_device_supply_benefits_recall_ref",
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
    {"id": "homeinfusion.intake_order_packet", "name": "Home Infusion Intake Order Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cms.home_infusion_therapy", "medicare.home_infusion", "hhs.hipaa_privacy_rule"], "one": "Prepare home-infusion intake with therapy order, drug/supply scope, patient consent, privacy boundary, and receipt.", "problem": "Agents need order and service-scope receipts before routing home-infusion therapy workflows.", "receipts": ["patient_ref", "order_ref", "therapy_scope", "privacy_status", "decision"]},
    {"id": "homeinfusion.medication_compounding_delivery_packet", "name": "Home Infusion Medication Compounding Delivery Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cms.home_infusion_therapy", "medicare.home_infusion", "hhs.hipaa_security_rule"], "one": "Coordinate infusion medication preparation and delivery with drug/supply scope, cold-chain/security caveat, and receipt.", "problem": "Agents need pharmacy, delivery, and safety receipts before routing infusion medication tasks.", "receipts": ["patient_ref", "therapy_ref", "delivery_scope", "security_status", "decision"]},
    {"id": "homeinfusion.line_care_training_packet", "name": "Home Infusion Line Care Training Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cms.home_infusion_therapy", "medicare.home_infusion", "hhs.hipaa_privacy_rule"], "one": "Prepare line-care training packets with access-device scope, caregiver training status, safety caveat, and receipt.", "problem": "Agents need training and access-device receipts before routing home-infusion education or visits.", "receipts": ["patient_ref", "access_device_ref", "training_status", "safety_caveat", "decision"]},
    {"id": "homeinfusion.adverse_event_escalation_packet", "name": "Home Infusion Adverse Event Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.home_infusion_therapy", "fda.medical_devices", "twilio.messaging_compliance"], "one": "Escalate infusion adverse events with symptom/device scope, urgency caveat, clinician contact, and receipt.", "problem": "Agents need urgent escalation and clinician-review receipts before routing infusion adverse-event communications.", "receipts": ["patient_ref", "event_ref", "urgency_caveat", "escalation_status", "decision"]},
    {"id": "homeinfusion.nursing_visit_coordination_packet", "name": "Home Infusion Nursing Visit Coordination Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cms.home_infusion_therapy", "medicare.home_infusion", "twilio.messaging_compliance"], "one": "Coordinate home-infusion nursing visits with therapy schedule, authorized recipient, appointment scope, and message receipt.", "problem": "Agents need schedule and messaging receipts before coordinating nursing visit reminders.", "receipts": ["patient_ref", "visit_ref", "therapy_schedule", "message_status", "decision"]},
    {"id": "homeinfusion.supplies_reorder_packet", "name": "Home Infusion Supplies Reorder Packet", "cat": "notification_alerting", "score": 48, "sources": ["medicare.home_infusion", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send infusion supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need supply and messaging receipts before sending infusion replenishment reminders.", "receipts": ["patient_ref", "supply_ref", "schedule_status", "message_status", "decision"]},
    {"id": "oxygen.prescription_medical_necessity_packet", "name": "Oxygen Prescription Medical Necessity Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.oxygen", "medlineplus.oxygen_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare oxygen prescription packets with qualifying order/source scope, medical-necessity caveat, and clinician receipt.", "problem": "Agents need prescription and medical-necessity receipts before routing oxygen equipment workflows.", "receipts": ["patient_ref", "order_ref", "oxygen_scope", "review_status", "decision"]},
    {"id": "oxygen.concentrator_delivery_setup_packet", "name": "Oxygen Concentrator Delivery Setup Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.oxygen", "fda.home_use_devices", "medlineplus.oxygen_therapy"], "one": "Coordinate oxygen concentrator delivery/setup with device source, home setup scope, safety instructions, and receipt.", "problem": "Agents need home-use device and setup receipts before routing oxygen concentrator delivery.", "receipts": ["patient_ref", "device_ref", "delivery_scope", "safety_status", "decision"]},
    {"id": "oxygen.portable_oxygen_travel_packet", "name": "Portable Oxygen Travel Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.oxygen", "medlineplus.oxygen_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare portable oxygen travel packets with prescription/device scope, supplier coordination, travel caveat, and receipt.", "problem": "Agents need prescription and supplier receipts before routing portable oxygen travel support.", "receipts": ["patient_ref", "device_ref", "travel_scope", "supplier_status", "decision"]},
    {"id": "oxygen.safety_fire_risk_packet", "name": "Oxygen Safety Fire Risk Packet", "cat": "security_compliance", "score": 50, "sources": ["medlineplus.oxygen_therapy", "fda.home_use_devices", "cdc.copd"], "one": "Prepare home oxygen safety packets with fire-risk caveat, device/source scope, caregiver instructions, and receipt.", "problem": "Agents need oxygen safety receipts before sending home oxygen education or setup tasks.", "receipts": ["patient_ref", "device_ref", "safety_scope", "instruction_status", "decision"]},
    {"id": "respiratory.nebulizer_order_packet", "name": "Nebulizer Order Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.nebulizers", "medlineplus.asthma", "cdc.asthma"], "one": "Prepare nebulizer order packets with medication/device scope, condition context, caregiver instruction, and receipt.", "problem": "Agents need medication, device, and instruction receipts before routing nebulizer workflows.", "receipts": ["patient_ref", "device_ref", "medication_scope", "instruction_status", "decision"]},
    {"id": "respiratory.ventilator_home_care_packet", "name": "Home Ventilator Care Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.ventilators", "fda.home_use_devices", "hhs.hipaa_security_rule"], "one": "Route home ventilator care with device/source scope, backup plan, caregiver training, clinician review, and receipt.", "problem": "Agents need device, backup, and clinician-review receipts before routing ventilator home-care workflows.", "receipts": ["patient_ref", "device_ref", "backup_plan_status", "training_status", "decision"]},
    {"id": "respiratory.tracheostomy_supplies_packet", "name": "Tracheostomy Supplies Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.tracheostomy", "medicare.dme", "hhs.hipaa_privacy_rule"], "one": "Prepare tracheostomy supply packets with device/supply schedule, caregiver instruction, emergency caveat, and receipt.", "problem": "Agents need supply and safety receipts before routing tracheostomy replenishment or education tasks.", "receipts": ["patient_ref", "supply_ref", "instruction_status", "safety_caveat", "decision"]},
    {"id": "respiratory.pulse_ox_monitor_packet", "name": "Pulse Oximeter Monitor Packet", "cat": "data_validation", "score": 48, "sources": ["fda.home_use_devices", "fda.medical_devices", "medlineplus.oxygen_therapy"], "one": "Track pulse-oximeter monitoring with device source, reading context, non-diagnostic caveat, escalation boundary, and receipt.", "problem": "Agents need reading-context and device receipts before routing pulse-ox alerts or summaries.", "receipts": ["patient_ref", "device_ref", "reading_context", "escalation_status", "decision"]},
    {"id": "sleeptherapy.cpap_setup_packet", "name": "CPAP Setup Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.cpap", "medlineplus.sleep_apnea", "fda.home_use_devices"], "one": "Prepare CPAP setup packets with device source, mask/tubing scope, sleep-therapy caveat, and receipt.", "problem": "Agents need device and setup receipts before routing CPAP delivery or education workflows.", "receipts": ["patient_ref", "device_ref", "setup_scope", "education_status", "decision"]},
    {"id": "sleeptherapy.pap_adherence_followup_packet", "name": "PAP Adherence Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.cpap", "medlineplus.sleep_apnea", "twilio.messaging_compliance"], "one": "Track PAP adherence follow-up with usage/status scope, payer caveat, authorized message boundary, and receipt.", "problem": "Agents need adherence and messaging receipts before routing PAP compliance follow-up.", "receipts": ["patient_ref", "device_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "sleeptherapy.mask_fit_resupply_packet", "name": "PAP Mask Fit Resupply Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.cpap", "medlineplus.sleep_apnea", "twilio.messaging_compliance"], "one": "Route PAP mask fit/resupply with mask type, fit issue, supply schedule, message boundary, and receipt.", "problem": "Agents need supply and fit receipts before routing PAP resupply or mask-change workflows.", "receipts": ["patient_ref", "mask_ref", "supply_schedule", "message_status", "decision"]},
    {"id": "sleeptherapy.sleep_study_referral_packet", "name": "Sleep Study Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.sleep_apnea", "medicare.cpap", "hhs.hipaa_privacy_rule"], "one": "Prepare sleep-study referrals with symptom/source scope, records, patient consent, and receipt.", "problem": "Agents need referral and record-sharing receipts before routing sleep-study workflows.", "receipts": ["patient_ref", "referral_ref", "record_scope", "consent_status", "decision"]},
    {"id": "sleeptherapy.recall_safety_notice_packet", "name": "Sleep Therapy Recall Safety Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.medical_device_recalls", "fda.device_recall_what_to_do", "twilio.messaging_compliance"], "one": "Send PAP/sleep-device recall notices with device match, FDA source, authorized recipient, opt-out boundary, and receipt.", "problem": "Agents need recall-source and messaging receipts before contacting patients about sleep-device recalls.", "receipts": ["patient_ref", "device_ref", "recall_ref", "message_status", "decision"]},
    {"id": "respiratorybenefits.medicare_oxygen_packet", "name": "Medicare Oxygen Benefits Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.oxygen", "medicare.dme", "medlineplus.oxygen_therapy"], "one": "Summarize Medicare oxygen benefits with equipment/supply scope, prescription caveat, supplier status, and receipt.", "problem": "Agents need Medicare oxygen coverage receipts before explaining or routing oxygen benefit workflows.", "receipts": ["patient_ref", "coverage_ref", "equipment_scope", "supplier_status", "decision"]},
    {"id": "respiratorybenefits.medicare_cpap_packet", "name": "Medicare CPAP Benefits Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.cpap", "medicare.dme", "medlineplus.sleep_apnea"], "one": "Review Medicare CPAP coverage with trial/adherence caveat, device/supply scope, and receipt.", "problem": "Agents need CPAP coverage and adherence receipts before routing sleep-therapy benefit explanations.", "receipts": ["patient_ref", "coverage_ref", "device_scope", "adherence_scope", "decision"]},
    {"id": "respiratorybenefits.medicaid_epsdt_packet", "name": "Medicaid EPSDT Respiratory Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.epsdt", "medicare.dme", "medlineplus.asthma"], "one": "Summarize Medicaid respiratory equipment context with EPSDT source, pediatric treatment scope, eligibility caveat, and receipt.", "problem": "Agents need Medicaid and pediatric service-scope receipts before explaining respiratory benefits.", "receipts": ["patient_ref", "payer_ref", "service_scope", "eligibility_status", "decision"]},
    {"id": "respiratorybenefits.marketplace_benefit_packet", "name": "Marketplace Respiratory Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.essential_health_benefits", "medicare.dme", "medlineplus.copd"], "one": "Prepare Marketplace respiratory-benefit packets with plan/source scope, equipment caveat, service boundary, and receipt.", "problem": "Agents need plan and service-scope receipts before explaining respiratory equipment benefit options.", "receipts": ["patient_ref", "plan_ref", "benefit_scope", "coverage_caveat", "decision"]},
    {"id": "respiratoryrecall.device_recall_notice_packet", "name": "Respiratory Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.medical_device_recalls", "fda.device_recall_what_to_do", "twilio.messaging_compliance"], "one": "Send respiratory-device recall notices with device match, FDA source, authorized recipient, opt-out, and receipt.", "problem": "Agents need recall-source and messaging receipts before contacting patients about respiratory-device recalls.", "receipts": ["patient_ref", "device_ref", "recall_ref", "message_status", "decision"]},
    {"id": "respiratoryrecall.supply_reorder_message_packet", "name": "Respiratory Supply Reorder Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["medicare.dme", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send respiratory supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need supply and messaging receipts before sending respiratory replenishment reminders.", "receipts": ["patient_ref", "supply_ref", "schedule_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Home infusion intake, compounding/delivery, line-care training, nursing visit, supply reorder, or adverse-event action completed without therapy order/source scope, patient consent, drug/supply/device boundary, clinical escalation state, and reviewer receipt", "url": URLS["cms.home_infusion_therapy"], "reason": "Home infusion workflows combine therapy orders, drugs, supplies, line access, nursing visits, delivery, adverse events, and sensitive health data.", "risk": "privacy", "safe_alternative": "Use home infusion intake, compounding/delivery, line-care training, adverse-event escalation, nursing visit coordination, and supplies reorder packets."},
    {"item": "Oxygen prescription, concentrator setup, portable oxygen, oxygen safety/fire risk, nebulizer, ventilator, tracheostomy, or pulse-ox action completed without prescription/source scope, device safety caveat, caregiver instruction, and clinician/reviewer receipt", "url": URLS["medicare.oxygen"], "reason": "Respiratory equipment workflows can create direct safety risks when prescription, setup, monitoring, and emergency boundaries are weak.", "risk": "unsafe", "safe_alternative": "Use oxygen prescription, concentrator setup, portable oxygen, safety/fire-risk, nebulizer, ventilator, tracheostomy, and pulse-ox packets."},
    {"item": "CPAP/PAP setup, adherence, mask fit, resupply, sleep-study referral, or sleep-device recall action completed without device/source scope, sleep-therapy caveat, adherence/fit status, message boundary, and receipt", "url": URLS["medicare.cpap"], "reason": "Sleep therapy workflows require device, supply, adherence, referral, recall, and patient communication receipts.", "risk": "privacy", "safe_alternative": "Use CPAP setup, PAP adherence follow-up, mask fit/resupply, sleep study referral, and sleep therapy recall packets."},
    {"item": "Oxygen, CPAP, respiratory DME, Medicaid EPSDT, Marketplace, home infusion, or supply benefit action completed without payer/source context, service/device/supply scope, supplier documentation, patient financial consent, and receipt", "url": URLS["healthcaregov.essential_health_benefits"], "reason": "Respiratory and home-infusion benefits vary by payer, device, supply, service, medical necessity, supplier, and plan.", "risk": "financial", "safe_alternative": "Use Medicare oxygen, Medicare CPAP, Medicaid EPSDT respiratory, Marketplace respiratory, and home infusion benefit packets."},
    {"item": "Respiratory supply reorder, oxygen setup, PAP adherence, home-infusion visit, recall notice, or adverse-event message sent without authorized recipient, opt-out, no-sensitive-content boundary, therapy/device/supply scope, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Respiratory and infusion messages can disclose sensitive therapy, device, supply, diagnosis, or appointment context if message boundaries are weak.", "risk": "privacy", "safe_alternative": "Use respiratory supply reorder, oxygen setup, PAP adherence, nursing visit coordination, recall notice, and adverse-event escalation packets."},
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
    marker = "## Batch 108 - Home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CMS/Medicare home infusion, Medicare oxygen, CPAP, nebulizers, ventilators, DME, Medicaid EPSDT, HealthCare.gov essential health benefits, FDA home-use devices and medical-device recalls, CDC COPD/asthma, MedlinePlus oxygen therapy, sleep apnea, tracheostomy, COPD, asthma, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["home infusion intake delivery nursing adverse-event and supply workflow", "oxygen prescription setup travel safety and benefit workflow", "respiratory nebulizer ventilator tracheostomy and pulse-ox workflow", "sleep therapy CPAP adherence mask resupply referral and recall workflow", "respiratory device recall and supply reorder message-boundary workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["home infusion intake endpoint", "oxygen medical necessity endpoint", "respiratory supply reorder endpoint", "PAP adherence follow-up endpoint", "respiratory device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["home infusion delivery coordination worker", "oxygen safety review worker", "ventilator home care review worker", "PAP adherence reconciliation worker", "respiratory benefits coverage worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["home infusion order reviewer", "oxygen safety caveat reviewer", "ventilator home-care boundary reviewer", "CPAP adherence benefit reviewer", "respiratory recall message privacy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["home infusion intake MCP tool", "oxygen setup MCP tool", "respiratory supply MCP tool", "sleep therapy follow-up MCP tool", "respiratory recall MCP tool"])
    write_json(ROOT / "catalog" / "home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-patterns.json", {"schema": "common-capability-actions.home_infusion_oxygen_respiratory_therapy_sleep_therapy_supplies_benefits_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-worker-actions.md").write_text(f"""# Home Infusion, Oxygen, Respiratory Therapy, Sleep Therapy, Supplies, Benefits, And Recall Worker Actions

Batch 108 completed: `{NOW}`

This slice adds home-infusion intake, medication compounding/delivery, line-care
training, adverse-event escalation, nursing visit coordination, infusion supply
reorder, oxygen medical-necessity, oxygen concentrator setup, portable oxygen
travel, oxygen safety/fire-risk, nebulizer orders, ventilator home care,
tracheostomy supplies, pulse-ox monitoring, CPAP setup, PAP adherence follow-up,
mask fit/resupply, sleep-study referral, sleep-device recall notices, Medicare
oxygen, Medicare CPAP, Medicaid EPSDT respiratory, Marketplace respiratory
benefits, respiratory-device recall notices, and respiratory supply reorder
messages.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Home-infusion workflows need therapy order, drug/supply, access-device,
  nursing visit, delivery, adverse-event, and patient privacy receipts.
- Oxygen and respiratory workflows need prescription, medical necessity, setup,
  safety, caregiver instruction, device, monitoring, emergency, and clinician
  review receipts.
- Sleep-therapy workflows need device, mask/supply, adherence, referral, recall,
  payer, and messaging receipts.
- Benefits and recall workflows need payer/source, device/service/supply scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, Medicaid, HealthCare.gov, FDA,
  CDC, MedlinePlus, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, home-infusion pharmacy, respiratory DME supplier, EHR,
  oxygen supplier, ventilator monitoring system, PAP adherence system, payer
  portal, benefits platform, medical-device recall feed, logistics system,
  messaging system, or production respiratory/home-infusion system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home infusion, oxygen, respiratory,
  sleep therapy, benefits, recall, messaging, payer, supplier, or production
  care integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall.md"
    marker = "## Batch 108 Expansion"
    text = path.read_text() if path.exists() else "# Home Infusion / Oxygen / Respiratory Therapy / Sleep Therapy / Supplies / Benefits / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Home infusion: intake, medication delivery, line-care training, adverse-event
  escalation, nursing visits, and supply reorders.
- Oxygen and respiratory therapy: medical necessity, concentrator delivery,
  portable oxygen, fire/safety risk, nebulizers, ventilators, tracheostomy
  supplies, and pulse-ox monitoring.
- Sleep therapy: CPAP setup, PAP adherence, mask fit/resupply, sleep-study
  referral, and sleep-device recall notices.
- Benefits and recall: Medicare oxygen, Medicare CPAP, Medicaid EPSDT,
  Marketplace respiratory benefits, device recalls, and supply reorder messages.

Representative Batch 108 action IDs:

{action_ids}

Primary Batch 108 report:

```text
/home/username/code_projects/common-capability-actions/reports/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 108 added home infusion, oxygen, respiratory therapy, sleep therapy,
supplies, benefits, and recall workflow actions. High-fit additions include
home-infusion intake, medication delivery, line-care training, adverse-event
escalation, nursing visit coordination, infusion supply reorder, oxygen medical
necessity, concentrator setup, portable oxygen travel, oxygen fire/safety risk,
nebulizer orders, ventilator home care, tracheostomy supplies, pulse-ox
monitoring, CPAP setup, PAP adherence, mask resupply, sleep-study referrals,
sleep-device recall notices, Medicare oxygen, Medicare CPAP, Medicaid EPSDT
respiratory, Marketplace respiratory benefits, respiratory-device recalls, and
respiratory supply reorder messages.

Strategic finding:

Teleon should treat respiratory and home-infusion work as order, prescription,
medical-necessity, therapy, device, drug/supply, setup, caregiver instruction,
adherence, monitoring, adverse-event escalation, payer, financial consent,
recall, and message-boundary work. Agents need patient, therapy, device, supply,
supplier, benefit, appointment, recipient, source, review, and message receipts
before summarizing, messaging, estimating, ordering, delivering, monitoring,
escalating, refilling, or closing these workflows.

No packages were installed. No CMS, Medicare, Medicaid, HealthCare.gov, FDA,
CDC, MedlinePlus, HHS, NIST, Twilio, cloud, paid API, secret, browser,
container, home-infusion pharmacy, respiratory DME supplier, EHR, oxygen
supplier, ventilator monitoring system, PAP adherence system, payer portal,
benefits platform, medical-device recall feed, logistics system, messaging
system, or production respiratory/home-infusion system was used by this batch.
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
        "CMS/Medicare home infusion, Medicare oxygen, CPAP, nebulizers, ventilators, DME, Medicaid EPSDT, HealthCare.gov essential health benefits, FDA home-use devices and medical-device recalls, CDC COPD/asthma, MedlinePlus oxygen therapy, sleep apnea, tracheostomy, COPD, asthma, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging sources",
        "Home infusion workflows covering intake, medication delivery, line-care training, adverse-event escalation, nursing visits, and supplies reorder",
        "Oxygen, respiratory therapy, sleep therapy, benefits, and recall workflows covering medical necessity, concentrator setup, portable oxygen, safety/fire risk, nebulizers, ventilators, tracheostomy, pulse ox, CPAP setup, PAP adherence, mask resupply, sleep study referrals, recall notices, coverage packets, and supply messages",
    ]
    state["batch_108"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_108"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 108 - Home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows"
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
- Added `catalog/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-worker-actions.md`.
- Added `use-cases/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Home-infusion workflows need therapy order, drug/supply, access-device,
  nursing visit, delivery, adverse-event, and privacy receipts.
- Oxygen and respiratory workflows need prescription, medical necessity, setup,
  safety, caregiver instruction, device, monitoring, emergency, and clinician
  review receipts.
- Sleep-therapy workflows need device, mask/supply, adherence, referral, recall,
  payer, and messaging receipts.
- Benefits and recall workflows need payer/source, device/service/supply scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CMS, Medicare, Medicaid, HealthCare.gov, FDA, CDC, MedlinePlus, HHS, NIST,
  Twilio, cloud resource, paid API, secret, browser, container, home-infusion
  pharmacy, respiratory DME supplier, EHR, oxygen supplier, ventilator
  monitoring system, PAP adherence system, payer portal, benefits platform,
  medical-device recall feed, logistics system, messaging system, or production
  respiratory/home-infusion system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 108" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 108

Completed home infusion, oxygen, respiratory therapy, sleep therapy, supplies,
benefits, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-worker-actions.md
```

New high-fit home-infusion, oxygen, respiratory, sleep-therapy, benefits, and
recall candidates:

- `homeinfusion.intake_order_packet`
- `homeinfusion.adverse_event_escalation_packet`
- `oxygen.prescription_medical_necessity_packet`
- `oxygen.safety_fire_risk_packet`
- `respiratory.ventilator_home_care_packet`
- `sleeptherapy.pap_adherence_followup_packet`
- `sleeptherapy.recall_safety_notice_packet`
- `respiratorybenefits.medicare_oxygen_packet`
- `respiratoryrecall.device_recall_notice_packet`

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
