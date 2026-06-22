#!/usr/bin/env python3
"""Append Batch 152 retail clinic, urgent care pharmacy, benefit, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 152
SLICE = "retail clinic medication management, urgent care pharmacy workflows, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "occupational health clinic medication management, workplace injury, testing, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.urgent_care", "Medicare Urgently Needed Care", "https://www.medicare.gov/coverage/urgently-needed-care", "Medicare.gov", "Official Medicare context for urgently needed care coverage."),
    ("medicare.fqhc", "Medicare Federally Qualified Health Center Services", "https://www.medicare.gov/coverage/federally-qualified-health-center-services", "Medicare.gov", "Official Medicare FQHC services coverage context."),
    ("cms.place_of_service_codes", "CMS Place Of Service Code Sets", "https://www.cms.gov/medicare/coding-billing/place-of-service-codes/code-sets", "Centers for Medicare & Medicaid Services", "Official CMS place-of-service code-set context."),
    ("cdc.antibiotic_prescribing", "CDC Outpatient Antibiotic Prescribing And Use", "https://www.cdc.gov/antibiotic-use/hcp/clinical-care/index.html", "CDC", "Official CDC outpatient antibiotic prescribing clinical care context."),
    ("cdc.sepsis", "CDC Sepsis", "https://www.cdc.gov/sepsis/", "CDC", "Official CDC sepsis context."),
    ("cdc.respiratory_viruses", "CDC Respiratory Viruses", "https://www.cdc.gov/respiratory-viruses/", "CDC", "Official CDC respiratory viruses context."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
    ("vaers.home", "VAERS", "https://vaers.hhs.gov/", "HHS / CDC / FDA", "Official VAERS adverse-event reporting system context."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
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
        "deterministic_first_path": "collect_retail_clinic_urgent_care_medication_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_retail_clinic_urgent_care_medication_benefit_authorization_adverse_event_message_or_recall_decision_to_clinician_pharmacist_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_visit_test_medication_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_visit_test_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_retail_clinic_urgent_care_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_retail_clinic_urgent_care_medication_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_retail_clinic_urgent_care_medication_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_patient_visit_test_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_retail_clinic_urgent_care_medication_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_visit_test_medication_benefit_authorization_message_recall_ref",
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
    {"id": "retailclinic.visit_intake_scope_packet", "name": "Retail Clinic Visit Intake Scope Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.urgent_care", "cms.place_of_service_codes", "hhs.hipaa_privacy_rule"], "one": "Prepare retail-clinic intake packets with visit type, place-of-service, patient consent, privacy boundary, and receipt.", "problem": "Agents need visit scope, place-of-service, consent, and privacy receipts before routing retail-clinic medication work.", "receipts": ["patient_ref", "visit_ref", "place_of_service_scope", "consent_status", "privacy_scope", "decision"]},
    {"id": "retailclinic.point_of_care_test_order_result_packet", "name": "Retail Clinic Point Of Care Test Order Result Packet", "cat": "data_validation", "score": 49, "sources": ["cdc.respiratory_viruses", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Validate retail-clinic point-of-care test orders and results with test/source scope, patient message boundary, and receipt.", "problem": "Agents need test, result, source, and messaging receipts before routing retail-clinic result follow-up.", "receipts": ["patient_ref", "test_ref", "result_scope", "source_scope", "message_boundary", "decision"]},
    {"id": "retailclinic.medication_history_reconciliation_packet", "name": "Retail Clinic Medication History Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Reconcile medication history in retail clinics with label, vocabulary, patient-reported changes, and reviewer receipt.", "problem": "Agents need medication history, vocabulary, label, patient-reported, and reviewer receipts before urgent medication decisions.", "receipts": ["patient_ref", "visit_ref", "medication_history_scope", "rxnorm_scope", "label_scope", "review_status", "decision"]},
    {"id": "retailclinic.vaccine_screening_vis_consent_packet", "name": "Retail Clinic Vaccine Screening VIS Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["cdc.vaccine_information_statements", "vaers.home", "hhs.hipaa_privacy_rule"], "one": "Prepare retail-clinic vaccine screening with contraindication caveat, VIS delivery, consent, adverse-event context, and receipt.", "problem": "Agents need vaccine screening, VIS, consent, and adverse-event receipts before routing retail-clinic immunization tasks.", "receipts": ["patient_ref", "vaccine_ref", "screening_scope", "vis_status", "consent_status", "adverse_event_context", "decision"]},
    {"id": "retailclinic.antibiotic_stewardship_packet", "name": "Retail Clinic Antibiotic Stewardship Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.antibiotic_prescribing", "dailymed.labels", "cdc.medication_safety"], "one": "Route retail-clinic antibiotic stewardship packets with diagnosis, symptom duration, drug label, watchful-waiting caveat, and reviewer receipt.", "problem": "Agents need diagnosis, symptom, label, stewardship, and reviewer receipts before suggesting antibiotic-related actions.", "receipts": ["patient_ref", "diagnosis_scope", "symptom_duration_scope", "drug_label_scope", "stewardship_caveat", "review_status", "decision"]},
    {"id": "retailclinic.strep_flu_covid_respiratory_protocol_packet", "name": "Retail Clinic Strep Flu Covid Respiratory Protocol Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.respiratory_viruses", "cdc.antibiotic_prescribing", "medlineplus.drug_information"], "one": "Route respiratory protocol packets with symptom/test source, medication context, red-flag caveat, and review receipt.", "problem": "Agents need symptom, test, respiratory, medication, and red-flag receipts before routing retail-clinic respiratory workflows.", "receipts": ["patient_ref", "symptom_scope", "test_scope", "medication_scope", "red_flag_caveat", "review_status", "decision"]},
    {"id": "retailclinic.minor_injury_medication_packet", "name": "Retail Clinic Minor Injury Medication Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.drug_information", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare minor-injury medication packets with injury scope, OTC/Rx label context, contraindication caveat, and receipt.", "problem": "Agents need injury, medication, label, contraindication, and reviewer receipts before routing minor-injury medication guidance.", "receipts": ["patient_ref", "injury_scope", "medication_scope", "label_scope", "contraindication_caveat", "review_status", "decision"]},
    {"id": "urgentcare.triage_acuity_red_flag_packet", "name": "Urgent Care Triage Acuity Red Flag Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.urgent_care", "cdc.sepsis", "hhs.hipaa_privacy_rule"], "one": "Route urgent-care red-flag triage with acuity, symptoms, escalation caveat, privacy boundary, and receipt.", "problem": "Agents need acuity, symptom, escalation, and reviewer receipts before routing urgent-care medication or referral tasks.", "receipts": ["patient_ref", "visit_ref", "acuity_scope", "symptom_scope", "red_flag_status", "escalation_status", "decision"]},
    {"id": "urgentcare.sepsis_warning_escalation_packet", "name": "Urgent Care Sepsis Warning Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.sepsis", "fda.medwatch", "medlineplus.drug_reactions"], "one": "Route possible sepsis warning escalation with symptom/vital source, medication exposure, severity, and clinician receipt.", "problem": "Agents need sepsis-warning, medication exposure, severity, and clinician receipts before urgent escalation.", "receipts": ["patient_ref", "symptom_vital_scope", "medication_exposure_scope", "severity_scope", "escalation_status", "review_status", "decision"]},
    {"id": "urgentcare.medication_allergy_interaction_packet", "name": "Urgent Care Medication Allergy Interaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_reactions", "fda.medwatch"], "one": "Route urgent-care medication/allergy/interaction packets with drug label, allergy history, reaction severity, and reviewer receipt.", "problem": "Agents need drug, allergy, reaction, severity, and reviewer receipts before urgent-care prescribing or dispensing tasks.", "receipts": ["patient_ref", "drug_scope", "allergy_scope", "reaction_scope", "severity_scope", "review_status", "decision"]},
    {"id": "urgentcare.short_course_prescription_review_packet", "name": "Urgent Care Short Course Prescription Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "cdc.antibiotic_prescribing", "fda.medication_errors"], "one": "Review urgent-care short-course prescriptions with indication, dose/duration, label, stewardship, medication-error caveat, and receipt.", "problem": "Agents need indication, dose, duration, label, stewardship, and error-caveat receipts before routing short-course prescriptions.", "receipts": ["patient_ref", "prescription_ref", "indication_scope", "dose_duration_scope", "label_scope", "medication_error_caveat", "decision"]},
    {"id": "urgentcare.discharge_medication_instruction_packet", "name": "Urgent Care Discharge Medication Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["medlineplus.drug_information", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare urgent-care discharge medication instructions with education source, authorized recipient, no-sensitive-content boundary, and receipt.", "problem": "Agents need education-source, recipient, privacy, and opt-out receipts before sending urgent-care medication instructions.", "receipts": ["patient_ref", "visit_ref", "medication_scope", "education_source_scope", "authorized_recipient", "message_boundary", "decision"]},
    {"id": "urgentcare.followup_referral_handoff_packet", "name": "Urgent Care Follow-Up Referral Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.urgent_care", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Route urgent-care follow-up referral handoffs with diagnosis, medication, provider, patient-message boundary, and receipt.", "problem": "Agents need diagnosis, medication, provider, privacy, and message receipts before routing follow-up handoffs.", "receipts": ["patient_ref", "visit_ref", "diagnosis_scope", "medication_scope", "provider_handoff_status", "message_boundary", "decision"]},
    {"id": "walkinclinic.pediatric_medication_dosing_packet", "name": "Walk-In Clinic Pediatric Medication Dosing Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route pediatric medication dosing packets with age/weight, label source, caregiver consent, and clinician review receipt.", "problem": "Agents need age, weight, label, caregiver, and clinician receipts before routing pediatric medication dose checks.", "receipts": ["patient_ref", "caregiver_ref", "age_weight_scope", "drug_label_scope", "consent_status", "review_status", "decision"]},
    {"id": "walkinclinic.pregnancy_lactation_medication_caution_packet", "name": "Walk-In Clinic Pregnancy Lactation Medication Caution Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route pregnancy/lactation medication caution packets with patient-stated status, drug label, counseling boundary, and reviewer receipt.", "problem": "Agents need pregnancy/lactation, label, counseling, and reviewer receipts before medication guidance in walk-in clinics.", "receipts": ["patient_ref", "status_scope", "drug_label_scope", "counseling_boundary", "review_status", "decision"]},
    {"id": "retailpharmacyclinic.pharmacist_prescriber_collaboration_packet", "name": "Retail Pharmacy Clinic Pharmacist Prescriber Collaboration Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Coordinate pharmacist/prescriber collaboration with medication vocabulary, recommendation, handoff, privacy boundary, and receipt.", "problem": "Agents need medication, recommendation, handoff, and privacy receipts before routing retail-clinic collaboration tasks.", "receipts": ["patient_ref", "medication_scope", "rxnorm_scope", "recommendation_scope", "handoff_status", "privacy_scope", "decision"]},
    {"id": "urgentcarebenefits.urgent_care_coverage_packet", "name": "Urgent Care Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.urgent_care", "cms.place_of_service_codes", "healthcaregov.prior_authorization"], "one": "Prepare urgent-care coverage packets with service/place-of-service scope, payer status, prior-authorization caveat, and receipt.", "problem": "Agents need service, place-of-service, payer, and authorization receipts before routing urgent-care benefit work.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "place_of_service_scope", "payer_status", "authorization_caveat", "decision"]},
    {"id": "urgentcarebenefits.fqhc_retail_clinic_coverage_packet", "name": "FQHC Retail Clinic Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.fqhc", "cms.place_of_service_codes", "healthcaregov.appeal_insurance_decision"], "one": "Prepare FQHC/retail-clinic coverage packets with service source, setting caveat, payer decision, appeal boundary, and receipt.", "problem": "Agents need setting, service, payer, and appeal receipts before explaining clinic coverage decisions.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "setting_scope", "payer_decision_status", "appeal_caveat", "decision"]},
    {"id": "urgentcareauth.point_of_care_medication_prior_authorization_packet", "name": "Point Of Care Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medicare.urgent_care"], "one": "Prepare point-of-care medication prior-authorization packets with drug, diagnosis, urgent-care visit evidence, payer status, and receipt.", "problem": "Agents need drug, diagnosis, urgent-care evidence, payer, and authorization receipts before routing clinic medication authorizations.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "diagnosis_scope", "visit_evidence_scope", "payer_status", "decision"]},
    {"id": "urgentcareauth.referral_imaging_lab_authorization_packet", "name": "Urgent Care Referral Imaging Lab Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medicare.urgent_care", "healthcaregov.appeal_insurance_decision"], "one": "Prepare urgent-care referral/imaging/lab authorization packets with service, medical necessity, payer, appeal caveat, and receipt.", "problem": "Agents need service, evidence, payer, and appeal receipts before routing urgent-care referral or diagnostic authorizations.", "receipts": ["patient_ref", "authorization_ref", "service_scope", "medical_necessity_scope", "payer_status", "appeal_caveat", "decision"]},
    {"id": "urgentcareadverseevent.medication_reaction_report_packet", "name": "Urgent Care Medication Reaction Report Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route urgent-care medication reaction reports with exposure, reaction, severity, FDA reporting context, and reviewer receipt.", "problem": "Agents need exposure, reaction, severity, FDA, and reviewer receipts before routing urgent-care adverse drug events.", "receipts": ["patient_ref", "drug_exposure_scope", "reaction_scope", "severity_scope", "fda_reporting_context", "review_status", "decision"]},
    {"id": "urgentcareadverseevent.vaccine_adverse_event_packet", "name": "Urgent Care Vaccine Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["vaers.home", "cdc.vaccine_information_statements", "fda.medwatch"], "one": "Route urgent-care vaccine adverse-event packets with vaccine, VIS status, severity, VAERS context, and clinician review receipt.", "problem": "Agents need vaccine, VIS, severity, adverse-event, and reviewer receipts before routing vaccine safety follow-up.", "receipts": ["patient_ref", "vaccine_ref", "vis_status", "severity_scope", "vaers_context", "review_status", "decision"]},
    {"id": "urgentcaremessaging.after_visit_summary_message_packet", "name": "Urgent Care After Visit Summary Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Prepare urgent-care after-visit messages with education source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need recipient, privacy, education-source, and opt-out receipts before sending after-visit summaries.", "receipts": ["patient_ref", "visit_ref", "education_source_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "urgentcaremessaging.test_result_followup_message_packet", "name": "Urgent Care Test Result Follow-Up Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "cdc.respiratory_viruses"], "one": "Prepare urgent-care test-result follow-up messages with result source, authorized recipient, privacy boundary, opt-out, and receipt.", "problem": "Agents need result, recipient, privacy, and opt-out receipts before sending urgent-care test follow-up messages.", "receipts": ["patient_ref", "test_ref", "result_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "urgentcarerecall.clinic_dispensed_medication_recall_packet", "name": "Clinic Dispensed Medication Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare clinic-dispensed medication recall notices with FDA source, product/fill match, authorized recipient, pharmacist review, and receipt.", "problem": "Agents need recall, product, fill, recipient, and reviewer receipts before notifying urgent-care or retail-clinic patients.", "receipts": ["patient_ref", "dispense_ref", "recall_scope", "product_match_status", "fill_match_status", "authorized_recipient", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Retail clinic intake, point-of-care result, medication history, vaccine screening, antibiotic stewardship, or respiratory protocol workflow completed without visit/source/test/medication/consent/reviewer receipt", "url": URLS["medicare.urgent_care"], "reason": "Retail-clinic medication workflows require visit, place-of-service, test, medication, consent, stewardship, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use retail-clinic intake, point-of-care test, medication history, vaccine screening, antibiotic stewardship, and respiratory protocol packets."},
    {"item": "Urgent-care triage, sepsis warning, allergy interaction, short-course prescription, discharge medication, or referral handoff completed without acuity/source/medication/severity/escalation/reviewer receipt", "url": URLS["cdc.sepsis"], "reason": "Urgent-care workflows can affect escalation, medication safety, discharge instructions, and follow-up without acuity, symptom, medication, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use urgent-care triage, sepsis warning, medication allergy/interaction, short-course prescription, discharge medication, and referral handoff packets."},
    {"item": "Pediatric dosing, pregnancy/lactation caution, or pharmacist/prescriber collaboration completed without patient-status/label/vocabulary/caregiver/handoff/reviewer receipt", "url": URLS["dailymed.labels"], "reason": "Walk-in clinic medication decisions need patient-status, label, vocabulary, caregiver, and clinical handoff receipts.", "risk": "unsafe", "safe_alternative": "Use pediatric medication dosing, pregnancy/lactation medication caution, and pharmacist/prescriber collaboration packets."},
    {"item": "Urgent-care coverage, FQHC coverage, point-of-care medication prior authorization, or referral/imaging/lab authorization completed without service/place-of-service/drug/evidence/payer/appeal receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Clinic benefit and authorization work can create financial or access risk without service, place-of-service, evidence, payer, and appeal boundaries.", "risk": "financial", "safe_alternative": "Use urgent-care coverage, FQHC retail-clinic coverage, point-of-care medication prior authorization, and referral/imaging/lab authorization packets."},
    {"item": "Urgent-care adverse-event, vaccine adverse-event, after-visit message, test-result message, or clinic-dispensed recall notice completed without FDA/VAERS/source/product/exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Urgent-care safety and messaging workflows require source, exposure, product, recipient, opt-out, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use medication reaction report, vaccine adverse-event, after-visit message, test-result follow-up, and clinic-dispensed medication recall packets."},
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
    marker = "## Batch 152 - Retail clinic and urgent care medication management"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare urgently needed care and FQHC coverage; CMS place-of-service codes; CDC outpatient antibiotic prescribing, sepsis, respiratory viruses, vaccine information statements, and medication safety; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedLinePlus; HealthCare.gov prior authorization and appeals; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "Retail clinic intake point-of-care test medication history vaccine screening antibiotic stewardship and respiratory protocol workflow",
        "Urgent-care triage sepsis medication allergy short-course prescription discharge and referral workflow",
        "Walk-in clinic pediatric pregnancy lactation and pharmacist-prescriber collaboration workflow",
        "Urgent-care benefit coverage prior authorization referral imaging and lab authorization workflow",
        "Urgent-care adverse-event after-visit test-result and medication recall messaging workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "retail clinic visit intake endpoint",
        "urgent-care triage escalation endpoint",
        "retail clinic antibiotic stewardship endpoint",
        "urgent-care authorization endpoint",
        "clinic-dispensed recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "retail clinic test-result worker",
        "urgent-care medication safety worker",
        "urgent-care benefit authorization worker",
        "walk-in clinic medication review worker",
        "clinic recall and patient-message worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "retail clinic medication intake reviewer",
        "urgent-care red-flag triage reviewer",
        "urgent-care antibiotic stewardship reviewer",
        "clinic benefit authorization reviewer",
        "urgent-care after-visit message reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "retail clinic medication MCP tool",
        "urgent-care triage MCP tool",
        "retail clinic point-of-care result MCP tool",
        "urgent-care authorization MCP tool",
        "clinic medication recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.retail_clinic_urgent_care_medication_management_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Retail Clinic And Urgent Care Medication Management, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 152 completed: `{NOW}`

This slice adds retail-clinic intake, point-of-care test order/result,
medication history reconciliation, vaccine screening/VIS consent, antibiotic
stewardship, respiratory protocols, minor-injury medication packets,
urgent-care red-flag triage, sepsis warning escalation, medication
allergy/interaction review, short-course prescription review, discharge
medication instructions, referral handoff, pediatric dosing,
pregnancy/lactation medication caution, pharmacist/prescriber collaboration,
urgent-care coverage, FQHC/retail clinic coverage, point-of-care medication
prior authorization, referral/imaging/lab authorization, medication reaction
reports, vaccine adverse-event packets, after-visit messages, test-result
follow-up messages, and clinic-dispensed medication recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Retail-clinic workflows need visit, place-of-service, test, medication,
  vaccine, VIS, consent, stewardship, and reviewer receipts.
- Urgent-care workflows need acuity, red-flag, sepsis-warning, allergy,
  interaction, prescription, discharge, referral, and escalation receipts.
- Walk-in clinic medication workflows need pediatric, pregnancy/lactation,
  label, vocabulary, caregiver, pharmacist, prescriber, and handoff receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, service, evidence, appeal, FDA/VAERS source, authorized-recipient,
  opt-out, product match, and reviewer receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, CDC, VAERS, FDA, DailyMed,
  RxNorm, MedLinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, retail clinic, urgent-care clinic, EHR,
  e-prescribing network, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any retail-clinic, urgent-care,
  benefit, authorization, adverse-event, messaging, recall, or production care
  integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 152 Expansion"
    text = path.read_text() if path.exists() else "# Retail Clinic / Urgent Care / Medication / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Retail clinic front door: intake, point-of-care results, medication history,
  vaccine screening, antibiotic stewardship, respiratory protocols, and
  minor-injury medication review.
- Urgent-care safety: triage, sepsis warning escalation, allergy/interaction
  review, short-course prescription review, discharge medication instructions,
  and referral handoffs.
- Walk-in medication context: pediatric dosing, pregnancy/lactation caution,
  and pharmacist/prescriber collaboration.
- Coverage and follow-up: urgent-care coverage, FQHC/retail-clinic coverage,
  medication prior authorization, referral/imaging/lab authorization, adverse
  events, patient messages, and recall notices.

Representative Batch 152 action IDs:

{action_ids}

Primary Batch 152 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 152 added retail-clinic and urgent-care medication management, benefit,
authorization, adverse-event, patient messaging, and recall workflow actions.
High-fit additions include retail-clinic intake, point-of-care results,
medication history reconciliation, vaccine screening, antibiotic stewardship,
respiratory protocols, minor-injury medication packets, urgent-care triage,
sepsis warning escalation, medication allergy review, short-course
prescription review, discharge medication instructions, referral handoff,
pediatric dosing, pregnancy/lactation medication caution,
pharmacist/prescriber collaboration, urgent-care coverage, FQHC/retail-clinic
coverage, medication prior authorization, referral/imaging/lab authorization,
medication reaction reports, vaccine adverse-event packets, after-visit
messages, test-result follow-up, and clinic-dispensed medication recall
notices.

Strategic finding:

Teleon should treat retail clinic and urgent-care medication work as visit,
place-of-service, test, medication, vaccine, VIS, consent, antibiotic
stewardship, acuity, red-flag, sepsis warning, pediatric, pregnancy/lactation,
benefit, authorization, FDA/VAERS source, authorized-recipient, opt-out,
product match, and clinical review receipt work.

No packages were installed. No Medicare, CMS, CDC, VAERS, FDA, DailyMed,
RxNorm, MedLinePlus, HealthCare.gov, HHS, Twilio, cloud, paid API, secret,
browser, container, retail clinic, urgent-care clinic, EHR, e-prescribing
network, pharmacy, payer portal, authorization platform, messaging platform,
or production care system was used by this batch.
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
        "Medicare urgently needed care and FQHC coverage; CMS place-of-service codes; CDC outpatient antibiotic prescribing, sepsis, respiratory viruses, VIS and medication safety; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedLinePlus; HealthCare.gov authorization and appeals; HHS HIPAA; and Twilio messaging sources",
        "Retail clinic workflows covering intake, point-of-care tests, medication history, vaccine screening, antibiotic stewardship, respiratory protocols, minor-injury medication review, and pharmacist/prescriber collaboration",
        "Urgent-care workflows covering red-flag triage, sepsis warnings, allergy/interaction review, short-course prescriptions, discharge instructions, referral handoffs, benefits, authorization, adverse events, messages, and recalls",
    ]
    state["batch_152"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_152"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 152 - Retail clinic and urgent care medication management"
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

- Retail-clinic workflows need visit, place-of-service, test, medication,
  vaccine, VIS, consent, stewardship, and reviewer receipts.
- Urgent-care workflows need acuity, red-flag, sepsis-warning, allergy,
  interaction, prescription, discharge, referral, and escalation receipts.
- Walk-in medication workflows need pediatric, pregnancy/lactation, label,
  vocabulary, caregiver, pharmacist, prescriber, and handoff receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, service, evidence, appeal, FDA/VAERS source, authorized-recipient,
  opt-out, product match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, CDC, VAERS, FDA, DailyMed, RxNorm, MedLinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, retail clinic, urgent-care clinic, EHR, e-prescribing network,
  pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 152" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 152

Completed retail clinic medication management, urgent care pharmacy workflows,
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

New high-fit retail-clinic, urgent-care, benefit, authorization,
adverse-event, messaging, and recall candidates:

- `retailclinic.visit_intake_scope_packet`
- `retailclinic.medication_history_reconciliation_packet`
- `retailclinic.antibiotic_stewardship_packet`
- `urgentcare.triage_acuity_red_flag_packet`
- `urgentcare.sepsis_warning_escalation_packet`
- `urgentcare.medication_allergy_interaction_packet`
- `walkinclinic.pediatric_medication_dosing_packet`
- `urgentcarebenefits.urgent_care_coverage_packet`
- `urgentcareauth.point_of_care_medication_prior_authorization_packet`
- `urgentcareadverseevent.medication_reaction_report_packet`
- `urgentcarerecall.clinic_dispensed_medication_recall_packet`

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
