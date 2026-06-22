#!/usr/bin/env python3
"""Append Batch 154 school health clinic, student injury, immunization, testing, benefits, authorization, adverse-event, family messaging, and recall actions."""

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
BATCH = 154
SLICE = "school health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, family messaging, and recall workflows"
NEXT_SLICE = "college campus health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, messaging, and recall workflows"
REPORT = "school-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-family-messaging-recall-worker-actions.md"
PATTERNS = "school-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-family-messaging-recall-patterns.json"
USE_CASE = "school-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-family-messaging-recall.md"

SOURCES = [
    ("cdc.healthy_schools_about", "CDC Healthy Schools", "https://www.cdc.gov/healthy-schools/about/index.html", "CDC", "Official CDC Healthy Schools context."),
    ("cdc.heads_up", "CDC HEADS UP", "https://www.cdc.gov/heads-up/", "CDC", "Official CDC HEADS UP concussion and brain injury context."),
    ("cms.medicaid_school_based_services_smd", "CMS Medicaid School-Based Services Guidance", "https://www.medicaid.gov/federal-policy-guidance/downloads/smd23006.pdf", "Centers for Medicare & Medicaid Services", "Official CMS State Medicaid Director letter for school-based services."),
    ("ed.ferpa", "FERPA", "https://studentprivacy.ed.gov/ferpa", "U.S. Department of Education", "Official FERPA context from the Student Privacy Policy Office."),
    ("studentprivacy.ferpa", "Eligible Student Guide To FERPA", "https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa", "U.S. Department of Education", "Official FERPA guide context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("cdc.immunization_schedules", "CDC Immunization Schedules", "https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html", "CDC", "Official CDC context for child/adolescent and adult immunization schedules."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
    ("cdc.vaccines_for_children", "CDC Vaccines For Children Program", "https://www.cdc.gov/vaccines-for-children/", "CDC", "Official CDC context for VFC eligibility and program operations."),
    ("cdc.respiratory_viruses", "CDC Respiratory Viruses", "https://www.cdc.gov/respiratory-viruses/", "CDC", "Official CDC respiratory viruses context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("vaers.home", "VAERS", "https://vaers.hhs.gov/", "HHS / CDC / FDA", "Official VAERS adverse-event reporting system context."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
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
        "deterministic_first_path": "collect_school_health_student_injury_immunization_testing_benefit_authorization_adverse_event_family_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_school_health_student_injury_immunization_testing_benefit_authorization_adverse_event_family_message_or_recall_decision_to_nurse_clinician_family_school_admin_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "student_guardian_visit_injury_test_medication_benefit_authorization_message_or_recall_scope_recorded",
            "clinical_privacy_ferpa_hipaa_financial_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + student_guardian_visit_injury_test_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_school_health_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_school_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_school_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_student_guardian_visit_injury_test_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_school_health_student_injury_immunization_testing_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "student_guardian_visit_injury_test_medication_benefit_authorization_message_recall_ref",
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
    {"id": "schoolhealth.nurse_visit_intake_privacy_packet", "name": "School Nurse Visit Intake Privacy Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.healthy_schools_about", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare school nurse visit intake packets with student, guardian, presenting concern, FERPA/HIPAA boundary, and receipt.", "problem": "Agents need student, guardian, visit, school-record, health-record, and reviewer receipts before routing school clinic tasks.", "receipts": ["student_ref", "guardian_ref", "visit_ref", "presenting_concern_scope", "ferpa_hipaa_boundary", "review_status", "decision"]},
    {"id": "schoolhealth.student_health_record_release_packet", "name": "Student Health Record Release Packet", "cat": "security_compliance", "score": 50, "sources": ["ed.ferpa", "studentprivacy.ferpa", "hhs.hipaa_privacy_rule"], "one": "Review student health-record release packets with education-record scope, health-record scope, consent, recipient, and receipt.", "problem": "Agents need FERPA/HIPAA, consent, recipient, and minimum-necessary receipts before sharing student health context.", "receipts": ["student_ref", "guardian_ref", "record_scope", "consent_status", "authorized_recipient", "ferpa_hipaa_boundary", "decision"]},
    {"id": "schoolhealth.chronic_condition_action_plan_packet", "name": "School Chronic Condition Action Plan Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.healthy_schools_about", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare school chronic-condition action plans with condition, medication, emergency action, guardian consent, privacy boundary, and receipt.", "problem": "Agents need condition, medication, emergency, guardian, and privacy receipts before routing school action plans.", "receipts": ["student_ref", "condition_ref", "medication_scope", "emergency_action_scope", "guardian_consent_status", "review_status", "decision"]},
    {"id": "schoolhealth.emergency_contact_guardian_authorization_packet", "name": "Emergency Contact Guardian Authorization Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ed.ferpa", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Prepare emergency contact and guardian authorization packets with contact priority, consent, communication boundary, and receipt.", "problem": "Agents need guardian, contact, consent, and communication receipts before routing family notifications.", "receipts": ["student_ref", "guardian_ref", "contact_scope", "consent_status", "message_boundary", "decision"]},
    {"id": "schoolmedication.medication_administration_authorization_packet", "name": "School Medication Administration Authorization Packet", "cat": "legal_ops", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "ed.ferpa"], "one": "Prepare school medication administration authorizations with medication vocabulary, dose/time, prescriber/guardian authorization, and receipt.", "problem": "Agents need medication, dose, timing, prescriber, guardian, and school-record receipts before routing school medication administration.", "receipts": ["student_ref", "medication_ref", "rxnorm_scope", "dose_time_scope", "prescriber_authorization_status", "guardian_authorization_status", "decision"]},
    {"id": "schoolmedication.rescue_medication_availability_packet", "name": "School Rescue Medication Availability Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "cdc.medication_safety"], "one": "Check school rescue-medication availability with medication label, location, expiration, emergency action plan, and reviewer receipt.", "problem": "Agents need rescue-medication, expiration, location, emergency-plan, and reviewer receipts before routing school medication readiness tasks.", "receipts": ["student_ref", "medication_ref", "label_scope", "location_scope", "expiration_status", "emergency_action_scope", "review_status", "decision"]},
    {"id": "schoolmedication.field_trip_medication_packet", "name": "Field Trip Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "ed.ferpa", "twilio.messaging_compliance"], "one": "Prepare field-trip medication packets with trip, dose schedule, authorized staff, guardian consent, communication boundary, and receipt.", "problem": "Agents need trip, medication, staff authorization, guardian consent, and communication receipts before routing offsite medication plans.", "receipts": ["student_ref", "trip_ref", "medication_scope", "authorized_staff_scope", "guardian_consent_status", "message_boundary", "decision"]},
    {"id": "schoolmedication.diabetes_supplies_medication_packet", "name": "School Diabetes Supplies Medication Packet", "cat": "healthcare_admin", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare school diabetes supply/medication packets with medication, device/supply, emergency action, guardian consent, and receipt.", "problem": "Agents need medication, supply, emergency-plan, consent, and reviewer receipts before routing school diabetes care tasks.", "receipts": ["student_ref", "condition_ref", "medication_scope", "supply_scope", "emergency_action_scope", "guardian_consent_status", "decision"]},
    {"id": "studentinjury.concussion_return_to_learn_packet", "name": "Student Concussion Return-To-Learn Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.heads_up", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Route concussion return-to-learn packets with injury source, symptoms, academic accommodation boundary, privacy, and clinician review receipt.", "problem": "Agents need injury, symptom, accommodation, school-record, privacy, and reviewer receipts before routing concussion follow-up.", "receipts": ["student_ref", "injury_ref", "symptom_scope", "return_to_learn_scope", "accommodation_boundary", "review_status", "decision"]},
    {"id": "studentinjury.playground_sports_injury_triage_packet", "name": "Playground Sports Injury Triage Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.heads_up", "cdc.healthy_schools_about", "hhs.hipaa_privacy_rule"], "one": "Route playground/sports injury triage with incident source, symptoms, red-flag caveat, guardian notification, and receipt.", "problem": "Agents need incident, symptom, red-flag, guardian, and reviewer receipts before routing school injury escalation.", "receipts": ["student_ref", "incident_ref", "symptom_scope", "red_flag_caveat", "guardian_notification_status", "review_status", "decision"]},
    {"id": "studentinjury.first_aid_family_notification_packet", "name": "Student First Aid Family Notification Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare student first-aid family notifications with incident scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need incident, recipient, school-record, privacy, and opt-out receipts before sending family injury messages.", "receipts": ["student_ref", "incident_ref", "authorized_recipient", "message_boundary", "opt_out_status", "privacy_scope", "decision"]},
    {"id": "schoolimmunization.immunization_record_gap_packet", "name": "School Immunization Record Gap Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.immunization_schedules", "cdc.vaccine_information_statements", "ed.ferpa"], "one": "Identify school immunization record gaps with schedule source, school-record scope, guardian notification boundary, and receipt.", "problem": "Agents need schedule, record, guardian, and privacy receipts before routing school immunization follow-up.", "receipts": ["student_ref", "immunization_record_ref", "schedule_scope", "gap_scope", "guardian_notification_boundary", "decision"]},
    {"id": "schoolimmunization.vfc_eligibility_referral_packet", "name": "School VFC Eligibility Referral Packet", "cat": "finance_accounting", "score": 49, "sources": ["cdc.vaccines_for_children", "cms.medicaid_school_based_services_smd", "ed.ferpa"], "one": "Prepare school VFC eligibility referrals with age/coverage source, guardian consent, school-record privacy, and receipt.", "problem": "Agents need eligibility, coverage, guardian, and privacy receipts before routing school vaccine access support.", "receipts": ["student_ref", "vfc_ref", "eligibility_scope", "coverage_scope", "guardian_consent_status", "privacy_scope", "decision"]},
    {"id": "schoolimmunization.vis_delivery_consent_packet", "name": "School VIS Delivery Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["cdc.vaccine_information_statements", "cdc.immunization_schedules", "ed.ferpa"], "one": "Track school vaccine information statement delivery and consent with vaccine, recipient, timestamp, guardian scope, and receipt.", "problem": "Agents need VIS, guardian, consent, and school-record receipts before routing school vaccination events.", "receipts": ["student_ref", "vaccine_ref", "vis_delivery_status", "guardian_consent_status", "timestamp_scope", "decision"]},
    {"id": "schooltesting.respiratory_virus_test_followup_packet", "name": "School Respiratory Virus Test Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.respiratory_viruses", "ed.ferpa", "twilio.messaging_compliance"], "one": "Prepare respiratory-virus test follow-up packets with test result, school attendance boundary, family message boundary, and receipt.", "problem": "Agents need test, attendance, family-message, and privacy receipts before routing school respiratory illness follow-up.", "receipts": ["student_ref", "test_ref", "result_scope", "attendance_boundary", "authorized_recipient", "message_boundary", "decision"]},
    {"id": "schoolbenefits.medicaid_school_based_service_packet", "name": "Medicaid School-Based Service Packet", "cat": "finance_accounting", "score": 50, "sources": ["cms.medicaid_school_based_services_smd", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare Medicaid school-based service packets with service, student eligibility, consent/privacy boundary, documentation, and receipt.", "problem": "Agents need service, eligibility, documentation, FERPA/HIPAA, and guardian consent receipts before routing school-based Medicaid work.", "receipts": ["student_ref", "service_ref", "eligibility_scope", "documentation_scope", "consent_status", "ferpa_hipaa_boundary", "decision"]},
    {"id": "schoolbenefits.health_service_documentation_packet", "name": "School Health Service Documentation Packet", "cat": "finance_accounting", "score": 48, "sources": ["cms.medicaid_school_based_services_smd", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare school health service documentation packets with service log, practitioner scope, privacy boundary, and billing caveat receipt.", "problem": "Agents need service-log, practitioner, billing, and privacy receipts before routing school health documentation for reimbursement.", "receipts": ["student_ref", "service_ref", "service_log_scope", "practitioner_scope", "billing_caveat", "privacy_scope", "decision"]},
    {"id": "schoolauth.medication_administration_consent_packet", "name": "School Medication Administration Consent Packet", "cat": "legal_ops", "score": 50, "sources": ["dailymed.labels", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare medication administration consent packets with medication, prescriber order, guardian consent, staff authorization, and receipt.", "problem": "Agents need medication, prescriber, guardian, staff, and privacy receipts before school medication administration.", "receipts": ["student_ref", "medication_ref", "prescriber_order_status", "guardian_consent_status", "staff_authorization_scope", "privacy_scope", "decision"]},
    {"id": "schoolauth.school_health_referral_authorization_packet", "name": "School Health Referral Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["cms.medicaid_school_based_services_smd", "ed.ferpa", "hhs.hipaa_privacy_rule"], "one": "Prepare school health referral authorizations with service need, referral source, guardian consent, privacy, and payer caveat receipt.", "problem": "Agents need referral, service, guardian, payer, and privacy receipts before routing school health service authorizations.", "receipts": ["student_ref", "referral_ref", "service_need_scope", "guardian_consent_status", "payer_caveat", "privacy_scope", "decision"]},
    {"id": "schooladverseevent.medication_reaction_school_packet", "name": "School Medication Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route school medication reaction packets with drug exposure, symptom severity, guardian notification, FDA reporting caveat, and receipt.", "problem": "Agents need drug, symptom, severity, guardian, FDA, and reviewer receipts before routing school medication adverse events.", "receipts": ["student_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "guardian_notification_status", "fda_reporting_context", "decision"]},
    {"id": "schooladverseevent.vaccine_adverse_event_school_packet", "name": "School Vaccine Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["vaers.home", "cdc.vaccine_information_statements", "fda.medwatch"], "one": "Route school vaccine adverse-event packets with vaccine, VIS, severity, VAERS context, guardian notification, and clinician receipt.", "problem": "Agents need vaccine, VIS, adverse-event, severity, guardian, VAERS, and reviewer receipts before routing vaccine safety follow-up.", "receipts": ["student_ref", "vaccine_ref", "vis_status", "severity_scope", "vaers_context", "guardian_notification_status", "review_status", "decision"]},
    {"id": "schoolmessaging.family_aftercare_instruction_packet", "name": "Family Aftercare Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "ed.ferpa", "medlineplus.drug_information"], "one": "Prepare family aftercare instructions with education source, authorized recipient, school-record privacy, opt-out, and receipt.", "problem": "Agents need education-source, recipient, FERPA/privacy, and opt-out receipts before sending school clinic aftercare messages.", "receipts": ["student_ref", "visit_ref", "education_source_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "schoolmessaging.medication_refill_supply_reminder_packet", "name": "School Medication Refill Supply Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "ed.ferpa", "dailymed.labels"], "one": "Prepare school medication refill/supply reminders with medication, supply status, authorized recipient, privacy boundary, opt-out, and receipt.", "problem": "Agents need medication, supply, recipient, privacy, and opt-out receipts before sending refill or supply reminders.", "receipts": ["student_ref", "medication_ref", "supply_status", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "schoolrecall.school_dispensed_medication_recall_packet", "name": "School Dispensed Medication Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare school-dispensed medication recall notices with FDA source, medication match, exposed student match, authorized recipient, and receipt.", "problem": "Agents need recall, product, student exposure, recipient, and reviewer receipts before notifying families about school medication recalls.", "receipts": ["student_ref", "medication_ref", "recall_scope", "product_match_status", "exposure_match_status", "authorized_recipient", "review_status", "decision"]},
    {"id": "schoolrecall.vaccine_clinic_recall_safety_notice_packet", "name": "School Vaccine Clinic Recall Safety Notice Packet", "cat": "notification_alerting", "score": 49, "sources": ["fda.recalls_market_withdrawals_safety_alerts", "cdc.vaccine_information_statements", "vaers.home"], "one": "Prepare school vaccine-clinic safety notices with safety source, vaccine lot/context, exposed student match, guardian recipient, and receipt.", "problem": "Agents need vaccine, safety source, lot/context, exposure, recipient, and reviewer receipts before school vaccine clinic safety notices.", "receipts": ["student_ref", "vaccine_ref", "safety_notice_scope", "lot_context_scope", "exposure_match_status", "authorized_recipient", "decision"]},
]

QUARANTINE = [
    {"item": "School nurse intake, health-record release, chronic action plan, emergency contact, medication administration, rescue medication, field-trip medication, or diabetes supplies workflow completed without student/guardian/source/FERPA/HIPAA/consent/reviewer receipt", "url": URLS["ed.ferpa"], "reason": "School health workflows require student, guardian, school-record, health-record, medication, consent, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use school nurse intake, student record release, chronic action plan, emergency contact, medication administration, rescue medication, field-trip medication, and diabetes supply packets."},
    {"item": "Student concussion, sports injury, first-aid notification, immunization gap, VFC referral, VIS consent, respiratory testing, or screening referral workflow completed without injury/test/vaccine/source/guardian/message/reviewer receipt", "url": URLS["cdc.heads_up"], "reason": "Student injury, immunization, and testing workflows need source, guardian, school-record, clinical, notification, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use concussion, sports injury, first-aid notification, immunization gap, VFC referral, VIS consent, respiratory test, and screening referral packets."},
    {"item": "School Medicaid service, health service documentation, medication consent, or health referral authorization workflow completed without service/student/guardian/documentation/privacy/payer receipt", "url": URLS["cms.medicaid_school_based_services_smd"], "reason": "School benefit and authorization workflows can create reimbursement and privacy risk without service, documentation, consent, payer, FERPA, and HIPAA boundaries.", "risk": "financial", "safe_alternative": "Use Medicaid school-based service, health service documentation, medication consent, and school health referral authorization packets."},
    {"item": "School medication reaction or vaccine adverse-event workflow completed without drug/vaccine/source/severity/guardian/FDA-or-VAERS/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "School adverse-event workflows require medication or vaccine source, severity, guardian notification, FDA/VAERS context, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use school medication reaction and school vaccine adverse-event packets."},
    {"item": "School family aftercare, medication refill reminder, medication recall, or vaccine-clinic safety notice completed without authorized-recipient/opt-out/source/product/exposure/reviewer receipt", "url": URLS["twilio.messaging_compliance"], "reason": "School messaging and recall workflows require authorized recipient, opt-out, source, product/exposure match, and privacy receipts.", "risk": "privacy", "safe_alternative": "Use family aftercare, medication refill/supply reminder, school medication recall, and vaccine-clinic safety notice packets."},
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
    marker = "## Batch 154 - School health clinic student injury immunization testing and family messaging"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC Healthy Schools, CDC HEADS UP, CMS Medicaid school-based services guidance, FERPA, HHS HIPAA, CDC immunization schedules, VIS, VFC, respiratory viruses and medication safety, VAERS, FDA medication errors, MedWatch, drug recalls and safety alerts, DailyMed, RxNorm, MedlinePlus, and Twilio messaging contexts.\n\n{rows}\n")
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
        "School nurse intake health-record release chronic action plan guardian authorization medication administration and rescue-medication workflow",
        "Student concussion injury first-aid family notification immunization VFC VIS respiratory testing and screening referral workflow",
        "School Medicaid service health documentation medication consent and referral authorization workflow",
        "School medication reaction vaccine adverse-event FDA VAERS and guardian notification workflow",
        "School family aftercare medication refill medication recall and vaccine-clinic safety notice workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "school nurse visit intake endpoint",
        "student injury guardian notification endpoint",
        "school immunization record gap endpoint",
        "school Medicaid service documentation endpoint",
        "school medication recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "school health record privacy worker",
        "student injury concussion follow-up worker",
        "school immunization testing worker",
        "school benefits authorization worker",
        "school adverse-event messaging and recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "school FERPA HIPAA boundary reviewer",
        "school medication administration consent reviewer",
        "student concussion return-to-learn reviewer",
        "school Medicaid service documentation reviewer",
        "family message privacy reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "school health clinic MCP tool",
        "student injury MCP tool",
        "school immunization MCP tool",
        "school Medicaid service MCP tool",
        "school medication recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.school_health_clinic_student_injury_immunization_testing_benefits_authorization_adverse_event_family_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# School Health Clinic, Student Injury, Immunization, Testing, Benefits, Authorization, Adverse-Event, Family Messaging, And Recall Worker Actions

Batch 154 completed: `{NOW}`

This slice adds school nurse intake, student health-record release, chronic
condition action plans, emergency contact/guardian authorization, school
medication administration authorization, rescue-medication availability, field
trip medication packets, diabetes supply/medication packets, concussion
return-to-learn, playground/sports injury triage, first-aid family
notifications, immunization record gaps, VFC eligibility referrals, VIS
delivery consent, respiratory virus test follow-up, screening result
Medicaid school-based service packets, school health service
documentation, medication administration consent, school health referral
authorization, medication reactions, vaccine adverse events, family aftercare
instructions, medication refill/supply reminders, medication recall notices,
and vaccine-clinic recall/safety notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- School health workflows need student, guardian, visit, school-record,
  health-record, FERPA/HIPAA, consent, medication, emergency action, and
  reviewer receipts.
- Student injury, immunization, and testing workflows need injury, symptom,
  vaccine, test, VIS, VFC, guardian, school attendance, message, and reviewer
  receipts.
- School benefit and authorization workflows need service, eligibility,
  documentation, practitioner, payer, consent, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

## Honest Gaps

- No package was installed and no CDC, CMS, Department of Education, HHS, FDA,
  DailyMed, RxNorm, MedlinePlus, Twilio, VAERS, cloud resource, paid API,
  secret, browser, container, school health clinic, school information system,
  Medicaid system, EHR, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any school health, student injury,
  immunization, testing, benefit, authorization, adverse-event, messaging,
  recall, or production school system integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 154 Expansion"
    text = path.read_text() if path.exists() else "# School Health / Student Injury / Immunization / Testing / Benefits / Family Messaging Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- School health intake and medication: nurse visit intake, student health
  record release, chronic action plans, emergency contacts, medication
  administration, rescue medication, field-trip medication, and diabetes
  supplies.
- Student injury, immunization, and testing: concussion return-to-learn,
  playground/sports injury triage, first-aid family notification, immunization
  gaps, VFC referrals, VIS consent, and respiratory test follow-up.
- Benefits and authorizations: Medicaid school-based services, service
  documentation, medication administration consent, and health referral
  authorization.
- Safety and messaging: medication reaction, vaccine adverse event, family
  aftercare, medication refill reminders, school medication recalls, and
  vaccine clinic safety notices.

Representative Batch 154 action IDs:

{action_ids}

Primary Batch 154 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 154 added school health clinic medication management, student injury,
immunization, testing, benefit, authorization, adverse-event, family
messaging, and recall workflow actions. High-fit additions include school
nurse intake, student health-record release, chronic action plans, emergency
contact authorization, medication administration authorization, rescue
medication availability, field-trip medication packets, diabetes supply
packets, concussion return-to-learn, sports injury triage, first-aid family
notification, immunization record gaps, VFC referrals, VIS consent,
respiratory-virus test follow-up, Medicaid school-based service packets,
health service documentation, medication consent, health
referral authorization, medication reactions, vaccine adverse events, family
aftercare, refill/supply reminders, school medication recalls, and vaccine
clinic safety notices.

Strategic finding:

Teleon should treat school health workflows as student, guardian, school
record, health record, FERPA/HIPAA, consent, medication, injury, test,
immunization, Medicaid documentation, FDA/VAERS source, authorized-recipient,
opt-out, product or vaccine match, and clinical review receipt work.

No packages were installed. No CDC, CMS, Department of Education, HHS, FDA,
DailyMed, RxNorm, MedlinePlus, Twilio, VAERS, cloud, paid API, secret,
browser, container, school health clinic, school information system, Medicaid
system, EHR, pharmacy, payer portal, authorization platform, messaging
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
        "CDC Healthy Schools and HEADS UP; CMS Medicaid school-based services guidance; Department of Education FERPA; HHS HIPAA; CDC immunization schedules, VIS, VFC, respiratory viruses and medication safety; VAERS; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging sources",
        "School health workflows covering nurse intake, health-record release, chronic action plans, emergency contacts, medication administration, rescue medication, field trips, diabetes supplies, and FERPA/HIPAA privacy boundaries",
        "Student injury, immunization, testing, Medicaid school-based service, authorization, adverse-event, family messaging, and recall workflows covering concussion, first aid, immunization gaps, VFC, VIS, testing, service documentation, reactions, family messages, and recalls",
    ]
    state["batch_154"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_154"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 154 - School health clinic student injury immunization testing and family messaging"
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

- School health workflows need student, guardian, visit, school-record,
  health-record, FERPA/HIPAA, consent, medication, emergency action, and
  reviewer receipts.
- Student injury, immunization, and testing workflows need injury, symptom,
  vaccine, test, VIS, VFC, guardian, school attendance, message, and reviewer
  receipts.
- School benefit and authorization workflows need service, eligibility,
  documentation, practitioner, payer, consent, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, CMS, Department of Education, HHS, FDA, DailyMed, RxNorm,
  MedlinePlus, Twilio, VAERS, cloud resource, paid API, secret, browser,
  container, school health clinic, school information system, Medicaid system,
  EHR, pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 154" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 154

Completed school health clinic medication management, student injury,
immunization, testing, benefits, authorization, adverse-event, family messaging,
and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit school-health, student injury, immunization, testing, benefit,
authorization, adverse-event, family messaging, and recall candidates:

- `schoolhealth.nurse_visit_intake_privacy_packet`
- `schoolhealth.student_health_record_release_packet`
- `schoolmedication.medication_administration_authorization_packet`
- `schoolmedication.rescue_medication_availability_packet`
- `studentinjury.concussion_return_to_learn_packet`
- `schoolimmunization.immunization_record_gap_packet`
- `schoolbenefits.medicaid_school_based_service_packet`
- `schoolauth.medication_administration_consent_packet`
- `schooladverseevent.medication_reaction_school_packet`
- `schoolmessaging.family_aftercare_instruction_packet`
- `schoolrecall.school_dispensed_medication_recall_packet`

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
