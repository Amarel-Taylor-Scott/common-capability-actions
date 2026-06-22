#!/usr/bin/env python3
"""Append Batch 142 ambulatory surgery center pharmacy, perioperative medication, sterile supply, anesthesia handoff, benefit, authorization, adverse-event, patient messaging, and recall actions."""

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
BATCH = 142
SLICE = "ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "ambulatory-surgery-center-pharmacy-perioperative-medications-sterile-supplies-anesthesia-handoffs-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "ambulatory-surgery-center-pharmacy-perioperative-medications-sterile-supplies-anesthesia-handoffs-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "ambulatory-surgery-center-pharmacy-perioperative-medications-sterile-supplies-anesthesia-handoffs-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.ambulatory_surgical_centers", "Medicare Ambulatory Surgical Centers", "https://www.medicare.gov/coverage/ambulatory-surgical-centers", "Medicare.gov", "Official Medicare ambulatory surgical center coverage context."),
    ("medicare.surgery", "Medicare Surgery Coverage", "https://www.medicare.gov/coverage/surgery", "Medicare.gov", "Official Medicare surgery coverage context."),
    ("cms.asc_payment", "CMS Ambulatory Surgical Center Payment", "https://www.cms.gov/medicare/payment/prospective-payment-systems/ambulatory-surgical-center-asc", "Centers for Medicare & Medicaid Services", "Official CMS ambulatory surgical center payment-system context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
    ("ahrq.red_toolkit", "AHRQ Re-Engineered Discharge Toolkit", "https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html", "Agency for Healthcare Research and Quality", "Official AHRQ discharge toolkit context."),
    ("jointcommission.national_patient_safety_goals", "The Joint Commission National Patient Safety Goals", "https://www.jointcommission.org/standards/national-patient-safety-goals/", "The Joint Commission", "Official Joint Commission National Patient Safety Goals context."),
    ("cdc.injection_safety_clinical_safety", "CDC Clinical Safety: Injection Safety", "https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html", "CDC", "Official CDC clinical injection-safety context."),
    ("cdc.hand_hygiene", "CDC Hand Hygiene", "https://www.cdc.gov/hand-hygiene/", "CDC", "Official CDC hand hygiene context."),
    ("usp.chapter_797", "USP General Chapter 797", "https://www.usp.org/compounding/general-chapter-797", "United States Pharmacopeia", "Official USP context for sterile compounding chapter 797."),
    ("usp.chapter_800", "USP General Chapter 800", "https://www.usp.org/compounding/general-chapter-800", "United States Pharmacopeia", "Official USP context for hazardous drug handling chapter 800."),
    ("fda.compounding", "FDA Human Drug Compounding", "https://www.fda.gov/drugs/human-drug-compounding", "FDA", "Official FDA human drug compounding context."),
    ("cdc.niosh_hazardous_drugs_2024", "NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings", "https://www.cdc.gov/niosh/docs/2025-103/default.html", "CDC / NIOSH", "Official current NIOSH hazardous drugs list context."),
    ("medlineplus.anesthesia", "MedlinePlus Anesthesia", "https://medlineplus.gov/anesthesia.html", "National Library of Medicine", "Official MedlinePlus anesthesia context."),
    ("medlineplus.pain", "MedlinePlus Pain", "https://medlineplus.gov/pain.html", "National Library of Medicine", "Official MedlinePlus pain context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("fda.opioid_medications", "FDA Opioid Medications", "https://www.fda.gov/drugs/information-drug-class/opioid-medications", "FDA", "Official FDA opioid medication information."),
    ("fda.naloxone", "FDA Naloxone", "https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts", "FDA", "Official FDA naloxone drug facts context."),
    ("fda.disposal_unused_medicines", "FDA Disposal Of Unused Medicines", "https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know", "FDA", "Official FDA context for safe disposal of unused medicines."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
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
        "common_current_implementations": ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"],
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"],
        "agent_interfaces": ["HTTP API", "MCP tool", "webhook", "dashboard action"],
        "deterministic_first_path": "collect_asc_pharmacy_perioperative_medication_sterile_supply_anesthesia_handoff_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_asc_pharmacy_perioperative_medication_sterile_supply_anesthesia_handoff_benefit_authorization_adverse_event_message_or_recall_decision_to_asc_pharmacist_clinician_anesthesia_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_procedure_medication_supply_anesthesia_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_sterility_hazardous_drug_anesthesia_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + asc_patient_procedure_medication_supply_anesthesia_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_asc_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_asc_pharmacy_perioperative_medication_sterile_supply_anesthesia_handoff_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_asc_pharmacy_perioperative_medication_sterile_supply_anesthesia_handoff_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_asc_patient_medication_procedure_anesthesia_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_asc_pharmacy_perioperative_medication_sterile_supply_anesthesia_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "asc_patient_procedure_medication_supply_anesthesia_benefit_authorization_message_recall_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"],
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "ascpharmacy.preop_medication_reconciliation_packet", "name": "ASC Pre-Op Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.ambulatory_surgical_centers", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Prepare ASC pre-op medication reconciliation with procedure/source scope, home-medication uncertainty, anesthesia handoff, and pharmacist review receipt.", "problem": "Agents need procedure, medication-history, anesthesia, source, and reviewer receipts before routing ASC medication work.", "receipts": ["patient_ref", "procedure_ref", "home_medication_scope", "anesthesia_handoff_status", "review_status", "decision"]},
    {"id": "ascpharmacy.same_day_medication_hold_resume_packet", "name": "Same-Day Medication Hold Resume Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ahrq.medication_reconciliation", "medlineplus.drug_information", "ahrq.red_toolkit"], "one": "Coordinate same-day medication holds and resumes with product/source scope, timing caveat, discharge instruction owner, and receipt.", "problem": "Agents need hold/resume timing, product, discharge, and owner receipts before closing ASC medication instructions.", "receipts": ["patient_ref", "medication_ref", "hold_resume_scope", "instruction_owner", "decision"]},
    {"id": "ascpharmacy.anticoagulant_hold_clearance_packet", "name": "Anticoagulant Hold Clearance Packet", "cat": "human_approval_review", "score": 50, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "jointcommission.national_patient_safety_goals"], "one": "Route anticoagulant hold clearance with product/source scope, bleed/thrombosis caveat, procedure timing, prescriber/anesthesia review, and receipt.", "problem": "Agents need anticoagulant, procedure, timing, risk, and reviewer receipts before routing perioperative hold decisions.", "receipts": ["patient_ref", "anticoagulant_ref", "procedure_timing_scope", "risk_scope", "review_status", "decision"]},
    {"id": "ascpharmacy.diabetes_medication_perioperative_packet", "name": "Diabetes Medication Perioperative Packet", "cat": "human_approval_review", "score": 49, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare perioperative diabetes medication packets with product/source scope, fasting and glucose caveats, anesthesia review, and receipt.", "problem": "Agents need fasting, glucose, product, and anesthesia/pharmacist receipts before routing diabetes medication instructions.", "receipts": ["patient_ref", "diabetes_medication_ref", "fasting_scope", "glucose_scope", "review_status", "decision"]},
    {"id": "ambulatorysurgery.surgical_antibiotic_prophylaxis_packet", "name": "ASC Surgical Antibiotic Prophylaxis Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cdc.injection_safety_clinical_safety", "dailymed.labels", "jointcommission.national_patient_safety_goals"], "one": "Coordinate ASC surgical antibiotic prophylaxis with procedure/source scope, allergy and timing caveats, dose review, and receipt.", "problem": "Agents need procedure, timing, allergy, dose, and reviewer receipts before routing ASC prophylaxis tasks.", "receipts": ["patient_ref", "procedure_ref", "antibiotic_scope", "timing_scope", "review_status", "decision"]},
    {"id": "ambulatorysurgery.timeout_medication_readiness_packet", "name": "Procedure Time-Out Medication Readiness Packet", "cat": "human_approval_review", "score": 49, "sources": ["jointcommission.national_patient_safety_goals", "medlineplus.drug_information", "hhs.hipaa_security_rule"], "one": "Validate procedure time-out medication readiness with patient/procedure/source scope, implants/supplies, allergy status, and receipt.", "problem": "Agents need patient, procedure, medication, supply, allergy, and readiness receipts before closing ASC time-out support.", "receipts": ["patient_ref", "procedure_ref", "medication_supply_scope", "allergy_status", "readiness_status", "decision"]},
    {"id": "surgicalsupplies.implant_lot_traceability_packet", "name": "Implant Lot Traceability Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.medical_devices", "fda.medical_device_recalls", "hhs.hipaa_security_rule"], "one": "Validate ASC implant lot traceability with device/source scope, case exposure, lot/serial evidence, recall caveat, and receipt.", "problem": "Agents need device, lot, serial, case-exposure, and recall receipts before routing ASC implant traceability tasks.", "receipts": ["patient_ref", "procedure_ref", "device_ref", "lot_serial_scope", "case_exposure_status", "decision"]},
    {"id": "ambulatorysurgery.discharge_analgesia_plan_packet", "name": "ASC Discharge Analgesia Plan Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.pain", "fda.opioid_medications", "fda.disposal_unused_medicines"], "one": "Prepare ASC discharge analgesia plans with opioid/nonopioid source scope, disposal education, naloxone caveat if needed, and receipt.", "problem": "Agents need analgesia, opioid, disposal, education, and reviewer receipts before routing post-op pain plans.", "receipts": ["patient_ref", "procedure_ref", "analgesia_scope", "education_status", "review_status", "decision"]},
    {"id": "periopmedication.local_anesthetic_max_dose_packet", "name": "Local Anesthetic Maximum Dose Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.anesthesia", "fda.medwatch"], "one": "Review local-anesthetic maximum dose packets with product/source scope, weight and cumulative dose caveats, toxicity boundary, and receipt.", "problem": "Agents need product, weight, cumulative dose, toxicity, and reviewer receipts before routing local-anesthetic dosing support.", "receipts": ["patient_ref", "local_anesthetic_ref", "dose_scope", "toxicity_boundary", "review_status", "decision"]},
    {"id": "periopmedication.neuromuscular_blocker_reversal_packet", "name": "Neuromuscular Blocker Reversal Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.anesthesia", "dailymed.labels", "fda.medication_guides"], "one": "Route neuromuscular blocker reversal packets with product/source scope, monitoring caveat, anesthesia owner, and receipt.", "problem": "Agents need product, monitoring, reversal, and anesthesia-owner receipts before routing reversal follow-up.", "receipts": ["patient_ref", "anesthesia_ref", "reversal_scope", "monitoring_scope", "owner_status", "decision"]},
    {"id": "proceduresedation.sedation_medication_monitoring_packet", "name": "Procedure Sedation Medication Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.anesthesia", "fda.medical_devices", "jointcommission.national_patient_safety_goals"], "one": "Track procedure sedation medication monitoring with drug/source scope, airway and device-monitoring caveats, anesthesia review, and receipt.", "problem": "Agents need sedation, airway, device, monitoring, and reviewer receipts before routing sedation-support work.", "receipts": ["patient_ref", "sedation_ref", "medication_scope", "monitoring_scope", "review_status", "decision"]},
    {"id": "proceduresedation.recovery_readiness_medication_packet", "name": "Recovery Readiness Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.anesthesia", "ahrq.red_toolkit", "twilio.messaging_compliance"], "one": "Coordinate recovery-readiness medication packets with sedation/source scope, nausea/pain/respiratory caveats, discharge owner, and receipt.", "problem": "Agents need recovery, pain, nausea, respiratory, and discharge-owner receipts before closing ASC recovery medication tasks.", "receipts": ["patient_ref", "recovery_ref", "symptom_medication_scope", "discharge_owner", "decision"]},
    {"id": "anesthesiahandoff.airway_risk_medication_handoff_packet", "name": "Airway Risk Medication Handoff Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.anesthesia", "jointcommission.national_patient_safety_goals", "hhs.hipaa_privacy_rule"], "one": "Prepare airway-risk medication handoffs with anesthesia/source scope, airway event caveat, receiving-team owner, and receipt.", "problem": "Agents need airway, anesthesia, medication, receiving-team, and privacy receipts before moving ASC handoff context.", "receipts": ["patient_ref", "airway_ref", "medication_handoff_scope", "receiving_team_owner", "decision"]},
    {"id": "anesthesiahandoff.controlled_substance_waste_packet", "name": "Anesthesia Controlled Substance Waste Packet", "cat": "security_compliance", "score": 49, "sources": ["jointcommission.national_patient_safety_goals", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Track anesthesia controlled-substance waste with product/source scope, administered amount, waste witness, discrepancy caveat, and receipt.", "problem": "Agents need product, administered amount, waste, witness, and discrepancy receipts before closing anesthesia medication waste workflows.", "receipts": ["product_ref", "case_ref", "administered_waste_scope", "witness_status", "decision"]},
    {"id": "sterilesupplies.single_dose_vial_safety_packet", "name": "Single-Dose Vial Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.injection_safety_clinical_safety", "cdc.hand_hygiene", "fda.medication_guides"], "one": "Validate single-dose vial safety with product/source scope, patient-use boundary, discard status, and reviewer receipt.", "problem": "Agents need vial, product, patient-use, discard, and reviewer receipts before closing ASC injection-safety workflows.", "receipts": ["product_ref", "vial_ref", "patient_use_boundary", "discard_status", "review_status", "decision"]},
    {"id": "sterilesupplies.multi_dose_vial_date_packet", "name": "Multi-Dose Vial Date Packet", "cat": "data_validation", "score": 49, "sources": ["cdc.injection_safety_clinical_safety", "cdc.hand_hygiene", "dailymed.labels"], "one": "Validate multi-dose vial dates with product/source scope, beyond-use/open-date caveat, storage status, and receipt.", "problem": "Agents need vial, date, storage, and discard receipts before routing multi-dose vial safety tasks.", "receipts": ["product_ref", "vial_ref", "open_date_scope", "storage_status", "decision"]},
    {"id": "sterilesupplies.sterile_syringe_prep_packet", "name": "Sterile Syringe Preparation Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.injection_safety_clinical_safety", "usp.chapter_797", "fda.compounding"], "one": "Prepare sterile syringe preparation packets with medication/source scope, preparation time, labeling, storage, and verification receipt.", "problem": "Agents need preparation, label, storage, timing, and verification receipts before routing ASC syringe preparation.", "receipts": ["syringe_ref", "medication_scope", "prep_time_scope", "label_status", "verification_status", "decision"]},
    {"id": "ascsterilecompounding.usp797_point_of_care_prep_packet", "name": "ASC USP 797 Point-Of-Care Prep Packet", "cat": "security_compliance", "score": 50, "sources": ["usp.chapter_797", "fda.compounding", "hhs.hipaa_security_rule"], "one": "Prepare ASC point-of-care sterile prep records with USP/source scope, environment, personnel, product, and pharmacist verification receipt.", "problem": "Agents need USP, environment, personnel, product, and verification receipts before closing ASC sterile-prep records.", "receipts": ["prep_ref", "environment_scope", "personnel_scope", "product_scope", "verification_status", "decision"]},
    {"id": "ascsterilecompounding.hazardous_drug_procedure_packet", "name": "ASC Hazardous Drug Procedure Packet", "cat": "security_compliance", "score": 49, "sources": ["usp.chapter_800", "cdc.niosh_hazardous_drugs_2024", "fda.compounding"], "one": "Route ASC hazardous-drug procedure packets with drug/source scope, containment and PPE caveats, exposure boundary, and receipt.", "problem": "Agents need hazardous-drug, PPE, containment, exposure, and reviewer receipts before routing ASC hazardous-drug work.", "receipts": ["drug_ref", "procedure_ref", "containment_scope", "ppe_scope", "review_status", "decision"]},
    {"id": "asctransition.postop_prescription_access_packet", "name": "Post-Op Prescription Access Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ahrq.red_toolkit", "medicare.part_d", "twilio.messaging_compliance"], "one": "Coordinate post-op prescription access with medication/source scope, pickup barrier, authorized message, and follow-up receipt.", "problem": "Agents need medication, access, recipient, and follow-up receipts before routing ASC post-op prescription support.", "receipts": ["patient_ref", "prescription_ref", "access_barrier_scope", "message_status", "followup_owner", "decision"]},
    {"id": "asctransition.postop_antibiotic_or_pain_followup_packet", "name": "Post-Op Antibiotic Or Pain Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["ahrq.red_toolkit", "medlineplus.pain", "twilio.messaging_compliance"], "one": "Prepare post-op antibiotic or pain follow-up messages with symptom/source scope, return-precaution caveat, opt-out, and receipt.", "problem": "Agents need symptom, medication, return-precaution, recipient, and opt-out receipts before sending post-op follow-up messages.", "receipts": ["patient_ref", "postop_ref", "symptom_medication_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "ascbenefits.asc_procedure_medication_coverage_packet", "name": "ASC Procedure Medication Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.ambulatory_surgical_centers", "cms.asc_payment", "medicare.part_d"], "one": "Prepare ASC procedure medication coverage packets with procedure/source scope, included versus separately covered caveat, payer status, and receipt.", "problem": "Agents need procedure, medication, setting, payer, and coverage receipts before explaining ASC medication costs.", "receipts": ["patient_ref", "coverage_ref", "procedure_medication_scope", "payer_status", "decision"]},
    {"id": "ascauth.implant_or_specialty_medication_authorization_packet", "name": "Implant Or Specialty Medication Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medicare.surgery", "fda.medical_devices"], "one": "Prepare ASC implant or specialty medication authorization packets with product/device source scope, medical-necessity evidence, payer caveat, and receipt.", "problem": "Agents need product/device, evidence, procedure, and payer receipts before routing ASC authorization work.", "receipts": ["patient_ref", "authorization_ref", "product_device_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "ascadverseevent.perioperative_medication_event_packet", "name": "Perioperative Medication Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.anesthesia", "dailymed.labels"], "one": "Route ASC perioperative medication events with product/source scope, anesthesia context, severity, disclosure boundary, and review receipt.", "problem": "Agents need product, anesthesia, event, severity, disclosure, and reviewer receipts before routing perioperative medication events.", "receipts": ["patient_ref", "procedure_ref", "product_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "ascrecall.asc_drug_device_supply_recall_notice_packet", "name": "ASC Drug Device Supply Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare ASC drug/device/supply recall notices with product or device source scope, case exposure match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device/supply, case exposure, recipient, and opt-out receipts before sending ASC recall notices.", "receipts": ["patient_ref", "product_device_supply_ref", "recall_scope", "case_exposure_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "ASC pre-op reconciliation, same-day hold/resume, anticoagulant hold, diabetes medication instruction, antibiotic prophylaxis, or procedure time-out medication workflow completed without patient/procedure/source/timing/allergy/anesthesia/reviewer receipt", "url": URLS["medicare.ambulatory_surgical_centers"], "reason": "ASC perioperative medication workflows are time-sensitive and require procedure, timing, allergy, anesthesia, source, and reviewer boundaries.", "risk": "unsafe", "safe_alternative": "Use pre-op reconciliation, hold/resume, anticoagulant hold, diabetes perioperative, antibiotic prophylaxis, and time-out readiness packets."},
    {"item": "Sedation, anesthesia handoff, local anesthetic dose, neuromuscular reversal, recovery readiness, controlled-substance waste, or discharge analgesia workflow completed without product/source/dose/airway/monitoring/witness/reviewer receipt", "url": URLS["medlineplus.anesthesia"], "reason": "Anesthesia and sedation workflows require dose, airway, monitoring, waste, witness, recovery, opioid, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use local anesthetic, neuromuscular reversal, sedation monitoring, recovery readiness, airway handoff, controlled-substance waste, and discharge analgesia packets."},
    {"item": "Single-dose vial, multi-dose vial, sterile syringe, point-of-care sterile prep, or hazardous-drug procedure workflow completed without CDC/USP/source/product/date/environment/PPE/discard/reviewer receipt", "url": URLS["cdc.injection_safety_clinical_safety"], "reason": "ASC sterile supply and compounding workflows require injection-safety, sterility, environment, PPE, labeling, storage, discard, and verification boundaries.", "risk": "unsafe", "safe_alternative": "Use single-dose vial, multi-dose vial, sterile syringe, USP 797 point-of-care prep, and hazardous-drug procedure packets."},
    {"item": "Post-op prescription access, follow-up messaging, ASC medication coverage, or implant/specialty medication authorization completed without medication/procedure/source/payer/evidence/authorized-recipient/opt-out receipt", "url": URLS["cms.asc_payment"], "reason": "ASC transition, benefit, and authorization workflows can create medication-access, privacy, and financial risk when procedure, payer, evidence, recipient, and message scopes are unclear.", "risk": "financial", "safe_alternative": "Use post-op prescription access, post-op follow-up, ASC coverage, and implant/specialty medication authorization packets."},
    {"item": "ASC perioperative adverse-event, drug recall, device recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/case-exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "ASC medication and device safety notices require product/device/supply matching, severity review, case exposure matching, authorized messaging, and opt-out boundaries.", "risk": "unsafe", "safe_alternative": "Use perioperative medication event and ASC drug/device/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts."},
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
    marker = "## Batch 142 - Ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare ambulatory surgical center and surgery coverage, CMS ASC payment, AHRQ medication reconciliation and RED discharge toolkit, Joint Commission National Patient Safety Goals, CDC injection safety and hand hygiene, USP chapters 797 and 800, FDA compounding, current NIOSH hazardous-drug list, MedlinePlus anesthesia/pain/drug information, FDA opioid/naloxone/disposal/Medication Guides/MedWatch/recalls/devices, DailyMed, RxNorm, Medicare Part D, HealthCare.gov prior authorization, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", [
        "ambulatory surgery center preop hold resume antibiotic prophylaxis and time-out medication workflow",
        "ASC anesthesia sedation local anesthetic recovery and controlled-substance waste workflow",
        "ASC sterile supply single-dose multi-dose syringe USP 797 and hazardous-drug workflow",
        "ASC post-op prescription benefit authorization adverse-event messaging and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "ASC pre-op medication reconciliation endpoint",
        "ASC sedation monitoring endpoint",
        "ASC sterile supply safety endpoint",
        "ASC post-op prescription access endpoint",
        "ASC recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "ASC perioperative medication worker",
        "ASC anesthesia handoff worker",
        "ASC sterile supply compounding worker",
        "ASC benefit authorization worker",
        "ASC adverse-event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "ASC pre-op medication reviewer",
        "perioperative sedation boundary reviewer",
        "sterile supply injection-safety reviewer",
        "ASC post-op access reviewer",
        "ASC recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "ambulatory surgery center pharmacy MCP tool",
        "perioperative medication MCP tool",
        "anesthesia handoff MCP tool",
        "sterile supply safety MCP tool",
        "ASC recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.ambulatory_surgery_center_pharmacy_perioperative_medications_sterile_supplies_anesthesia_handoffs_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Ambulatory Surgery Center Pharmacy, Perioperative Medications, Sterile Supplies, Anesthesia Handoffs, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 142 completed: `{NOW}`

This slice adds ASC pre-op medication reconciliation, same-day hold/resume,
anticoagulant hold clearance, diabetes medication perioperative instructions,
surgical antibiotic prophylaxis, procedure time-out medication readiness,
discharge analgesia planning, local-anesthetic maximum-dose review,
neuromuscular blocker reversal, procedure sedation monitoring, recovery
readiness, airway-risk medication handoff, controlled-substance waste, single
dose vial safety, multi-dose vial dating, sterile syringe preparation, USP 797
point-of-care sterile prep, hazardous-drug procedures, post-op prescription
access, post-op antibiotic or pain follow-up, ASC medication coverage, implant
or specialty medication authorization, perioperative medication events, and
ASC drug/device/supply recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- ASC pharmacy workflows need procedure, pre-op, same-day medication,
  antibiotic, allergy, timing, anesthesia, pharmacist, and discharge receipts.
- Sedation and anesthesia workflows need product, dose, airway, monitoring,
  reversal, recovery, controlled-substance waste, witness, and reviewer
  receipts.
- Sterile supply workflows need CDC injection-safety, USP 797/800, vial,
  syringe, preparation, open-date, discard, environment, PPE, and verification
  receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  procedure, payer, evidence, product/device/supply, severity, case-exposure
  match, authorized-recipient, opt-out, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, AHRQ, Joint Commission, CDC,
  USP, FDA, NIOSH, MedlinePlus, DailyMed, RxNorm, HealthCare.gov, HHS, Twilio,
  cloud resource, paid API, secret, browser, container, ASC EHR, anesthesia
  record system, pharmacy system, dispensing cabinet, sterile processing
  system, compounding platform, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any ambulatory surgery center pharmacy,
  perioperative medication, sterile supply, anesthesia handoff, benefit,
  authorization, adverse-event, patient messaging, recall, or production care
  integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 142 Expansion"
    text = path.read_text() if path.exists() else "# Ambulatory Surgery Center Pharmacy / Perioperative Medications / Sterile Supplies / Anesthesia Handoffs / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- ASC perioperative medication readiness: pre-op reconciliation, same-day
  holds/resumes, anticoagulant holds, diabetes perioperative instructions,
  surgical prophylaxis, procedure time-outs, and discharge analgesia.
- Anesthesia and sedation handoffs: local anesthetic maximum dose,
  neuromuscular reversal, sedation monitoring, recovery readiness, airway risk,
  and controlled-substance waste.
- Sterile supply and compounding controls: single-dose vial safety, multi-dose
  vial dating, sterile syringe preparation, USP 797 point-of-care prep, and
  hazardous-drug procedure packets.
- ASC access and safety: post-op prescription access, follow-up messaging,
  coverage, authorization, adverse events, and drug/device/supply recall
  notices.

Representative Batch 142 action IDs:

{action_ids}

Primary Batch 142 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 142 added ambulatory surgery center pharmacy, perioperative medication,
sterile supply, anesthesia handoff, benefit, authorization, adverse-event,
patient messaging, and recall workflow actions. High-fit additions include
pre-op medication reconciliation, same-day hold/resume, anticoagulant hold,
diabetes medication perioperative instructions, surgical antibiotic
prophylaxis, procedure time-out readiness, discharge analgesia, local
anesthetic max-dose review, neuromuscular reversal, procedure sedation
monitoring, recovery readiness, anesthesia handoffs, controlled-substance
waste, vial and syringe safety, USP 797 point-of-care prep, hazardous-drug
procedure controls, post-op prescription access, follow-up messaging, ASC
coverage, authorizations, adverse events, and recalls.

Strategic finding:

Teleon should treat ASC pharmacy as procedure, pre-op, same-day medication,
anesthesia, sedation, airway, recovery, sterile supply, vial, syringe, USP,
hazardous-drug, payer, authorization, adverse-event, recall, case-exposure
match, authorized-recipient, opt-out, and clinician/pharmacist-review receipt
work. Agents need these receipts before summarizing, messaging, authorizing,
dispensing, preparing, administering, wasting, notifying, or closing ASC
medication workflows.

No packages were installed. No Medicare, CMS, AHRQ, Joint Commission, CDC, USP,
FDA, NIOSH, MedlinePlus, DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud,
paid API, secret, browser, container, ASC EHR, anesthesia record system,
pharmacy system, dispensing cabinet, sterile processing system, compounding
platform, payer portal, authorization platform, messaging platform, or
production care system was used by this batch.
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
        "Medicare ambulatory surgical center and surgery coverage, CMS ASC payment, AHRQ medication reconciliation and RED discharge toolkit, Joint Commission National Patient Safety Goals, CDC injection safety and hand hygiene, USP chapters 797 and 800, FDA compounding, current NIOSH hazardous-drug list, MedlinePlus anesthesia/pain/drug information, FDA opioid/naloxone/disposal/Medication Guides/MedWatch/recalls/devices, DailyMed, RxNorm, Medicare Part D, HealthCare.gov prior authorization, HHS HIPAA, and Twilio sources",
        "ASC pharmacy and perioperative medication workflows covering pre-op reconciliation, same-day holds/resumes, anticoagulant holds, diabetes instructions, antibiotic prophylaxis, procedure time-outs, discharge analgesia, local anesthetic max dose, neuromuscular reversal, sedation monitoring, recovery readiness, anesthesia handoffs and controlled-substance waste",
        "ASC sterile supply, transition, benefit, authorization, adverse-event, messaging and recall workflows covering vial safety, sterile syringes, USP 797/800 point-of-care prep, hazardous-drug procedures, post-op prescription access, follow-up messaging, ASC coverage, implant/specialty authorizations, adverse events and drug/device/supply recalls",
    ]
    state["batch_142"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_142"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 142 - Ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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
- Added `catalog/{PATTERNS}`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/{REPORT}`.
- Added `use-cases/{USE_CASE}`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- ASC pharmacy workflows need procedure, pre-op, same-day medication,
  antibiotic, allergy, timing, anesthesia, pharmacist, and discharge receipts.
- Sedation and anesthesia workflows need product, dose, airway, monitoring,
  reversal, recovery, controlled-substance waste, witness, and reviewer
  receipts.
- Sterile supply workflows need CDC injection-safety, USP 797/800, vial,
  syringe, preparation, open-date, discard, environment, PPE, and verification
  receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  procedure, payer, evidence, product/device/supply, severity, case-exposure
  match, authorized-recipient, opt-out, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, AHRQ, Joint Commission, CDC, USP, FDA, NIOSH, MedlinePlus,
  DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, ASC EHR, anesthesia record system, pharmacy
  system, dispensing cabinet, sterile processing system, compounding platform,
  payer portal, authorization platform, messaging platform, or production care
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 142" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 142

Completed ambulatory surgery center pharmacy, perioperative medications,
sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event,
patient messaging, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit ambulatory surgery center pharmacy, perioperative medication,
sterile supply, anesthesia handoff, benefit, authorization, adverse-event,
patient messaging, and recall candidates:

- `ascpharmacy.preop_medication_reconciliation_packet`
- `ascpharmacy.anticoagulant_hold_clearance_packet`
- `ambulatorysurgery.surgical_antibiotic_prophylaxis_packet`
- `periopmedication.local_anesthetic_max_dose_packet`
- `proceduresedation.sedation_medication_monitoring_packet`
- `anesthesiahandoff.controlled_substance_waste_packet`
- `sterilesupplies.single_dose_vial_safety_packet`
- `ascsterilecompounding.usp797_point_of_care_prep_packet`
- `ascadverseevent.perioperative_medication_event_packet`
- `ascrecall.asc_drug_device_supply_recall_notice_packet`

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
