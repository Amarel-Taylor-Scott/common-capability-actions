#!/usr/bin/env python3
"""Append Batch 124 cardiology pharmacy, anticoagulation, cardiac device benefits, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 124
SLICE = "cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("nhlbi.atrial_fibrillation", "NHLBI Atrial Fibrillation", "https://www.nhlbi.nih.gov/health/atrial-fibrillation", "National Heart, Lung, and Blood Institute", "Official NHLBI context for atrial fibrillation and stroke/heart-failure complications."),
    ("nhlbi.heart_failure", "NHLBI Heart Failure", "https://www.nhlbi.nih.gov/health/heart-failure", "National Heart, Lung, and Blood Institute", "Official NHLBI context for heart failure."),
    ("nhlbi.coronary_heart_disease", "NHLBI Coronary Heart Disease", "https://www.nhlbi.nih.gov/health/coronary-heart-disease", "National Heart, Lung, and Blood Institute", "Official NHLBI context for coronary heart disease."),
    ("nhlbi.high_blood_pressure", "NHLBI High Blood Pressure", "https://www.nhlbi.nih.gov/health/high-blood-pressure", "National Heart, Lung, and Blood Institute", "Official NHLBI context for high blood pressure."),
    ("medlineplus.stroke", "MedlinePlus Stroke", "https://medlineplus.gov/stroke.html", "National Library of Medicine", "Official MedlinePlus stroke context."),
    ("medlineplus.warfarin", "MedlinePlus Warfarin", "https://medlineplus.gov/druginfo/meds/a682277.html", "National Library of Medicine", "Official MedlinePlus warfarin drug information."),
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
    ("medicare.cardiac_rehab", "Medicare Cardiac Rehabilitation Programs", "https://www.medicare.gov/coverage/cardiac-rehabilitation-programs", "Medicare.gov", "Official Medicare context for cardiac rehabilitation coverage."),
    ("medicare.cardiovascular_screenings", "Medicare Cardiovascular Disease Screenings", "https://www.medicare.gov/coverage/cardiovascular-disease-screenings", "Medicare.gov", "Official Medicare context for cardiovascular disease screenings."),
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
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
        "deterministic_first_path": str(spec.get("det", "collect_cardiology_pharmacy_anticoagulation_cardiac_device_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_cardiology_pharmacy_anticoagulation_cardiac_device_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_cardiology_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_cardiac_condition_medication_anticoagulation_device_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_cardiac_condition_medication_anticoagulation_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_cardiology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_cardiology_pharmacy_anticoagulation_cardiac_device_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_cardiology_pharmacy_anticoagulation_cardiac_device_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_cardiac_condition_medication_anticoagulation_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_cardiology_pharmacy_anticoagulation_cardiac_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_cardiac_condition_medication_anticoagulation_device_benefit_authorization_recall_ref",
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
    {"id": "cardiologypharmacy.cardiac_medication_history_packet", "name": "Cardiac Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nhlbi.coronary_heart_disease", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare cardiac medication-history packets with active medication scope, condition caveat, cardiology/pharmacist review, and receipt.", "problem": "Agents need medication and heart-condition receipts before routing cardiology medication workflows.", "receipts": ["patient_ref", "cardiac_condition_ref", "medication_scope", "review_status", "decision"]},
    {"id": "cardiologypharmacy.heart_failure_medication_reconciliation_packet", "name": "Heart Failure Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nhlbi.heart_failure", "dailymed.labels", "nlm.rxnorm"], "one": "Reconcile heart-failure medications with active list, symptom/source scope, renal/electrolyte caveat, and receipt.", "problem": "Agents need reconciled heart-failure medication receipts before summarizing or routing care-team handoffs.", "receipts": ["patient_ref", "heart_failure_ref", "medication_list_scope", "review_status", "decision"]},
    {"id": "cardiologypharmacy.heart_failure_diuretic_monitoring_packet", "name": "Heart Failure Diuretic Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.heart_failure", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route heart-failure diuretic monitoring with weight/symptom source scope, medication caveat, authorized message, and review receipt.", "problem": "Agents need weight, symptom, medication, and messaging receipts before routing diuretic follow-up.", "receipts": ["patient_ref", "diuretic_ref", "monitoring_scope", "message_status", "decision"]},
    {"id": "cardiologypharmacy.antiarrhythmic_medication_review_packet", "name": "Antiarrhythmic Medication Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.atrial_fibrillation", "dailymed.labels", "fda.medwatch"], "one": "Review antiarrhythmic medications with rhythm/source scope, adverse-event caveat, cardiology/pharmacist review, and receipt.", "problem": "Agents need rhythm, drug, and adverse-event receipts before routing antiarrhythmic support.", "receipts": ["patient_ref", "antiarrhythmic_ref", "rhythm_scope", "review_status", "decision"]},
    {"id": "cardiologypharmacy.atrial_fibrillation_stroke_prevention_packet", "name": "Atrial Fibrillation Stroke Prevention Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.atrial_fibrillation", "medlineplus.stroke", "dailymed.labels"], "one": "Prepare AF stroke-prevention medication packets with stroke-risk/source scope, anticoagulation caveat, reviewer, and receipt.", "problem": "Agents need AF, stroke-risk, and anticoagulation receipts before routing prevention support.", "receipts": ["patient_ref", "atrial_fibrillation_ref", "stroke_prevention_scope", "review_status", "decision"]},
    {"id": "cardiologypharmacy.hypertension_therapy_followup_packet", "name": "Hypertension Therapy Follow-Up Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nhlbi.high_blood_pressure", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate hypertension therapy follow-up with blood-pressure/source scope, medication caveat, authorized message, and receipt.", "problem": "Agents need blood-pressure and medication receipts before routing hypertension follow-up messages.", "receipts": ["patient_ref", "hypertension_ref", "therapy_scope", "message_status", "decision"]},
    {"id": "anticoagulationpharmacy.warfarin_inr_monitoring_packet", "name": "Warfarin INR Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.warfarin", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Track warfarin INR monitoring with lab/source scope, dose caveat, bleeding risk, pharmacist review, and receipt.", "problem": "Agents need INR, dose, and reviewer receipts before routing warfarin monitoring tasks.", "receipts": ["patient_ref", "warfarin_ref", "inr_scope", "review_status", "decision"]},
    {"id": "anticoagulationpharmacy.doac_adherence_packet", "name": "DOAC Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["nhlbi.atrial_fibrillation", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route DOAC adherence packets with indication/source scope, missed-dose caveat, authorized message, and pharmacist review receipt.", "problem": "Agents need indication, medication, and message receipts before anticoagulant adherence outreach.", "receipts": ["patient_ref", "doac_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "anticoagulationpharmacy.antiplatelet_dual_therapy_packet", "name": "Dual Antiplatelet Therapy Packet", "cat": "human_approval_review", "score": 49, "sources": ["nhlbi.coronary_heart_disease", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare dual-antiplatelet therapy packets with stent/ACS source scope, bleeding caveat, cardiology/pharmacist review, and receipt.", "problem": "Agents need antiplatelet, coronary, and bleeding-risk receipts before routing therapy support.", "receipts": ["patient_ref", "antiplatelet_ref", "therapy_scope", "review_status", "decision"]},
    {"id": "anticoagulationpharmacy.periprocedural_anticoagulation_handoff_packet", "name": "Periprocedural Anticoagulation Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.warfarin", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare periprocedural anticoagulation handoffs with procedure/source scope, hold/resume caveat, care-team recipient, and receipt.", "problem": "Agents need procedure and anticoagulation receipts before routing perioperative handoffs.", "receipts": ["patient_ref", "procedure_ref", "anticoagulation_scope", "handoff_status", "decision"]},
    {"id": "anticoagulationpharmacy.bleeding_risk_escalation_packet", "name": "Bleeding Risk Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.warfarin", "fda.medwatch", "twilio.messaging_compliance"], "one": "Escalate anticoagulant bleeding concerns with symptom/source scope, urgent caveat, clinician contact, and receipt.", "problem": "Agents need urgent bleeding-risk and clinician-review receipts before routing anticoagulation safety messages.", "receipts": ["patient_ref", "bleeding_event_ref", "anticoagulant_scope", "escalation_status", "decision"]},
    {"id": "anticoagulationpharmacy.thromboembolism_symptom_escalation_packet", "name": "Thromboembolism Symptom Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.atrial_fibrillation", "medlineplus.stroke", "twilio.messaging_compliance"], "one": "Escalate thromboembolism warning symptoms with stroke/source scope, anticoagulation context, urgent caveat, and receipt.", "problem": "Agents need stroke-risk and urgency receipts before routing thromboembolism symptom follow-up.", "receipts": ["patient_ref", "symptom_ref", "stroke_risk_scope", "escalation_status", "decision"]},
    {"id": "cardiacdevice.pacemaker_medication_handoff_packet", "name": "Pacemaker Medication Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.medical_devices", "nhlbi.atrial_fibrillation", "hhs.hipaa_privacy_rule"], "one": "Prepare pacemaker medication handoffs with device/source scope, rhythm-medication caveat, authorized recipient, and receipt.", "problem": "Agents need device, rhythm, and medication receipts before routing pacemaker care-team handoffs.", "receipts": ["patient_ref", "pacemaker_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "cardiacdevice.icd_medication_handoff_packet", "name": "ICD Medication Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.medical_devices", "nhlbi.heart_failure", "hhs.hipaa_privacy_rule"], "one": "Prepare ICD medication handoffs with implanted-device/source scope, heart-failure/rhythm caveat, and recipient receipt.", "problem": "Agents need implanted-device and cardiac-medication receipts before routing ICD handoffs.", "receipts": ["patient_ref", "icd_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "cardiacdevice.cardiac_stent_antiplatelet_packet", "name": "Cardiac Stent Antiplatelet Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.coronary_heart_disease", "fda.medical_devices", "dailymed.labels"], "one": "Route cardiac-stent antiplatelet support with stent/source scope, adherence/bleeding caveat, cardiology/pharmacist review, and receipt.", "problem": "Agents need stent, antiplatelet, and reviewer receipts before routing post-stent medication support.", "receipts": ["patient_ref", "stent_ref", "antiplatelet_scope", "review_status", "decision"]},
    {"id": "cardiacdevice.heart_valve_anticoagulation_packet", "name": "Heart Valve Anticoagulation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.warfarin", "fda.medical_devices", "dailymed.labels"], "one": "Prepare heart-valve anticoagulation packets with valve/device source scope, anticoagulation caveat, reviewer, and receipt.", "problem": "Agents need valve/device and anticoagulation receipts before routing heart-valve medication support.", "receipts": ["patient_ref", "valve_ref", "anticoagulation_scope", "review_status", "decision"]},
    {"id": "cardiacdispensing.anticoagulant_dispense_education_packet", "name": "Anticoagulant Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.warfarin", "dailymed.labels", "fda.medication_guides"], "one": "Track anticoagulant dispensing with drug/source scope, bleeding education, Medication Guide boundary, and receipt.", "problem": "Agents need dispensing and education receipts before routing anticoagulant pharmacy workflows.", "receipts": ["patient_ref", "anticoagulant_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "cardiacdispensing.cardiac_medication_storage_expiry_packet", "name": "Cardiac Medication Storage Expiry Packet", "cat": "security_compliance", "score": 48, "sources": ["dailymed.labels", "fda.drug_recalls", "hhs.hipaa_security_rule"], "one": "Check cardiac medication storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.", "problem": "Agents need storage, expiry, and recall receipts before routing cardiac medication inventory follow-up.", "receipts": ["clinic_ref", "cardiac_medication_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "cardiacdispensing.home_bp_monitor_medication_packet", "name": "Home BP Monitor Medication Packet", "cat": "data_validation", "score": 48, "sources": ["nhlbi.high_blood_pressure", "fda.home_use_devices", "hhs.hipaa_security_rule"], "one": "Validate home blood-pressure monitor medication receipts with device/source scope, reading context, privacy boundary, and review status.", "problem": "Agents need device and reading-context receipts before routing hypertension medication summaries.", "receipts": ["patient_ref", "bp_monitor_ref", "reading_context", "privacy_status", "decision"]},
    {"id": "cardiologyadverseevent.anticoagulant_bleeding_event_packet", "name": "Anticoagulant Bleeding Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.warfarin", "fda.medwatch", "dailymed.labels"], "one": "Route anticoagulant bleeding events with drug/source scope, severity caveat, FDA reporting context, and cardiology/pharmacist receipt.", "problem": "Agents need anticoagulant, bleeding, severity, and reviewer receipts before routing safety follow-up.", "receipts": ["patient_ref", "anticoagulant_ref", "bleeding_event_scope", "review_status", "decision"]},
    {"id": "cardiologyadverseevent.antiarrhythmic_adverse_event_packet", "name": "Antiarrhythmic Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.atrial_fibrillation", "fda.medwatch", "dailymed.labels"], "one": "Route antiarrhythmic adverse events with rhythm/drug source scope, severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need rhythm-medication and adverse-event receipts before routing antiarrhythmic safety follow-up.", "receipts": ["patient_ref", "antiarrhythmic_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "cardiologyadverseevent.cardiac_device_medication_event_packet", "name": "Cardiac Device Medication Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medical_devices", "fda.medwatch", "dailymed.labels"], "one": "Route cardiac device plus medication events with device/drug source scope, severity caveat, cardiology review, and receipt.", "problem": "Agents need device, medication, and safety-event receipts before routing combined cardiac follow-up.", "receipts": ["patient_ref", "cardiac_device_ref", "event_scope", "review_status", "decision"]},
    {"id": "cardiologybenefits.cardiac_rehab_medication_benefit_packet", "name": "Cardiac Rehab Medication Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.cardiac_rehab", "medicare.cardiovascular_screenings", "healthcaregov.essential_health_benefits"], "one": "Prepare cardiac rehab medication benefit packets with service/source scope, eligibility caveat, medication support context, and receipt.", "problem": "Agents need benefit and service-scope receipts before explaining cardiac rehab or medication-support coverage.", "receipts": ["patient_ref", "benefit_ref", "service_scope", "coverage_status", "decision"]},
    {"id": "cardiologyauth.anticoagulant_prior_authorization_packet", "name": "Anticoagulant Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "dailymed.labels"], "one": "Prepare anticoagulant prior-authorizations with drug/source scope, indication evidence, payer caveat, and receipt.", "problem": "Agents need drug, evidence, and payer receipts before routing anticoagulant authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "cardiologyrecall.cardiac_drug_device_recall_notice_packet", "name": "Cardiac Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare cardiac drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and review receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending cardiac recall notices.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Cardiac medication history, heart-failure reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke prevention, or hypertension follow-up completed without patient/source scope, cardiac-condition caveat, medication/lab boundary, cardiology/pharmacist review, and receipt", "url": URLS["nhlbi.atrial_fibrillation"], "reason": "Cardiology pharmacy workflows can affect stroke prevention, heart failure, arrhythmia control, blood pressure, renal/electrolyte status, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use cardiac medication history, heart-failure reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke prevention, and hypertension therapy packets."},
    {"item": "Warfarin INR monitoring, DOAC adherence, dual antiplatelet therapy, periprocedural anticoagulation, bleeding escalation, or thromboembolism symptom escalation completed without anticoagulant/source scope, lab/procedure/symptom caveat, urgent boundary, reviewer, and receipt", "url": URLS["medlineplus.warfarin"], "reason": "Anticoagulation workflows can create bleeding, clotting, stroke, procedure, and medication-adherence safety risk when source and review boundaries are weak.", "risk": "unsafe", "safe_alternative": "Use warfarin INR, DOAC adherence, dual antiplatelet, periprocedural handoff, bleeding escalation, and thromboembolism escalation packets."},
    {"item": "Pacemaker, ICD, stent, heart-valve, home BP monitor, anticoagulant dispensing, or cardiac medication storage/expiry workflow completed without device/product/source scope, compatibility or safety caveat, education, reviewer, and receipt", "url": URLS["fda.medical_devices"], "reason": "Cardiac device and dispensing workflows combine implanted devices, antithrombotic therapy, device data, storage, education, and safety boundaries.", "risk": "privacy", "safe_alternative": "Use pacemaker handoff, ICD handoff, stent antiplatelet, heart-valve anticoagulation, anticoagulant dispense education, storage/expiry, and home BP monitor packets."},
    {"item": "Anticoagulant bleeding event, antiarrhythmic adverse event, cardiac device-medication event, cardiac drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, cardiology/pharmacist review, and receipt", "url": URLS["fda.medwatch"], "reason": "Cardiology adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use anticoagulant bleeding, antiarrhythmic adverse event, cardiac device-medication event, and cardiac drug/device recall notice packets."},
    {"item": "Cardiac rehab medication benefit, cardiovascular screening benefit, anticoagulant prior authorization, cardiac device benefit explanation, or patient message completed without payer/source context, service/product/device scope, clinical evidence, financial consent, authorized recipient, and receipt", "url": URLS["medicare.cardiac_rehab"], "reason": "Cardiology benefits and authorizations vary by payer, service, device, medication, clinical evidence, facility, and authorized recipient.", "risk": "financial", "safe_alternative": "Use cardiac rehab medication benefit and anticoagulant prior-authorization packets with payer, evidence, consent, and receipt fields."},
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
    marker = "## Batch 124 - Cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NHLBI atrial fibrillation, heart failure, coronary heart disease, high blood pressure; MedlinePlus stroke, warfarin, and drug information; DailyMed, RxNorm, FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, recall instructions; Medicare cardiac rehabilitation, cardiovascular screenings and DME; HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["cardiology pharmacy medication history heart failure diuretic antiarrhythmic AF stroke prevention and hypertension workflow", "anticoagulation warfarin INR DOAC antiplatelet periprocedural bleeding and thromboembolism workflow", "cardiac device pacemaker ICD stent valve BP monitor and medication handoff workflow", "cardiac dispensing anticoagulant education medication storage expiry and home monitor workflow", "cardiology benefit authorization adverse-event drug-device recall and patient notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["cardiac medication history endpoint", "warfarin INR monitoring endpoint", "anticoagulant bleeding escalation endpoint", "cardiac device medication event endpoint", "cardiac drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["cardiology pharmacy review worker", "anticoagulation monitoring worker", "cardiac device medication handoff worker", "cardiology authorization worker", "cardiac adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["heart failure medication reviewer", "warfarin INR reviewer", "anticoagulant bleeding escalation reviewer", "cardiac device medication reviewer", "cardiology benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["cardiology pharmacy MCP tool", "anticoagulation monitoring MCP tool", "cardiac device handoff MCP tool", "cardiology authorization MCP tool", "cardiac recall notice MCP tool"])
    write_json(ROOT / "catalog" / "cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.cardiology_pharmacy_anticoagulation_cardiac_device_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Cardiology Pharmacy, Anticoagulation Medications, Cardiac Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 124 completed: `{NOW}`

This slice adds cardiac medication history, heart-failure medication
reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke-prevention
support, hypertension therapy follow-up, warfarin INR monitoring, DOAC
adherence, dual antiplatelet therapy, periprocedural anticoagulation handoffs,
bleeding-risk escalation, thromboembolism symptom escalation, pacemaker and ICD
medication handoffs, cardiac stent antiplatelet support, heart-valve
anticoagulation, anticoagulant dispense education, cardiac medication
storage/expiry, home BP monitor medication receipts, anticoagulant bleeding
events, antiarrhythmic adverse events, cardiac device-medication events, cardiac
rehab medication benefits, anticoagulant prior authorization, and cardiac
drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Cardiology pharmacy workflows need cardiac condition, medication, lab,
  symptom, stroke-risk, blood-pressure, and cardiology/pharmacist review
  receipts.
- Anticoagulation workflows need indication, INR/lab, procedure, missed-dose,
  bleeding, thromboembolism, urgent escalation, and message receipts.
- Cardiac device workflows need pacemaker, ICD, stent, valve, home-use monitor,
  device/source, antithrombotic, and care-team handoff receipts.
- Cardiology adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Cardiology benefit and authorization workflows need payer/source, service,
  medication/device, clinical evidence, financial-consent, and authorization
  receipts.

## Honest Gaps

- No package was installed and no NHLBI, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, cardiology EHR, anticoagulation clinic system, cardiac
  device system, pharmacy system, payer portal, authorization platform, device
  inventory system, monitoring platform, messaging platform, or production
  cardiology/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any cardiology pharmacy, anticoagulation,
  cardiac device, authorization, dispensing, adverse-event, messaging, recall,
  or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 124 Expansion"
    text = path.read_text() if path.exists() else "# Cardiology Pharmacy / Anticoagulation / Cardiac Device Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Cardiology pharmacy: cardiac medication history, heart-failure medication
  reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke
  prevention, and hypertension follow-up.
- Anticoagulation pharmacy: warfarin INR monitoring, DOAC adherence, dual
  antiplatelet therapy, periprocedural handoffs, bleeding escalation, and
  thromboembolism symptom escalation.
- Cardiac device and dispensing: pacemaker/ICD medication handoffs, stent
  antiplatelets, heart-valve anticoagulation, anticoagulant dispense education,
  cardiac medication storage/expiry, and home BP monitor receipts.
- Benefits, authorization, adverse event, and recall: anticoagulant adverse
  events, antiarrhythmic events, cardiac device-medication events, cardiac rehab
  medication benefits, anticoagulant prior authorization, and cardiac drug/device
  recall notices.

Representative Batch 124 action IDs:

{action_ids}

Primary Batch 124 report:

```text
/home/username/code_projects/common-capability-actions/reports/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 124 added cardiology pharmacy, anticoagulation medication, cardiac-device
benefit, prior authorization, dispensing, adverse-event, and recall workflow
actions. High-fit additions include cardiac medication history, heart-failure
medication reconciliation, diuretic monitoring, antiarrhythmic review, AF
stroke-prevention support, hypertension follow-up, warfarin INR monitoring, DOAC
adherence, antiplatelet therapy, periprocedural anticoagulation handoffs,
bleeding escalation, thromboembolism escalation, pacemaker/ICD handoffs, stent
antiplatelet support, heart-valve anticoagulation, anticoagulant dispense
education, adverse-event packets, cardiac rehab medication benefits, prior
authorization, and cardiac drug/device recall notices.

Strategic finding:

Teleon should treat cardiology pharmacy and anticoagulation support as patient,
cardiac condition, medication, lab/INR, procedure, cardiac device, product,
benefit, authorization, adverse-event, recall, authorized-recipient, and
cardiology/pharmacist-review receipt work. Agents need source, medication,
product/device, payer, reviewer, urgency, and message receipts before
summarizing, messaging, authorizing, dispensing, notifying, or closing these
workflows.

No packages were installed. No NHLBI, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, cardiology EHR, anticoagulation clinic system, cardiac device system,
pharmacy system, payer portal, authorization platform, device inventory system,
monitoring platform, messaging platform, or production cardiology/pharmacy
system was used by this batch.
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
        "NHLBI atrial fibrillation, heart failure, coronary heart disease and high blood pressure; MedlinePlus stroke, warfarin and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, device recalls and recall instructions; Medicare cardiac rehabilitation, cardiovascular screenings and DME; HealthCare.gov/CMS essential health benefits; HHS HIPAA; and Twilio sources",
        "Cardiology pharmacy and anticoagulation workflows covering cardiac medication history, heart-failure reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke prevention, hypertension therapy, warfarin INR monitoring, DOAC adherence, dual antiplatelet therapy, periprocedural handoffs, bleeding escalation, and thromboembolism escalation",
        "Cardiac device, dispensing, benefits, authorization, adverse-event, and recall workflows covering pacemaker/ICD medication handoffs, stent antiplatelets, heart-valve anticoagulation, anticoagulant dispense education, medication storage/expiry, home BP monitor receipts, adverse events, cardiac rehab benefits, prior authorization, and drug/device recall notices",
    ]
    state["batch_124"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_124"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 124 - Cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Cardiology pharmacy workflows need cardiac condition, medication, lab,
  symptom, stroke-risk, blood-pressure, and cardiology/pharmacist review
  receipts.
- Anticoagulation workflows need indication, INR/lab, procedure, missed-dose,
  bleeding, thromboembolism, urgent escalation, and message receipts.
- Cardiac device workflows need pacemaker, ICD, stent, valve, home-use monitor,
  device/source, antithrombotic, and care-team handoff receipts.
- Cardiology adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Cardiology benefit and authorization workflows need payer/source, service,
  medication/device, clinical evidence, financial-consent, and authorization
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NHLBI, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container, cardiology
  EHR, anticoagulation clinic system, cardiac device system, pharmacy system,
  payer portal, authorization platform, device inventory system, monitoring
  platform, messaging platform, or production cardiology/pharmacy system was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 124" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 124

Completed cardiology pharmacy, anticoagulation medications, cardiac device
benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit cardiology pharmacy, anticoagulation, cardiac device benefits,
authorization, dispensing, adverse-event, and recall candidates:

- `cardiologypharmacy.cardiac_medication_history_packet`
- `cardiologypharmacy.heart_failure_diuretic_monitoring_packet`
- `cardiologypharmacy.atrial_fibrillation_stroke_prevention_packet`
- `anticoagulationpharmacy.warfarin_inr_monitoring_packet`
- `anticoagulationpharmacy.periprocedural_anticoagulation_handoff_packet`
- `anticoagulationpharmacy.bleeding_risk_escalation_packet`
- `cardiacdevice.cardiac_stent_antiplatelet_packet`
- `cardiologyadverseevent.anticoagulant_bleeding_event_packet`
- `cardiologyauth.anticoagulant_prior_authorization_packet`
- `cardiologyrecall.cardiac_drug_device_recall_notice_packet`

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
