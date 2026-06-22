#!/usr/bin/env python3
"""Append Batch 140 emergency department pharmacy, urgent medication, transitions, benefit, authorization, dispensing, adverse-event, follow-up messaging, and recall actions."""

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
BATCH = 140
SLICE = "emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows"
NEXT_SLICE = "hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall-worker-actions.md"
PATTERNS = "emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall-patterns.json"
USE_CASE = "emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall.md"

SOURCES = [
    ("cms.emtala", "CMS Emergency Medical Treatment And Labor Act", "https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act", "Centers for Medicare & Medicaid Services", "Official CMS EMTALA context."),
    ("medicare.emergency_department_services", "Medicare Emergency Department Services", "https://www.medicare.gov/coverage/emergency-department-services", "Medicare.gov", "Official Medicare emergency department coverage context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
    ("ahrq.red_toolkit", "AHRQ Re-Engineered Discharge Toolkit", "https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html", "Agency for Healthcare Research and Quality", "Official AHRQ discharge toolkit context."),
    ("cdc.sepsis_clinical_care", "CDC Sepsis Clinical Care", "https://www.cdc.gov/sepsis/hcp/clinical-care/index.html", "CDC", "Official CDC sepsis clinical-care context."),
    ("cdc.hospital_antibiotic_stewardship", "CDC Core Elements Of Hospital Antibiotic Stewardship Programs", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html", "CDC", "Official CDC hospital antibiotic stewardship context."),
    ("cdc.overdose_prevention", "CDC Overdose Prevention", "https://www.cdc.gov/overdose-prevention/", "CDC", "Official CDC overdose-prevention context."),
    ("poisonhelp.hrsa", "Poison Help", "https://poisonhelp.hrsa.gov/", "Health Resources and Services Administration", "Official HRSA Poison Help context."),
    ("fda.opioid_medications", "FDA Opioid Medications", "https://www.fda.gov/drugs/information-drug-class/opioid-medications", "FDA", "Official FDA opioid medication information."),
    ("fda.naloxone", "FDA Naloxone", "https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts", "FDA", "Official FDA naloxone drug facts context."),
    ("fda.disposal_unused_medicines", "FDA Disposal Of Unused Medicines", "https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know", "FDA", "Official FDA context for safe disposal of unused medicines."),
    ("medlineplus.warfarin", "MedlinePlus Warfarin", "https://medlineplus.gov/druginfo/meds/a682277.html", "National Library of Medicine", "Official MedlinePlus warfarin drug information."),
    ("medlineplus.apixaban", "MedlinePlus Apixaban", "https://medlineplus.gov/druginfo/meds/a613032.html", "National Library of Medicine", "Official MedlinePlus apixaban drug information."),
    ("medlineplus.pain", "MedlinePlus Pain", "https://medlineplus.gov/pain.html", "National Library of Medicine", "Official MedlinePlus pain context."),
    ("medlineplus.asthma", "MedlinePlus Asthma", "https://medlineplus.gov/asthma.html", "National Library of Medicine", "Official MedlinePlus asthma context."),
    ("medlineplus.albuterol_inhalation", "MedlinePlus Albuterol Inhalation", "https://medlineplus.gov/druginfo/meds/a682145.html", "National Library of Medicine", "Official MedlinePlus albuterol inhalation drug information."),
    ("medlineplus.copd", "MedlinePlus COPD", "https://medlineplus.gov/copd.html", "National Library of Medicine", "Official MedlinePlus COPD context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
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
        "deterministic_first_path": "collect_emergency_department_pharmacy_urgent_medication_transition_benefit_authorization_dispensing_adverse_event_followup_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_emergency_department_pharmacy_urgent_medication_transition_benefit_authorization_dispensing_adverse_event_followup_message_or_recall_decision_to_ed_pharmacist_clinician_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_urgent_medication_transition_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "emergency_clinical_privacy_financial_time_critical_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + emergency_department_patient_medication_transition_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_emergency_department_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_emergency_department_pharmacy_urgent_medication_transition_benefit_authorization_dispensing_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_emergency_department_pharmacy_urgent_medication_transition_benefit_authorization_dispensing_adverse_event_followup_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_emergency_department_patient_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_emergency_department_pharmacy_urgent_medication_transition_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "emergency_department_patient_medication_transition_benefit_authorization_message_recall_ref",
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
    {"id": "emergencypharmacy.urgent_medication_history_packet", "name": "Urgent Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ahrq.medication_reconciliation", "cms.emtala", "hhs.hipaa_privacy_rule"], "one": "Prepare urgent ED medication histories with source scope, patient/caregiver caveat, emergency boundary, pharmacist review, and receipt.", "problem": "Agents need medication-history, emergency, source, and reviewer receipts before summarizing ED pharmacy context.", "receipts": ["patient_ref", "encounter_ref", "medication_history_scope", "emergency_boundary", "review_status", "decision"]},
    {"id": "emergencypharmacy.best_possible_medication_history_packet", "name": "Best Possible Medication History Packet", "cat": "data_validation", "score": 50, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "nlm.rxnorm"], "one": "Validate best-possible medication histories with reconciliation evidence, product normalization, uncertainty flags, and pharmacist review receipt.", "problem": "Agents need reconciliation, terminology, uncertainty, and reviewer receipts before routing ED medication-history decisions.", "receipts": ["patient_ref", "bpmh_ref", "source_count", "uncertainty_flags", "review_status", "decision"]},
    {"id": "emergencypharmacy.critical_allergy_reconciliation_packet", "name": "Critical Allergy Reconciliation Packet", "cat": "human_approval_review", "score": 50, "sources": ["ahrq.medication_reconciliation", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Reconcile critical ED allergies with reaction/source scope, product class caveat, urgency boundary, clinician/pharmacist review, and receipt.", "problem": "Agents need allergy, reaction, medication-class, and reviewer receipts before routing urgent medication choices.", "receipts": ["patient_ref", "allergy_ref", "reaction_scope", "urgency_boundary", "review_status", "decision"]},
    {"id": "emergencypharmacy.high_alert_medication_verification_packet", "name": "High-Alert Medication Verification Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "fda.medication_guides", "hhs.hipaa_security_rule"], "one": "Verify ED high-alert medication packets with product/source scope, dose/route/time caveat, dual-review owner, and receipt.", "problem": "Agents need product, dose, route, timing, and dual-review receipts before routing high-alert ED medication tasks.", "receipts": ["patient_ref", "product_ref", "dose_route_time_scope", "dual_review_status", "decision"]},
    {"id": "emergencypharmacy.emtala_medication_transfer_packet", "name": "EMTALA Medication Transfer Packet", "cat": "legal_ops", "score": 50, "sources": ["cms.emtala", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Prepare EMTALA transfer medication packets with stabilization/source scope, medication list, receiving-recipient boundary, and receipt.", "problem": "Agents need transfer, stabilization, medication-list, recipient, and privacy receipts before routing ED transfer medication context.", "receipts": ["patient_ref", "transfer_ref", "medication_scope", "recipient_boundary", "review_status", "decision"]},
    {"id": "sepsispharmacy.initial_antibiotic_bundle_packet", "name": "Initial Sepsis Antibiotic Bundle Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cdc.sepsis_clinical_care", "cdc.hospital_antibiotic_stewardship", "dailymed.labels"], "one": "Coordinate initial sepsis antibiotic packets with time/source scope, allergy and culture caveats, dose/renal review, and receipt.", "problem": "Agents need time-critical, allergy, culture, dose, and reviewer receipts before routing sepsis antibiotic tasks.", "receipts": ["patient_ref", "sepsis_ref", "antibiotic_scope", "time_critical_boundary", "review_status", "decision"]},
    {"id": "sepsispharmacy.antibiotic_deescalation_followup_packet", "name": "Sepsis Antibiotic De-Escalation Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.sepsis_clinical_care", "cdc.hospital_antibiotic_stewardship", "ahrq.red_toolkit"], "one": "Route sepsis antibiotic de-escalation follow-up with culture/source scope, discharge plan caveat, stewardship review, and receipt.", "problem": "Agents need culture, discharge, stewardship, and owner receipts before routing antibiotic de-escalation follow-up.", "receipts": ["patient_ref", "culture_ref", "antibiotic_followup_scope", "stewardship_review_status", "decision"]},
    {"id": "antibioticstewardship.ed_antibiotic_time_out_packet", "name": "ED Antibiotic Time-Out Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.hospital_antibiotic_stewardship", "ahrq.red_toolkit", "dailymed.labels"], "one": "Prepare ED antibiotic time-out packets with indication/source scope, duration and follow-up caveats, stewardship owner, and receipt.", "problem": "Agents need indication, duration, follow-up, and stewardship receipts before closing ED antibiotic workflows.", "receipts": ["patient_ref", "antibiotic_ref", "indication_scope", "duration_scope", "owner_status", "decision"]},
    {"id": "overdose.naloxone_administration_followup_packet", "name": "Naloxone Administration Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.naloxone", "cdc.overdose_prevention", "fda.opioid_medications"], "one": "Route naloxone administration follow-up with overdose/source scope, recurrence-risk caveat, observation and handoff owner, and receipt.", "problem": "Agents need overdose, naloxone, observation, recurrence-risk, and reviewer receipts before routing ED overdose follow-up.", "receipts": ["patient_ref", "overdose_ref", "naloxone_scope", "observation_status", "handoff_owner", "decision"]},
    {"id": "overdose.opioid_discharge_harm_reduction_packet", "name": "Opioid Discharge Harm Reduction Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.overdose_prevention", "fda.naloxone", "fda.disposal_unused_medicines"], "one": "Prepare opioid discharge harm-reduction packets with source scope, naloxone education, medicine disposal, follow-up owner, and receipt.", "problem": "Agents need harm-reduction, naloxone, disposal, and follow-up receipts before closing opioid-related ED discharge tasks.", "receipts": ["patient_ref", "opioid_ref", "harm_reduction_scope", "education_status", "followup_owner", "decision"]},
    {"id": "poisoncontrol.toxic_exposure_handoff_packet", "name": "Toxic Exposure Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["poisonhelp.hrsa", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route toxic-exposure handoffs with poison/source scope, substance and timing caveats, Poison Help boundary, clinician review, and receipt.", "problem": "Agents need exposure, substance, timing, poison-center, and clinician receipts before routing toxicology handoffs.", "receipts": ["patient_ref", "exposure_ref", "substance_timing_scope", "poison_help_boundary", "review_status", "decision"]},
    {"id": "anticoagulation.warfarin_bleed_reversal_packet", "name": "Warfarin Bleed Reversal Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.warfarin", "dailymed.labels", "fda.medwatch"], "one": "Prepare warfarin bleed-reversal packets with product/source scope, bleed severity and INR caveats, reversal owner, and receipt.", "problem": "Agents need product, bleed, lab, severity, and owner receipts before routing anticoagulation reversal tasks.", "receipts": ["patient_ref", "warfarin_ref", "bleed_severity_scope", "lab_scope", "review_status", "decision"]},
    {"id": "anticoagulation.doac_bleed_reversal_packet", "name": "DOAC Bleed Reversal Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.apixaban", "dailymed.labels", "fda.medwatch"], "one": "Prepare DOAC bleed-reversal packets with product/source scope, last-dose and renal caveats, severity boundary, reversal owner, and receipt.", "problem": "Agents need product, last-dose, renal, severity, and reviewer receipts before routing DOAC reversal tasks.", "receipts": ["patient_ref", "doac_ref", "last_dose_scope", "renal_scope", "review_status", "decision"]},
    {"id": "analgesia.acute_pain_opioid_nonopioid_review_packet", "name": "Acute Pain Opioid Nonopioid Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.pain", "fda.opioid_medications", "medlineplus.drug_information"], "one": "Review acute ED pain medication packets with pain/source scope, opioid/nonopioid caveat, contraindication screen, and receipt.", "problem": "Agents need pain, medication, contraindication, opioid, and reviewer receipts before routing acute analgesia support.", "receipts": ["patient_ref", "pain_ref", "analgesia_scope", "contraindication_scope", "review_status", "decision"]},
    {"id": "respiratoryed.asthma_rescue_medication_packet", "name": "Asthma Rescue Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.asthma", "medlineplus.albuterol_inhalation", "ahrq.red_toolkit"], "one": "Coordinate asthma rescue-medication packets with symptom/source scope, inhaler education, discharge follow-up owner, and receipt.", "problem": "Agents need symptom, inhaler, education, and follow-up receipts before closing ED asthma medication workflows.", "receipts": ["patient_ref", "asthma_ref", "rescue_medication_scope", "education_status", "followup_owner", "decision"]},
    {"id": "respiratoryed.copd_rescue_medication_packet", "name": "COPD Rescue Medication Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.copd", "medlineplus.albuterol_inhalation", "ahrq.red_toolkit"], "one": "Coordinate COPD rescue-medication packets with symptom/source scope, inhaler or steroid/antibiotic caveats, discharge owner, and receipt.", "problem": "Agents need COPD symptom, medication, education, and discharge-owner receipts before routing ED respiratory follow-up.", "receipts": ["patient_ref", "copd_ref", "rescue_medication_scope", "education_status", "followup_owner", "decision"]},
    {"id": "edtransition.discharge_medication_reconciliation_packet", "name": "ED Discharge Medication Reconciliation Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["ahrq.medication_reconciliation", "ahrq.red_toolkit", "hhs.hipaa_privacy_rule"], "one": "Prepare ED discharge medication reconciliation with continued/stopped/new medication scope, patient instructions, follow-up owner, and receipt.", "problem": "Agents need discharge, medication-change, instruction, and owner receipts before closing ED transition workflows.", "receipts": ["patient_ref", "discharge_ref", "medication_change_scope", "instruction_status", "followup_owner", "decision"]},
    {"id": "edtransition.short_course_antibiotic_followup_packet", "name": "Short-Course Antibiotic Follow-Up Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cdc.hospital_antibiotic_stewardship", "ahrq.red_toolkit", "dailymed.labels"], "one": "Track short-course antibiotic follow-up with indication/source scope, duration and return-precaution caveats, message owner, and receipt.", "problem": "Agents need duration, indication, return-precaution, and follow-up receipts before routing short-course antibiotic messages.", "receipts": ["patient_ref", "antibiotic_ref", "duration_scope", "return_precaution_scope", "followup_owner", "decision"]},
    {"id": "edtransition.prescription_pickup_barrier_packet", "name": "Prescription Pickup Barrier Packet", "cat": "human_approval_review", "score": 48, "sources": ["ahrq.red_toolkit", "medicare.part_d", "twilio.messaging_compliance"], "one": "Route ED prescription pickup barriers with medication/source scope, cost/transport/pharmacy caveat, authorized message, and receipt.", "problem": "Agents need barrier, benefit, recipient, and message receipts before routing ED prescription access support.", "receipts": ["patient_ref", "prescription_ref", "barrier_scope", "message_status", "review_status", "decision"]},
    {"id": "eddispensing.take_home_medication_packet", "name": "ED Take-Home Medication Packet", "cat": "security_compliance", "score": 49, "sources": ["cms.emtala", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Prepare ED take-home medication packets with product/source scope, lot/quantity, counseling caveat, chain-of-custody owner, and receipt.", "problem": "Agents need product, quantity, counseling, and chain-of-custody receipts before closing take-home medication workflows.", "receipts": ["patient_ref", "take_home_medication_ref", "product_quantity_scope", "counseling_status", "custody_owner", "decision"]},
    {"id": "eddispensing.after_hours_starter_pack_packet", "name": "After-Hours Starter Pack Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.emergency_department_services", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate after-hours starter packs with product/source scope, pharmacy-access caveat, counseling and follow-up owner, and receipt.", "problem": "Agents need starter-pack, access, counseling, and follow-up receipts before routing after-hours ED dispensing support.", "receipts": ["patient_ref", "starter_pack_ref", "product_scope", "access_caveat", "followup_owner", "decision"]},
    {"id": "edbenefits.emergency_department_drug_coverage_packet", "name": "Emergency Department Drug Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.emergency_department_services", "medicare.part_d", "healthcaregov.prior_authorization"], "one": "Prepare ED drug coverage packets with emergency service/source scope, Part D or plan caveat, cost/appeal boundary, and receipt.", "problem": "Agents need emergency-service, drug-coverage, cost, and payer receipts before explaining ED medication coverage.", "receipts": ["patient_ref", "coverage_ref", "drug_scope", "payer_scope", "decision"]},
    {"id": "edauth.urgent_medication_prior_authorization_exception_packet", "name": "Urgent Medication Prior Authorization Exception Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "ahrq.red_toolkit"], "one": "Prepare urgent medication authorization exception packets with medication/source scope, clinical urgency, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need urgency, evidence, medication, and payer receipts before routing ED medication authorization exceptions.", "receipts": ["patient_ref", "authorization_ref", "urgent_medication_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "edadverseevent.emergency_drug_event_packet", "name": "Emergency Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_information", "dailymed.labels"], "one": "Route ED drug adverse-event packets with product/source scope, severity and emergency encounter caveats, FDA context, and review receipt.", "problem": "Agents need product, event, severity, encounter, and reviewer receipts before routing ED medication safety follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "severity_scope", "encounter_ref", "review_status", "decision"]},
    {"id": "edrecall.emergency_drug_device_recall_notice_packet", "name": "Emergency Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare ED drug/device recall notices with product or device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, encounter, patient-match, recipient, and opt-out receipts before sending ED recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "encounter_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "ED medication history, best-possible medication history, critical allergy, high-alert medication, or EMTALA transfer medication workflow completed without source/encounter/emergency/allergy/dose/recipient/reviewer receipt", "url": URLS["cms.emtala"], "reason": "Emergency medication decisions and transfers are time-sensitive and require source, urgency, allergy, dose, receiving-recipient, and human-review boundaries.", "risk": "unsafe", "safe_alternative": "Use urgent medication history, best-possible medication history, allergy reconciliation, high-alert verification, and EMTALA transfer medication packets."},
    {"item": "Sepsis antibiotic, antibiotic de-escalation, ED antibiotic time-out, short-course antibiotic, or respiratory rescue-medication workflow completed without indication/source/timing/culture/allergy/duration/follow-up receipt", "url": URLS["cdc.sepsis_clinical_care"], "reason": "Time-critical antibiotics and respiratory rescue medications require indication, timing, culture, allergy, education, and stewardship/follow-up boundaries.", "risk": "unsafe", "safe_alternative": "Use initial sepsis antibiotic, antibiotic de-escalation, antibiotic time-out, asthma rescue, COPD rescue, and short-course follow-up packets."},
    {"item": "Overdose, naloxone, opioid discharge, toxic exposure, poison-control, anticoagulation reversal, acute pain, or high-risk ED medication workflow completed without product/source/severity/timing/observation/poison-center/reviewer receipt", "url": URLS["poisonhelp.hrsa"], "reason": "Overdose, toxicology, anticoagulation reversal, and analgesia workflows can rapidly affect patient safety if product, severity, timing, observation, and reviewer scopes are unclear.", "risk": "unsafe", "safe_alternative": "Use naloxone follow-up, opioid harm-reduction, toxic exposure handoff, warfarin reversal, DOAC reversal, and acute pain review packets."},
    {"item": "ED discharge reconciliation, prescription pickup barrier, take-home medication, starter pack, coverage, or urgent authorization workflow completed without medication/source/payer/recipient/counseling/follow-up/chain-of-custody receipt", "url": URLS["ahrq.red_toolkit"], "reason": "ED transition and dispensing workflows can create medication errors, access failures, privacy leakage, or financial risk when medication-change, payer, recipient, and follow-up scopes are unclear.", "risk": "financial", "safe_alternative": "Use discharge medication reconciliation, prescription pickup barrier, take-home medication, starter pack, coverage, and urgent authorization exception packets."},
    {"item": "ED adverse-event, drug recall, device recall, safety notice, or patient follow-up message completed without FDA/source/product/device/severity/encounter-match/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "ED medication safety notices require product/device matching, severity review, encounter matching, authorized messaging, and opt-out boundaries.", "risk": "unsafe", "safe_alternative": "Use emergency drug event and emergency drug/device recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts."},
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
    marker = "## Batch 140 - Emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CMS EMTALA; Medicare emergency department services and Part D; AHRQ medication reconciliation and RED discharge toolkit; CDC sepsis, hospital antibiotic stewardship and overdose prevention; HRSA Poison Help; FDA opioid medications, naloxone, disposal, Medication Guides, MedWatch, recalls and medical devices; MedlinePlus warfarin, apixaban, pain, asthma, albuterol, COPD and drug information; DailyMed; RxNorm; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "emergency department medication history allergy high-alert and EMTALA transfer workflow",
        "sepsis antibiotic stewardship overdose poison anticoagulation and acute analgesia workflow",
        "ED discharge medication reconciliation dispensing benefits authorization and follow-up workflow",
        "ED adverse-event drug/device recall and safety notice workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "ED medication history endpoint",
        "sepsis antibiotic timing endpoint",
        "overdose naloxone follow-up endpoint",
        "ED discharge medication reconciliation endpoint",
        "ED recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "ED medication reconciliation worker",
        "sepsis antibiotic stewardship worker",
        "overdose poison anticoagulation queue worker",
        "ED discharge dispensing access worker",
        "ED adverse-event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "ED medication history reviewer",
        "time-critical antibiotic reviewer",
        "overdose poison anticoagulation safety reviewer",
        "ED discharge medication access reviewer",
        "ED recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "emergency department pharmacy MCP tool",
        "sepsis antibiotic stewardship MCP tool",
        "overdose poison handoff MCP tool",
        "ED medication transition MCP tool",
        "ED recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.emergency_department_pharmacy_urgent_medications_transitions_benefits_authorization_dispensing_adverse_event_follow_up_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Emergency Department Pharmacy, Urgent Medications, Transitions, Benefits, Authorization, Dispensing, Adverse-Event, Follow-Up Messaging, And Recall Worker Actions

Batch 140 completed: `{NOW}`

This slice adds urgent medication histories, best-possible medication-history
validation, critical allergy reconciliation, high-alert medication
verification, EMTALA transfer medication packets, initial sepsis antibiotic
bundles, sepsis antibiotic de-escalation follow-up, ED antibiotic time-outs,
naloxone administration follow-up, opioid discharge harm-reduction, toxic
exposure handoff, warfarin and DOAC bleed-reversal routing, acute pain
opioid/nonopioid review, asthma and COPD rescue-medication packets, ED
discharge medication reconciliation, short-course antibiotic follow-up,
prescription pickup barrier routing, take-home medication packets, after-hours
starter packs, ED drug coverage review, urgent medication prior-authorization
exceptions, emergency drug adverse-event routing, and emergency drug/device
recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Emergency department pharmacy workflows need encounter, emergency boundary,
  medication-history, allergy, dose/route/time, transfer, recipient,
  pharmacist/clinician-review, and EMTALA-sensitive receipts.
- Time-critical medication workflows need sepsis, antibiotic timing, culture,
  allergy, stewardship, overdose, naloxone, toxic exposure, anticoagulation,
  pain, and respiratory rescue receipts.
- ED transition workflows need discharge medication-change, patient
  instruction, prescription-access, pickup barrier, starter-pack, coverage,
  prior-authorization, follow-up owner, chain-of-custody, and message receipts.
- Safety workflows need FDA product/device, adverse-event severity, recall,
  encounter match, affected-patient match, authorized-recipient, opt-out, and
  human-review receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, AHRQ, CDC, HRSA Poison Help,
  FDA, MedlinePlus, DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud
  resource, paid API, secret, browser, container, ED EHR, hospital pharmacy
  system, medication-administration system, poison-control platform, payer
  portal, authorization platform, dispensing cabinet, messaging platform, or
  production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any emergency department pharmacy,
  urgent medication, transition, benefit, authorization, dispensing,
  adverse-event, follow-up messaging, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 140 Expansion"
    text = path.read_text() if path.exists() else "# Emergency Department Pharmacy / Urgent Medications / Transitions / Benefits / Authorization / Dispensing / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- ED medication intake and transfer: urgent medication history, best-possible
  medication history, critical allergy reconciliation, high-alert verification,
  and EMTALA medication transfer packets.
- Time-critical treatment: sepsis antibiotics, antibiotic de-escalation,
  antibiotic time-outs, overdose/naloxone follow-up, toxic exposure, warfarin
  and DOAC reversal, acute pain, asthma rescue, and COPD rescue packets.
- ED transition and access: discharge medication reconciliation, short-course
  antibiotic follow-up, prescription pickup barriers, take-home medications,
  starter packs, coverage review, and urgent authorization exceptions.
- ED safety notices: adverse-event packets and emergency drug/device recall
  notice packets.

Representative Batch 140 action IDs:

{action_ids}

Primary Batch 140 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 140 added emergency department pharmacy, urgent medication, transition,
benefit, prior authorization, dispensing, adverse-event, follow-up messaging,
and recall workflow actions. High-fit additions include urgent medication
histories, best-possible medication history validation, critical allergy
reconciliation, high-alert verification, EMTALA transfer medication packets,
initial sepsis antibiotics, antibiotic de-escalation, ED antibiotic time-outs,
naloxone administration follow-up, opioid discharge harm-reduction, toxic
exposure handoffs, warfarin and DOAC reversal routing, acute pain review,
asthma/COPD rescue medication packets, ED discharge medication reconciliation,
short-course antibiotic follow-up, prescription pickup barriers, take-home
medications, starter packs, ED drug coverage review, urgent authorization
exceptions, adverse events, and recalls.

Strategic finding:

Teleon should treat ED pharmacy as encounter, emergency boundary, source,
medication-history, allergy, dose/route/time, transfer, time-critical
antibiotic, toxicology, overdose, anticoagulation, respiratory rescue,
transition, coverage, authorization, chain-of-custody, adverse-event, recall,
affected-patient match, authorized-recipient, opt-out, and clinician/pharmacist
review receipt work. Agents need these receipts before summarizing, messaging,
authorizing, dispensing, transferring, escalating, notifying, or closing ED
medication workflows.

No packages were installed. No CMS, Medicare, AHRQ, CDC, HRSA Poison Help, FDA,
MedlinePlus, DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud, paid API,
secret, browser, container, ED EHR, hospital pharmacy system,
medication-administration system, poison-control platform, payer portal,
authorization platform, dispensing cabinet, messaging platform, or production
care system was used by this batch.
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
        "CMS EMTALA; Medicare emergency department services and Part D; AHRQ medication reconciliation and RED discharge toolkit; CDC sepsis, hospital antibiotic stewardship and overdose prevention; HRSA Poison Help; FDA opioid medications, naloxone, disposal, Medication Guides, MedWatch, recalls and medical devices; MedlinePlus warfarin, apixaban, pain, asthma, albuterol, COPD and drug information; DailyMed; RxNorm; HealthCare.gov prior authorization; HHS HIPAA; and Twilio sources",
        "Emergency department medication intake and time-critical workflows covering urgent medication histories, best-possible medication histories, critical allergies, high-alert verification, EMTALA transfer medications, sepsis antibiotics, antibiotic stewardship, overdose/naloxone, toxic exposures, anticoagulation reversal, acute pain, asthma and COPD rescue medications",
        "Emergency department transition, benefit, authorization, dispensing, adverse-event, messaging and recall workflows covering discharge reconciliation, antibiotic follow-up, prescription pickup barriers, take-home medications, starter packs, drug coverage, urgent authorization exceptions, safety events and drug/device recalls",
    ]
    state["batch_140"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_140"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 140 - Emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows"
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

- Emergency department pharmacy workflows need encounter, emergency boundary,
  medication-history, allergy, dose/route/time, transfer, recipient,
  pharmacist/clinician-review, and EMTALA-sensitive receipts.
- Time-critical medication workflows need sepsis, antibiotic timing, culture,
  allergy, stewardship, overdose, naloxone, toxic exposure, anticoagulation,
  pain, and respiratory rescue receipts.
- ED transition workflows need discharge medication-change, patient
  instruction, prescription-access, pickup barrier, starter-pack, coverage,
  prior-authorization, follow-up owner, chain-of-custody, and message receipts.
- Safety workflows need FDA product/device, adverse-event severity, recall,
  encounter match, affected-patient match, authorized-recipient, opt-out, and
  human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CMS, Medicare, AHRQ, CDC, HRSA Poison Help, FDA, MedlinePlus, DailyMed,
  RxNorm, HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, ED EHR, hospital pharmacy system, medication
  administration system, poison-control platform, payer portal, authorization
  platform, dispensing cabinet, messaging platform, or production care system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 140" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 140

Completed emergency department pharmacy, urgent medications, transitions of
care, benefits, authorization, dispensing, adverse-event, follow-up messaging,
and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit emergency department pharmacy, urgent medication, transition,
benefit, authorization, dispensing, adverse-event, follow-up messaging, and
recall candidates:

- `emergencypharmacy.urgent_medication_history_packet`
- `emergencypharmacy.best_possible_medication_history_packet`
- `emergencypharmacy.critical_allergy_reconciliation_packet`
- `sepsispharmacy.initial_antibiotic_bundle_packet`
- `overdose.naloxone_administration_followup_packet`
- `poisoncontrol.toxic_exposure_handoff_packet`
- `anticoagulation.warfarin_bleed_reversal_packet`
- `anticoagulation.doac_bleed_reversal_packet`
- `edtransition.discharge_medication_reconciliation_packet`
- `edrecall.emergency_drug_device_recall_notice_packet`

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
