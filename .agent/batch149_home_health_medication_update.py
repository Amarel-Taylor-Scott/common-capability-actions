#!/usr/bin/env python3
"""Append Batch 149 home health medication management, nursing visit, DME, benefit, authorization, adverse-event, messaging, and recall actions."""

from __future__ import annotations

import argparse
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
BATCH = 149
SLICE = "home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "home-health-medication-management-nursing-visits-durable-medical-equipment-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "home-health-medication-management-nursing-visits-durable-medical-equipment-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "home-health-medication-management-nursing-visits-durable-medical-equipment-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.home_health_services", "Medicare Home Health Services", "https://www.medicare.gov/coverage/home-health-services", "Medicare.gov", "Official Medicare home health services coverage context."),
    ("cms.home_health_agencies", "CMS Home Health Agencies", "https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/home-health-agencies", "Centers for Medicare & Medicaid Services", "Official CMS home health agency quality, safety, oversight, and standards context."),
    ("cms.home_health_quality_reporting", "CMS Home Health Quality Reporting Program", "https://www.cms.gov/medicare/quality/home-health", "Centers for Medicare & Medicaid Services", "Official CMS home health quality reporting context."),
    ("cms.home_health_pps", "CMS Home Health PPS", "https://www.cms.gov/medicare/payment/prospective-payment-systems/home-health", "Centers for Medicare & Medicaid Services", "Official CMS home health prospective payment context."),
    ("medicare.durable_medical_equipment", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare durable medical equipment coverage context."),
    ("cms.medicare_coverage_database", "CMS Medicare Coverage Database", "https://www.cms.gov/medicare-coverage-database/", "Centers for Medicare & Medicaid Services", "Official CMS Medicare coverage database entry point."),
    ("medicare.home_infusion", "Medicare Home Infusion Therapy Services And Supplies", "https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies", "Medicare.gov", "Official Medicare home infusion therapy coverage context."),
    ("medicare.infusion_pumps", "Medicare Infusion Pumps And Supplies", "https://www.medicare.gov/coverage/infusion-pumps-supplies", "Medicare.gov", "Official Medicare infusion-pump and supply coverage context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("cdc.injection_safety_clinical_safety", "CDC Clinical Safety: Injection Safety", "https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html", "CDC", "Official CDC clinical injection-safety context."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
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
        "deterministic_first_path": "collect_home_health_medication_nursing_visit_dme_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_home_health_medication_nursing_visit_dme_benefit_authorization_adverse_event_message_or_recall_decision_to_home_health_nurse_pharmacist_prescriber_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_home_health_episode_medication_visit_dme_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_device_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_home_health_episode_medication_visit_dme_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_home_health_medication_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_home_health_medication_nursing_visit_dme_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_home_health_medication_nursing_visit_dme_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_home_health_medication_benefit_device_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_home_health_medication_nursing_visit_dme_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_home_health_episode_medication_visit_dme_benefit_authorization_message_recall_ref",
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
    {"id": "homehealth.start_of_care_medication_reconciliation_packet", "name": "Home Health Start-Of-Care Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.home_health_services", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Prepare home health start-of-care medication reconciliation with referral/source scope, active medication list, discrepancies, and nurse/pharmacist review receipt.", "problem": "Agents need episode, referral, medication-list, discrepancy, and reviewer receipts before routing home health medication work.", "receipts": ["patient_ref", "episode_ref", "referral_scope", "medication_list_scope", "discrepancy_scope", "review_status", "decision"]},
    {"id": "homehealth.plan_of_care_medication_order_packet", "name": "Home Health Plan-Of-Care Medication Order Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cms.home_health_agencies", "medicare.home_health_services", "dailymed.labels"], "one": "Route plan-of-care medication order packets with order/source scope, prescriber signature status, nursing frequency, and receipt.", "problem": "Agents need order, prescriber, nursing-frequency, and medication receipts before closing plan-of-care medication tasks.", "receipts": ["patient_ref", "plan_of_care_ref", "medication_order_scope", "prescriber_signature_status", "nursing_frequency_scope", "decision"]},
    {"id": "homehealth.skilled_nursing_medication_teachback_packet", "name": "Skilled Nursing Medication Teach-Back Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.home_health_services", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare skilled nursing medication teach-back packets with medication/source scope, patient or caregiver role, comprehension status, and receipt.", "problem": "Agents need medication, caregiver, education, and teach-back receipts before closing home health medication education.", "receipts": ["patient_ref", "caregiver_ref", "medication_scope", "teach_back_status", "review_status", "decision"]},
    {"id": "homehealth.prn_medication_use_monitor_packet", "name": "PRN Medication Use Monitor Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "cdc.medication_safety"], "one": "Monitor PRN medication use with symptom/source scope, frequency, maximum-dose caveat, and nurse/pharmacist review receipt.", "problem": "Agents need symptom, frequency, max-dose, and reviewer receipts before routing PRN medication concerns.", "receipts": ["patient_ref", "medication_ref", "symptom_scope", "frequency_scope", "maximum_dose_scope", "review_status", "decision"]},
    {"id": "homehealth.high_risk_medication_fall_packet", "name": "Home Health High-Risk Medication Fall Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "medlineplus.drug_information", "cms.home_health_quality_reporting"], "one": "Route high-risk medication fall packets with medication/source scope, fall event or risk, home-safety caveat, and review receipt.", "problem": "Agents need high-risk medication, fall, home-safety, and reviewer receipts before routing fall-risk medication interventions.", "receipts": ["patient_ref", "fall_or_risk_ref", "medication_risk_scope", "home_safety_scope", "review_status", "decision"]},
    {"id": "homehealth.insulin_glucose_monitor_packet", "name": "Home Health Insulin Glucose Monitor Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medwatch"], "one": "Route home health insulin/glucose monitor packets with insulin/source scope, glucose trend caveat, hypoglycemia boundary, and receipt.", "problem": "Agents need insulin, glucose trend, hypoglycemia, and reviewer receipts before routing home health diabetes medication tasks.", "receipts": ["patient_ref", "insulin_ref", "glucose_trend_scope", "hypoglycemia_boundary", "review_status", "decision"]},
    {"id": "homehealth.anticoagulant_home_monitor_packet", "name": "Home Health Anticoagulant Monitor Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medwatch"], "one": "Route home anticoagulant monitoring packets with medication/source scope, lab or bleeding symptom caveat, dose, and review receipt.", "problem": "Agents need anticoagulant, lab/symptom, dose, and reviewer receipts before routing home anticoagulant concerns.", "receipts": ["patient_ref", "anticoagulant_ref", "lab_or_symptom_scope", "dose_scope", "review_status", "decision"]},
    {"id": "homehealth.wound_care_medication_supply_packet", "name": "Home Health Wound Medication Supply Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.home_health_services", "dailymed.labels", "fda.medical_devices"], "one": "Coordinate wound-care medication and supply packets with wound/source scope, dressing or topical medication, device/supply caveat, and receipt.", "problem": "Agents need wound, topical medication, supply, device, and reviewer receipts before routing wound-care medication supply work.", "receipts": ["patient_ref", "wound_ref", "topical_medication_scope", "supply_scope", "review_status", "decision"]},
    {"id": "homehealth.injection_training_packet", "name": "Home Health Injection Training Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.injection_safety_clinical_safety", "dailymed.labels", "medicare.home_health_services"], "one": "Prepare home injection training packets with medication/source scope, injection technique, sharps safety, caregiver role, and receipt.", "problem": "Agents need medication, injection-safety, caregiver, and reviewer receipts before closing home injection training.", "receipts": ["patient_ref", "medication_ref", "technique_scope", "sharps_safety_scope", "caregiver_status", "decision"]},
    {"id": "homehealth.medication_adherence_barrier_packet", "name": "Home Health Medication Adherence Barrier Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "medlineplus.drug_information", "twilio.messaging_compliance"], "one": "Route medication adherence-barrier packets with patient-stated barrier, medication/source scope, message boundary, and review receipt.", "problem": "Agents need barrier, medication, recipient, and reviewer receipts before routing home health adherence support.", "receipts": ["patient_ref", "medication_ref", "barrier_scope", "message_status", "review_status", "decision"]},
    {"id": "nursingvisit.medication_admin_observation_packet", "name": "Nursing Visit Medication Administration Observation Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.home_health_services", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Record nursing-visit medication administration observations with medication/source scope, observed technique, discrepancy, and receipt.", "problem": "Agents need observation, medication, technique, and discrepancy receipts before routing administration interventions.", "receipts": ["patient_ref", "visit_ref", "medication_scope", "observed_technique_scope", "discrepancy_status", "decision"]},
    {"id": "nursingvisit.missed_visit_medication_risk_packet", "name": "Missed Visit Medication Risk Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.home_health_services", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Coordinate missed nursing visits with medication-risk/source scope, reschedule urgency, authorized recipient, opt-out, and receipt.", "problem": "Agents need visit, medication-risk, recipient, and opt-out receipts before rescheduling home health medication visits.", "receipts": ["patient_ref", "visit_ref", "medication_risk_scope", "reschedule_urgency_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "nursingvisit.vital_sign_medication_escalation_packet", "name": "Vital Sign Medication Escalation Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.drug_reactions", "dailymed.labels", "medicare.home_health_services"], "one": "Route vital-sign medication escalations with medication/source scope, abnormal vital context, symptom caveat, and on-call receipt.", "problem": "Agents need abnormal vital, symptom, medication, and escalation receipts before routing home health medication concerns.", "receipts": ["patient_ref", "visit_ref", "medication_scope", "vital_sign_scope", "symptom_scope", "escalation_owner", "decision"]},
    {"id": "homehealthdme.oxygen_equipment_medication_safety_packet", "name": "Oxygen Equipment Medication Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["medicare.durable_medical_equipment", "fda.medical_devices", "medlineplus.drug_information"], "one": "Prepare oxygen equipment medication-safety packets with device/source scope, respiratory medication context, home-safety caveat, and receipt.", "problem": "Agents need oxygen device, respiratory medication, home-safety, and reviewer receipts before routing oxygen-related medication support.", "receipts": ["patient_ref", "oxygen_equipment_ref", "medication_scope", "home_safety_scope", "review_status", "decision"]},
    {"id": "homehealthdme.nebulizer_supply_medication_packet", "name": "Nebulizer Supply Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.durable_medical_equipment", "fda.medical_devices", "dailymed.labels"], "one": "Coordinate nebulizer supplies with medication/source scope, device status, supply quantity, cleaning caveat, and receipt.", "problem": "Agents need nebulizer device, medication, supply, and cleaning receipts before routing home respiratory medication support.", "receipts": ["patient_ref", "nebulizer_ref", "medication_scope", "supply_quantity_scope", "cleaning_scope", "decision"]},
    {"id": "homehealthdme.mobility_device_fall_medication_packet", "name": "Mobility Device Fall Medication Packet", "cat": "human_approval_review", "score": 48, "sources": ["medicare.durable_medical_equipment", "fda.medical_devices", "cdc.medication_safety"], "one": "Route mobility-device fall medication packets with device/source scope, fall-risk medications, home-safety caveat, and receipt.", "problem": "Agents need device, medication-risk, fall, and home-safety receipts before routing DME-linked fall interventions.", "receipts": ["patient_ref", "mobility_device_ref", "medication_risk_scope", "fall_risk_scope", "home_safety_scope", "decision"]},
    {"id": "homehealthbenefits.home_health_eligibility_plan_packet", "name": "Home Health Eligibility Plan Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.home_health_services", "cms.home_health_pps", "healthcaregov.prior_authorization"], "one": "Prepare home health eligibility and plan packets with episode/source scope, skilled need, homebound caveat, payer status, and receipt.", "problem": "Agents need episode, skilled-need, homebound, payer, and review receipts before routing home health benefit work.", "receipts": ["patient_ref", "episode_ref", "skilled_need_scope", "homebound_scope", "payer_status", "decision"]},
    {"id": "homehealthbenefits.dme_coverage_coordination_packet", "name": "Home Health DME Coverage Coordination Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.durable_medical_equipment", "cms.medicare_coverage_database", "healthcaregov.prior_authorization"], "one": "Prepare home health DME coverage packets with device/source scope, medical necessity evidence, supplier caveat, and payer receipt.", "problem": "Agents need device, evidence, supplier, and payer receipts before routing DME coverage work.", "receipts": ["patient_ref", "device_ref", "medical_necessity_scope", "supplier_scope", "payer_status", "decision"]},
    {"id": "homehealthauth.home_health_service_authorization_packet", "name": "Home Health Service Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.home_health_services", "cms.home_health_agencies"], "one": "Prepare home health service authorization packets with service/source scope, skilled need evidence, visit frequency, payer caveat, and receipt.", "problem": "Agents need service, evidence, visit-frequency, and payer receipts before routing home health authorizations.", "receipts": ["patient_ref", "authorization_ref", "service_scope", "visit_frequency_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "homehealthauth.dme_prior_authorization_packet", "name": "Home Health DME Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.durable_medical_equipment", "fda.medical_devices"], "one": "Prepare DME prior-authorization packets with device/source scope, medical necessity evidence, supplier status, and receipt.", "problem": "Agents need device, evidence, supplier, and payer receipts before routing DME prior authorization.", "receipts": ["patient_ref", "authorization_ref", "device_scope", "medical_necessity_scope", "supplier_status", "decision"]},
    {"id": "homehealthadverseevent.medication_error_home_visit_packet", "name": "Home Visit Medication Error Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medication_errors", "fda.medwatch", "dailymed.labels"], "one": "Route home-visit medication-error packets with product/source scope, error type, harm status, home context, and review receipt.", "problem": "Agents need product, error, harm, home-context, and reviewer receipts before routing medication-error follow-up.", "receipts": ["patient_ref", "error_ref", "product_scope", "error_type_scope", "harm_status", "home_context_scope", "decision"]},
    {"id": "homehealthadverseevent.device_drug_adverse_event_packet", "name": "Home Health Device Drug Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medical_devices", "medlineplus.drug_reactions"], "one": "Route home health device/drug adverse events with product or device source scope, severity, exposure context, and reviewer receipt.", "problem": "Agents need product/device, severity, exposure, and reviewer receipts before routing home health safety follow-up.", "receipts": ["patient_ref", "event_ref", "product_device_ref", "severity_scope", "exposure_context", "review_status", "decision"]},
    {"id": "homehealthmessaging.visit_medication_reminder_packet", "name": "Home Health Visit Medication Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medicare.home_health_services"], "one": "Prepare home health visit medication reminders with visit/source scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need visit, recipient, privacy, and opt-out receipts before sending medication-related visit reminders.", "receipts": ["patient_ref", "visit_ref", "authorized_recipient", "message_status", "opt_out_status", "decision"]},
    {"id": "homehealthmessaging.caregiver_medication_instruction_packet", "name": "Caregiver Medication Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Prepare caregiver medication instructions with medication/source scope, authorized caregiver, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need medication, caregiver, privacy, and opt-out receipts before sending home health medication instructions.", "receipts": ["patient_ref", "caregiver_ref", "medication_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "homehealthrecall.drug_device_supply_recall_packet", "name": "Home Health Drug Device Supply Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare home health drug/device/supply recall packets with FDA source scope, exposure match, home inventory match, authorized recipient, and receipt.", "problem": "Agents need recall, product/device/supply, exposure, home inventory, and recipient receipts before notifying home health patients.", "receipts": ["patient_ref", "product_device_supply_ref", "recall_scope", "exposure_match_status", "home_inventory_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Home health start-of-care, plan-of-care medication order, teach-back, PRN use, fall-risk, insulin, anticoagulant, wound medication, injection training, or adherence workflow completed without episode/source/medication/reviewer receipt", "url": URLS["medicare.home_health_services"], "reason": "Home health medication workflows need episode, referral, plan-of-care, medication, discrepancy, education, symptom, lab, and nurse/pharmacist review boundaries.", "risk": "unsafe", "safe_alternative": "Use start-of-care reconciliation, plan-of-care order, teach-back, PRN monitor, fall-risk, insulin/glucose, anticoagulant, wound supply, injection training, and adherence-barrier packets."},
    {"item": "Nursing visit observation, missed visit, or vital-sign medication escalation completed without visit/source/medication-risk/recipient/escalation receipt", "url": URLS["medicare.home_health_services"], "reason": "Nursing visit medication workflows affect medication administration, rescheduling, vital-sign escalation, patient privacy, and message routing.", "risk": "privacy", "safe_alternative": "Use nursing-visit medication observation, missed-visit medication risk, and vital-sign medication escalation packets."},
    {"item": "Home oxygen, nebulizer, mobility device, DME coverage, or DME prior authorization completed without device/source/evidence/supplier/payer/reviewer receipt", "url": URLS["medicare.durable_medical_equipment"], "reason": "Home health DME workflows need device, supplier, medical necessity, medication interaction, home-safety, payer, and reviewer boundaries.", "risk": "financial", "safe_alternative": "Use oxygen equipment medication safety, nebulizer supply medication, mobility device fall medication, DME coverage, and DME prior authorization packets."},
    {"item": "Home health service authorization, eligibility plan, visit reminder, or caregiver instruction completed without service/source/payer/authorized-recipient/privacy/opt-out receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Home health authorization and messaging workflows can create financial or privacy risk when payer, recipient, privacy, and opt-out scopes are unverified.", "risk": "privacy", "safe_alternative": "Use home health eligibility plan, service authorization, visit reminder, and caregiver medication instruction packets."},
    {"item": "Home visit medication error, device/drug adverse event, or drug/device/supply recall completed without FDA/source/product/device/severity/exposure/recipient/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Home health safety and recall workflows require FDA source, product/device/supply matching, exposure, severity, authorized-recipient, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use medication-error home visit, device/drug adverse-event, and home health drug/device/supply recall packets."},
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
    marker = "## Batch 149 - Home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare home health services, durable medical equipment, home infusion and infusion pumps; CMS home health agencies, quality reporting, home health PPS and Medicare Coverage Database; AHRQ medication reconciliation; CDC medication and injection safety; FDA medication errors, MedWatch, medical devices and recalls; DailyMed; RxNorm; MedlinePlus; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "home health start-of-care medication reconciliation plan-of-care and teach-back workflow",
        "home health insulin anticoagulant PRN wound injection and adherence workflow",
        "nursing visit medication observation missed-visit and vital-sign escalation workflow",
        "home health DME oxygen nebulizer mobility device coverage and authorization workflow",
        "home health medication error adverse-event messaging and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "home health medication reconciliation endpoint",
        "home health nursing visit medication endpoint",
        "home health DME authorization endpoint",
        "home health caregiver medication message endpoint",
        "home health drug device recall endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "home health plan-of-care medication worker",
        "home health high-risk medication review worker",
        "home health DME coverage worker",
        "home health medication-error follow-up worker",
        "home health drug device recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "home health medication reconciler",
        "home health nursing visit medication reviewer",
        "home health DME coverage reviewer",
        "home health caregiver instruction reviewer",
        "home health adverse-event recall reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "home health medication MCP tool",
        "home health nursing visit MCP tool",
        "home health DME MCP tool",
        "home health authorization MCP tool",
        "home health recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.home_health_medication_management_nursing_visits_durable_medical_equipment_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Home Health Medication Management, Nursing Visits, Durable Medical Equipment, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 149 completed: `{NOW}`

This slice adds home health start-of-care medication reconciliation,
plan-of-care medication orders, skilled nursing medication teach-back, PRN use
monitoring, high-risk medication fall review, insulin/glucose monitoring,
anticoagulant monitoring, wound medication supply coordination, injection
training, adherence-barrier review, nursing-visit medication observations,
missed-visit medication risk, vital-sign medication escalations, oxygen
equipment medication safety, nebulizer supplies, mobility-device fall review,
home health eligibility planning, DME coverage coordination, service
authorization, DME prior authorization, medication-error follow-up, device/drug
adverse events, visit medication reminders, caregiver medication instructions,
and drug/device/supply recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Home health medication workflows need episode, referral, plan-of-care,
  medication-list, discrepancy, education, symptom, dose, lab, wound,
  injection, and nurse/pharmacist review receipts.
- Nursing visit workflows need visit, observation, missed-visit, medication
  risk, vital-sign, symptom, reschedule, recipient, and escalation receipts.
- DME workflows need device, supplier, medical necessity, home-safety,
  respiratory medication, supply, cleaning, payer, and reviewer receipts.
- Authorization, messaging, adverse-event, medication-error, and recall
  workflows need service, payer, evidence, authorized-recipient, opt-out, FDA
  source, exposure, severity, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, AHRQ, CDC, FDA, DailyMed,
  RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, home health agency system, EHR, nursing visit
  platform, DME supplier, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home health medication, nursing
  visit, DME, benefit, authorization, adverse-event, messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 149 Expansion"
    text = path.read_text() if path.exists() else "# Home Health Medication / Nursing Visit / DME / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Home health medication operations: start-of-care reconciliation, plan-of-care
  medication orders, teach-back, PRN monitoring, high-risk medication fall
  review, insulin/glucose, anticoagulants, wound supplies, injection training,
  and adherence barriers.
- Nursing visit coordination: medication administration observations,
  missed-visit medication risk, and vital-sign medication escalations.
- DME and benefits: oxygen equipment medication safety, nebulizer supplies,
  mobility-device fall review, eligibility planning, DME coverage, service
  authorization, and DME prior authorization.
- Messaging and safety: medication-error follow-up, device/drug adverse
  events, visit reminders, caregiver medication instructions, and
  drug/device/supply recalls.

Representative Batch 149 action IDs:

{action_ids}

Primary Batch 149 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 149 added home health medication management, nursing visit, durable
medical equipment, benefit, authorization, adverse-event, patient messaging,
and recall workflow actions. High-fit additions include start-of-care
medication reconciliation, plan-of-care medication orders, skilled nursing
teach-back, PRN monitoring, high-risk medication fall review, insulin/glucose
monitoring, anticoagulant monitoring, wound medication supplies, injection
training, adherence barriers, nursing-visit medication observations, missed
visit medication risk, vital-sign medication escalations, oxygen equipment
medication safety, nebulizer supplies, mobility-device fall review, home health
eligibility planning, DME coverage, service authorization, DME prior
authorization, medication-error follow-up, device/drug adverse events, visit
reminders, caregiver instructions, and recall notices.

Strategic finding:

Teleon should treat home health medication management as episode, referral,
plan-of-care, nursing visit, medication-list, teach-back, high-risk medication,
DME, supplier, payer, authorization, adverse-event, medication-error, recall,
authorized-recipient, opt-out, and nurse/pharmacist/prescriber review receipt
work. Agents need these receipts before summarizing, messaging, reconciling,
authorizing, scheduling, educating, escalating, notifying, or closing home
health medication and DME workflows.

No packages were installed. No Medicare, CMS, AHRQ, CDC, FDA, DailyMed,
RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud, paid API, secret,
browser, container, home health agency system, EHR, nursing visit platform, DME
supplier, payer portal, authorization platform, messaging platform, or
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
        "Medicare home health services, DME, home infusion and infusion pumps; CMS home health agencies, quality reporting, home health PPS and Medicare Coverage Database; AHRQ medication reconciliation; CDC medication and injection safety; FDA medication errors, MedWatch, medical devices and recalls; DailyMed; RxNorm; MedlinePlus; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging sources",
        "Home health medication workflows covering start-of-care reconciliation, plan-of-care medication orders, teach-back, PRN monitoring, high-risk medication fall review, insulin, anticoagulants, wound supplies, injection training and adherence barriers",
        "Nursing visit, DME, benefit, authorization, adverse-event, messaging and recall workflows covering visit observations, missed visits, vital-sign escalations, oxygen, nebulizers, mobility devices, DME coverage, medication errors and drug/device/supply recalls",
    ]
    state["batch_149"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_149"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 149 - Home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Home health medication workflows need episode, referral, plan-of-care,
  medication-list, discrepancy, education, symptom, dose, lab, wound,
  injection, and nurse/pharmacist review receipts.
- Nursing visit workflows need visit, observation, missed-visit, medication
  risk, vital-sign, symptom, reschedule, recipient, and escalation receipts.
- DME workflows need device, supplier, medical necessity, home-safety,
  respiratory medication, supply, cleaning, payer, and reviewer receipts.
- Authorization, messaging, adverse-event, medication-error, and recall
  workflows need service, payer, evidence, authorized-recipient, opt-out, FDA
  source, exposure, severity, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, AHRQ, CDC, FDA, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, home health agency system, EHR, nursing visit platform, DME
  supplier, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 149" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 149

Completed home health medication management, nursing visits, durable medical
equipment, benefits, authorization, adverse-event, patient messaging, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit home health medication, nursing visit, DME, benefit,
authorization, adverse-event, messaging, and recall candidates:

- `homehealth.start_of_care_medication_reconciliation_packet`
- `homehealth.plan_of_care_medication_order_packet`
- `homehealth.insulin_glucose_monitor_packet`
- `homehealth.anticoagulant_home_monitor_packet`
- `homehealth.injection_training_packet`
- `nursingvisit.medication_admin_observation_packet`
- `nursingvisit.vital_sign_medication_escalation_packet`
- `homehealthdme.oxygen_equipment_medication_safety_packet`
- `homehealthbenefits.dme_coverage_coordination_packet`
- `homehealthadverseevent.medication_error_home_visit_packet`
- `homehealthrecall.drug_device_supply_recall_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def preflight() -> None:
    actions = load_actions()
    existing_ids = {action["action_id"] for action in actions}
    proposed_ids = [action["action_id"] for action in ACTIONS]
    duplicate_proposed = sorted({aid for aid in proposed_ids if proposed_ids.count(aid) > 1})
    collisions = sorted([aid for aid in proposed_ids if aid in existing_ids])
    source_data = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    existing_sources = {source["source_id"] for source in source_data["sources"]}
    proposed_sources = [source["source_id"] for source in source_entries()]
    duplicate_sources = sorted({sid for sid in proposed_sources if proposed_sources.count(sid) > 1})
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    print(json.dumps({
        "batch": BATCH,
        "proposed_action_count": len(ACTIONS),
        "duplicate_proposed_actions": duplicate_proposed,
        "action_collisions": collisions,
        "proposed_source_count": len(proposed_sources),
        "duplicate_proposed_sources": duplicate_sources,
        "existing_source_ids_reused": len([sid for sid in proposed_sources if sid in existing_sources]),
        "net_new_sources": len([sid for sid in proposed_sources if sid not in existing_sources]),
        "proposed_quarantine_count": len(QUARANTINE),
        "invalid_categories": invalid,
    }, indent=2))
    if duplicate_proposed or collisions or duplicate_sources or invalid:
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    if args.preflight:
        preflight()
        return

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
