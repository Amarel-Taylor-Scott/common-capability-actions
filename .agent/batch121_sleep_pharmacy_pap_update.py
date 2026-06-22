#!/usr/bin/env python3
"""Append Batch 121 sleep medicine pharmacy, PAP support, benefits, authorization, dispensing, adverse-event, and recall actions."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from batch112_pharmacy_clinical_services_update import (
    ALLOWED_CATEGORIES,
    ROOT,
    WORKSPACE,
    append_patterns,
    contract,
    load_actions,
    read_json,
    score,
    top_actions,
    write_actions,
    write_json,
    write_quarantine_report,
    write_top_reports,
)

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 121
SLICE = "sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("medlineplus.sleep_apnea", "MedlinePlus Sleep Apnea", "https://medlineplus.gov/sleepapnea.html", "National Library of Medicine", "Official MedlinePlus context for sleep apnea."),
    ("medlineplus.oxygen_therapy", "MedlinePlus Oxygen Therapy", "https://medlineplus.gov/oxygentherapy.html", "National Library of Medicine", "Official MedlinePlus context for oxygen therapy."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.home_use_devices", "FDA Home Use Devices", "https://www.fda.gov/medical-devices/home-use-devices", "FDA", "Official FDA context for home-use medical devices."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("medicare.cpap", "Medicare CPAP Coverage", "https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy", "Medicare.gov", "Official Medicare context for CPAP therapy coverage."),
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
    ("medicare.oxygen", "Medicare Oxygen Equipment And Supplies", "https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies", "Medicare.gov", "Official Medicare context for oxygen equipment and supplies."),
    ("medicare.ventilators", "Medicare Ventilators", "https://www.medicare.gov/coverage/ventilators", "Medicare.gov", "Official Medicare context for ventilator coverage."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid EPSDT context."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("cms.ehb", "CMS Essential Health Benefits", "https://www.cms.gov/marketplace/resources/data/essential-health-benefits", "Centers for Medicare & Medicaid Services", "Official CMS essential-health-benefits data context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
]

URLS = {source_id: url for source_id, _, url, _, _ in SOURCES}


def src(*source_ids: str) -> list[str]:
    return [URLS[source_id] for source_id in source_ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": source_id, "title": title, "url": url, "publisher": publisher, "source_type": "official_or_primary_docs", "notes": notes}
        for source_id, title, url, publisher, notes in SOURCES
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
        "deterministic_first_path": str(spec.get("det", "collect_sleep_pharmacy_pap_respiratory_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_sleep_pharmacy_pap_respiratory_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_sleep_clinician_respiratory_therapist_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_sleep_condition_medication_pap_device_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_sleep_condition_medication_pap_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_sleep_pharmacy_pap_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_sleep_pharmacy_pap_respiratory_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_sleep_pharmacy_pap_respiratory_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_sleep_condition_medication_pap_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_sleep_pharmacy_pap_respiratory_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_sleep_condition_medication_pap_device_benefit_authorization_recall_ref",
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
    {"id": "sleeppharmacy.sleep_apnea_medication_history_packet", "name": "Sleep Apnea Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.sleep_apnea", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare sleep-apnea medication-history packets with active medication scope, respiratory/sedation caveat, sleep-clinician/pharmacist review, and receipt.", "problem": "Agents need medication and sleep-condition receipts before routing PAP or sleep-medicine workflows.", "receipts": ["patient_ref", "sleep_condition_ref", "medication_scope", "review_status", "decision"]},
    {"id": "sleeppharmacy.sedative_risk_review_packet", "name": "Sedative Risk Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.sleep_apnea", "dailymed.labels", "medlineplus.drug_information"], "one": "Route sedative-risk review with sleep-apnea/source scope, medication caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need medication-risk and reviewer receipts before summarizing sleep-related sedative concerns.", "receipts": ["patient_ref", "sedative_ref", "risk_scope", "review_status", "decision"]},
    {"id": "sleeppharmacy.opioid_respiratory_depression_review_packet", "name": "Opioid Respiratory Depression Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.sleep_apnea", "dailymed.labels", "fda.medication_guides"], "one": "Prepare opioid respiratory-depression review packets with medication/source scope, sleep-breathing caveat, prescriber escalation, and receipt.", "problem": "Agents need opioid, respiratory, and escalation receipts before routing sleep-risk medication reviews.", "receipts": ["patient_ref", "opioid_ref", "respiratory_risk_scope", "escalation_status", "decision"]},
    {"id": "sleeppharmacy.insomnia_medication_pap_interaction_packet", "name": "Insomnia Medication PAP Interaction Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.sleep_apnea", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review insomnia-medication and PAP interaction concerns with drug/source scope, adherence caveat, clinician review, and receipt.", "problem": "Agents need sleep-medication and PAP adherence receipts before routing patient-facing support.", "receipts": ["patient_ref", "insomnia_medication_ref", "pap_adherence_scope", "review_status", "decision"]},
    {"id": "sleeppharmacy.nocturnal_hypoxemia_medication_handoff_packet", "name": "Nocturnal Hypoxemia Medication Handoff Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.oxygen_therapy", "medlineplus.sleep_apnea", "dailymed.labels"], "one": "Prepare nocturnal hypoxemia medication handoffs with oxygen/sleep source scope, medication caveat, care-team recipient, and receipt.", "problem": "Agents need oxygen, sleep, medication, and recipient receipts before routing respiratory sleep handoffs.", "receipts": ["patient_ref", "hypoxemia_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "pappharmacy.pap_order_medication_context_packet", "name": "PAP Order Medication Context Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.cpap", "medlineplus.sleep_apnea", "dailymed.labels"], "one": "Prepare PAP order medication-context packets with device/order source scope, medication caveat, setup owner, and receipt.", "problem": "Agents need order, device, and medication-context receipts before routing PAP setup.", "receipts": ["patient_ref", "pap_order_ref", "medication_context", "setup_owner", "decision"]},
    {"id": "pappharmacy.pap_humidification_dryness_support_packet", "name": "PAP Humidification Dryness Support Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medicare.cpap", "fda.home_use_devices", "medlineplus.sleep_apnea"], "one": "Prepare PAP humidification/dryness support with device/source scope, symptom caveat, cleaning/safety boundary, and receipt.", "problem": "Agents need device and symptom receipts before routing PAP comfort support.", "receipts": ["patient_ref", "pap_device_ref", "dryness_scope", "education_status", "decision"]},
    {"id": "pappharmacy.pap_congestion_mouth_dryness_packet", "name": "PAP Congestion Mouth Dryness Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.sleep_apnea", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route PAP congestion or mouth-dryness support with symptom/source scope, medication-product caveat, authorized message, and receipt.", "problem": "Agents need symptom, product, and messaging receipts before sending PAP comfort support.", "receipts": ["patient_ref", "pap_symptom_ref", "product_scope", "message_status", "decision"]},
    {"id": "pappharmacy.pap_mask_skin_irritation_support_packet", "name": "PAP Mask Skin Irritation Support Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.home_use_devices", "fda.medwatch", "hhs.hipaa_privacy_rule"], "one": "Route PAP mask skin-irritation support with device/source scope, severity caveat, fit/material review, and receipt.", "problem": "Agents need device, severity, and reviewer receipts before routing mask irritation support.", "receipts": ["patient_ref", "mask_ref", "skin_irritation_scope", "review_status", "decision"]},
    {"id": "pappharmacy.pap_cleaning_supply_safety_packet", "name": "PAP Cleaning Supply Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.home_use_devices", "fda.medical_devices", "hhs.hipaa_security_rule"], "one": "Prepare PAP cleaning supply safety packets with device/product source scope, cleaning caveat, storage boundary, and receipt.", "problem": "Agents need product and safety receipts before routing PAP cleaning-supply support.", "receipts": ["patient_ref", "cleaning_supply_ref", "safety_scope", "education_status", "decision"]},
    {"id": "papdispensing.cpap_device_dispense_packet", "name": "CPAP Device Dispense Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.cpap", "fda.home_use_devices", "hhs.hipaa_privacy_rule"], "one": "Track CPAP device dispensing with order/source scope, setup education, supplier status, and receipt.", "problem": "Agents need order, device, and supplier receipts before routing CPAP dispensing workflows.", "receipts": ["patient_ref", "cpap_device_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "papdispensing.bipap_device_dispense_packet", "name": "BiPAP Device Dispense Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.dme", "medicare.ventilators", "fda.home_use_devices"], "one": "Track BiPAP device dispensing with device/source scope, respiratory support caveat, setup education, and receipt.", "problem": "Agents need respiratory-device and setup receipts before routing BiPAP dispensing.", "receipts": ["patient_ref", "bipap_device_ref", "dispense_scope", "review_status", "decision"]},
    {"id": "papdispensing.pap_mask_resupply_packet", "name": "PAP Mask Resupply Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.cpap", "medicare.dme", "twilio.messaging_compliance"], "one": "Route PAP mask resupply with mask type, replacement schedule, authorized recipient, opt-out, and receipt.", "problem": "Agents need supply and messaging receipts before sending PAP mask resupply reminders.", "receipts": ["patient_ref", "mask_ref", "resupply_schedule", "message_status", "decision"]},
    {"id": "papdispensing.pap_tubing_filter_resupply_packet", "name": "PAP Tubing Filter Resupply Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.cpap", "medicare.dme", "fda.home_use_devices"], "one": "Route PAP tubing/filter resupply with device compatibility, replacement schedule, supplier owner, and receipt.", "problem": "Agents need compatibility and supplier receipts before routing PAP accessory replenishment.", "receipts": ["patient_ref", "supply_ref", "compatibility_scope", "supplier_status", "decision"]},
    {"id": "papdispensing.pap_remote_monitoring_receipt_packet", "name": "PAP Remote Monitoring Receipt Packet", "cat": "data_validation", "score": 49, "sources": ["medicare.cpap", "hhs.hipaa_security_rule", "hhs.hipaa_privacy_rule"], "one": "Validate PAP remote-monitoring receipts with device/source scope, usage-data boundary, privacy/security controls, and review status.", "problem": "Agents need usage-data and privacy receipts before routing PAP adherence summaries.", "receipts": ["patient_ref", "device_ref", "usage_data_scope", "privacy_status", "decision"]},
    {"id": "sleepbenefits.medicare_cpap_trial_packet", "name": "Medicare CPAP Trial Packet", "cat": "finance_accounting", "score": 50, "sources": ["medicare.cpap", "medicare.dme", "medlineplus.sleep_apnea"], "one": "Prepare Medicare CPAP trial packets with device/source scope, trial/adherence caveat, supplier documentation, and receipt.", "problem": "Agents need coverage and trial receipts before explaining CPAP benefit requirements.", "receipts": ["patient_ref", "coverage_ref", "trial_scope", "adherence_scope", "decision"]},
    {"id": "sleepbenefits.pap_supplies_benefit_packet", "name": "PAP Supplies Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.cpap", "medicare.dme", "healthcaregov.essential_health_benefits"], "one": "Prepare PAP supplies benefit packets with supply/source scope, plan caveat, replacement schedule, and receipt.", "problem": "Agents need payer and supply receipts before explaining PAP resupply coverage.", "receipts": ["patient_ref", "benefit_ref", "supply_scope", "coverage_status", "decision"]},
    {"id": "sleepbenefits.sleep_study_coverage_packet", "name": "Sleep Study Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medlineplus.sleep_apnea", "medicare.cpap", "healthcaregov.essential_health_benefits"], "one": "Prepare sleep-study coverage packets with symptom/source scope, payer caveat, referral documentation, and receipt.", "problem": "Agents need referral and coverage receipts before routing sleep-study benefit explanations.", "receipts": ["patient_ref", "coverage_ref", "referral_scope", "documentation_status", "decision"]},
    {"id": "sleepauth.pap_prior_authorization_packet", "name": "PAP Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "medicare.cpap"], "one": "Prepare PAP prior-authorizations with device/source scope, clinical evidence, payer caveat, and receipt.", "problem": "Agents need device, evidence, and payer receipts before routing PAP authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "device_scope", "evidence_status", "decision"]},
    {"id": "sleepauth.pap_adherence_documentation_packet", "name": "PAP Adherence Documentation Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.cpap", "hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule"], "one": "Prepare PAP adherence documentation packets with usage/source scope, privacy caveat, payer submission status, and receipt.", "problem": "Agents need usage and privacy receipts before routing payer adherence documentation.", "receipts": ["patient_ref", "adherence_ref", "usage_scope", "submission_status", "decision"]},
    {"id": "sleepadverseevent.pap_pressure_intolerance_event_packet", "name": "PAP Pressure Intolerance Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.sleep_apnea", "fda.medwatch", "fda.home_use_devices"], "one": "Route PAP pressure-intolerance events with device/source scope, severity caveat, clinician review, and receipt.", "problem": "Agents need symptom, device, and reviewer receipts before routing pressure-intolerance support.", "receipts": ["patient_ref", "device_ref", "event_scope", "review_status", "decision"]},
    {"id": "sleepadverseevent.pap_skin_breakdown_event_packet", "name": "PAP Skin Breakdown Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.home_use_devices", "fda.medwatch", "hhs.hipaa_privacy_rule"], "one": "Route PAP skin-breakdown events with mask/device scope, severity caveat, care-team review, and receipt.", "problem": "Agents need device and adverse-event receipts before routing skin-breakdown follow-up.", "receipts": ["patient_ref", "mask_ref", "skin_event_scope", "review_status", "decision"]},
    {"id": "sleepadverseevent.pap_device_safety_event_packet", "name": "PAP Device Safety Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medical_devices", "fda.home_use_devices"], "one": "Route PAP device safety events with device/source scope, FDA reporting context, severity caveat, and reviewer receipt.", "problem": "Agents need device, severity, and FDA reporting receipts before routing PAP safety events.", "receipts": ["patient_ref", "device_ref", "safety_event_scope", "review_status", "decision"]},
    {"id": "sleeprecall.pap_device_recall_notice_packet", "name": "PAP Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.medical_device_recalls", "fda.device_recall_what_to_do", "twilio.messaging_compliance"], "one": "Prepare PAP device recall notices with device/source scope, affected patient match, authorized message, opt-out, and review receipt.", "problem": "Agents need recall, product, patient-match, and recipient receipts before sending PAP recall notices.", "receipts": ["patient_ref", "device_ref", "recall_scope", "message_status", "decision"]},
    {"id": "respiratorysleep.nocturnal_oxygen_safety_packet", "name": "Nocturnal Oxygen Safety Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.oxygen", "medlineplus.oxygen_therapy", "fda.home_use_devices"], "one": "Prepare nocturnal oxygen safety packets with prescription/device scope, sleep-therapy caveat, fire-risk education, and receipt.", "problem": "Agents need oxygen, device, and safety receipts before routing respiratory sleep support.", "receipts": ["patient_ref", "oxygen_device_ref", "safety_scope", "education_status", "decision"]},
]

QUARANTINE = [
    {"item": "Sleep-apnea medication history, sedative risk review, opioid respiratory-depression review, insomnia medication/PAP interaction, or nocturnal hypoxemia handoff completed without medication/source scope, sleep/respiratory caveat, prescriber/sleep-clinician/pharmacist review, and receipt", "url": URLS["dailymed.labels"], "reason": "Sleep medicine pharmacy workflows can affect sedation, respiratory depression, PAP adherence, oxygen use, and urgent handoff decisions.", "risk": "unsafe", "safe_alternative": "Use sleep apnea medication history, sedative risk review, opioid respiratory-depression review, insomnia medication/PAP interaction, and nocturnal hypoxemia handoff packets."},
    {"item": "PAP order, humidification, congestion/dryness, mask irritation, cleaning supply, device dispense, resupply, or remote-monitoring workflow completed without device/source scope, compatibility or setup caveat, privacy boundary, reviewer, and receipt", "url": URLS["medicare.cpap"], "reason": "PAP workflows combine device setup, comfort support, product safety, usage data, resupply, privacy, and payer documentation.", "risk": "privacy", "safe_alternative": "Use PAP order medication context, humidification support, congestion/mouth dryness, mask irritation, cleaning supply safety, device dispense, resupply, and remote-monitoring receipt packets."},
    {"item": "CPAP trial, PAP supplies benefit, sleep-study coverage, PAP prior authorization, or adherence documentation completed without payer/source context, device/service/supply scope, clinical evidence, usage-data privacy, financial consent, and receipt", "url": URLS["healthcaregov.essential_health_benefits"], "reason": "Sleep therapy benefits and authorizations vary by payer, service, device, trial, adherence, supplier, documentation, and plan.", "risk": "financial", "safe_alternative": "Use Medicare CPAP trial, PAP supplies benefit, sleep-study coverage, PAP prior authorization, and PAP adherence documentation packets."},
    {"item": "PAP pressure intolerance, skin breakdown, device safety event, nocturnal oxygen support, or adverse-event workflow completed without symptom/device/source scope, severity caveat, FDA reporting context when relevant, clinician review, and receipt", "url": URLS["fda.medwatch"], "reason": "Sleep therapy adverse events can create safety risk when device, symptom, severity, and reviewer scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use PAP pressure intolerance, PAP skin breakdown, PAP device safety event, and nocturnal oxygen safety packets."},
    {"item": "PAP device recall, PAP resupply, PAP adherence, sleep-study referral, CPAP setup, or respiratory sleep message sent without affected patient/device match, authorized recipient, opt-out, no-sensitive-content boundary, and receipt", "url": URLS["fda.medical_device_recalls"], "reason": "Sleep-device recall and follow-up messages can disclose sensitive diagnosis, device, adherence, supply, or appointment data if boundaries are weak.", "risk": "privacy", "safe_alternative": "Use PAP device recall notice, PAP mask/tubing resupply, PAP adherence documentation, sleep-study coverage, and CPAP device dispense packets."},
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
    marker = "## Batch 121 - Sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for MedlinePlus sleep apnea, oxygen therapy and drug context; DailyMed, RxNorm, FDA Medication Guides, home-use devices, medical devices, medical-device recalls, recall instructions, MedWatch, drug recalls and safety alerts; Medicare CPAP, DME, oxygen and ventilator coverage; Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["sleep medicine pharmacy sedative opioid insomnia and nocturnal hypoxemia workflow", "PAP equipment medication context humidification congestion mask irritation and cleaning supply workflow", "CPAP BiPAP dispensing PAP resupply and remote monitoring workflow", "sleep therapy benefit authorization adherence documentation and sleep study coverage workflow", "PAP adverse event nocturnal oxygen safety and device recall notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["sleep apnea medication history endpoint", "PAP order medication context endpoint", "PAP adherence documentation endpoint", "PAP device safety event endpoint", "PAP device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["sleep medicine pharmacy review worker", "PAP dispensing resupply worker", "PAP remote monitoring receipt worker", "sleep benefit authorization worker", "PAP adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["sleep medication risk reviewer", "PAP setup and comfort reviewer", "PAP resupply compatibility reviewer", "PAP benefit authorization reviewer", "PAP recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["sleep medicine pharmacy MCP tool", "PAP device support MCP tool", "PAP benefits authorization MCP tool", "PAP adverse event MCP tool", "PAP recall notice MCP tool"])
    write_json(ROOT / "catalog" / "sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.sleep_pharmacy_pap_respiratory_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Sleep Medicine Pharmacy, PAP Equipment Medication Support, Respiratory Sleep Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 121 completed: `{NOW}`

This slice adds sleep-apnea medication history, sedative risk review, opioid
respiratory-depression review, insomnia medication/PAP interaction review,
nocturnal hypoxemia medication handoffs, PAP order medication context,
humidification and dryness support, congestion/mouth-dryness support, mask skin
irritation support, PAP cleaning supply safety, CPAP and BiPAP dispensing, PAP
mask/tubing/filter resupply, PAP remote-monitoring receipts, Medicare CPAP
trial context, PAP supplies benefits, sleep-study coverage, PAP prior
authorization, PAP adherence documentation, PAP pressure intolerance, PAP skin
breakdown, PAP device safety events, PAP recall notices, and nocturnal oxygen
safety support.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Sleep medicine pharmacy workflows need medication, sedation, respiratory
  depression, nocturnal oxygen, adherence, and sleep-clinician/pharmacist review
  receipts.
- PAP support workflows need order, setup, mask, humidification, dryness,
  congestion, cleaning-product, compatibility, usage-data, privacy, and supplier
  receipts.
- CPAP/BiPAP dispensing and resupply workflows need device, accessory,
  replacement schedule, education, supplier, and message receipts.
- Sleep benefits and authorization workflows need payer/source, trial,
  adherence, sleep-study, clinical-evidence, financial-consent, and submission
  receipts.
- PAP adverse-event and recall workflows need device/source, severity, FDA
  reporting context, affected-patient match, authorized-recipient, opt-out, and
  clinician review receipts.

## Honest Gaps

- No package was installed and no MedlinePlus, DailyMed, RxNorm, FDA, Medicare,
  Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, sleep-lab system, PAP vendor system, DME supplier system,
  respiratory therapy system, pharmacy system, payer portal, authorization
  platform, device-monitoring platform, inventory system, messaging platform,
  or production sleep/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any sleep medicine pharmacy, PAP,
  respiratory sleep benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 121 Expansion"
    text = path.read_text() if path.exists() else "# Sleep Pharmacy / PAP / Respiratory Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Sleep pharmacy: sleep-apnea medication history, sedative risk, opioid
  respiratory-depression risk, insomnia medication/PAP interaction, and
  nocturnal hypoxemia handoff.
- PAP equipment support: order medication context, humidification, congestion,
  mouth dryness, mask irritation, and cleaning supply safety.
- PAP dispensing and monitoring: CPAP/BiPAP dispense, mask resupply,
  tubing/filter resupply, and remote-monitoring receipts.
- Benefits and authorization: Medicare CPAP trials, PAP supplies benefit,
  sleep-study coverage, prior authorization, and adherence documentation.
- Adverse event and recall: pressure intolerance, skin breakdown, device safety
  events, device recall notices, and nocturnal oxygen safety.

Representative Batch 121 action IDs:

{action_ids}

Primary Batch 121 report:

```text
/home/username/code_projects/common-capability-actions/reports/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 121 added sleep medicine pharmacy, PAP equipment medication support,
respiratory sleep benefit, prior authorization, dispensing, adverse-event, and
recall workflow actions. High-fit additions include sleep-apnea medication
history, sedative risk review, opioid respiratory-depression review, insomnia
medication/PAP interaction, nocturnal hypoxemia handoffs, PAP order context,
humidification/dryness support, mask irritation, PAP cleaning supply safety,
CPAP/BiPAP dispensing, PAP resupply, remote-monitoring receipts, CPAP trial
benefits, sleep-study coverage, prior authorization, adherence documentation,
PAP adverse events, recall notices, and nocturnal oxygen safety.

Strategic finding:

Teleon should treat sleep pharmacy and PAP support as patient, sleep condition,
medication, respiratory risk, PAP device, supply, benefit, authorization,
adherence, adverse-event, recall, authorized-recipient, and clinician/pharmacist
review receipt work. Agents need source, medication, product/device, payer,
usage-data, reviewer, urgency, and message receipts before summarizing,
messaging, authorizing, dispensing, notifying, or closing these workflows.

No packages were installed. No MedlinePlus, DailyMed, RxNorm, FDA, Medicare,
Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, sleep-lab system, PAP vendor system, DME supplier system,
respiratory therapy system, pharmacy system, payer portal, authorization
platform, device-monitoring platform, inventory system, messaging platform, or
production sleep/pharmacy system was used by this batch.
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
        "MedlinePlus sleep apnea, oxygen therapy and drug information; DailyMed; RxNorm; FDA Medication Guides, home-use devices, medical devices, device recalls, recall instructions, MedWatch, drug recalls and safety alerts; Medicare CPAP, DME, oxygen and ventilator coverage; Medicaid EPSDT; HealthCare.gov/CMS essential health benefits; HHS HIPAA; and Twilio sources",
        "Sleep pharmacy and PAP support workflows covering sleep-apnea medication history, sedative risk, opioid respiratory-depression risk, insomnia medication/PAP interaction, nocturnal hypoxemia, PAP order context, humidification, congestion, mask irritation, cleaning supplies, and device setup",
        "PAP dispensing, monitoring, benefits, authorization, adverse-event, and recall workflows covering CPAP/BiPAP dispense, mask/tubing/filter resupply, remote monitoring, CPAP trials, supplies benefits, sleep-study coverage, prior authorization, adherence documentation, pressure intolerance, skin breakdown, safety events, recall notices, and nocturnal oxygen",
    ]
    state["batch_121"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_121"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 121 - Sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Sleep medicine pharmacy workflows need medication, sedation, respiratory
  depression, nocturnal oxygen, adherence, and sleep-clinician/pharmacist review
  receipts.
- PAP support workflows need order, setup, mask, humidification, dryness,
  congestion, cleaning-product, compatibility, usage-data, privacy, and supplier
  receipts.
- CPAP/BiPAP dispensing and resupply workflows need device, accessory,
  replacement schedule, education, supplier, and message receipts.
- Sleep benefits and authorization workflows need payer/source, trial,
  adherence, sleep-study, clinical-evidence, financial-consent, and submission
  receipts.
- PAP adverse-event and recall workflows need device/source, severity, FDA
  reporting context, affected-patient match, authorized-recipient, opt-out, and
  clinician review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No MedlinePlus, DailyMed, RxNorm, FDA, Medicare, Medicaid, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  sleep-lab system, PAP vendor system, DME supplier system, respiratory therapy
  system, pharmacy system, payer portal, authorization platform,
  device-monitoring platform, inventory system, messaging platform, or
  production sleep/pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 121" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 121

Completed sleep medicine pharmacy, PAP equipment medication support,
respiratory sleep benefits, authorization, dispensing, adverse-event, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit sleep pharmacy, PAP, respiratory sleep benefits, authorization,
dispensing, adverse-event, and recall candidates:

- `sleeppharmacy.sleep_apnea_medication_history_packet`
- `sleeppharmacy.opioid_respiratory_depression_review_packet`
- `pappharmacy.pap_order_medication_context_packet`
- `pappharmacy.pap_cleaning_supply_safety_packet`
- `papdispensing.cpap_device_dispense_packet`
- `papdispensing.pap_remote_monitoring_receipt_packet`
- `sleepbenefits.medicare_cpap_trial_packet`
- `sleepauth.pap_prior_authorization_packet`
- `sleepadverseevent.pap_device_safety_event_packet`
- `sleeprecall.pap_device_recall_notice_packet`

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

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_top_reports(actions)
    write_quarantine_report()
    write_batch_report()
    write_use_case_page()
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "slice": SLICE,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "added_sources": added_sources,
        "added_quarantine": added_quarantine,
        "total_actions": len(actions),
        "total_sources": source_count,
        "total_quarantine": quarantine_count,
    }, indent=2))


if __name__ == "__main__":
    main()
