#!/usr/bin/env python3
"""Append Batch 155 college campus health clinic, student injury, immunization, testing, benefits, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 155
SLICE = "college campus health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, messaging, and recall workflows"
NEXT_SLICE = "correctional health medication management, intake, injury, testing, benefits, authorization, adverse-event, messaging, and recall workflows"
REPORT = "college-campus-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-messaging-recall-worker-actions.md"
PATTERNS = "college-campus-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-messaging-recall-patterns.json"
USE_CASE = "college-campus-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-messaging-recall.md"

SOURCES = [
    ("cdc.sti_clinical_guidance", "CDC STI Clinical Guidance", "https://www.cdc.gov/sti/hcp/clinical-guidance/index.html", "CDC", "Official CDC sexually transmitted infections clinical guidance context."),
    ("cdc.contraception", "CDC Contraception", "https://www.cdc.gov/contraception/", "CDC", "Official CDC contraception context."),
    ("cdc.meningococcal_vaccines", "CDC Meningococcal Vaccines", "https://www.cdc.gov/meningococcal/vaccines/index.html", "CDC", "Official CDC meningococcal vaccine context."),
    ("cdc.meningococcal_risk_factors", "CDC Meningococcal Risk Factors", "https://www.cdc.gov/meningococcal/about/risk-factors.html", "CDC", "Official CDC meningococcal risk factor context."),
    ("ed.campus_security", "Department Of Education Campus Security", "https://www.ed.gov/teaching-and-administration/safe-learning-environments/school-safety-and-security/campus-security", "U.S. Department of Education", "Official Department of Education campus security context."),
    ("ed.ferpa", "FERPA", "https://studentprivacy.ed.gov/ferpa", "U.S. Department of Education", "Official FERPA context from the Student Privacy Policy Office."),
    ("studentprivacy.ferpa", "Eligible Student Guide To FERPA", "https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa", "U.S. Department of Education", "Official FERPA guide context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("samhsa.988", "SAMHSA 988", "https://www.samhsa.gov/mental-health/988", "SAMHSA", "Official SAMHSA 988 context."),
    ("samhsa.find_help", "SAMHSA Find Help", "https://www.samhsa.gov/find-help", "SAMHSA", "Official SAMHSA find-help context."),
    ("cdc.heads_up", "CDC HEADS UP", "https://www.cdc.gov/heads-up/", "CDC", "Official CDC HEADS UP concussion and brain injury context."),
    ("cdc.immunization_schedules", "CDC Immunization Schedules", "https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html", "CDC", "Official CDC context for child/adolescent and adult immunization schedules."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
    ("cdc.respiratory_viruses", "CDC Respiratory Viruses", "https://www.cdc.gov/respiratory-viruses/", "CDC", "Official CDC respiratory viruses context."),
    ("vaers.home", "VAERS", "https://vaers.hhs.gov/", "HHS / CDC / FDA", "Official VAERS adverse-event reporting system context."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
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
        "deterministic_first_path": "collect_college_campus_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_college_campus_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_decision_to_clinician_counselor_student_services_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "student_visit_injury_test_medication_benefit_authorization_message_or_recall_scope_recorded",
            "clinical_privacy_ferpa_hipaa_financial_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + student_visit_injury_test_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_college_campus_health_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_college_campus_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_college_campus_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_student_visit_injury_test_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_college_campus_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "student_visit_injury_test_medication_benefit_authorization_message_recall_ref",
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
    {"id": "collegehealth.student_health_visit_intake_packet", "name": "College Student Health Visit Intake Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ed.ferpa", "hhs.hipaa_privacy_rule", "ed.campus_security"], "one": "Prepare college student health visit intake packets with student identity, visit concern, FERPA/HIPAA boundary, and receipt.", "problem": "Agents need student, visit, privacy, and reviewer receipts before routing campus clinic care tasks.", "receipts": ["student_ref", "visit_ref", "presenting_concern_scope", "ferpa_hipaa_boundary", "review_status", "decision"]},
    {"id": "collegehealth.student_record_consent_release_packet", "name": "College Student Record Consent Release Packet", "cat": "security_compliance", "score": 50, "sources": ["ed.ferpa", "studentprivacy.ferpa", "hhs.hipaa_privacy_rule"], "one": "Review student health-record release packets with education-record scope, health-record scope, consent, authorized recipient, and receipt.", "problem": "Agents need FERPA/HIPAA, consent, recipient, and minimum-necessary receipts before sharing campus health context.", "receipts": ["student_ref", "record_scope", "consent_status", "authorized_recipient", "ferpa_hipaa_boundary", "decision"]},
    {"id": "collegehealth.mental_health_crisis_referral_packet", "name": "College Mental Health Crisis Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.988", "samhsa.find_help", "hhs.hipaa_privacy_rule"], "one": "Route campus mental-health crisis referral packets with risk signal, crisis resource, privacy boundary, escalation status, and receipt.", "problem": "Agents need risk, resource, privacy, escalation, and human-review receipts before routing campus crisis tasks.", "receipts": ["student_ref", "risk_signal_scope", "resource_scope", "privacy_scope", "escalation_status", "review_status", "decision"]},
    {"id": "collegehealth.campus_safety_emergency_handoff_packet", "name": "Campus Safety Emergency Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ed.campus_security", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare campus safety emergency handoffs with incident source, care concern, authorized recipient, message boundary, and receipt.", "problem": "Agents need incident, care, recipient, privacy, and escalation receipts before routing campus safety handoffs.", "receipts": ["student_ref", "incident_ref", "care_concern_scope", "authorized_recipient", "message_boundary", "escalation_status", "decision"]},
    {"id": "collegehealth.sexual_health_confidential_visit_packet", "name": "College Sexual Health Confidential Visit Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.sti_clinical_guidance", "cdc.contraception", "hhs.hipaa_privacy_rule"], "one": "Prepare confidential sexual-health visit packets with concern, testing/counseling scope, contraception source, privacy boundary, and receipt.", "problem": "Agents need confidential visit, testing, counseling, contraception, and privacy receipts before routing campus sexual-health workflows.", "receipts": ["student_ref", "visit_ref", "testing_scope", "counseling_scope", "contraception_source_scope", "privacy_scope", "decision"]},
    {"id": "campusclinic.chronic_condition_action_plan_packet", "name": "Campus Chronic Condition Action Plan Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.drug_information", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare campus chronic-condition action plans with condition, medication, emergency plan, academic support boundary, and receipt.", "problem": "Agents need condition, medication, emergency, academic-boundary, and privacy receipts before routing chronic campus care.", "receipts": ["student_ref", "condition_ref", "medication_scope", "emergency_plan_scope", "academic_support_boundary", "decision"]},
    {"id": "campusclinic.concussion_return_to_class_packet", "name": "Campus Concussion Return-To-Class Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.heads_up", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Route campus concussion return-to-class packets with injury source, symptoms, academic accommodation boundary, privacy, and review receipt.", "problem": "Agents need injury, symptom, accommodation, education-record, privacy, and reviewer receipts before concussion follow-up.", "receipts": ["student_ref", "injury_ref", "symptom_scope", "return_to_class_scope", "accommodation_boundary", "review_status", "decision"]},
    {"id": "campusclinic.sports_injury_medication_packet", "name": "Campus Sports Injury Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.heads_up", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare campus sports-injury medication packets with injury, medication, red-flag caveat, athletic participation boundary, and receipt.", "problem": "Agents need injury, medication, red-flag, participation, and reviewer receipts before routing sports injury medication guidance.", "receipts": ["student_ref", "injury_ref", "medication_scope", "red_flag_caveat", "participation_boundary", "review_status", "decision"]},
    {"id": "campusmedication.medication_administration_storage_packet", "name": "Campus Medication Administration Storage Packet", "cat": "legal_ops", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_security_rule"], "one": "Prepare campus medication administration/storage packets with medication vocabulary, dose/time, storage boundary, authorization, and receipt.", "problem": "Agents need medication, dose, storage, authorization, and security receipts before routing campus medication administration.", "receipts": ["student_ref", "medication_ref", "rxnorm_scope", "dose_time_scope", "storage_boundary", "authorization_status", "decision"]},
    {"id": "campusmedication.rescue_medication_availability_packet", "name": "Campus Rescue Medication Availability Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medication_errors"], "one": "Check campus rescue-medication availability with medication label, location, expiration, emergency plan, and reviewer receipt.", "problem": "Agents need rescue-medication, expiration, location, emergency-plan, and reviewer receipts before routing campus readiness tasks.", "receipts": ["student_ref", "medication_ref", "label_scope", "location_scope", "expiration_status", "emergency_plan_scope", "review_status", "decision"]},
    {"id": "campusimmunization.meningococcal_requirement_packet", "name": "Campus Meningococcal Requirement Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.meningococcal_vaccines", "cdc.meningococcal_risk_factors", "cdc.vaccine_information_statements"], "one": "Prepare campus meningococcal requirement packets with vaccine source, risk context, VIS status, student record boundary, and receipt.", "problem": "Agents need vaccine, risk, VIS, record, and privacy receipts before routing campus immunization requirements.", "receipts": ["student_ref", "vaccine_ref", "risk_scope", "vis_status", "record_boundary", "decision"]},
    {"id": "campusimmunization.immunization_record_gap_packet", "name": "Campus Immunization Record Gap Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.immunization_schedules", "cdc.vaccine_information_statements", "ed.ferpa"], "one": "Identify campus immunization record gaps with schedule source, student-record scope, notification boundary, and receipt.", "problem": "Agents need schedule, vaccine, record, notification, and privacy receipts before routing campus immunization follow-up.", "receipts": ["student_ref", "immunization_record_ref", "schedule_scope", "gap_scope", "notification_boundary", "decision"]},
    {"id": "campusimmunization.vis_delivery_consent_packet", "name": "Campus VIS Delivery Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["cdc.vaccine_information_statements", "cdc.immunization_schedules", "ed.ferpa"], "one": "Track campus vaccine information statement delivery and consent with vaccine, recipient, timestamp, student-record scope, and receipt.", "problem": "Agents need VIS, consent, vaccine, and student-record receipts before routing campus vaccination events.", "receipts": ["student_ref", "vaccine_ref", "vis_delivery_status", "consent_status", "timestamp_scope", "decision"]},
    {"id": "campustesting.sti_test_result_followup_packet", "name": "Campus STI Test Result Follow-Up Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cdc.sti_clinical_guidance", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Prepare STI test-result follow-up packets with test source, result boundary, counseling/referral scope, authorized recipient, and receipt.", "problem": "Agents need test, result, counseling, referral, privacy, and message receipts before routing STI follow-up.", "receipts": ["student_ref", "test_ref", "result_boundary", "counseling_scope", "authorized_recipient", "message_boundary", "decision"]},
    {"id": "campustesting.respiratory_virus_test_followup_packet", "name": "Campus Respiratory Virus Test Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.respiratory_viruses", "ed.ferpa", "twilio.messaging_compliance"], "one": "Prepare respiratory-virus test follow-up with result source, class/residence boundary, authorized recipient, message boundary, and receipt.", "problem": "Agents need test, class/residence boundary, privacy, recipient, and message receipts before campus illness follow-up.", "receipts": ["student_ref", "test_ref", "result_scope", "class_residence_boundary", "authorized_recipient", "message_boundary", "decision"]},
    {"id": "campustesting.pregnancy_contraception_counseling_packet", "name": "Campus Pregnancy Contraception Counseling Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.contraception", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route pregnancy/contraception counseling packets with student concern, counseling source, medication context, privacy boundary, and receipt.", "problem": "Agents need concern, counseling, medication, privacy, and reviewer receipts before routing campus reproductive-health counseling.", "receipts": ["student_ref", "concern_scope", "counseling_source_scope", "medication_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "campusbenefits.student_health_fee_service_packet", "name": "Student Health Fee Service Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare student health fee service packets with service scope, coverage caveat, student-record/privacy boundary, and receipt.", "problem": "Agents need service, coverage, student-record, and privacy receipts before explaining campus clinic service coverage.", "receipts": ["student_ref", "service_ref", "coverage_scope", "fee_caveat", "privacy_scope", "decision"]},
    {"id": "campusbenefits.medicaid_or_plan_referral_packet", "name": "Campus Medicaid Or Plan Referral Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "hhs.hipaa_privacy_rule"], "one": "Prepare Medicaid or student-plan referral packets with service, payer, authorization/appeal caveat, privacy boundary, and receipt.", "problem": "Agents need service, payer, authorization, appeal, and privacy receipts before routing external coverage referrals.", "receipts": ["student_ref", "coverage_ref", "service_scope", "payer_scope", "authorization_caveat", "appeal_caveat", "decision"]},
    {"id": "campusauth.medication_prior_authorization_packet", "name": "Campus Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare campus medication prior-authorization packets with drug, diagnosis, student visit evidence, payer status, and receipt.", "problem": "Agents need drug, diagnosis, visit evidence, payer, and authorization receipts before routing campus medication authorization work.", "receipts": ["student_ref", "authorization_ref", "drug_scope", "diagnosis_scope", "visit_evidence_scope", "payer_status", "decision"]},
    {"id": "campusauth.specialist_referral_authorization_packet", "name": "Campus Specialist Referral Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "hhs.hipaa_privacy_rule"], "one": "Prepare campus specialist referral authorizations with service need, medical necessity, payer status, appeal caveat, and receipt.", "problem": "Agents need referral, service, payer, appeal, and privacy receipts before routing campus specialist authorizations.", "receipts": ["student_ref", "referral_ref", "service_need_scope", "medical_necessity_scope", "payer_status", "appeal_caveat", "decision"]},
    {"id": "campusadverseevent.medication_reaction_packet", "name": "Campus Medication Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route campus medication reaction packets with drug exposure, symptom severity, FDA reporting context, privacy, and reviewer receipt.", "problem": "Agents need drug, symptom, severity, FDA, privacy, and reviewer receipts before routing campus medication adverse events.", "receipts": ["student_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "fda_reporting_context", "review_status", "decision"]},
    {"id": "campusadverseevent.vaccine_adverse_event_packet", "name": "Campus Vaccine Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["vaers.home", "cdc.vaccine_information_statements", "fda.medwatch"], "one": "Route campus vaccine adverse-event packets with vaccine, VIS status, severity, VAERS context, privacy, and clinician receipt.", "problem": "Agents need vaccine, VIS, severity, VAERS, privacy, and reviewer receipts before routing campus vaccine safety follow-up.", "receipts": ["student_ref", "vaccine_ref", "vis_status", "severity_scope", "vaers_context", "review_status", "decision"]},
    {"id": "campusmessaging.aftercare_instruction_packet", "name": "Campus Aftercare Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Prepare campus aftercare instructions with education source, authorized recipient, privacy boundary, opt-out, and receipt.", "problem": "Agents need education-source, recipient, privacy, and opt-out receipts before sending campus aftercare messages.", "receipts": ["student_ref", "visit_ref", "education_source_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "campusmessaging.test_result_followup_message_packet", "name": "Campus Test Result Follow-Up Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "cdc.sti_clinical_guidance"], "one": "Prepare campus test-result follow-up messages with result source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need result, recipient, privacy, and opt-out receipts before sending campus test follow-up messages.", "receipts": ["student_ref", "test_ref", "result_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "campusrecall.campus_dispensed_medication_recall_packet", "name": "Campus Dispensed Medication Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare campus-dispensed medication recall notices with FDA source, product match, exposed student match, authorized recipient, and receipt.", "problem": "Agents need recall, product, exposure, recipient, and reviewer receipts before notifying students about campus medication recalls.", "receipts": ["student_ref", "medication_ref", "recall_scope", "product_match_status", "exposure_match_status", "authorized_recipient", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "College student health intake, record release, mental-health crisis referral, campus safety handoff, or sexual-health confidential visit completed without student/source/FERPA/HIPAA/consent/escalation/reviewer receipt", "url": URLS["ed.ferpa"], "reason": "Campus health workflows require student identity, education-record, health-record, confidentiality, consent, escalation, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use college intake, student record release, mental-health crisis referral, campus safety handoff, and sexual-health confidential visit packets."},
    {"item": "Campus chronic condition, concussion, sports injury, medication administration, rescue medication, immunization, STI, respiratory, or contraception workflow completed without source/medication/test/vaccine/privacy/reviewer receipt", "url": URLS["cdc.sti_clinical_guidance"], "reason": "Campus medication, injury, immunization, and testing workflows need clinical source, medication, test, vaccine, privacy, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use chronic action plan, concussion return-to-class, sports injury, medication administration/storage, rescue medication, immunization, STI, respiratory test, and contraception counseling packets."},
    {"item": "Campus student health fee, plan referral, medication prior authorization, or specialist referral authorization completed without service/drug/source/payer/evidence/privacy/appeal receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Campus benefit and authorization workflows can create financial or access risk without service, payer, evidence, appeal, and privacy boundaries.", "risk": "financial", "safe_alternative": "Use student health fee service, Medicaid or plan referral, medication prior authorization, and specialist referral authorization packets."},
    {"item": "Campus medication reaction or vaccine adverse-event workflow completed without drug/vaccine/source/severity/FDA-or-VAERS/privacy/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Campus adverse-event workflows require medication or vaccine source, severity, FDA/VAERS context, privacy, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use campus medication reaction and vaccine adverse-event packets."},
    {"item": "Campus aftercare, test-result message, or medication recall notice completed without authorized-recipient/opt-out/source/product/exposure/reviewer receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Campus messaging and recall workflows require authorized recipient, opt-out, source, product/exposure match, and privacy receipts.", "risk": "privacy", "safe_alternative": "Use aftercare instruction, test-result follow-up, and campus-dispensed medication recall packets."},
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
    marker = "## Batch 155 - College campus health clinic student injury immunization testing and messaging"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC STI clinical guidance, contraception, meningococcal vaccines and risk factors, HEADS UP, immunization schedules, VIS, and respiratory viruses; Department of Education campus security and FERPA; HHS HIPAA; SAMHSA 988 and Find Help; VAERS; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; HealthCare.gov authorization and appeals; and Twilio messaging contexts.\n\n{rows}\n")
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
        "College campus health intake record release mental-health crisis sexual-health and campus safety workflow",
        "Campus chronic condition concussion sports injury medication administration rescue medication and immunization workflow",
        "Campus STI respiratory pregnancy contraception test result and counseling workflow",
        "Campus benefit plan referral medication prior authorization and specialist referral authorization workflow",
        "Campus adverse-event aftercare test-result messaging and medication recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "campus health visit intake endpoint",
        "campus mental-health crisis referral endpoint",
        "campus STI test follow-up endpoint",
        "campus medication authorization endpoint",
        "campus medication recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "campus student health record privacy worker",
        "campus injury concussion follow-up worker",
        "campus immunization testing worker",
        "campus benefit authorization worker",
        "campus adverse-event messaging and recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "campus FERPA HIPAA boundary reviewer",
        "campus mental-health crisis escalation reviewer",
        "campus sexual-health confidentiality reviewer",
        "campus benefit authorization reviewer",
        "campus test-result message privacy reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "campus health clinic MCP tool",
        "campus student injury MCP tool",
        "campus STI testing MCP tool",
        "campus medication authorization MCP tool",
        "campus medication recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.college_campus_health_clinic_student_injury_immunization_testing_benefits_authorization_adverse_event_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# College Campus Health Clinic, Student Injury, Immunization, Testing, Benefits, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 155 completed: `{NOW}`

This slice adds campus health visit intake, student record consent release,
mental-health crisis referrals, campus safety emergency handoffs, sexual-health
confidential visits, chronic condition action plans, concussion return-to-class,
sports injury medication packets, medication administration/storage, rescue
medication availability, meningococcal requirements, immunization record gaps,
VIS consent, STI test follow-up, respiratory-virus test follow-up,
pregnancy/contraception counseling, student health fee service packets, plan
referrals, medication prior authorization, specialist referral authorization,
medication reactions, vaccine adverse events, aftercare instructions,
test-result follow-up messages, and campus-dispensed medication recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Campus health workflows need student, visit, education-record,
  health-record, FERPA/HIPAA, consent, confidentiality, crisis escalation, and
  reviewer receipts.
- Injury, medication, immunization, STI, respiratory, contraception, and
  testing workflows need clinical source, medication, vaccine, test, privacy,
  counseling, and reviewer receipts.
- Benefit and authorization workflows need service, payer, authorization,
  evidence, appeal, student-plan, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

## Honest Gaps

- No package was installed and no CDC, Department of Education, HHS, SAMHSA,
  FDA, DailyMed, RxNorm, MedlinePlus, HealthCare.gov, Twilio, VAERS, cloud
  resource, paid API, secret, browser, container, campus health clinic,
  student information system, EHR, pharmacy, payer portal, authorization
  platform, messaging platform, campus safety system, or production care
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any campus health, student injury,
  immunization, testing, benefit, authorization, adverse-event, messaging,
  recall, or production campus system integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 155 Expansion"
    text = path.read_text() if path.exists() else "# College Campus Health / Student Injury / Immunization / Testing / Benefits / Messaging Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Campus health front door: visit intake, record release, mental-health crisis
  referrals, campus safety handoffs, sexual-health confidential visits, and
  chronic condition plans.
- Student injury and medication: concussion return-to-class, sports injury
  medication, medication administration/storage, and rescue medication
  readiness.
- Immunization and testing: meningococcal requirements, immunization gaps, VIS
  consent, STI testing, respiratory testing, and contraception counseling.
- Benefits and follow-up: student health fee services, plan referrals,
  medication prior authorization, specialist referral authorization, adverse
  events, aftercare, test-result messages, and recall notices.

Representative Batch 155 action IDs:

{action_ids}

Primary Batch 155 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 155 added college campus health clinic medication management, student
injury, immunization, testing, benefit, authorization, adverse-event,
messaging, and recall workflow actions. High-fit additions include campus
health intake, student record release, mental-health crisis referral, campus
safety handoff, sexual-health confidential visits, chronic action plans,
concussion return-to-class, sports injury medication, medication
administration/storage, rescue medication availability, meningococcal
requirements, immunization gaps, VIS consent, STI test follow-up,
respiratory-virus follow-up, pregnancy/contraception counseling, student health
fee service packets, plan referrals, medication prior authorization,
specialist referral authorization, medication reactions, vaccine adverse
events, aftercare messages, test-result follow-up messages, and medication
recall notices.

Strategic finding:

Teleon should treat campus health workflows as student, visit, education
record, health record, FERPA/HIPAA, consent, confidentiality, crisis
escalation, medication, injury, test, immunization, payer, FDA/VAERS source,
authorized-recipient, opt-out, product or vaccine match, and clinical review
receipt work.

No packages were installed. No CDC, Department of Education, HHS, SAMHSA, FDA,
DailyMed, RxNorm, MedlinePlus, HealthCare.gov, Twilio, VAERS, cloud, paid API,
secret, browser, container, campus health clinic, student information system,
EHR, pharmacy, payer portal, authorization platform, messaging platform,
campus safety system, or production care system was used by this batch.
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
        "CDC STI clinical guidance, contraception, meningococcal vaccines/risk, HEADS UP, immunization schedules, VIS and respiratory viruses; Department of Education campus security and FERPA; HHS HIPAA; SAMHSA 988 and Find Help; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; HealthCare.gov authorization and appeals; and Twilio messaging sources",
        "Campus health workflows covering intake, record release, mental-health crisis referral, campus safety handoff, confidential sexual-health visits, chronic action plans, concussion follow-up, sports injuries, medication administration, rescue medication, and immunization requirements",
        "Campus testing, benefit, authorization, adverse-event, messaging, and recall workflows covering STI/respiratory testing, contraception counseling, student-plan referrals, prior authorization, adverse events, aftercare, test messages, and recalls",
    ]
    state["batch_155"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_155"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 155 - College campus health clinic student injury immunization testing and messaging"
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

- Campus health workflows need student, visit, education-record,
  health-record, FERPA/HIPAA, consent, confidentiality, crisis escalation, and
  reviewer receipts.
- Injury, medication, immunization, STI, respiratory, contraception, and
  testing workflows need clinical source, medication, vaccine, test, privacy,
  counseling, and reviewer receipts.
- Benefit and authorization workflows need service, payer, authorization,
  evidence, appeal, student-plan, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, Department of Education, HHS, SAMHSA, FDA, DailyMed, RxNorm,
  MedlinePlus, HealthCare.gov, Twilio, VAERS, cloud resource, paid API,
  secret, browser, container, campus health clinic, student information system,
  EHR, pharmacy, payer portal, authorization platform, messaging platform,
  campus safety system, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 155" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 155

Completed college campus health clinic medication management, student injury,
immunization, testing, benefits, authorization, adverse-event, messaging, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit campus-health, student injury, immunization, testing, benefit,
authorization, adverse-event, messaging, and recall candidates:

- `collegehealth.student_health_visit_intake_packet`
- `collegehealth.mental_health_crisis_referral_packet`
- `collegehealth.sexual_health_confidential_visit_packet`
- `campusclinic.concussion_return_to_class_packet`
- `campusmedication.rescue_medication_availability_packet`
- `campusimmunization.meningococcal_requirement_packet`
- `campustesting.sti_test_result_followup_packet`
- `campusbenefits.medicaid_or_plan_referral_packet`
- `campusauth.medication_prior_authorization_packet`
- `campusadverseevent.medication_reaction_packet`
- `campusrecall.campus_dispensed_medication_recall_packet`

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
