#!/usr/bin/env python3
"""Append Batch 126 respiratory pharmacy, asthma/COPD, nebulizer/oxygen benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 126
SLICE = "respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("nhlbi.asthma", "NHLBI Asthma", "https://www.nhlbi.nih.gov/health/asthma", "National Heart, Lung, and Blood Institute", "Official NHLBI context for asthma."),
    ("nhlbi.copd", "NHLBI COPD", "https://www.nhlbi.nih.gov/health/copd", "National Heart, Lung, and Blood Institute", "Official NHLBI context for COPD."),
    ("cdc.asthma", "CDC Asthma", "https://www.cdc.gov/asthma/", "CDC", "Official CDC asthma context."),
    ("cdc.copd", "CDC COPD", "https://www.cdc.gov/copd/", "CDC", "Official CDC COPD context."),
    ("medlineplus.asthma", "MedlinePlus Asthma", "https://medlineplus.gov/asthma.html", "National Library of Medicine", "Official MedlinePlus asthma context."),
    ("medlineplus.copd", "MedlinePlus COPD", "https://medlineplus.gov/copd.html", "National Library of Medicine", "Official MedlinePlus COPD context."),
    ("medlineplus.albuterol_inhalation", "MedlinePlus Albuterol Oral Inhalation", "https://medlineplus.gov/druginfo/meds/a682145.html", "National Library of Medicine", "Official MedlinePlus albuterol inhalation drug information."),
    ("medlineplus.budesonide_inhalation", "MedlinePlus Budesonide Oral Inhalation", "https://medlineplus.gov/druginfo/meds/a608007.html", "National Library of Medicine", "Official MedlinePlus budesonide inhalation drug information."),
    ("medlineplus.oxygen_therapy", "MedlinePlus Oxygen Therapy", "https://medlineplus.gov/oxygentherapy.html", "National Library of Medicine", "Official MedlinePlus oxygen therapy context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.home_use_devices", "FDA Home Use Devices", "https://www.fda.gov/medical-devices/home-use-devices", "FDA", "Official FDA context for home-use medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("medicare.nebulizers", "Medicare Nebulizers And Nebulizer Medications", "https://www.medicare.gov/coverage/nebulizers-nebulizer-medications", "Medicare.gov", "Official Medicare context for nebulizer and nebulizer medication coverage."),
    ("medicare.oxygen", "Medicare Oxygen Equipment, Accessories, And Supplies", "https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies", "Medicare.gov", "Official Medicare context for oxygen equipment, accessories, and supplies coverage."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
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
        "deterministic_first_path": str(spec.get("det", "collect_respiratory_asthma_copd_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_respiratory_asthma_copd_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_respiratory_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_respiratory_condition_medication_device_supply_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_respiratory_condition_medication_device_supply_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_respiratory_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_respiratory_asthma_copd_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_respiratory_asthma_copd_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_respiratory_medication_device_supply_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_respiratory_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_respiratory_condition_medication_device_supply_benefit_authorization_recall_ref",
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
    {"id": "respiratorypharmacy.asthma_medication_history_packet", "name": "Asthma Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nhlbi.asthma", "medlineplus.asthma", "hhs.hipaa_privacy_rule"], "one": "Prepare asthma medication-history packets with active medication scope, severity/control caveat, pharmacist review, and receipt.", "problem": "Agents need asthma condition and medication receipts before routing asthma pharmacy workflows.", "receipts": ["patient_ref", "asthma_ref", "medication_scope", "review_status", "decision"]},
    {"id": "respiratorypharmacy.copd_medication_reconciliation_packet", "name": "COPD Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nhlbi.copd", "medlineplus.copd", "dailymed.labels"], "one": "Reconcile COPD medications with active list, exacerbation/source scope, oxygen caveat, pharmacist review, and receipt.", "problem": "Agents need COPD medication and respiratory-status receipts before routing COPD medication support.", "receipts": ["patient_ref", "copd_ref", "medication_scope", "review_status", "decision"]},
    {"id": "asthmapharmacy.rescue_inhaler_overuse_packet", "name": "Rescue Inhaler Overuse Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.asthma", "medlineplus.albuterol_inhalation", "twilio.messaging_compliance"], "one": "Escalate rescue-inhaler overuse with symptom/source scope, albuterol caveat, authorized message, and care-team receipt.", "problem": "Agents need asthma symptom, rescue-use, and escalation receipts before routing overuse follow-up.", "receipts": ["patient_ref", "albuterol_ref", "use_scope", "escalation_status", "decision"]},
    {"id": "asthmapharmacy.controller_inhaler_adherence_packet", "name": "Controller Inhaler Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["nhlbi.asthma", "medlineplus.budesonide_inhalation", "twilio.messaging_compliance"], "one": "Route controller-inhaler adherence with product/source scope, refill caveat, authorized message, and pharmacist review receipt.", "problem": "Agents need controller-product, refill, and message receipts before inhaler adherence outreach.", "receipts": ["patient_ref", "controller_inhaler_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "asthmapharmacy.inhaled_corticosteroid_counseling_packet", "name": "Inhaled Corticosteroid Counseling Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nhlbi.asthma", "medlineplus.budesonide_inhalation", "dailymed.labels"], "one": "Prepare inhaled corticosteroid counseling packets with product/source scope, technique/rinse caveat, reviewer, and receipt.", "problem": "Agents need product and counseling receipts before routing inhaled-steroid education.", "receipts": ["patient_ref", "ics_ref", "education_scope", "review_status", "decision"]},
    {"id": "asthmapharmacy.asthma_action_plan_handoff_packet", "name": "Asthma Action Plan Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["nhlbi.asthma", "cdc.asthma", "hhs.hipaa_privacy_rule"], "one": "Prepare asthma action-plan handoffs with zone/source scope, medication caveat, authorized care-team recipient, and receipt.", "problem": "Agents need action-plan, medication, and recipient receipts before routing asthma handoffs.", "receipts": ["patient_ref", "action_plan_ref", "zone_scope", "handoff_status", "decision"]},
    {"id": "copdpharmacy.lama_laba_adherence_packet", "name": "LAMA LABA Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["nhlbi.copd", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route LAMA/LABA adherence packets with COPD/source scope, inhaler schedule caveat, authorized message, and receipt.", "problem": "Agents need COPD maintenance-medication and message receipts before adherence outreach.", "receipts": ["patient_ref", "maintenance_inhaler_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "copdpharmacy.exacerbation_medication_handoff_packet", "name": "COPD Exacerbation Medication Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.copd", "cdc.copd", "hhs.hipaa_privacy_rule"], "one": "Prepare COPD exacerbation medication handoffs with symptom/source scope, urgent caveat, care-team recipient, and receipt.", "problem": "Agents need symptom, medication, oxygen, and care-team receipts before routing COPD exacerbation support.", "receipts": ["patient_ref", "exacerbation_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "copdpharmacy.oral_steroid_antibiotic_followup_packet", "name": "COPD Oral Steroid Antibiotic Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["nhlbi.copd", "dailymed.labels", "fda.medwatch"], "one": "Track COPD oral steroid/antibiotic follow-up with course/source scope, adverse-event caveat, and pharmacist review receipt.", "problem": "Agents need medication-course and safety receipts before routing COPD acute-medication follow-up.", "receipts": ["patient_ref", "acute_medication_ref", "course_scope", "review_status", "decision"]},
    {"id": "copdpharmacy.smoking_cessation_medication_handoff_packet", "name": "Smoking Cessation Medication Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cdc.copd", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare smoking-cessation medication handoffs with COPD/asthma source scope, medication caveat, recipient, and receipt.", "problem": "Agents need respiratory-condition and medication receipts before routing smoking-cessation support.", "receipts": ["patient_ref", "cessation_medication_ref", "condition_scope", "handoff_status", "decision"]},
    {"id": "inhaler.technique_check_packet", "name": "Inhaler Technique Check Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.asthma", "nhlbi.copd", "dailymed.labels"], "one": "Validate inhaler technique checks with device/source scope, spacer/mouthpiece caveat, pharmacist review, and receipt.", "problem": "Agents need device and technique receipts before concluding inhaler-use problems.", "receipts": ["patient_ref", "inhaler_device_ref", "technique_scope", "review_status", "decision"]},
    {"id": "inhaler.spacer_device_training_packet", "name": "Spacer Device Training Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nhlbi.asthma", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Coordinate spacer-device training with device/source scope, age/caregiver caveat, education status, and receipt.", "problem": "Agents need device, caregiver, and education receipts before routing spacer training.", "receipts": ["patient_ref", "spacer_ref", "training_scope", "caregiver_status", "decision"]},
    {"id": "nebulizer.nebulizer_medication_setup_packet", "name": "Nebulizer Medication Setup Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.nebulizers", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate nebulizer medication setup with drug/device source scope, prescription caveat, education, and receipt.", "problem": "Agents need nebulizer, medication, and prescription receipts before routing setup workflows.", "receipts": ["patient_ref", "nebulizer_ref", "medication_scope", "education_status", "decision"]},
    {"id": "nebulizer.nebulizer_cleaning_adherence_packet", "name": "Nebulizer Cleaning Adherence Packet", "cat": "security_compliance", "score": 48, "sources": ["fda.home_use_devices", "medicare.nebulizers", "twilio.messaging_compliance"], "one": "Track nebulizer cleaning adherence with device/source scope, infection-control caveat, authorized message, and receipt.", "problem": "Agents need cleaning, device, and message receipts before sending nebulizer maintenance reminders.", "receipts": ["patient_ref", "nebulizer_ref", "cleaning_scope", "message_status", "decision"]},
    {"id": "oxygen.home_oxygen_recertification_packet", "name": "Home Oxygen Recertification Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.oxygen", "medlineplus.oxygen_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare home oxygen recertification packets with prescription/source scope, equipment caveat, supplier status, and receipt.", "problem": "Agents need oxygen order, equipment, supplier, and coverage receipts before routing recertification.", "receipts": ["patient_ref", "oxygen_ref", "certification_scope", "supplier_status", "decision"]},
    {"id": "oxygen.ambulatory_oxygen_equipment_packet", "name": "Ambulatory Oxygen Equipment Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.oxygen", "medlineplus.oxygen_therapy", "fda.home_use_devices"], "one": "Coordinate ambulatory oxygen equipment with device/source scope, flow-rate caveat, travel/use boundary, and receipt.", "problem": "Agents need oxygen equipment and safety receipts before routing portable oxygen support.", "receipts": ["patient_ref", "oxygen_equipment_ref", "use_scope", "safety_status", "decision"]},
    {"id": "oxygen.no_smoking_home_safety_packet", "name": "Home Oxygen No-Smoking Safety Packet", "cat": "notification_alerting", "score": 50, "sources": ["medlineplus.oxygen_therapy", "fda.home_use_devices", "twilio.messaging_compliance"], "one": "Route home oxygen no-smoking safety reminders with source scope, household-recipient caveat, opt-out, and receipt.", "problem": "Agents need oxygen safety and authorized-recipient receipts before sending home oxygen reminders.", "receipts": ["patient_ref", "oxygen_safety_ref", "recipient_scope", "message_status", "decision"]},
    {"id": "respiratorydispensing.inhaler_dispense_education_packet", "name": "Inhaler Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.albuterol_inhalation", "medlineplus.budesonide_inhalation", "fda.medication_guides"], "one": "Track inhaler dispensing with product/source scope, technique education, Medication Guide boundary, and receipt.", "problem": "Agents need product and education receipts before routing inhaler dispense workflows.", "receipts": ["patient_ref", "inhaler_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "respiratorydispensing.nebulizer_solution_storage_packet", "name": "Nebulizer Solution Storage Packet", "cat": "security_compliance", "score": 48, "sources": ["dailymed.labels", "fda.drug_recalls", "hhs.hipaa_security_rule"], "one": "Check nebulizer solution storage and expiry with product/source scope, recall caveat, quarantine owner, and receipt.", "problem": "Agents need storage, expiry, and recall receipts before routing nebulizer solution inventory follow-up.", "receipts": ["clinic_ref", "nebulizer_solution_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "respiratorybenefits.nebulizer_medication_benefit_packet", "name": "Nebulizer Medication Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.nebulizers", "healthcaregov.prior_authorization", "cms.ehb"], "one": "Prepare nebulizer medication benefit packets with equipment/drug source scope, payer caveat, supplier status, and receipt.", "problem": "Agents need nebulizer equipment, medication, and payer receipts before explaining coverage.", "receipts": ["patient_ref", "benefit_ref", "equipment_drug_scope", "coverage_status", "decision"]},
    {"id": "respiratoryauth.inhaler_prior_authorization_packet", "name": "Inhaler Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "cms.ehb"], "one": "Prepare inhaler prior authorizations with drug/source scope, diagnosis evidence, payer caveat, and receipt.", "problem": "Agents need drug, diagnosis, evidence, and payer receipts before routing inhaler authorization requests.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "respiratoryauth.asthma_biologic_prior_authorization_packet", "name": "Asthma Biologic Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["nhlbi.asthma", "healthcaregov.prior_authorization", "dailymed.labels"], "one": "Prepare asthma biologic prior-authorizations with disease/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need severe-asthma, drug, evidence, and payer receipts before routing biologic authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "biologic_scope", "evidence_status", "decision"]},
    {"id": "respiratoryadverseevent.inhaler_adverse_event_packet", "name": "Inhaler Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.albuterol_inhalation", "dailymed.labels"], "one": "Route inhaler adverse events with drug/source scope, severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need inhaler product, symptom, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "inhaler_ref", "event_scope", "review_status", "decision"]},
    {"id": "respiratoryadverseevent.oxygen_device_event_packet", "name": "Oxygen Device Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medwatch", "fda.medical_devices", "medlineplus.oxygen_therapy"], "one": "Route oxygen-device events with equipment/source scope, severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need oxygen equipment, event, and reviewer receipts before routing device safety follow-up.", "receipts": ["patient_ref", "oxygen_device_ref", "event_scope", "review_status", "decision"]},
    {"id": "respiratoryrecall.inhaler_nebulizer_device_recall_notice_packet", "name": "Inhaler Nebulizer Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare inhaler/nebulizer recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending respiratory recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Asthma or COPD medication history, reconciliation, rescue-inhaler overuse, controller adherence, inhaled-steroid counseling, action-plan handoff, LAMA/LABA adherence, exacerbation handoff, steroid/antibiotic follow-up, or cessation-medication handoff completed without patient/source scope, condition caveat, medication boundary, care-team/pharmacist review, and receipt", "url": URLS["nhlbi.asthma"], "reason": "Respiratory medication workflows can affect asthma control, COPD exacerbation risk, rescue overuse, maintenance adherence, acute treatment, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use asthma medication history, COPD medication reconciliation, rescue overuse, controller adherence, inhaled corticosteroid, action-plan, LAMA/LABA, exacerbation, acute medication, and cessation-medication packets."},
    {"item": "Inhaler technique, spacer training, nebulizer setup, nebulizer cleaning, oxygen equipment, or home oxygen safety workflow completed without device/source scope, education caveat, oxygen/fire safety boundary, authorized recipient, and receipt", "url": URLS["medicare.oxygen"], "reason": "Respiratory device workflows combine medication delivery, oxygen/fire risk, home-use devices, caregiver education, equipment setup, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use inhaler technique, spacer training, nebulizer setup, nebulizer cleaning, oxygen recertification, ambulatory oxygen, and no-smoking safety packets."},
    {"item": "Inhaler dispensing, nebulizer solution storage, nebulizer benefit, oxygen benefit, inhaler authorization, or asthma biologic authorization completed without product/source scope, payer context, supplier status, education boundary, financial consent, and receipt", "url": URLS["medicare.nebulizers"], "reason": "Respiratory dispensing, benefit, and authorization workflows vary by medication, equipment, supplier, payer, quantity, diagnosis, and prior therapy evidence.", "risk": "financial", "safe_alternative": "Use inhaler dispense education, nebulizer solution storage, nebulizer medication benefit, inhaler prior authorization, and asthma biologic authorization packets."},
    {"item": "Inhaler adverse event, oxygen device event, inhaler recall, nebulizer recall, oxygen recall, or respiratory patient notice completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "Respiratory adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use inhaler adverse-event, oxygen device-event, and inhaler/nebulizer device recall notice packets."},
    {"item": "Respiratory patient messages about acute shortness of breath, low oxygen, rescue-inhaler overuse, oxygen fire risk, medication changes, or device recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Respiratory symptoms and oxygen-device workflows can be urgent and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts."},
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
    marker = "## Batch 126 - Respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NHLBI asthma and COPD; CDC asthma and COPD; MedlinePlus asthma, COPD, albuterol, budesonide, oxygen therapy, and drug information; DailyMed, RxNorm, FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls and recall instructions; Medicare nebulizer and oxygen coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["respiratory pharmacy asthma COPD medication reconciliation adherence and exacerbation workflow", "inhaler technique spacer training nebulizer setup and oxygen safety workflow", "respiratory dispensing nebulizer oxygen benefit and inhaler authorization workflow", "respiratory adverse-event oxygen device event and recall notification workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["asthma rescue inhaler overuse endpoint", "COPD exacerbation handoff endpoint", "nebulizer medication setup endpoint", "home oxygen recertification endpoint", "respiratory recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["respiratory pharmacy review worker", "inhaler adherence worker", "nebulizer oxygen benefit worker", "respiratory authorization worker", "respiratory adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["asthma medication reviewer", "COPD medication reviewer", "inhaler technique reviewer", "oxygen safety reviewer", "respiratory benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["respiratory pharmacy MCP tool", "asthma COPD medication MCP tool", "nebulizer oxygen benefit MCP tool", "respiratory authorization MCP tool", "respiratory recall notice MCP tool"])
    write_json(ROOT / "catalog" / "respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.respiratory_pharmacy_asthma_copd_nebulizer_oxygen_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Respiratory Pharmacy, Asthma/COPD Medications, Nebulizer And Oxygen Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 126 completed: `{NOW}`

This slice adds asthma medication history, COPD medication reconciliation,
rescue-inhaler overuse escalation, controller adherence, inhaled corticosteroid
counseling, asthma action-plan handoffs, COPD maintenance adherence,
exacerbation handoffs, acute steroid/antibiotic follow-up, cessation-medication
handoffs, inhaler technique checks, spacer training, nebulizer medication setup
and cleaning, home oxygen recertification, ambulatory oxygen equipment, oxygen
fire-safety reminders, inhaler dispensing, nebulizer solution storage,
nebulizer benefits, inhaler and asthma-biologic authorizations, inhaler adverse
events, oxygen device events, and inhaler/nebulizer recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Respiratory medication workflows need patient, condition, medication, symptom,
  rescue-use, maintenance-adherence, acute-course, care-team review, and message
  receipts.
- Inhaler, nebulizer, and oxygen workflows need device, technique, education,
  oxygen/fire-safety, caregiver, supplier, and reviewer receipts.
- Respiratory benefits and authorization workflows need payer/source, equipment,
  medication, diagnosis evidence, supplier, prior-therapy, and financial-consent
  receipts.
- Respiratory adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  or pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NHLBI, CDC, MedlinePlus, DailyMed, RxNorm,
  FDA, Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, respiratory EHR, pharmacy system, nebulizer
  platform, oxygen supplier system, payer portal, authorization platform, device
  inventory system, messaging platform, or production respiratory-care system
  was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any respiratory pharmacy, asthma/COPD
  medication, inhaler, nebulizer, oxygen, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 126 Expansion"
    text = path.read_text() if path.exists() else "# Respiratory Pharmacy / Asthma / COPD / Nebulizer / Oxygen / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Respiratory pharmacy: asthma medication history, COPD medication
  reconciliation, rescue-inhaler overuse, controller adherence, inhaled
  corticosteroid counseling, asthma action-plan handoffs, and COPD acute
  medication handoffs.
- Device and oxygen operations: inhaler technique, spacer training, nebulizer
  setup and cleaning, home oxygen recertification, ambulatory oxygen equipment,
  and oxygen fire-safety reminders.
- Dispensing, benefits, authorization, adverse event, and recall: inhaler
  dispensing, nebulizer solution storage, nebulizer benefits, inhaler and asthma
  biologic authorization, inhaler adverse events, oxygen device events, and
  inhaler/nebulizer recall notices.

Representative Batch 126 action IDs:

{action_ids}

Primary Batch 126 report:

```text
/home/username/code_projects/common-capability-actions/reports/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 126 added respiratory pharmacy, asthma/COPD medication, inhaler, nebulizer,
oxygen benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include asthma medication history, COPD
medication reconciliation, rescue-inhaler overuse, controller adherence, inhaled
corticosteroid counseling, asthma action-plan handoffs, COPD maintenance
adherence, exacerbation handoffs, acute oral steroid/antibiotic follow-up,
cessation-medication handoffs, inhaler technique checks, spacer training,
nebulizer setup and cleaning, home oxygen recertification, ambulatory oxygen,
oxygen fire-safety reminders, inhaler dispensing, nebulizer solution storage,
nebulizer benefits, inhaler and asthma-biologic authorization, inhaler adverse
events, oxygen device events, and inhaler/nebulizer recall notices.

Strategic finding:

Teleon should treat respiratory pharmacy and home respiratory-device support as
patient, condition, medication, device, oxygen, supplier, benefit,
authorization, adverse-event, recall, authorized-recipient, and
clinician/pharmacist-review receipt work. Agents need source, product/device,
symptom/urgency, payer, reviewer, safety, and message receipts before
summarizing, messaging, authorizing, dispensing, notifying, or closing these
workflows.

No packages were installed. No NHLBI, CDC, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, respiratory EHR, pharmacy system, nebulizer platform, oxygen supplier
system, payer portal, authorization platform, device inventory system, messaging
platform, or production respiratory-care system was used by this batch.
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
        "NHLBI asthma and COPD; CDC asthma and COPD; MedlinePlus asthma, COPD, albuterol, budesonide, oxygen therapy and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls and recall instructions; Medicare nebulizer and oxygen coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Respiratory pharmacy workflows covering asthma medication history, COPD medication reconciliation, rescue-inhaler overuse, controller adherence, inhaled corticosteroid counseling, action-plan handoffs, LAMA/LABA adherence, exacerbation handoffs, acute medication follow-up, and cessation medication handoffs",
        "Inhaler, nebulizer, oxygen, dispensing, benefit, authorization, adverse-event, and recall workflows covering technique checks, spacer training, nebulizer setup/cleaning, oxygen recertification, ambulatory oxygen, no-smoking safety, inhaler dispense education, nebulizer storage, benefits, authorizations, adverse events, and recall notices",
    ]
    state["batch_126"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_126"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 126 - Respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Respiratory medication workflows need patient, condition, medication, symptom,
  rescue-use, maintenance-adherence, acute-course, care-team review, and message
  receipts.
- Inhaler, nebulizer, and oxygen workflows need device, technique, education,
  oxygen/fire-safety, caregiver, supplier, and reviewer receipts.
- Respiratory benefits and authorization workflows need payer/source, equipment,
  medication, diagnosis evidence, supplier, prior-therapy, and financial-consent
  receipts.
- Respiratory adverse-event and recall workflows need FDA source,
  product/device, affected-patient match, severity, authorized recipient,
  opt-out, and clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NHLBI, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  respiratory EHR, pharmacy system, nebulizer platform, oxygen supplier system,
  payer portal, authorization platform, device inventory system, messaging
  platform, or production respiratory-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 126" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 126

Completed respiratory pharmacy, asthma and COPD medications, nebulizer and
oxygen benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit respiratory pharmacy, asthma/COPD medication, nebulizer, oxygen
benefit, authorization, dispensing, adverse-event, and recall candidates:

- `respiratorypharmacy.asthma_medication_history_packet`
- `respiratorypharmacy.copd_medication_reconciliation_packet`
- `asthmapharmacy.rescue_inhaler_overuse_packet`
- `asthmapharmacy.asthma_action_plan_handoff_packet`
- `copdpharmacy.exacerbation_medication_handoff_packet`
- `inhaler.technique_check_packet`
- `nebulizer.nebulizer_medication_setup_packet`
- `oxygen.no_smoking_home_safety_packet`
- `respiratoryauth.inhaler_prior_authorization_packet`
- `respiratoryrecall.inhaler_nebulizer_device_recall_notice_packet`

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
