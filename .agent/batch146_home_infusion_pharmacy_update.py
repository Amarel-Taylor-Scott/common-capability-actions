#!/usr/bin/env python3
"""Append Batch 146 home infusion pharmacy, parenteral nutrition, line care, benefit, authorization, adverse-event, patient messaging, and recall actions."""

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
BATCH = 146
SLICE = "home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "home-infusion-pharmacy-parenteral-nutrition-line-care-supplies-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "home-infusion-pharmacy-parenteral-nutrition-line-care-supplies-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "home-infusion-pharmacy-parenteral-nutrition-line-care-supplies-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.home_infusion", "Medicare Home Infusion Therapy Services And Supplies", "https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies", "Medicare.gov", "Official Medicare home infusion therapy coverage context."),
    ("cms.home_infusion_therapy", "CMS Home Infusion Therapy Services", "https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy", "Centers for Medicare & Medicaid Services", "Official CMS home infusion therapy context."),
    ("medicare.infusion_pumps", "Medicare Infusion Pumps And Supplies", "https://www.medicare.gov/coverage/infusion-pumps-supplies", "Medicare.gov", "Official Medicare infusion-pump and supply coverage context."),
    ("medicare.durable_medical_equipment", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare durable medical equipment coverage context."),
    ("cms.medicare_coverage_database", "CMS Medicare Coverage Database", "https://www.cms.gov/medicare-coverage-database/", "Centers for Medicare & Medicaid Services", "Official CMS Medicare coverage database entry point."),
    ("medicare.home_health_services", "Medicare Home Health Services", "https://www.medicare.gov/coverage/home-health-services", "Medicare.gov", "Official Medicare home health services coverage context."),
    ("usp.chapter_797", "USP General Chapter 797", "https://www.usp.org/compounding/general-chapter-797", "United States Pharmacopeia", "Official USP context for sterile compounding chapter 797."),
    ("usp.chapter_800", "USP General Chapter 800", "https://www.usp.org/compounding/general-chapter-800", "United States Pharmacopeia", "Official USP context for hazardous drug handling chapter 800."),
    ("fda.compounding", "FDA Human Drug Compounding", "https://www.fda.gov/drugs/human-drug-compounding", "FDA", "Official FDA human drug compounding context."),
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
    ("cdc.injection_safety_clinical_safety", "CDC Clinical Safety: Injection Safety", "https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html", "CDC", "Official CDC clinical injection-safety context."),
    ("cdc.niosh_hazardous_drugs_2024", "NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings", "https://www.cdc.gov/niosh/docs/2025-103/default.html", "CDC / NIOSH", "Official current NIOSH hazardous drugs list context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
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
        "deterministic_first_path": "collect_home_infusion_pharmacy_parenteral_nutrition_line_care_supply_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_home_infusion_pharmacy_parenteral_nutrition_line_care_supply_benefit_authorization_adverse_event_message_or_recall_decision_to_home_infusion_pharmacist_nurse_prescriber_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "home_infusion_patient_medication_nutrition_line_pump_supply_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_device_line_care_compounding_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + home_infusion_patient_medication_nutrition_line_pump_supply_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_home_infusion_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_home_infusion_pharmacy_parenteral_nutrition_line_care_supply_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_home_infusion_pharmacy_parenteral_nutrition_line_care_supply_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_home_infusion_patient_medication_nutrition_line_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_home_infusion_pharmacy_parenteral_nutrition_line_care_supply_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "home_infusion_patient_medication_nutrition_line_pump_supply_benefit_authorization_message_recall_ref",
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
    {"id": "homeinfusion.start_of_care_plan_receipt_packet", "name": "Home Infusion Start Of Care Plan Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.home_infusion", "cms.home_infusion_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare home infusion start-of-care packets with therapy source scope, prescriber order, nursing/pharmacy handoff, patient consent, and receipt.", "problem": "Agents need therapy, order, nursing, pharmacy, consent, and reviewer receipts before opening home infusion workflows.", "receipts": ["patient_ref", "therapy_ref", "prescriber_order_scope", "nursing_pharmacy_handoff_status", "consent_status", "decision"]},
    {"id": "homeinfusion.home_safety_storage_assessment_packet", "name": "Home Infusion Safety Storage Assessment Packet", "cat": "security_compliance", "score": 49, "sources": ["medicare.home_infusion", "fda.medical_devices", "hhs.hipaa_security_rule"], "one": "Assess home infusion storage and safety with medication/device source scope, home environment caveat, privacy boundary, and receipt.", "problem": "Agents need storage, device, home-safety, and privacy receipts before routing home infusion setup tasks.", "receipts": ["patient_ref", "home_assessment_ref", "storage_scope", "device_scope", "review_status", "decision"]},
    {"id": "homeinfusion.nursing_teach_back_competency_packet", "name": "Home Infusion Teach-Back Competency Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.home_health_services", "medicare.home_infusion", "medlineplus.drug_information"], "one": "Route home infusion teach-back competency packets with therapy/source scope, patient/caregiver role, training completion, and nurse/pharmacist receipt.", "problem": "Agents need caregiver, training, therapy, and reviewer receipts before closing home infusion education workflows.", "receipts": ["patient_ref", "caregiver_ref", "training_scope", "teach_back_status", "review_status", "decision"]},
    {"id": "homeinfusion.after_hours_triage_packet", "name": "Home Infusion After-Hours Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.drug_reactions", "fda.medwatch", "twilio.messaging_compliance"], "one": "Route after-hours home infusion triage with symptom/source scope, urgency boundary, on-call owner, authorized message, and receipt.", "problem": "Agents need symptom, urgency, on-call, recipient, and message receipts before routing home infusion after-hours issues.", "receipts": ["patient_ref", "triage_ref", "symptom_scope", "urgency_boundary", "on_call_owner", "message_status", "decision"]},
    {"id": "homeinfusion.delivery_chain_of_custody_packet", "name": "Home Infusion Delivery Chain Of Custody Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.home_infusion", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Track home infusion delivery chain of custody with shipment/source scope, authorized recipient, temperature or handling caveat, and receipt.", "problem": "Agents need shipment, recipient, handling, and privacy receipts before confirming home infusion deliveries.", "receipts": ["patient_ref", "shipment_ref", "authorized_recipient", "handling_scope", "delivery_status", "decision"]},
    {"id": "homeinfusion.missed_visit_reschedule_packet", "name": "Home Infusion Missed Visit Reschedule Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.home_health_services", "medicare.home_infusion", "twilio.messaging_compliance"], "one": "Coordinate missed home infusion visits with visit/source scope, therapy risk caveat, authorized reminder, opt-out, and receipt.", "problem": "Agents need visit, therapy-risk, recipient, and opt-out receipts before rescheduling home infusion care.", "receipts": ["patient_ref", "visit_ref", "therapy_risk_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "parenteralnutrition.tpn_order_review_packet", "name": "TPN Order Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.medicare_coverage_database", "dailymed.labels", "ahrq.medication_reconciliation"], "one": "Prepare total parenteral nutrition order review packets with formula/source scope, medication reconciliation, prescriber order, and pharmacist review receipt.", "problem": "Agents need TPN formula, medication-list, order, and pharmacist receipts before routing nutrition therapy tasks.", "receipts": ["patient_ref", "tpn_order_ref", "formula_scope", "medication_reconciliation_status", "review_status", "decision"]},
    {"id": "parenteralnutrition.electrolyte_lab_monitor_packet", "name": "Parenteral Nutrition Electrolyte Lab Monitor Packet", "cat": "data_validation", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Validate parenteral nutrition electrolyte lab monitoring with formula/source scope, lab timing caveat, abnormal-result escalation, and receipt.", "problem": "Agents need formula, lab, timing, abnormal-result, and reviewer receipts before routing parenteral nutrition monitoring.", "receipts": ["patient_ref", "formula_ref", "lab_scope", "timing_scope", "escalation_status", "decision"]},
    {"id": "parenteralnutrition.central_line_lipid_filter_packet", "name": "Parenteral Nutrition Central-Line Lipid Filter Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.medical_devices", "dailymed.labels", "cdc.injection_safety_clinical_safety"], "one": "Prepare central-line lipid/filter packets with line/device/source scope, product instructions caveat, and review receipt.", "problem": "Agents need line, device, lipid, filter, and reviewer receipts before routing parenteral nutrition administration support.", "receipts": ["patient_ref", "line_ref", "lipid_filter_scope", "device_scope", "review_status", "decision"]},
    {"id": "parenteralnutrition.tpn_compounding_bud_packet", "name": "TPN Compounding BUD Packet", "cat": "security_compliance", "score": 50, "sources": ["usp.chapter_797", "fda.compounding", "hhs.hipaa_security_rule"], "one": "Prepare TPN compounding records with sterile-prep/source scope, lot, beyond-use date, storage condition, and pharmacist verification receipt.", "problem": "Agents need sterile-prep, lot, BUD, storage, and verification receipts before closing TPN compounding workflows.", "receipts": ["prep_ref", "formula_ref", "lot_scope", "bud_scope", "storage_scope", "verification_status", "decision"]},
    {"id": "parenteralnutrition.pump_rate_programming_packet", "name": "Parenteral Nutrition Pump Rate Programming Packet", "cat": "security_compliance", "score": 50, "sources": ["medicare.infusion_pumps", "fda.medical_devices", "dailymed.labels"], "one": "Validate parenteral nutrition pump rate programming with formula/source scope, rate, taper, device profile, and review receipt.", "problem": "Agents need formula, rate, taper, pump, and reviewer receipts before closing TPN pump programming tasks.", "receipts": ["patient_ref", "pump_ref", "formula_scope", "rate_taper_scope", "device_profile", "review_status", "decision"]},
    {"id": "parenteralnutrition.formula_change_authorization_packet", "name": "Parenteral Nutrition Formula Change Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "cms.medicare_coverage_database", "dailymed.labels"], "one": "Prepare parenteral nutrition formula-change authorization packets with formula/source scope, lab or tolerance evidence, payer caveat, and receipt.", "problem": "Agents need formula, evidence, payer, and authorization receipts before routing TPN formula changes.", "receipts": ["patient_ref", "authorization_ref", "formula_change_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "linecare.catheter_dressing_change_schedule_packet", "name": "Catheter Dressing Change Schedule Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.injection_safety_clinical_safety", "medicare.home_health_services", "hhs.hipaa_privacy_rule"], "one": "Coordinate catheter dressing-change schedules with line/source scope, visit timing, infection caveat, authorized reminder, and receipt.", "problem": "Agents need line, schedule, visit, infection-boundary, and message receipts before coordinating line-care visits.", "receipts": ["patient_ref", "line_ref", "schedule_scope", "visit_status", "message_status", "decision"]},
    {"id": "linecare.flush_lock_supply_packet", "name": "Flush Lock Supply Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.medical_devices", "dailymed.labels", "medicare.home_infusion"], "one": "Prepare flush and lock supply packets with line/device/source scope, medication or saline/heparin caveat, quantity, and receipt.", "problem": "Agents need line, device, medication, supply quantity, and reviewer receipts before routing flush/lock supply refills.", "receipts": ["patient_ref", "line_ref", "flush_lock_scope", "supply_quantity_scope", "review_status", "decision"]},
    {"id": "linecare.central_line_complication_escalation_packet", "name": "Central Line Complication Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.injection_safety_clinical_safety", "fda.medwatch", "medlineplus.drug_reactions"], "one": "Escalate central-line complications with line/source scope, symptom severity, stop-use caveat, on-call owner, and receipt.", "problem": "Agents need line, symptom, severity, stop-use, and on-call receipts before routing central-line complications.", "receipts": ["patient_ref", "line_ref", "complication_scope", "severity_scope", "on_call_owner", "decision"]},
    {"id": "linecare.home_line_infection_triage_packet", "name": "Home Line Infection Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.injection_safety_clinical_safety", "medlineplus.drug_reactions", "hhs.hipaa_privacy_rule"], "one": "Route home line infection triage with line/source scope, symptom severity, escalation boundary, privacy caveat, and receipt.", "problem": "Agents need line, infection, symptom, escalation, and privacy receipts before routing home infusion infection concerns.", "receipts": ["patient_ref", "line_ref", "infection_scope", "severity_scope", "escalation_status", "decision"]},
    {"id": "homeinfusionpump.pump_alarm_triage_packet", "name": "Home Infusion Pump Alarm Triage Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.infusion_pumps", "fda.medical_devices", "twilio.messaging_compliance"], "one": "Route home infusion pump alarm triage with pump/source scope, alarm type, therapy-interruption caveat, authorized message, and receipt.", "problem": "Agents need pump, alarm, therapy-interruption, recipient, and reviewer receipts before routing pump alarm support.", "receipts": ["patient_ref", "pump_ref", "alarm_scope", "therapy_interruption_scope", "message_status", "decision"]},
    {"id": "homeinfusionpump.pump_cleaning_maintenance_packet", "name": "Home Infusion Pump Cleaning Maintenance Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.medical_devices", "medicare.durable_medical_equipment", "hhs.hipaa_security_rule"], "one": "Prepare pump cleaning and maintenance packets with device/source scope, manufacturer-instruction caveat, schedule, and receipt.", "problem": "Agents need device, schedule, instruction, and reviewer receipts before closing pump maintenance reminders.", "receipts": ["patient_ref", "pump_ref", "maintenance_scope", "instruction_scope", "review_status", "decision"]},
    {"id": "homeinfusionpump.pump_failure_replacement_packet", "name": "Home Infusion Pump Failure Replacement Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.durable_medical_equipment", "medicare.infusion_pumps", "fda.medical_devices"], "one": "Coordinate pump failure replacement with device/source scope, therapy interruption, DME supplier caveat, replacement status, and receipt.", "problem": "Agents need device, supplier, therapy-interruption, and replacement receipts before routing pump failure workflows.", "receipts": ["patient_ref", "pump_ref", "failure_scope", "supplier_scope", "replacement_status", "decision"]},
    {"id": "homeinfusionbenefits.home_infusion_benefit_verification_packet", "name": "Home Infusion Benefit Verification Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.home_infusion", "cms.home_infusion_therapy", "healthcaregov.prior_authorization"], "one": "Prepare home infusion benefit verification packets with therapy/source scope, site-of-care, payer caveat, patient responsibility, and receipt.", "problem": "Agents need therapy, site-of-care, payer, and financial receipts before explaining or routing home infusion benefits.", "receipts": ["patient_ref", "benefit_ref", "therapy_scope", "site_of_care_scope", "payer_status", "decision"]},
    {"id": "homeinfusionbenefits.dme_supplier_assignment_packet", "name": "DME Supplier Assignment Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.durable_medical_equipment", "medicare.infusion_pumps", "medicare.home_infusion"], "one": "Prepare DME supplier assignment packets with pump/supply source scope, supplier enrollment/assignment caveat, rental or purchase status, and receipt.", "problem": "Agents need supplier, pump, supply, assignment, and cost receipts before routing DME home infusion workflows.", "receipts": ["patient_ref", "supplier_ref", "pump_supply_scope", "assignment_status", "rental_purchase_scope", "decision"]},
    {"id": "homeinfusionauth.home_infusion_prior_authorization_packet", "name": "Home Infusion Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.home_infusion", "cms.home_infusion_therapy"], "one": "Prepare home infusion prior-authorization packets with therapy/source scope, clinical evidence, site-of-care caveat, payer status, and receipt.", "problem": "Agents need therapy, evidence, payer, and site-of-care receipts before routing home infusion authorizations.", "receipts": ["patient_ref", "authorization_ref", "therapy_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "homeinfusionmessaging.delivery_visit_reminder_packet", "name": "Home Infusion Delivery Visit Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medicare.home_infusion"], "one": "Prepare delivery and visit reminder messages with therapy/source scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need recipient, privacy, therapy, and opt-out receipts before sending home infusion reminders.", "receipts": ["patient_ref", "appointment_or_delivery_ref", "authorized_recipient", "message_status", "opt_out_status", "decision"]},
    {"id": "homeinfusionadverseevent.medication_error_reporting_packet", "name": "Home Infusion Medication Error Reporting Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medication_errors", "fda.medwatch", "dailymed.labels"], "one": "Route home infusion medication-error packets with product/source scope, error type, patient-harm caveat, reporting context, and reviewer receipt.", "problem": "Agents need product, error, harm, reporting, and reviewer receipts before routing home infusion medication-error follow-up.", "receipts": ["patient_ref", "product_ref", "error_scope", "harm_scope", "reporting_context", "review_status", "decision"]},
    {"id": "homeinfusionrecall.drug_device_supply_patient_notice_packet", "name": "Home Infusion Drug Device Supply Patient Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare home infusion drug/device/supply recall notices with FDA source scope, treatment exposure match, authorized recipient, opt-out, and receipt.", "problem": "Agents need recall, drug/device/supply, exposure, recipient, and opt-out receipts before notifying home infusion patients.", "receipts": ["patient_ref", "product_device_supply_ref", "recall_scope", "treatment_exposure_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Home infusion start-of-care, home safety, teach-back, delivery, missed-visit, or after-hours triage workflow completed without therapy/source/order/caregiver/recipient/reviewer receipt", "url": URLS["medicare.home_infusion"], "reason": "Home infusion workflows can affect medication safety, privacy, nursing handoffs, delivery confirmation, and on-call escalation.", "risk": "unsafe", "safe_alternative": "Use home infusion start-of-care, home safety, teach-back, after-hours triage, delivery chain-of-custody, and missed-visit packets."},
    {"item": "TPN order review, lab monitoring, lipid/filter setup, compounding BUD, pump-rate programming, or formula-change authorization completed without formula/source/lab/line/device/sterile-prep/payer/reviewer receipt", "url": URLS["usp.chapter_797"], "reason": "Parenteral nutrition workflows need formula, lab, central-line, pump, sterile compounding, BUD, payer, and pharmacist review boundaries.", "risk": "unsafe", "safe_alternative": "Use TPN order review, electrolyte lab monitor, lipid/filter, compounding BUD, pump-rate programming, and formula-change authorization packets."},
    {"item": "Line-care dressing, flush/lock supply, central-line complication, infection triage, pump alarm, pump maintenance, or pump failure workflow completed without line/device/source/severity/on-call/supplier/reviewer receipt", "url": URLS["fda.medical_devices"], "reason": "Line-care and pump workflows need line, device, alarm, infection, severity, supplier, and reviewer receipts before agents coordinate action.", "risk": "unsafe", "safe_alternative": "Use catheter dressing schedule, flush/lock supply, central-line complication, infection triage, pump alarm, pump maintenance, and pump failure packets."},
    {"item": "Home infusion benefit verification, DME supplier assignment, or prior authorization completed without therapy/device/supply/source/payer/evidence/site-of-care/assignment receipt", "url": URLS["medicare.durable_medical_equipment"], "reason": "Benefit, DME, and authorization workflows vary by therapy, site-of-care, supplier assignment, payer, and evidence requirements.", "risk": "financial", "safe_alternative": "Use home infusion benefit verification, DME supplier assignment, and home infusion prior authorization packets."},
    {"item": "Home infusion delivery reminder, visit reminder, medication-error follow-up, or drug/device/supply recall notice completed without authorized-recipient/opt-out/FDA/source/product/exposure/reviewer receipt", "url": URLS["fda.medication_errors"], "reason": "Messaging, medication-error, and recall workflows can create privacy, safety, or financial risk when recipient, exposure, product, and review scopes are not verified.", "risk": "privacy", "safe_alternative": "Use delivery/visit reminder, medication-error reporting, and home infusion drug/device/supply patient notice packets."},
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
    marker = "## Batch 146 - Home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare home infusion, infusion pumps, durable medical equipment, home health services; CMS home infusion and coverage database contexts; USP 797/800; FDA compounding, medication errors, MedWatch, devices and recalls; DailyMed; RxNorm; MedlinePlus drug information/reactions; CDC injection safety and NIOSH hazardous-drug context; AHRQ medication reconciliation; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "home infusion start-of-care teach-back delivery visit and after-hours triage workflow",
        "parenteral nutrition formula lab compounding and pump-rate workflow",
        "home line-care dressing flush lock complication and infection workflow",
        "home infusion pump alarm maintenance failure and DME supplier workflow",
        "home infusion benefit authorization messaging adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "home infusion start-of-care endpoint",
        "parenteral nutrition lab monitor endpoint",
        "line-care supply endpoint",
        "home infusion pump triage endpoint",
        "home infusion medication-error recall endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "home infusion delivery and visit worker",
        "TPN sterile compounding review worker",
        "line-care infection escalation worker",
        "pump failure DME replacement worker",
        "home infusion recall notice worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "home infusion start-of-care reviewer",
        "parenteral nutrition order reviewer",
        "line-care escalation reviewer",
        "pump failure triage reviewer",
        "home infusion benefit authorization reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "home infusion pharmacy MCP tool",
        "parenteral nutrition MCP tool",
        "line-care supply MCP tool",
        "home infusion pump MCP tool",
        "home infusion recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.home_infusion_pharmacy_parenteral_nutrition_line_care_supplies_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Home Infusion Pharmacy, Parenteral Nutrition, Line Care Supplies, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 146 completed: `{NOW}`

This slice adds home infusion start-of-care, home safety/storage, teach-back
competency, after-hours triage, delivery chain of custody, missed-visit
rescheduling, total parenteral nutrition order review, electrolyte lab
monitoring, central-line lipid/filter support, TPN compounding BUD tracking,
parenteral nutrition pump-rate programming, formula-change authorization,
catheter dressing schedules, flush/lock supplies, central-line complication
escalation, home line infection triage, home pump alarm triage, pump cleaning
and maintenance, pump failure replacement, home infusion benefit verification,
DME supplier assignment, home infusion prior authorization, delivery/visit
reminder messaging, medication-error reporting, and home infusion
drug/device/supply recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Home infusion workflows need therapy, prescriber order, nursing/pharmacy
  handoff, caregiver training, delivery, visit, on-call, authorized-recipient,
  and patient-consent receipts.
- Parenteral nutrition workflows need formula, lab, medication reconciliation,
  sterile compounding, BUD, storage, pump-rate, taper, line, filter, payer, and
  pharmacist review receipts.
- Line-care and pump workflows need catheter, dressing, flush/lock, infection,
  symptom severity, pump alarm, maintenance, DME supplier, replacement, and
  reviewer receipts.
- Benefit, authorization, messaging, adverse-event, medication-error, and
  recall workflows need therapy, device, supply, payer, evidence,
  site-of-care, FDA source, treatment-exposure, authorized-recipient, opt-out,
  and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, USP, FDA, DailyMed, RxNorm,
  MedlinePlus, CDC, NIOSH, AHRQ, HealthCare.gov, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, home infusion pharmacy system, EHR,
  pump platform, DME supplier, nursing agency, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home infusion pharmacy, parenteral
  nutrition, line-care, benefit, authorization, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 146 Expansion"
    text = path.read_text() if path.exists() else "# Home Infusion Pharmacy / Parenteral Nutrition / Line Care / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Home infusion operations: start-of-care, home safety/storage, teach-back,
  after-hours triage, delivery chain of custody, and missed-visit
  rescheduling.
- Parenteral nutrition: TPN order review, electrolyte labs, lipid/filter
  support, sterile compounding BUD, pump-rate programming, and formula-change
  authorization.
- Line care and pumps: dressing schedules, flush/lock supplies, central-line
  complications, infection triage, pump alarms, maintenance, and pump failure
  replacement.
- Home infusion finance and safety: benefit verification, DME supplier
  assignment, prior authorization, delivery/visit reminders, medication-error
  reporting, and drug/device/supply recall notices.

Representative Batch 146 action IDs:

{action_ids}

Primary Batch 146 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 146 added home infusion pharmacy, parenteral nutrition, line-care supply,
benefit, authorization, adverse-event, patient messaging, and recall workflow
actions. High-fit additions include start-of-care, home safety/storage,
teach-back competency, after-hours triage, delivery chain of custody,
missed-visit rescheduling, TPN order review, electrolyte lab monitoring,
lipid/filter support, TPN compounding BUD, pump-rate programming,
formula-change authorization, catheter dressing schedules, flush/lock supplies,
central-line complication escalation, home line infection triage, pump alarm
triage, pump maintenance, pump failure replacement, benefit verification, DME
supplier assignment, prior authorization, delivery/visit reminders,
medication-error reporting, and recall notices.

Strategic finding:

Teleon should treat home infusion pharmacy as therapy order, nursing/pharmacy
handoff, caregiver teach-back, delivery, on-call triage, parenteral nutrition
formula, lab, sterile compounding, BUD, pump-rate, line-care, DME supplier,
payer, authorization, medication-error, FDA recall, authorized-recipient,
opt-out, and pharmacist/nurse review receipt work. Agents need these receipts
before summarizing, messaging, scheduling, authorizing, preparing, delivering,
monitoring, notifying, or closing home infusion workflows.

No packages were installed. No Medicare, CMS, USP, FDA, DailyMed, RxNorm,
MedlinePlus, CDC, NIOSH, AHRQ, HealthCare.gov, HHS, Twilio, cloud, paid API,
secret, browser, container, home infusion pharmacy system, EHR, pump platform,
DME supplier, nursing agency, payer portal, authorization platform, messaging
platform, or production care system was used by this batch.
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
        "Medicare home infusion, infusion pumps, durable medical equipment and home health services; CMS home infusion and Medicare Coverage Database; USP 797/800; FDA compounding, medication errors, MedWatch, devices and recalls; DailyMed; RxNorm; MedlinePlus; CDC injection safety; NIOSH hazardous-drug list; AHRQ medication reconciliation; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging sources",
        "Home infusion operations covering start-of-care, safety/storage, teach-back, after-hours triage, delivery chain of custody and missed-visit rescheduling",
        "Parenteral nutrition, line-care, pump, benefit, authorization, messaging, medication-error and recall workflows covering TPN order review, lab monitoring, compounding BUD, pump-rate programming, catheter supplies, DME supplier assignment and FDA recall notices",
    ]
    state["batch_146"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_146"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 146 - Home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Home infusion workflows need therapy, prescriber order, nursing/pharmacy
  handoff, caregiver training, delivery, visit, on-call, authorized-recipient,
  and patient-consent receipts.
- Parenteral nutrition workflows need formula, lab, medication reconciliation,
  sterile compounding, BUD, storage, pump-rate, taper, line, filter, payer, and
  pharmacist review receipts.
- Line-care and pump workflows need catheter, dressing, flush/lock, infection,
  symptom severity, pump alarm, maintenance, DME supplier, replacement, and
  reviewer receipts.
- Benefit, authorization, messaging, medication-error, adverse-event, and
  recall workflows need therapy, device, supply, payer, evidence, site-of-care,
  FDA source, treatment-exposure, authorized-recipient, opt-out, and review
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, USP, FDA, DailyMed, RxNorm, MedlinePlus, CDC, NIOSH, AHRQ,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, home infusion pharmacy system, EHR, pump platform, DME supplier,
  nursing agency, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 146" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 146

Completed home infusion pharmacy, parenteral nutrition, line care supplies,
benefits, authorization, adverse-event, patient messaging, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit home infusion pharmacy, parenteral nutrition, line-care, pump,
benefit, authorization, messaging, medication-error, and recall candidates:

- `homeinfusion.start_of_care_plan_receipt_packet`
- `homeinfusion.nursing_teach_back_competency_packet`
- `homeinfusion.after_hours_triage_packet`
- `parenteralnutrition.tpn_order_review_packet`
- `parenteralnutrition.electrolyte_lab_monitor_packet`
- `parenteralnutrition.tpn_compounding_bud_packet`
- `linecare.central_line_complication_escalation_packet`
- `linecare.home_line_infection_triage_packet`
- `homeinfusionpump.pump_failure_replacement_packet`
- `homeinfusionadverseevent.medication_error_reporting_packet`
- `homeinfusionrecall.drug_device_supply_patient_notice_packet`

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
