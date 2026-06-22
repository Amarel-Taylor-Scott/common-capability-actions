#!/usr/bin/env python3
"""Append Batch 125 endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 125
SLICE = "endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("niddk.diabetes_overview", "NIDDK Diabetes Overview", "https://www.niddk.nih.gov/health-information/diabetes/overview", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for diabetes overview and management."),
    ("niddk.insulin_medicines_treatments", "NIDDK Insulin, Medicines, And Other Diabetes Treatments", "https://www.niddk.nih.gov/health-information/diabetes/overview/insulin-medicines-treatments", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for insulin, diabetes medicines, and diabetes treatments."),
    ("niddk.continuous_glucose_monitoring", "NIDDK Continuous Glucose Monitoring", "https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/continuous-glucose-monitoring", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for continuous glucose monitoring."),
    ("niddk.artificial_pancreas", "NIDDK Artificial Pancreas", "https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/artificial-pancreas", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for automated insulin-delivery and artificial pancreas systems."),
    ("cdc.diabetes_living_with", "CDC Living With Diabetes", "https://www.cdc.gov/diabetes/living-with/index.html", "CDC", "Official CDC context for diabetes self-care, monitoring, medicines, and DSMES."),
    ("medlineplus.insulin_human", "MedlinePlus Insulin Human Injection", "https://medlineplus.gov/druginfo/meds/a682611.html", "National Library of Medicine", "Official MedlinePlus insulin drug information."),
    ("medlineplus.metformin", "MedlinePlus Metformin", "https://medlineplus.gov/druginfo/meds/a696005.html", "National Library of Medicine", "Official MedlinePlus metformin drug information."),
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
    ("fda.unauthorized_glucose_wearables", "FDA Safety Communication On Unauthorized Glucose Smartwatches And Rings", "https://www.fda.gov/medical-devices/safety-communications/do-not-use-smartwatches-or-smart-rings-measure-blood-glucose-levels-fda-safety-communication", "FDA", "Official FDA safety communication for unauthorized glucose-measuring wearables."),
    ("medicare.continuous_glucose_monitors", "Medicare Continuous Glucose Monitors", "https://www.medicare.gov/coverage/continuous-glucose-monitors", "Medicare.gov", "Official Medicare context for CGM coverage."),
    ("medicare.diabetes_self_management_training", "Medicare Diabetes Self-Management Training", "https://www.medicare.gov/coverage/diabetes-self-management-training", "Medicare.gov", "Official Medicare context for diabetes self-management training coverage."),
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
        "deterministic_first_path": str(spec.get("det", "collect_endocrinology_diabetes_medication_cgm_pump_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_endocrinology_diabetes_medication_cgm_pump_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_diabetes_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_diabetes_medication_device_supply_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_diabetes_medication_device_supply_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_endocrinology_diabetes_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_endocrinology_diabetes_medication_cgm_pump_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_endocrinology_diabetes_medication_cgm_pump_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_diabetes_medication_device_supply_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_endocrinology_diabetes_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_diabetes_medication_device_supply_benefit_authorization_recall_ref",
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
    {"id": "endocrinologypharmacy.diabetes_medication_history_packet", "name": "Diabetes Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.diabetes_overview", "niddk.insulin_medicines_treatments", "hhs.hipaa_privacy_rule"], "one": "Prepare diabetes medication-history packets with active medication scope, diabetes type caveat, care-team review, and receipt.", "problem": "Agents need medication, condition, and diabetes-care review receipts before routing diabetes medication workflows.", "receipts": ["patient_ref", "diabetes_type_scope", "medication_scope", "review_status", "decision"]},
    {"id": "endocrinologypharmacy.insulin_regimen_reconciliation_packet", "name": "Insulin Regimen Reconciliation Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.insulin_medicines_treatments", "medlineplus.insulin_human", "dailymed.labels"], "one": "Reconcile insulin regimens with product/source scope, basal/bolus caveat, hypoglycemia boundary, pharmacist review, and receipt.", "problem": "Agents need insulin-product and regimen receipts before summarizing or routing insulin support.", "receipts": ["patient_ref", "insulin_ref", "regimen_scope", "review_status", "decision"]},
    {"id": "endocrinologypharmacy.noninsulin_medication_review_packet", "name": "Noninsulin Diabetes Medication Review Packet", "cat": "healthcare_admin", "score": 49, "sources": ["niddk.insulin_medicines_treatments", "medlineplus.metformin", "dailymed.labels"], "one": "Review noninsulin diabetes medications with indication/source scope, contraindication caveat, pharmacist review, and receipt.", "problem": "Agents need noninsulin drug and reviewer receipts before routing diabetes medication changes or questions.", "receipts": ["patient_ref", "noninsulin_medication_ref", "indication_scope", "review_status", "decision"]},
    {"id": "endocrinologypharmacy.hypoglycemia_risk_escalation_packet", "name": "Hypoglycemia Risk Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.insulin_medicines_treatments", "medlineplus.insulin_human", "twilio.messaging_compliance"], "one": "Escalate hypoglycemia risk with glucose/source scope, medication context, urgent caveat, authorized message, and receipt.", "problem": "Agents need glucose, medication, urgency, and authorized-message receipts before routing low-glucose follow-up.", "receipts": ["patient_ref", "glucose_event_ref", "medication_scope", "escalation_status", "decision"]},
    {"id": "endocrinologypharmacy.hyperglycemia_ketone_escalation_packet", "name": "Hyperglycemia Ketone Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.diabetes_overview", "cdc.diabetes_living_with", "twilio.messaging_compliance"], "one": "Escalate hyperglycemia or ketone concerns with symptom/source scope, urgent caveat, care-team recipient, and receipt.", "problem": "Agents need symptom, glucose, ketone, urgency, and care-team receipts before routing high-glucose follow-up.", "receipts": ["patient_ref", "hyperglycemia_ref", "ketone_scope", "escalation_status", "decision"]},
    {"id": "diabetespharmacy.insulin_titration_handoff_packet", "name": "Insulin Titration Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.insulin_medicines_treatments", "niddk.continuous_glucose_monitoring", "hhs.hipaa_privacy_rule"], "one": "Prepare insulin titration handoffs with glucose/source scope, dose-change caveat, clinician reviewer, and receipt.", "problem": "Agents need glucose evidence and reviewer receipts before routing insulin titration handoffs.", "receipts": ["patient_ref", "insulin_ref", "glucose_scope", "review_status", "decision"]},
    {"id": "diabetespharmacy.missed_insulin_dose_followup_packet", "name": "Missed Insulin Dose Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.insulin_human", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route missed-insulin follow-up with dose/source scope, high/low glucose caveat, authorized message, and receipt.", "problem": "Agents need dose, glucose, product, and message receipts before contacting patients about missed insulin.", "receipts": ["patient_ref", "insulin_ref", "dose_scope", "message_status", "decision"]},
    {"id": "diabetespharmacy.metformin_tolerability_packet", "name": "Metformin Tolerability Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.metformin", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Track metformin tolerability with symptom/source scope, medication caveat, pharmacist review, and receipt.", "problem": "Agents need symptom and medication receipts before routing metformin tolerability questions.", "receipts": ["patient_ref", "metformin_ref", "symptom_scope", "review_status", "decision"]},
    {"id": "diabetespharmacy.glp1_adherence_packet", "name": "GLP-1 Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.insulin_medicines_treatments", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route GLP-1 adherence packets with product/source scope, missed-dose caveat, authorized message, and pharmacist review receipt.", "problem": "Agents need diabetes drug, product, schedule, and message receipts before GLP-1 adherence outreach.", "receipts": ["patient_ref", "glp1_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "diabetespharmacy.sulfonylurea_hypoglycemia_packet", "name": "Sulfonylurea Hypoglycemia Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.insulin_medicines_treatments", "dailymed.labels", "fda.medwatch"], "one": "Route sulfonylurea hypoglycemia packets with drug/source scope, glucose-event caveat, pharmacist review, and receipt.", "problem": "Agents need drug and low-glucose receipts before routing sulfonylurea safety follow-up.", "receipts": ["patient_ref", "sulfonylurea_ref", "hypoglycemia_scope", "review_status", "decision"]},
    {"id": "diabetespharmacy.sick_day_medication_handoff_packet", "name": "Sick-Day Diabetes Medication Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["niddk.insulin_medicines_treatments", "cdc.diabetes_living_with", "hhs.hipaa_privacy_rule"], "one": "Prepare sick-day diabetes medication handoffs with illness/source scope, medication caveat, care-team recipient, and receipt.", "problem": "Agents need illness, medication, and care-team receipts before routing sick-day diabetes support.", "receipts": ["patient_ref", "illness_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "cgm.sensor_start_training_packet", "name": "CGM Sensor Start Training Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.continuous_glucose_monitoring", "medicare.continuous_glucose_monitors", "hhs.hipaa_privacy_rule"], "one": "Coordinate CGM sensor-start training with device/source scope, insertion education, caregiver boundary, and receipt.", "problem": "Agents need CGM device, training, and caregiver receipts before routing sensor-start workflows.", "receipts": ["patient_ref", "cgm_device_ref", "training_scope", "caregiver_status", "decision"]},
    {"id": "cgm.alert_setting_review_packet", "name": "CGM Alert Setting Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.continuous_glucose_monitoring", "fda.unauthorized_glucose_wearables", "twilio.messaging_compliance"], "one": "Review CGM alert settings with device/source scope, urgent-alert caveat, authorized recipient, and receipt.", "problem": "Agents need CGM alert and authorized-recipient receipts before routing safety-alert changes or messages.", "receipts": ["patient_ref", "cgm_alert_ref", "alert_scope", "recipient_status", "decision"]},
    {"id": "cgm.data_upload_review_packet", "name": "CGM Data Upload Review Packet", "cat": "data_validation", "score": 49, "sources": ["niddk.continuous_glucose_monitoring", "hhs.hipaa_security_rule", "hhs.hipaa_privacy_rule"], "one": "Validate CGM data-upload packets with source scope, date range, privacy boundary, reviewer, and receipt.", "problem": "Agents need data-range and privacy receipts before summarizing CGM uploads.", "receipts": ["patient_ref", "cgm_upload_ref", "date_range_scope", "privacy_status", "decision"]},
    {"id": "cgm.sensor_supply_reorder_packet", "name": "CGM Sensor Supply Reorder Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.continuous_glucose_monitors", "healthcaregov.prior_authorization", "cms.ehb"], "one": "Prepare CGM sensor reorder packets with device/supply scope, payer caveat, prescription status, and receipt.", "problem": "Agents need supply, payer, and authorization receipts before routing CGM sensor reorders.", "receipts": ["patient_ref", "cgm_supply_ref", "payer_scope", "authorization_status", "decision"]},
    {"id": "insulinpump.infusion_set_change_packet", "name": "Insulin Pump Infusion Set Change Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.artificial_pancreas", "niddk.insulin_medicines_treatments", "hhs.hipaa_privacy_rule"], "one": "Coordinate infusion-set changes with pump/source scope, site-change caveat, care-team review, and receipt.", "problem": "Agents need pump, infusion-set, and reviewer receipts before routing pump-maintenance workflows.", "receipts": ["patient_ref", "pump_ref", "infusion_set_scope", "review_status", "decision"]},
    {"id": "insulinpump.automated_insulin_delivery_handoff_packet", "name": "Automated Insulin Delivery Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.artificial_pancreas", "niddk.continuous_glucose_monitoring", "fda.medical_devices"], "one": "Prepare automated-insulin-delivery handoffs with pump/CGM/source scope, algorithm caveat, clinician reviewer, and receipt.", "problem": "Agents need pump, CGM, algorithm, and clinician receipts before routing automated insulin-delivery support.", "receipts": ["patient_ref", "aid_system_ref", "device_scope", "review_status", "decision"]},
    {"id": "diabetesdispensing.insulin_cold_chain_storage_packet", "name": "Insulin Cold Chain Storage Packet", "cat": "security_compliance", "score": 49, "sources": ["medlineplus.insulin_human", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Check insulin storage and cold-chain packets with product/source scope, temperature caveat, quarantine owner, and receipt.", "problem": "Agents need insulin storage, temperature, and quarantine receipts before routing dispensing or inventory follow-up.", "receipts": ["clinic_ref", "insulin_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "diabetesdispensing.test_strip_lancet_supply_packet", "name": "Test Strip Lancet Supply Packet", "cat": "finance_accounting", "score": 48, "sources": ["niddk.diabetes_overview", "medicare.continuous_glucose_monitors", "healthcaregov.prior_authorization"], "one": "Prepare test-strip and lancet supply packets with monitoring/source scope, payer caveat, quantity limit, and receipt.", "problem": "Agents need monitoring-supply and payer receipts before routing test-strip or lancet refill tasks.", "receipts": ["patient_ref", "monitoring_supply_ref", "quantity_scope", "coverage_status", "decision"]},
    {"id": "diabetesdispensing.glucagon_dispense_education_packet", "name": "Glucagon Dispense Education Packet", "cat": "healthcare_admin", "score": 48, "sources": ["niddk.insulin_medicines_treatments", "dailymed.labels", "fda.medication_guides"], "one": "Track glucagon dispensing and education with product/source scope, caregiver education boundary, and receipt.", "problem": "Agents need product and education receipts before routing glucagon dispense follow-up.", "receipts": ["patient_ref", "glucagon_ref", "education_scope", "caregiver_status", "decision"]},
    {"id": "diabetesbenefits.cgm_dme_benefit_packet", "name": "CGM DME Benefit Packet", "cat": "finance_accounting", "score": 50, "sources": ["medicare.continuous_glucose_monitors", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare CGM DME benefit packets with eligibility/source scope, prescription caveat, supplier assignment, and receipt.", "problem": "Agents need CGM benefit, supplier, and payer receipts before explaining or routing DME coverage tasks.", "receipts": ["patient_ref", "benefit_ref", "device_scope", "coverage_status", "decision"]},
    {"id": "diabetesbenefits.dsmes_referral_benefit_packet", "name": "DSMES Referral Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.diabetes_self_management_training", "cdc.diabetes_living_with", "hhs.hipaa_privacy_rule"], "one": "Prepare DSMES referral benefit packets with diagnosis/source scope, provider order caveat, hours/coverage boundary, and receipt.", "problem": "Agents need diabetes education benefit and referral receipts before routing DSMES support.", "receipts": ["patient_ref", "dsmes_ref", "benefit_scope", "coverage_status", "decision"]},
    {"id": "diabetesauth.glp1_prior_authorization_packet", "name": "GLP-1 Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "cms.ehb"], "one": "Prepare GLP-1 prior-authorization packets with drug/source scope, indication evidence, payer caveat, and receipt.", "problem": "Agents need drug, evidence, and payer receipts before routing GLP-1 authorization requests.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "diabetesadverseevent.diabetes_drug_device_event_packet", "name": "Diabetes Drug Device Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medical_devices", "dailymed.labels"], "one": "Route diabetes drug/device events with product/source scope, glucose-severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need diabetes medication/device, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "diabetesrecall.diabetes_drug_device_recall_notice_packet", "name": "Diabetes Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare diabetes drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending diabetes recall notices.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Diabetes medication history, insulin reconciliation, noninsulin medication review, hypoglycemia escalation, hyperglycemia escalation, insulin titration, missed-dose follow-up, metformin tolerability, GLP-1 adherence, sulfonylurea hypoglycemia, or sick-day handoff completed without patient/source scope, diabetes-type caveat, glucose context, medication boundary, pharmacist or clinician review, and receipt", "url": URLS["niddk.insulin_medicines_treatments"], "reason": "Diabetes medication workflows can affect insulin dosing, hypoglycemia, hyperglycemia, adherence, sick-day safety, and care-team routing.", "risk": "unsafe", "safe_alternative": "Use diabetes medication history, insulin regimen reconciliation, noninsulin review, hypoglycemia/hyperglycemia escalation, insulin titration, missed-dose, metformin, GLP-1, sulfonylurea, and sick-day packets."},
    {"item": "CGM sensor start, alert setting, data upload, sensor reorder, insulin pump infusion-set change, or automated-insulin-delivery handoff completed without device/source scope, glucose-alert caveat, privacy boundary, clinician review, and receipt", "url": URLS["niddk.continuous_glucose_monitoring"], "reason": "CGM and pump workflows combine device data, alerts, supplies, algorithms, caregivers, urgent glucose events, and privacy boundaries.", "risk": "privacy", "safe_alternative": "Use CGM sensor-start, alert-setting, data-upload, sensor-reorder, infusion-set, and automated-insulin-delivery handoff packets."},
    {"item": "Insulin cold-chain storage, test strip/lancet supply, glucagon dispense education, CGM DME benefit, DSMES benefit, or GLP-1 prior authorization completed without product/supply/source scope, payer context, education boundary, financial consent, and receipt", "url": URLS["medicare.continuous_glucose_monitors"], "reason": "Diabetes dispensing, benefit, and authorization workflows vary by product, supplier, prescription, education, coverage, and payer rules.", "risk": "financial", "safe_alternative": "Use insulin cold-chain, monitoring-supply, glucagon education, CGM DME benefit, DSMES benefit, and GLP-1 authorization packets."},
    {"item": "Diabetes drug/device adverse-event or recall notice completed without FDA/source context, product or device match, affected patient match, severity caveat, authorized recipient, opt-out, care-team review, and receipt", "url": URLS["fda.medwatch"], "reason": "Diabetes adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use diabetes drug/device event and recall notice packets with FDA source and reviewer receipts."},
    {"item": "Glucose-monitoring claims from watches, rings, apps, or unverified devices treated as clinical source data without FDA authorization context, device source, clinician review, and receipt", "url": URLS["fda.unauthorized_glucose_wearables"], "reason": "Unauthorized glucose-measuring wearables can produce inaccurate glucose information and unsafe downstream medication decisions.", "risk": "unsafe", "safe_alternative": "Use FDA-authorized device source checks, CGM alert review, data-upload validation, and clinician-review receipts before acting on glucose data."},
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
    marker = "## Batch 125 - Endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDDK diabetes overview, diabetes medicines, CGM and artificial pancreas contexts; CDC living-with-diabetes context; MedlinePlus insulin and metformin; DailyMed, RxNorm, FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, device recall instructions and unauthorized glucose wearable safety communication; Medicare CGM and DSMES coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["endocrinology diabetes medication history insulin reconciliation hypoglycemia hyperglycemia and sick-day workflow", "diabetes pharmacy insulin titration missed dose metformin GLP-1 sulfonylurea and adherence workflow", "CGM sensor training alert setting data upload supply reorder and glucose device workflow", "insulin pump infusion set automated insulin delivery and diabetes device handoff workflow", "diabetes dispensing benefit authorization adverse-event and recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["diabetes medication history endpoint", "hypoglycemia escalation endpoint", "CGM alert review endpoint", "CGM DME benefit endpoint", "diabetes drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["endocrinology pharmacy review worker", "diabetes glucose event escalation worker", "CGM data validation worker", "insulin pump handoff worker", "diabetes benefit authorization recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["diabetes medication reviewer", "insulin regimen reviewer", "hypoglycemia escalation reviewer", "CGM alert reviewer", "diabetes benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["endocrinology pharmacy MCP tool", "diabetes medication MCP tool", "CGM device MCP tool", "insulin pump MCP tool", "diabetes recall notice MCP tool"])
    write_json(ROOT / "catalog" / "endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.endocrinology_pharmacy_diabetes_medications_cgm_pump_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Endocrinology Pharmacy, Diabetes Medications, CGM And Pump Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 125 completed: `{NOW}`

This slice adds diabetes medication history, insulin reconciliation, noninsulin
medication review, hypoglycemia and hyperglycemia escalation, insulin titration,
missed-dose follow-up, metformin tolerability, GLP-1 adherence, sulfonylurea
hypoglycemia, sick-day medication handoffs, CGM training, alerts, uploads and
supply reorders, insulin pump infusion-set and automated-delivery handoffs,
insulin cold-chain storage, monitoring-supply dispensing, glucagon education,
CGM DME benefits, DSMES benefits, GLP-1 prior authorization, diabetes
drug/device adverse-event packets, and diabetes drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Diabetes medication workflows need patient, diabetes type, medication,
  glucose event, insulin product, care-team review, and message receipts.
- CGM and insulin pump workflows need device, data range, alert, caregiver,
  prescription, supplier, privacy, and clinician-review receipts.
- Diabetes dispensing workflows need insulin storage, monitoring supply,
  product, education, quantity, payer, and authorized-recipient receipts.
- Diabetes benefits and authorization workflows need payer/source, DME,
  DSMES, drug, indication evidence, supplier, provider order, and financial
  consent receipts.
- Diabetes adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, glucose-severity caveat, authorized recipient,
  opt-out, and clinician/pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIDDK, CDC, MedlinePlus, DailyMed, RxNorm,
  FDA, Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, endocrinology EHR, pharmacy system, CGM platform,
  insulin pump platform, payer portal, authorization platform, device inventory
  system, messaging platform, or production diabetes-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any endocrinology pharmacy, diabetes
  medication, CGM, pump, benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 125 Expansion"
    text = path.read_text() if path.exists() else "# Endocrinology Pharmacy / Diabetes Medications / CGM / Pump Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Endocrinology pharmacy: diabetes medication history, insulin regimen
  reconciliation, noninsulin diabetes medication review, hypoglycemia
  escalation, and hyperglycemia/ketone escalation.
- Diabetes pharmacy: insulin titration handoffs, missed-insulin follow-up,
  metformin tolerability, GLP-1 adherence, sulfonylurea hypoglycemia, and
  sick-day medication handoffs.
- CGM and pump operations: CGM sensor training, alert review, data upload
  review, supply reorder, pump infusion-set change, and automated-insulin
  delivery handoffs.
- Dispensing, benefits, authorization, adverse event, and recall: insulin
  storage, monitoring supplies, glucagon education, CGM DME benefits, DSMES
  benefits, GLP-1 authorization, diabetes drug/device events, and recall
  notices.

Representative Batch 125 action IDs:

{action_ids}

Primary Batch 125 report:

```text
/home/username/code_projects/common-capability-actions/reports/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 125 added endocrinology pharmacy, diabetes medication, CGM and insulin
pump benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include diabetes medication history,
insulin regimen reconciliation, noninsulin medication review, hypoglycemia and
hyperglycemia escalation, insulin titration handoffs, missed-insulin follow-up,
metformin tolerability, GLP-1 adherence, sulfonylurea hypoglycemia, sick-day
medication handoffs, CGM sensor training, alert review, data-upload review,
sensor supply reorders, pump infusion-set changes, automated insulin-delivery
handoffs, insulin storage, monitoring supplies, glucagon education, CGM DME
benefits, DSMES benefits, GLP-1 prior authorization, diabetes drug/device
events, and recall notices.

Strategic finding:

Teleon should treat endocrinology pharmacy and diabetes-device support as
patient, diabetes type, medication, glucose event, CGM, pump, supply, benefit,
authorization, adverse-event, recall, authorized-recipient, and
clinician/pharmacist-review receipt work. Agents need source, product/device,
data-range, payer, reviewer, urgency, and message receipts before summarizing,
messaging, authorizing, dispensing, notifying, or closing these workflows.

No packages were installed. No NIDDK, CDC, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, endocrinology EHR, pharmacy system, CGM platform, insulin pump
platform, payer portal, authorization platform, device inventory system,
messaging platform, or production diabetes-care system was used by this batch.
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
        "NIDDK diabetes overview, insulin medicines, continuous glucose monitoring and artificial pancreas; CDC living-with-diabetes; MedlinePlus insulin and metformin; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, device recalls, recall instructions and unauthorized glucose wearable safety communication; Medicare CGM and DSMES; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Endocrinology pharmacy and diabetes medication workflows covering medication history, insulin reconciliation, noninsulin review, hypoglycemia and hyperglycemia escalation, insulin titration, missed-dose follow-up, metformin tolerability, GLP-1 adherence, sulfonylurea hypoglycemia, and sick-day handoffs",
        "CGM, pump, dispensing, benefit, authorization, adverse-event, and recall workflows covering sensor training, alerts, uploads, reorders, infusion sets, automated insulin delivery, insulin cold chain, monitoring supplies, glucagon education, CGM DME, DSMES, GLP-1 authorization, drug/device events, and recall notices",
    ]
    state["batch_125"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_125"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 125 - Endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Diabetes medication workflows need patient, diabetes type, medication,
  glucose event, insulin product, care-team review, and message receipts.
- CGM and insulin pump workflows need device, data range, alert, caregiver,
  prescription, supplier, privacy, and clinician-review receipts.
- Diabetes dispensing workflows need insulin storage, monitoring supply,
  product, education, quantity, payer, and authorized-recipient receipts.
- Diabetes benefits and authorization workflows need payer/source, DME, DSMES,
  drug, indication evidence, supplier, provider order, and financial-consent
  receipts.
- Diabetes adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, glucose-severity caveat, authorized recipient,
  opt-out, and clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDDK, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  endocrinology EHR, pharmacy system, CGM platform, insulin pump platform, payer
  portal, authorization platform, device inventory system, messaging platform,
  or production diabetes-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 125" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 125

Completed endocrinology pharmacy, diabetes medications, CGM and pump benefits,
authorization, dispensing, adverse-event, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit endocrinology pharmacy, diabetes medication, CGM, pump benefit,
authorization, dispensing, adverse-event, and recall candidates:

- `endocrinologypharmacy.diabetes_medication_history_packet`
- `endocrinologypharmacy.insulin_regimen_reconciliation_packet`
- `endocrinologypharmacy.hypoglycemia_risk_escalation_packet`
- `endocrinologypharmacy.hyperglycemia_ketone_escalation_packet`
- `diabetespharmacy.insulin_titration_handoff_packet`
- `diabetespharmacy.sick_day_medication_handoff_packet`
- `cgm.alert_setting_review_packet`
- `insulinpump.automated_insulin_delivery_handoff_packet`
- `diabetesbenefits.cgm_dme_benefit_packet`
- `diabetesrecall.diabetes_drug_device_recall_notice_packet`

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
