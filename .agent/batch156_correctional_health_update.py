#!/usr/bin/env python3
"""Append Batch 156 correctional health medication, intake, injury, testing, benefits, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 156
SLICE = "correctional health medication management, intake, injury, testing, benefits, authorization, adverse-event, messaging, and recall workflows"
NEXT_SLICE = "community reentry health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows"
REPORT = "correctional-health-medication-intake-injury-testing-benefits-authorization-adverse-event-messaging-recall-worker-actions.md"
PATTERNS = "correctional-health-medication-intake-injury-testing-benefits-authorization-adverse-event-messaging-recall-patterns.json"
USE_CASE = "correctional-health-medication-intake-injury-testing-benefits-authorization-adverse-event-messaging-recall.md"

SOURCES = [
    ("bop.medical_care", "BOP Medical Care", "https://www.bop.gov/inmates/custody_and_care/medical_care.jsp", "Federal Bureau of Prisons", "Official BOP medical care context."),
    ("bop.mental_health", "BOP Mental Health", "https://www.bop.gov/inmates/custody_and_care/mental_health.jsp", "Federal Bureau of Prisons", "Official BOP mental health context."),
    ("bop.substance_abuse_treatment", "BOP Substance Abuse Treatment", "https://www.bop.gov/inmates/custody_and_care/substance_abuse_treatment.jsp", "Federal Bureau of Prisons", "Official BOP substance abuse treatment context."),
    ("bop.reentry", "BOP Reentry", "https://www.bop.gov/inmates/custody_and_care/reentry.jsp", "Federal Bureau of Prisons", "Official BOP reentry context."),
    ("cdc.correctional_health", "CDC Correctional Health", "https://www.cdc.gov/correctional-health/about/index.html", "CDC", "Official CDC correctional health context."),
    ("prea.resource_center", "National PREA Resource Center", "https://www.prearesourcecenter.org", "National PREA Resource Center", "Primary PREA resource center context."),
    ("healthcaregov.incarcerated_people", "HealthCare.gov Coverage For Incarcerated People", "https://www.healthcare.gov/incarcerated-people/", "HealthCare.gov", "Official HealthCare.gov context for coverage rules for incarcerated people."),
    ("healthcaregov.special_enrollment_period", "HealthCare.gov Special Enrollment Period", "https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/", "HealthCare.gov", "Official HealthCare.gov special enrollment period context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("samhsa.medications_substance_use_disorders", "SAMHSA Substance Use Treatment Options", "https://www.samhsa.gov/substance-use/treatment/options", "SAMHSA", "Official SAMHSA treatment options context for substance use."),
    ("samhsa.988", "SAMHSA 988", "https://www.samhsa.gov/mental-health/988", "SAMHSA", "Official SAMHSA 988 context."),
    ("samhsa.find_help", "SAMHSA Find Help", "https://www.samhsa.gov/find-help", "SAMHSA", "Official SAMHSA find-help context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("cdc.respiratory_viruses", "CDC Respiratory Viruses", "https://www.cdc.gov/respiratory-viruses/", "CDC", "Official CDC respiratory viruses context."),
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
        "deterministic_first_path": "collect_correctional_health_intake_injury_testing_medication_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_correctional_health_intake_injury_testing_medication_benefit_authorization_adverse_event_message_or_recall_decision_to_clinician_custody_reentry_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_custody_intake_injury_test_medication_benefit_authorization_message_or_recall_scope_recorded",
            "clinical_privacy_custody_reentry_financial_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_custody_intake_injury_test_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_correctional_health_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_correctional_health_intake_injury_testing_medication_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_correctional_health_intake_injury_testing_medication_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_patient_custody_intake_injury_test_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_correctional_health_intake_injury_testing_medication_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_custody_intake_injury_test_medication_benefit_authorization_message_recall_ref",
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
    {"id": "correctionalhealth.intake_medical_screening_packet", "name": "Correctional Health Intake Medical Screening Packet", "cat": "healthcare_admin", "score": 50, "sources": ["bop.medical_care", "cdc.correctional_health", "hhs.hipaa_privacy_rule"], "one": "Prepare correctional intake medical screening packets with custody intake, medical concern, privacy boundary, urgent review, and receipt.", "problem": "Agents need intake, medical, custody, privacy, and reviewer receipts before routing correctional health tasks.", "receipts": ["patient_ref", "custody_ref", "intake_ref", "medical_concern_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "correctionalhealth.medication_continuity_reconciliation_packet", "name": "Correctional Medication Continuity Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["bop.medical_care", "dailymed.labels", "nlm.rxnorm"], "one": "Reconcile correctional medication continuity with active medications, outside source caveat, RxNorm/label scope, and receipt.", "problem": "Agents need medication, source, vocabulary, label, and reviewer receipts before continuing or changing custody medications.", "receipts": ["patient_ref", "custody_ref", "medication_list_ref", "outside_source_caveat", "rxnorm_scope", "label_scope", "review_status", "decision"]},
    {"id": "correctionalhealth.chronic_condition_care_plan_packet", "name": "Correctional Chronic Condition Care Plan Packet", "cat": "healthcare_admin", "score": 49, "sources": ["bop.medical_care", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare chronic-condition care plans with condition, medication, monitoring interval, custody access boundary, and receipt.", "problem": "Agents need condition, medication, monitoring, custody access, and privacy receipts before routing correctional chronic care.", "receipts": ["patient_ref", "condition_ref", "medication_scope", "monitoring_interval_scope", "custody_access_boundary", "decision"]},
    {"id": "correctionalhealth.mental_health_suicide_risk_referral_packet", "name": "Correctional Mental Health Suicide Risk Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["bop.mental_health", "samhsa.988", "samhsa.find_help"], "one": "Route mental-health and suicide-risk referrals with risk signal, crisis resource, observation status, clinician review, and receipt.", "problem": "Agents need risk, crisis-resource, observation, escalation, and human-review receipts before routing correctional mental-health tasks.", "receipts": ["patient_ref", "risk_signal_scope", "crisis_resource_scope", "observation_status", "escalation_status", "review_status", "decision"]},
    {"id": "correctionalhealth.substance_use_withdrawal_moud_packet", "name": "Correctional Substance Use Withdrawal MOUD Packet", "cat": "human_approval_review", "score": 50, "sources": ["bop.substance_abuse_treatment", "samhsa.medications_substance_use_disorders", "dailymed.labels"], "one": "Route substance-use withdrawal/MOUD packets with withdrawal signal, medication source, custody observation, and clinician receipt.", "problem": "Agents need withdrawal, medication, observation, treatment, and reviewer receipts before routing correctional substance-use care.", "receipts": ["patient_ref", "withdrawal_signal_scope", "medication_scope", "custody_observation_scope", "treatment_boundary", "review_status", "decision"]},
    {"id": "correctionalhealth.infectious_disease_screening_packet", "name": "Correctional Infectious Disease Screening Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.correctional_health", "cdc.respiratory_viruses", "hhs.hipaa_privacy_rule"], "one": "Prepare correctional infectious-disease screening packets with intake/test source, housing boundary, privacy scope, and receipt.", "problem": "Agents need screening, test, housing, privacy, and reviewer receipts before routing correctional infectious disease follow-up.", "receipts": ["patient_ref", "custody_ref", "screening_ref", "test_scope", "housing_boundary", "privacy_scope", "decision"]},
    {"id": "jailhealth.booking_medication_property_transfer_packet", "name": "Jail Booking Medication Property Transfer Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bop.medical_care", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare booking medication property transfer packets with medication, chain-of-custody, verification, custody boundary, and receipt.", "problem": "Agents need medication, property, verification, chain-of-custody, and privacy receipts before routing jail booking medication tasks.", "receipts": ["patient_ref", "booking_ref", "medication_scope", "property_chain_status", "verification_status", "custody_boundary", "decision"]},
    {"id": "jailhealth.segregation_health_round_packet", "name": "Segregation Health Round Packet", "cat": "human_approval_review", "score": 49, "sources": ["bop.medical_care", "bop.mental_health", "hhs.hipaa_privacy_rule"], "one": "Route segregation health round packets with placement source, medical/mental-health concern, observation, privacy, and reviewer receipt.", "problem": "Agents need placement, health concern, observation, privacy, and reviewer receipts before routing segregation health follow-up.", "receipts": ["patient_ref", "custody_ref", "placement_scope", "health_concern_scope", "observation_status", "review_status", "decision"]},
    {"id": "prisonhealth.specialty_referral_request_packet", "name": "Correctional Specialty Referral Request Packet", "cat": "finance_accounting", "score": 49, "sources": ["bop.medical_care", "healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule"], "one": "Prepare specialty referral requests with diagnosis, requested service, custody transport caveat, payer/authorization status, and receipt.", "problem": "Agents need diagnosis, service, transport, payer, authorization, and privacy receipts before routing specialty care.", "receipts": ["patient_ref", "referral_ref", "diagnosis_scope", "service_scope", "transport_caveat", "payer_status", "decision"]},
    {"id": "prisonhealth.emergency_response_handoff_packet", "name": "Correctional Emergency Response Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["bop.medical_care", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Prepare correctional emergency response handoffs with incident, vital concern, transport destination, authorized recipient, and receipt.", "problem": "Agents need incident, emergency, transport, recipient, and privacy receipts before routing correctional emergency handoffs.", "receipts": ["patient_ref", "incident_ref", "vital_concern_scope", "transport_destination_scope", "authorized_recipient", "message_boundary", "decision"]},
    {"id": "incarceratedpatient.consent_release_privacy_packet", "name": "Incarcerated Patient Consent Release Privacy Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule", "bop.medical_care"], "one": "Review incarcerated-patient record release packets with custody context, consent, authorized recipient, minimum-necessary scope, and receipt.", "problem": "Agents need consent, custody context, recipient, minimum-necessary, and privacy receipts before sharing correctional health records.", "receipts": ["patient_ref", "custody_ref", "record_scope", "consent_status", "authorized_recipient", "minimum_necessary_scope", "decision"]},
    {"id": "custodymedication.observed_medication_administration_packet", "name": "Observed Medication Administration Packet", "cat": "healthcare_admin", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "bop.medical_care"], "one": "Prepare observed medication administration packets with medication, dose/time, patient identity, custody location, exception, and receipt.", "problem": "Agents need medication, dose, identity, location, exception, and reviewer receipts before documenting observed administration.", "receipts": ["patient_ref", "medication_ref", "dose_time_scope", "custody_location_scope", "exception_status", "decision"]},
    {"id": "custodymedication.controlled_medication_count_discrepancy_packet", "name": "Controlled Medication Count Discrepancy Packet", "cat": "legal_ops", "score": 50, "sources": ["dailymed.labels", "fda.medication_errors", "hhs.hipaa_security_rule"], "one": "Route controlled-medication count discrepancies with medication, count source, discrepancy scope, security boundary, and reviewer receipt.", "problem": "Agents need medication, count, discrepancy, security, and reviewer receipts before routing controlled-medication discrepancies.", "receipts": ["medication_ref", "count_ref", "discrepancy_scope", "security_boundary", "review_status", "decision"]},
    {"id": "custodymedication.formulary_substitution_review_packet", "name": "Correctional Formulary Substitution Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "medlineplus.drug_information"], "one": "Review formulary substitutions with original medication, substitute, indication, allergy caveat, patient notification boundary, and receipt.", "problem": "Agents need medication, substitute, indication, allergy, and notification receipts before correctional formulary substitution.", "receipts": ["patient_ref", "original_medication_ref", "substitute_medication_ref", "indication_scope", "allergy_caveat", "review_status", "decision"]},
    {"id": "custodymedication.release_medication_supply_packet", "name": "Release Medication Supply Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["bop.reentry", "dailymed.labels", "healthcaregov.special_enrollment_period"], "one": "Prepare release medication supply packets with medication list, days supply, reentry plan, coverage handoff, and receipt.", "problem": "Agents need medication, supply, reentry, coverage, and handoff receipts before release medication continuity work.", "receipts": ["patient_ref", "release_ref", "medication_scope", "days_supply_scope", "reentry_plan_scope", "coverage_handoff_status", "decision"]},
    {"id": "correctionaltesting.respiratory_symptom_test_packet", "name": "Correctional Respiratory Symptom Test Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.correctional_health", "cdc.respiratory_viruses", "hhs.hipaa_privacy_rule"], "one": "Prepare correctional respiratory symptom/test packets with symptom source, test status, housing/work-detail boundary, and receipt.", "problem": "Agents need symptom, test, housing/work boundary, and privacy receipts before routing respiratory follow-up.", "receipts": ["patient_ref", "symptom_scope", "test_status", "housing_work_boundary", "privacy_scope", "decision"]},
    {"id": "correctionaltesting.intake_sti_bloodborne_referral_packet", "name": "Correctional Intake STI Bloodborne Referral Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.correctional_health", "hhs.hipaa_privacy_rule", "samhsa.find_help"], "one": "Route intake STI/bloodborne referral packets with screening source, test/referral scope, consent/privacy boundary, and receipt.", "problem": "Agents need screening, test/referral, consent, privacy, and reviewer receipts before routing correctional infectious-disease referrals.", "receipts": ["patient_ref", "screening_ref", "test_referral_scope", "consent_status", "privacy_scope", "review_status", "decision"]},
    {"id": "correctionalbenefits.release_health_coverage_navigation_packet", "name": "Release Health Coverage Navigation Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.incarcerated_people", "healthcaregov.special_enrollment_period", "bop.reentry"], "one": "Prepare release health-coverage navigation packets with custody status, release date, SEP caveat, reentry handoff, and receipt.", "problem": "Agents need custody, release, coverage, SEP, and reentry receipts before routing health coverage navigation.", "receipts": ["patient_ref", "release_ref", "custody_status_scope", "release_date_scope", "sep_caveat", "reentry_handoff_status", "decision"]},
    {"id": "correctionalauth.nonformulary_medication_authorization_packet", "name": "Correctional Nonformulary Medication Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare nonformulary medication authorizations with drug, indication, prior therapy evidence, substitution caveat, and receipt.", "problem": "Agents need drug, indication, evidence, substitution, payer/authorization, and reviewer receipts before nonformulary medication work.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "indication_scope", "prior_therapy_evidence_status", "substitution_caveat", "decision"]},
    {"id": "correctionalauth.offsite_specialty_transport_authorization_packet", "name": "Offsite Specialty Transport Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["bop.medical_care", "healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule"], "one": "Prepare offsite specialty transport authorizations with clinical need, transport/security caveat, payer status, and receipt.", "problem": "Agents need clinical need, transport, security, payer, and privacy receipts before offsite specialty authorization.", "receipts": ["patient_ref", "authorization_ref", "clinical_need_scope", "transport_security_caveat", "payer_status", "privacy_scope", "decision"]},
    {"id": "correctionaladverseevent.medication_reaction_custody_packet", "name": "Custody Medication Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route custody medication reaction packets with drug exposure, symptom severity, FDA reporting context, custody observation, and receipt.", "problem": "Agents need drug, symptom, severity, FDA, observation, and reviewer receipts before routing custody adverse-drug events.", "receipts": ["patient_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "fda_reporting_context", "custody_observation_scope", "decision"]},
    {"id": "correctionaladverseevent.injury_use_of_force_health_review_packet", "name": "Injury Use-Of-Force Health Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["bop.medical_care", "prea.resource_center", "hhs.hipaa_privacy_rule"], "one": "Route injury/use-of-force health reviews with incident source, injury severity, mandated-reporting caveat, privacy, and reviewer receipt.", "problem": "Agents need incident, injury, reporting, privacy, and independent reviewer receipts before routing sensitive custody injury reviews.", "receipts": ["patient_ref", "incident_ref", "injury_severity_scope", "reporting_caveat", "privacy_scope", "review_status", "decision"]},
    {"id": "correctionalmessaging.release_care_instruction_packet", "name": "Release Care Instruction Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["bop.reentry", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare release-care instructions with reentry plan, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need reentry, recipient, privacy, and opt-out receipts before sending release care instructions.", "receipts": ["patient_ref", "release_ref", "reentry_plan_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "correctionalrecall.custody_medication_recall_packet", "name": "Custody Medication Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare custody medication recall notices with FDA source, product match, exposed patient match, facility stock status, and receipt.", "problem": "Agents need recall, product, patient exposure, stock, and reviewer receipts before notifying facilities or patients about custody medication recalls.", "receipts": ["patient_ref", "medication_ref", "recall_scope", "product_match_status", "exposure_match_status", "facility_stock_status", "review_status", "decision"]},
    {"id": "reentryhealth.community_care_warm_handoff_packet", "name": "Community Care Warm Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["bop.reentry", "samhsa.find_help", "healthcaregov.special_enrollment_period"], "one": "Prepare community care warm handoffs with release date, medications, appointment/referral, coverage handoff, and receipt.", "problem": "Agents need release, medication, appointment/referral, coverage, and consent receipts before routing reentry care continuity.", "receipts": ["patient_ref", "release_ref", "medication_scope", "appointment_referral_scope", "coverage_handoff_status", "consent_status", "decision"]},
]

QUARANTINE = [
    {"item": "Correctional intake, medication reconciliation, chronic care, mental-health risk, substance-use withdrawal/MOUD, or infectious-disease screening completed without custody/source/privacy/urgent-review receipt", "url": URLS["bop.medical_care"], "reason": "Correctional intake and clinical workflows require custody, medical, medication, risk, privacy, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use correctional intake, medication continuity, chronic care, mental-health referral, substance-use withdrawal/MOUD, and infectious disease screening packets."},
    {"item": "Jail booking medication transfer, segregation round, specialty referral, emergency handoff, record release, observed administration, controlled-medication count, or formulary substitution completed without custody/source/chain/security/reviewer receipt", "url": URLS["bop.medical_care"], "reason": "Correctional medication and referral workflows need custody, property, chain-of-custody, security, privacy, transport, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use booking medication transfer, segregation health round, specialty referral, emergency handoff, consent release, observed administration, count discrepancy, and formulary substitution packets."},
    {"item": "Release medication supply, respiratory testing, STI/bloodborne referral, release coverage navigation, nonformulary authorization, or offsite transport authorization completed without release/test/referral/coverage/payer/privacy receipt", "url": URLS["healthcaregov.incarcerated_people"], "reason": "Release, testing, benefit, and authorization workflows can create access and financial risk without release, test, coverage, payer, and privacy boundaries.", "risk": "financial", "safe_alternative": "Use release medication supply, respiratory testing, intake STI/bloodborne referral, release coverage navigation, nonformulary authorization, and offsite transport authorization packets."},
    {"item": "Custody medication reaction or injury/use-of-force health review completed without drug/injury/source/severity/FDA/reporting/privacy/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Correctional adverse-event and injury-review workflows need drug or incident source, severity, FDA/reporting context, privacy, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use custody medication reaction and injury/use-of-force health review packets."},
    {"item": "Release-care message, custody medication recall, or community care warm handoff completed without authorized-recipient/source/product/exposure/coverage/consent receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Correctional messaging, recall, and reentry workflows require recipient authority, privacy, product/exposure match, coverage, consent, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use release-care instruction, custody medication recall, and community care warm handoff packets."},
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
    marker = "## Batch 156 - Correctional health medication intake injury testing and reentry"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for BOP medical care, mental health, substance abuse treatment, and reentry; CDC correctional health and respiratory viruses; PREA Resource Center; HealthCare.gov incarcerated people, special enrollment, prior authorization and appeals; SAMHSA treatment, 988 and Find Help; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging contexts.\n\n{rows}\n")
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
        "Correctional intake medical screening medication continuity chronic care mental-health substance-use and infectious disease workflow",
        "Jail booking medication segregation health round specialty referral emergency handoff and custody medication workflow",
        "Correctional release testing coverage navigation nonformulary authorization and offsite transport workflow",
        "Correctional medication adverse-event injury use-of-force health review and PREA-sensitive workflow",
        "Correctional release-care notification medication recall and community reentry warm handoff workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "correctional intake medical screening endpoint",
        "custody medication administration endpoint",
        "release coverage navigation endpoint",
        "correctional adverse-event review endpoint",
        "custody medication recall endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "correctional health intake worker",
        "custody medication continuity worker",
        "correctional authorization worker",
        "correctional adverse-event and injury review worker",
        "reentry warm handoff and recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "correctional custody privacy boundary reviewer",
        "correctional medication continuity reviewer",
        "correctional substance-use withdrawal reviewer",
        "correctional release coverage reviewer",
        "correctional recall notification privacy reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "correctional health intake MCP tool",
        "custody medication MCP tool",
        "correctional testing MCP tool",
        "reentry coverage navigation MCP tool",
        "correctional medication recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.correctional_health_medication_intake_injury_testing_benefits_authorization_adverse_event_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Correctional Health Medication, Intake, Injury, Testing, Benefits, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 156 completed: `{NOW}`

This slice adds correctional medical intake, medication continuity
reconciliation, chronic-condition care plans, mental-health/suicide-risk
referrals, substance-use withdrawal/MOUD packets, infectious-disease screening,
booking medication property transfer, segregation health rounds, specialty
referral requests, emergency response handoffs, incarcerated-patient consent
release/privacy packets, observed medication administration, controlled
medication count discrepancies, formulary substitution review, release
medication supply, respiratory symptom/testing, intake STI/bloodborne
referrals, release health-coverage navigation, nonformulary medication
authorization, offsite specialty transport authorization, medication reactions,
injury/use-of-force health reviews, release-care instructions, custody
medication recall notices, and community care warm handoffs.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Correctional intake and clinical workflows need patient, custody, intake,
  medication, risk, infectious-disease, mental-health, substance-use, privacy,
  and reviewer receipts.
- Custody medication and referral workflows need chain-of-custody, property,
  administration, count, formulary, transport, security, and reviewer receipts.
- Release, benefit, authorization, and reentry workflows need release date,
  coverage, special enrollment, prior authorization, payer, referral, consent,
  and handoff receipts.
- Adverse-event, injury, messaging, and recall workflows need FDA/PREA/source
  context, severity, reporting caveat, authorized recipient, opt-out, product
  match, exposure match, and reviewer receipts.

## Honest Gaps

- No package was installed and no BOP, CDC, PREA Resource Center,
  HealthCare.gov, SAMHSA, HHS, FDA, DailyMed, RxNorm, MedlinePlus, Twilio,
  cloud resource, paid API, secret, browser, container, correctional facility,
  jail system, prison system, EHR, pharmacy, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any correctional health, intake, injury,
  testing, benefit, authorization, adverse-event, messaging, recall, or
  production custody system integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 156 Expansion"
    text = path.read_text() if path.exists() else "# Correctional Health / Intake / Medication / Testing / Benefits / Reentry Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Intake and continuity: medical screening, medication reconciliation,
  chronic-condition planning, mental-health referral, substance-use withdrawal,
  infectious-disease screening, booking medication transfer, and segregation
  health rounds.
- Custody medication and care routing: specialty referral, emergency handoff,
  record release, observed administration, count discrepancy, formulary
  substitution, release medication supply, and respiratory testing.
- Benefits and authorization: release coverage navigation, nonformulary
  medication authorization, offsite specialty transport authorization, and
  community care warm handoff.
- Safety and messaging: medication reactions, injury/use-of-force review,
  release-care instructions and custody medication recalls.

Representative Batch 156 action IDs:

{action_ids}

Primary Batch 156 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 156 added correctional health medication management, intake, injury,
testing, benefit, authorization, adverse-event, messaging, and recall workflow
actions. High-fit additions include correctional intake screening, medication
continuity reconciliation, chronic-care plans, mental-health/suicide-risk
referrals, substance-use withdrawal/MOUD packets, infectious-disease
screening, booking medication transfer, segregation health rounds, specialty
referrals, emergency handoffs, consent release/privacy packets, observed
administration, count discrepancies, formulary substitution, release
medication supply, respiratory testing, intake STI/bloodborne referrals,
release coverage navigation, nonformulary authorization, offsite transport,
medication reactions, injury/use-of-force health reviews, release-care
messages, custody recalls, and community care warm
handoffs.

Strategic finding:

Teleon should treat correctional health workflows as patient, custody, intake,
medication, risk, testing, injury, privacy, chain-of-custody, transport,
coverage, release, FDA/PREA source, authorized-recipient, opt-out, product
match, exposure match, and clinical review receipt work.

No packages were installed. No BOP, CDC, PREA Resource Center, HealthCare.gov,
SAMHSA, HHS, FDA, DailyMed, RxNorm, MedlinePlus, Twilio, cloud, paid API,
secret, browser, container, correctional facility, jail system, prison system,
EHR, pharmacy, payer portal, authorization platform, messaging platform, or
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
        "BOP medical care, mental health, substance abuse treatment and reentry; CDC correctional health and respiratory viruses; PREA Resource Center; HealthCare.gov incarcerated people, special enrollment, prior authorization and appeals; SAMHSA treatment, 988 and Find Help; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging sources",
        "Correctional clinical workflows covering intake, medication continuity, chronic care, mental health, substance use, infectious disease, booking transfer, segregation rounds, referrals, emergency handoffs, record release, and observed administration",
        "Correctional benefits, authorization, adverse-event, messaging, recall and reentry workflows covering release medication, respiratory/STI testing, coverage navigation, nonformulary authorization, offsite transport, reactions, injury review, recalls, and warm handoffs",
    ]
    state["batch_156"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_156"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 156 - Correctional health medication intake injury testing and reentry"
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

- Correctional intake and clinical workflows need patient, custody, intake,
  medication, risk, infectious-disease, mental-health, substance-use, privacy,
  and reviewer receipts.
- Custody medication and referral workflows need chain-of-custody, property,
  administration, count, formulary, transport, security, and reviewer receipts.
- Release, benefit, authorization, and reentry workflows need release date,
  coverage, special enrollment, prior authorization, payer, referral, consent,
  and handoff receipts.
- Adverse-event, injury, messaging, and recall workflows need FDA/PREA/source
  context, severity, reporting caveat, authorized recipient, opt-out, product
  match, exposure match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No BOP, CDC, PREA Resource Center, HealthCare.gov, SAMHSA, HHS, FDA,
  DailyMed, RxNorm, MedlinePlus, Twilio, cloud resource, paid API, secret,
  browser, container, correctional facility, jail system, prison system, EHR,
  pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 156" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 156

Completed correctional health medication management, intake, injury, testing,
benefits, authorization, adverse-event, messaging, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit correctional-health, intake, injury, testing, benefit,
authorization, adverse-event, messaging, and recall candidates:

- `correctionalhealth.intake_medical_screening_packet`
- `correctionalhealth.medication_continuity_reconciliation_packet`
- `correctionalhealth.mental_health_suicide_risk_referral_packet`
- `correctionalhealth.substance_use_withdrawal_moud_packet`
- `jailhealth.booking_medication_property_transfer_packet`
- `custodymedication.controlled_medication_count_discrepancy_packet`
- `custodymedication.release_medication_supply_packet`
- `correctionalbenefits.release_health_coverage_navigation_packet`
- `correctionalauth.offsite_specialty_transport_authorization_packet`
- `correctionaladverseevent.injury_use_of_force_health_review_packet`
- `correctionalrecall.custody_medication_recall_packet`
- `reentryhealth.community_care_warm_handoff_packet`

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
