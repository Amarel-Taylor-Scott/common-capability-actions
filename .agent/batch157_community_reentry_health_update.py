#!/usr/bin/env python3
"""Append Batch 157 community reentry health, medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 157
SLICE = "community reentry health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows"
NEXT_SLICE = "homeless shelter health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows"
REPORT = "community-reentry-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-worker-actions.md"
PATTERNS = "community-reentry-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-patterns.json"
USE_CASE = "community-reentry-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall.md"

SOURCES = [
    ("bop.reentry", "BOP Reentry", "https://www.bop.gov/inmates/custody_and_care/reentry.jsp", "Federal Bureau of Prisons", "Official BOP reentry context."),
    ("healthcaregov.incarcerated_people", "HealthCare.gov Coverage For Incarcerated People", "https://www.healthcare.gov/incarcerated-people/", "HealthCare.gov", "Official HealthCare.gov context for coverage rules for incarcerated people."),
    ("healthcaregov.special_enrollment_period", "HealthCare.gov Special Enrollment Period", "https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/", "HealthCare.gov", "Official HealthCare.gov special enrollment period context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("cms.medicaid_reentry_smd23003", "CMS Medicaid Reentry SMD 23-003", "https://www.medicaid.gov/federal-policy-guidance/downloads/smd23003.pdf", "Centers for Medicare & Medicaid Services", "Official CMS State Medicaid Director letter used for reentry-related Medicaid context."),
    ("cms.medicaid_reentry_smd23004", "CMS Medicaid Reentry SMD 23-004", "https://www.medicaid.gov/federal-policy-guidance/downloads/smd23004.pdf", "Centers for Medicare & Medicaid Services", "Official CMS State Medicaid Director letter used for reentry-related Medicaid context."),
    ("hud.housing_choice_vouchers", "HUD Housing Choice Voucher Program", "https://www.hud.gov/topics/housing_choice_voucher_program_section_8", "HUD", "Official HUD Housing Choice Voucher Program context."),
    ("hud.continuum_of_care", "HUD Continuum Of Care Program", "https://www.hud.gov/program_offices/comm_planning/coc", "HUD", "Official HUD Continuum of Care Program context."),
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
        "deterministic_first_path": "collect_community_reentry_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_community_reentry_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_decision_to_clinician_case_manager_housing_partner_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "person_release_medication_benefit_housing_transport_authorization_message_or_recall_scope_recorded",
            "clinical_privacy_reentry_financial_housing_transport_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + person_release_medication_benefit_housing_transport_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_community_reentry_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_community_reentry_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_community_reentry_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_person_release_medication_benefit_housing_transport_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_community_reentry_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "person_release_medication_benefit_housing_transport_authorization_message_recall_ref",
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
    {"id": "reentryhealth.medication_continuity_plan_packet", "name": "Reentry Medication Continuity Plan Packet", "cat": "healthcare_admin", "score": 50, "sources": ["bop.reentry", "dailymed.labels", "nlm.rxnorm"], "one": "Prepare reentry medication continuity plans with active list, days supply, pharmacy handoff, RxNorm/label scope, and receipt.", "problem": "Agents need release, medication, supply, pharmacy, vocabulary, and reviewer receipts before routing post-release medication continuity.", "receipts": ["person_ref", "release_ref", "medication_list_ref", "days_supply_scope", "pharmacy_handoff_status", "review_status", "decision"]},
    {"id": "reentryhealth.release_coverage_sep_packet", "name": "Release Coverage SEP Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.incarcerated_people", "healthcaregov.special_enrollment_period", "cms.medicaid_reentry_smd23003"], "one": "Prepare release coverage packets with custody status, release date, Medicaid/marketplace pathway, SEP caveat, and receipt.", "problem": "Agents need custody, release, coverage, SEP, and evidence receipts before routing reentry coverage navigation.", "receipts": ["person_ref", "release_ref", "custody_status_scope", "release_date_scope", "coverage_pathway_scope", "sep_caveat", "decision"]},
    {"id": "reentryhealth.moud_treatment_handoff_packet", "name": "Reentry MOUD Treatment Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.medications_substance_use_disorders", "samhsa.find_help", "dailymed.labels"], "one": "Route reentry MOUD treatment handoffs with medication, appointment, treatment provider, consent, and review receipt.", "problem": "Agents need medication, provider, appointment, consent, and reviewer receipts before routing MOUD reentry continuity.", "receipts": ["person_ref", "medication_ref", "provider_ref", "appointment_scope", "consent_status", "review_status", "decision"]},
    {"id": "reentryhealth.mental_health_crisis_handoff_packet", "name": "Reentry Mental Health Crisis Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.988", "samhsa.find_help", "hhs.hipaa_privacy_rule"], "one": "Route reentry mental-health crisis handoffs with risk signal, crisis resource, warm handoff, privacy boundary, and receipt.", "problem": "Agents need risk, resource, privacy, and warm-handoff receipts before routing reentry crisis support.", "receipts": ["person_ref", "risk_signal_scope", "crisis_resource_scope", "warm_handoff_status", "privacy_scope", "review_status", "decision"]},
    {"id": "reentryhealth.infectious_disease_followup_packet", "name": "Reentry Infectious Disease Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bop.reentry", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare infectious-disease reentry follow-up with condition, medication, appointment, privacy boundary, and receipt.", "problem": "Agents need condition, medication, appointment, privacy, and consent receipts before routing post-release infectious-disease care.", "receipts": ["person_ref", "condition_ref", "medication_scope", "appointment_scope", "privacy_scope", "decision"]},
    {"id": "communityreentry.primary_care_appointment_handoff_packet", "name": "Community Reentry Primary Care Appointment Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bop.reentry", "healthcaregov.special_enrollment_period", "hhs.hipaa_privacy_rule"], "one": "Prepare primary-care reentry handoffs with release date, clinic appointment, coverage status, consent, and receipt.", "problem": "Agents need release, appointment, coverage, consent, and privacy receipts before routing primary-care handoffs.", "receipts": ["person_ref", "release_ref", "clinic_ref", "appointment_scope", "coverage_status", "consent_status", "decision"]},
    {"id": "communityreentry.pharmacy_transfer_packet", "name": "Community Reentry Pharmacy Transfer Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bop.reentry", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare pharmacy-transfer packets with medication list, preferred pharmacy, prescriber contact, consent, and receipt.", "problem": "Agents need medication, pharmacy, prescriber, consent, and privacy receipts before routing post-release pharmacy transfers.", "receipts": ["person_ref", "medication_list_ref", "pharmacy_ref", "prescriber_contact_scope", "consent_status", "decision"]},
    {"id": "communityreentry.case_manager_consent_release_packet", "name": "Community Reentry Case Manager Consent Release Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule", "bop.reentry"], "one": "Review case-manager consent/release packets with reentry partner, data scope, minimum-necessary boundary, and receipt.", "problem": "Agents need consent, partner, data-scope, and minimum-necessary receipts before sharing reentry health context.", "receipts": ["person_ref", "partner_ref", "data_scope", "consent_status", "minimum_necessary_scope", "decision"]},
    {"id": "communityreentry.identity_benefits_document_packet", "name": "Community Reentry Identity Benefits Document Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["bop.reentry", "healthcaregov.incarcerated_people", "cms.medicaid_reentry_smd23003"], "one": "Prepare identity/benefits document packets with release proof, identity document status, coverage pathway, and receipt.", "problem": "Agents need identity, release, coverage, and document receipts before routing reentry benefits applications.", "receipts": ["person_ref", "release_ref", "identity_document_status", "coverage_pathway_scope", "document_gap_status", "decision"]},
    {"id": "reentrymedication.release_supply_refill_bridge_packet", "name": "Release Supply Refill Bridge Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["bop.reentry", "dailymed.labels", "healthcaregov.special_enrollment_period"], "one": "Prepare release medication supply/refill bridge packets with days supply, refill date, coverage caveat, pharmacy handoff, and receipt.", "problem": "Agents need supply, refill, coverage, and pharmacy receipts before bridging post-release medication access.", "receipts": ["person_ref", "medication_ref", "days_supply_scope", "refill_due_scope", "coverage_caveat", "pharmacy_handoff_status", "decision"]},
    {"id": "reentrymedication.high_risk_medication_monitoring_packet", "name": "Reentry High-Risk Medication Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "fda.medication_errors", "medlineplus.drug_reactions"], "one": "Route high-risk medication monitoring packets with drug label, safety concern, follow-up interval, and reviewer receipt.", "problem": "Agents need label, safety, monitoring, and reviewer receipts before routing high-risk post-release medication follow-up.", "receipts": ["person_ref", "medication_ref", "label_scope", "safety_concern_scope", "monitoring_interval_scope", "review_status", "decision"]},
    {"id": "reentrybenefits.medicaid_reactivation_packet", "name": "Reentry Medicaid Reactivation Packet", "cat": "finance_accounting", "score": 50, "sources": ["cms.medicaid_reentry_smd23003", "cms.medicaid_reentry_smd23004", "healthcaregov.incarcerated_people"], "one": "Prepare Medicaid reactivation packets with release status, eligibility evidence, application pathway, renewal caveat, and receipt.", "problem": "Agents need release, eligibility, application, renewal, and coverage receipts before routing Medicaid reactivation.", "receipts": ["person_ref", "release_ref", "eligibility_evidence_scope", "application_pathway_scope", "renewal_caveat", "decision"]},
    {"id": "reentrybenefits.marketplace_sep_packet", "name": "Reentry Marketplace SEP Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.incarcerated_people", "healthcaregov.special_enrollment_period", "healthcaregov.appeal_insurance_decision"], "one": "Prepare marketplace SEP packets with release date, eligibility caveat, plan/application status, appeal boundary, and receipt.", "problem": "Agents need release, SEP, plan, application, and appeal receipts before routing marketplace enrollment.", "receipts": ["person_ref", "release_ref", "sep_scope", "plan_application_status", "appeal_caveat", "decision"]},
    {"id": "reentrybenefits.coverage_appeal_evidence_packet", "name": "Reentry Coverage Appeal Evidence Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.appeal_insurance_decision", "healthcaregov.incarcerated_people", "hhs.hipaa_privacy_rule"], "one": "Prepare coverage appeal evidence packets with denial, release/custody evidence, medical necessity, privacy boundary, and receipt.", "problem": "Agents need denial, evidence, medical-necessity, release, and privacy receipts before routing coverage appeals.", "receipts": ["person_ref", "appeal_ref", "denial_scope", "release_evidence_scope", "medical_necessity_scope", "privacy_scope", "decision"]},
    {"id": "reentryhousing.housing_choice_voucher_referral_packet", "name": "Reentry Housing Choice Voucher Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["hud.housing_choice_vouchers", "bop.reentry", "hhs.hipaa_privacy_rule"], "one": "Prepare housing voucher referral packets with housing need, release status, privacy boundary, and referral receipt.", "problem": "Agents need housing, release, referral, and privacy receipts before routing reentry housing voucher support.", "receipts": ["person_ref", "release_ref", "housing_need_scope", "voucher_referral_status", "privacy_scope", "decision"]},
    {"id": "reentryhousing.coc_homelessness_referral_packet", "name": "Reentry CoC Homelessness Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hud.continuum_of_care", "bop.reentry", "samhsa.find_help"], "one": "Prepare Continuum-of-Care homelessness referrals with release date, housing status, behavioral-health need, and receipt.", "problem": "Agents need release, housing, behavioral-health, referral, and consent receipts before routing homelessness support.", "receipts": ["person_ref", "release_ref", "housing_status_scope", "behavioral_health_need_scope", "referral_status", "decision"]},
    {"id": "reentryhousing.medication_storage_housing_packet", "name": "Reentry Medication Storage Housing Packet", "cat": "human_approval_review", "score": 48, "sources": ["hud.continuum_of_care", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review medication storage needs in housing plans with drug label, storage condition, housing setting, privacy, and receipt.", "problem": "Agents need medication, storage, housing, privacy, and reviewer receipts before routing medication-safe housing plans.", "receipts": ["person_ref", "medication_ref", "storage_condition_scope", "housing_setting_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "reentrytransport.appointment_transport_plan_packet", "name": "Reentry Appointment Transportation Plan Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["bop.reentry", "healthcaregov.special_enrollment_period", "twilio.messaging_compliance"], "one": "Prepare appointment transportation plans with release location, appointment, transport gap, reminder boundary, and receipt.", "problem": "Agents need appointment, location, transport-gap, message, and consent receipts before routing reentry transport plans.", "receipts": ["person_ref", "release_location_scope", "appointment_ref", "transport_gap_status", "message_boundary", "decision"]},
    {"id": "reentrytransport.pharmacy_pickup_transport_packet", "name": "Reentry Pharmacy Pickup Transportation Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["bop.reentry", "dailymed.labels", "twilio.messaging_compliance"], "one": "Prepare pharmacy pickup transportation packets with medication urgency, pickup window, route support, reminder boundary, and receipt.", "problem": "Agents need medication, pickup, route, reminder, and consent receipts before routing pharmacy transport support.", "receipts": ["person_ref", "medication_ref", "pickup_window_scope", "route_support_scope", "message_boundary", "decision"]},
    {"id": "reentryauth.nonformulary_authorization_packet", "name": "Reentry Nonformulary Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare nonformulary authorization packets with drug, prior therapy evidence, release continuity caveat, payer status, and receipt.", "problem": "Agents need drug, evidence, continuity, payer, and authorization receipts before routing nonformulary reentry medications.", "receipts": ["person_ref", "authorization_ref", "drug_scope", "prior_therapy_evidence_status", "continuity_caveat", "payer_status", "decision"]},
    {"id": "reentryauth.specialty_referral_authorization_packet", "name": "Reentry Specialty Referral Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "hhs.hipaa_privacy_rule"], "one": "Prepare specialty referral authorizations with clinical need, release continuity, payer status, appeal caveat, and receipt.", "problem": "Agents need clinical need, release, payer, appeal, and privacy receipts before routing specialty referral authorizations.", "receipts": ["person_ref", "authorization_ref", "clinical_need_scope", "release_continuity_scope", "payer_status", "appeal_caveat", "decision"]},
    {"id": "reentryadverseevent.postrelease_medication_reaction_packet", "name": "Post-Release Medication Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route post-release medication reactions with drug exposure, symptom severity, FDA reporting context, privacy, and reviewer receipt.", "problem": "Agents need drug, symptom, severity, FDA, privacy, and reviewer receipts before routing post-release adverse events.", "receipts": ["person_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "fda_reporting_context", "review_status", "decision"]},
    {"id": "postreleasehealth.care_gap_escalation_packet", "name": "Post-Release Care Gap Escalation Packet", "cat": "human_approval_review", "score": 49, "sources": ["bop.reentry", "samhsa.find_help", "hhs.hipaa_privacy_rule"], "one": "Route post-release care-gap escalations with missed appointment, medication gap, risk signal, privacy, and reviewer receipt.", "problem": "Agents need gap, medication, appointment, risk, privacy, and reviewer receipts before escalating reentry care failures.", "receipts": ["person_ref", "care_gap_ref", "missed_appointment_scope", "medication_gap_scope", "risk_signal_scope", "review_status", "decision"]},
    {"id": "reentrymessaging.appointment_medication_reminder_packet", "name": "Reentry Appointment Medication Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Prepare appointment and medication reminders with authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need recipient, privacy, opt-out, and message-boundary receipts before sending reentry reminders.", "receipts": ["person_ref", "appointment_ref", "medication_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "reentryrecall.postrelease_medication_recall_notice_packet", "name": "Post-Release Medication Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare post-release medication recall notices with FDA source, product match, exposed person match, authorized recipient, and receipt.", "problem": "Agents need recall, product, exposure, recipient, and reviewer receipts before notifying reentry patients about medication recalls.", "receipts": ["person_ref", "medication_ref", "recall_scope", "product_match_status", "exposure_match_status", "authorized_recipient", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Reentry medication continuity, release coverage, MOUD handoff, mental-health crisis handoff, infectious-disease follow-up, primary-care handoff, pharmacy transfer, consent release, or identity/benefit document workflow completed without release/source/consent/privacy/reviewer receipt", "url": URLS["bop.reentry"], "reason": "Reentry health workflows require release, medication, coverage, treatment, consent, privacy, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use medication continuity, coverage SEP, MOUD handoff, mental-health crisis handoff, infectious-disease follow-up, primary-care handoff, pharmacy transfer, consent release, and identity/benefit document packets."},
    {"item": "Release medication supply, high-risk medication monitoring, Medicaid reactivation, marketplace SEP, or coverage appeal workflow completed without medication/source/coverage/payer/evidence/reviewer receipt", "url": URLS["cms.medicaid_reentry_smd23003"], "reason": "Reentry medication and benefit workflows can create access, safety, and financial risk without source, coverage, payer, evidence, and reviewer receipts.", "risk": "financial", "safe_alternative": "Use release supply bridge, high-risk monitoring, Medicaid reactivation, marketplace SEP, and coverage appeal evidence packets."},
    {"item": "Reentry housing voucher, CoC homelessness referral, medication storage housing, appointment transport, or pharmacy pickup transport workflow completed without housing/transport/source/consent/privacy/message receipt", "url": URLS["hud.continuum_of_care"], "reason": "Housing and transport workflows can expose health, housing, and justice-involved status without consent, privacy, and message-boundary receipts.", "risk": "privacy", "safe_alternative": "Use housing voucher, CoC homelessness, medication storage housing, appointment transportation, and pharmacy pickup transportation packets."},
    {"item": "Reentry nonformulary authorization, specialty referral authorization, post-release medication reaction, or care-gap escalation completed without drug/clinical/source/payer/severity/reviewer receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Authorization and adverse-event workflows need drug, clinical need, payer, severity, FDA, privacy, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use nonformulary authorization, specialty referral authorization, post-release medication reaction, and care-gap escalation packets."},
    {"item": "Reentry appointment reminder, medication reminder, or medication recall notice completed without authorized-recipient/opt-out/source/product/exposure/reviewer receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Reentry messaging and recall workflows require recipient authority, opt-out, source, product/exposure match, privacy, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use appointment/medication reminder and post-release medication recall notice packets."},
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
    marker = "## Batch 157 - Community reentry health medication continuity benefits housing transportation and recall"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for BOP reentry; HealthCare.gov incarcerated people, special enrollment, prior authorization and appeals; CMS Medicaid reentry guidance PDFs; HUD Housing Choice Voucher and Continuum of Care; SAMHSA treatment, 988 and Find Help; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging contexts.\n\n{rows}\n")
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
        "Community reentry medication continuity coverage MOUD mental-health infectious-disease primary-care and pharmacy handoff workflow",
        "Reentry Medicaid marketplace SEP coverage appeal and benefits evidence workflow",
        "Reentry housing voucher CoC homelessness medication-storage and transport planning workflow",
        "Reentry nonformulary specialty referral adverse-event and care-gap escalation workflow",
        "Reentry reminder messaging and post-release medication recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "reentry medication continuity endpoint",
        "reentry coverage SEP endpoint",
        "reentry housing referral endpoint",
        "reentry care-gap escalation endpoint",
        "post-release medication recall endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "reentry medication continuity worker",
        "reentry benefits coverage worker",
        "reentry housing transport coordination worker",
        "reentry authorization and adverse-event worker",
        "reentry messaging and recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "reentry release coverage reviewer",
        "reentry medication continuity reviewer",
        "reentry housing transport privacy reviewer",
        "reentry authorization evidence reviewer",
        "reentry recall message reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "reentry health continuity MCP tool",
        "reentry benefits MCP tool",
        "reentry housing transport MCP tool",
        "reentry medication authorization MCP tool",
        "post-release recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.community_reentry_health_medication_continuity_benefits_housing_transportation_authorization_adverse_event_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Community Reentry Health Medication Continuity, Benefits, Housing, Transportation, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 157 completed: `{NOW}`

This slice adds reentry medication continuity plans, release coverage SEP
packets, MOUD treatment handoffs, mental-health crisis handoffs,
infectious-disease follow-up, primary-care appointment handoffs, pharmacy
transfers, case-manager consent release, identity/benefits document packets,
release supply/refill bridges, high-risk medication monitoring, Medicaid
reactivation, marketplace SEP packets, coverage appeal evidence, housing
voucher referrals, CoC homelessness referrals, medication-storage housing
review, appointment transportation plans, pharmacy pickup transportation,
nonformulary authorization, specialty referral authorization, post-release
medication reactions, care-gap escalations, appointment/medication reminders,
and post-release medication recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Reentry health workflows need release, medication, coverage, treatment,
  consent, privacy, appointment, pharmacy, and reviewer receipts.
- Benefit workflows need custody/release status, Medicaid or marketplace path,
  SEP, eligibility, evidence, payer, appeal, and renewal receipts.
- Housing and transportation workflows need housing status, voucher or CoC
  referral, medication storage, appointment, pickup, route support, consent,
  and message-boundary receipts.
- Authorization, adverse-event, messaging, and recall workflows need drug,
  clinical need, payer, FDA source, severity, authorized recipient, opt-out,
  product match, exposure match, and reviewer receipts.

## Honest Gaps

- No package was installed and no BOP, HealthCare.gov, CMS, HUD, SAMHSA, HHS,
  FDA, DailyMed, RxNorm, MedlinePlus, Twilio, cloud resource, paid API, secret,
  browser, container, reentry provider, housing provider, transportation
  provider, EHR, pharmacy, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any community reentry health,
  medication, benefit, housing, transportation, authorization, adverse-event,
  messaging, recall, or production reentry integration is configured or
  healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 157 Expansion"
    text = path.read_text() if path.exists() else "# Community Reentry Health / Medication / Benefits / Housing / Transportation Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Health continuity: medication plans, coverage SEP, MOUD handoff,
  mental-health crisis handoff, infectious-disease follow-up, primary-care
  appointment handoff, pharmacy transfer, and case-manager consent release.
- Benefits: identity/benefit documents, Medicaid reactivation, marketplace
  SEP, coverage appeals, nonformulary authorization, and specialty referral
  authorization.
- Housing and transportation: voucher referrals, CoC homelessness referrals,
  medication-storage housing review, appointment transport, and pharmacy pickup
  transport.
- Safety and messaging: high-risk medication monitoring, medication reaction,
  care-gap escalation, appointment/medication reminders, and post-release
  medication recalls.

Representative Batch 157 action IDs:

{action_ids}

Primary Batch 157 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 157 added community reentry health medication continuity, benefits,
housing, transportation, authorization, adverse-event, messaging, and recall
workflow actions. High-fit additions include medication continuity, release
coverage SEP, MOUD handoff, mental-health crisis handoff, infectious-disease
follow-up, primary-care handoff, pharmacy transfer, consent release,
identity/benefit documents, release supply/refill bridge, high-risk medication
monitoring, Medicaid reactivation, marketplace SEP, coverage appeals, voucher
referrals, CoC homelessness referrals, medication-storage housing, appointment
transportation, pharmacy pickup transportation, nonformulary authorization,
specialty referral authorization, medication reactions, care-gap escalations,
reminders, and recall notices.

Strategic finding:

Teleon should treat community reentry workflows as release, medication,
coverage, housing, transportation, consent, privacy, payer, appointment,
pharmacy, FDA source, authorized-recipient, opt-out, product match, exposure
match, and clinical review receipt work.

No packages were installed. No BOP, HealthCare.gov, CMS, HUD, SAMHSA, HHS,
FDA, DailyMed, RxNorm, MedlinePlus, Twilio, cloud, paid API, secret, browser,
container, reentry provider, housing provider, transportation provider, EHR,
pharmacy, payer portal, authorization platform, messaging platform, or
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
        "BOP reentry; HealthCare.gov incarcerated people, special enrollment, prior authorization and appeals; CMS Medicaid reentry guidance PDFs; HUD Housing Choice Voucher and Continuum of Care; SAMHSA treatment, 988 and Find Help; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging sources",
        "Community reentry health workflows covering medication continuity, coverage SEP, MOUD handoff, mental-health crisis handoff, infectious-disease follow-up, primary care, pharmacy transfer, consent release, and identity/benefit documents",
        "Reentry benefits, housing, transportation, authorization, adverse-event, messaging and recall workflows covering Medicaid, marketplace SEP, coverage appeals, voucher/CoC referrals, transport, nonformulary/specialty auth, care gaps, reminders, and recalls",
    ]
    state["batch_157"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_157"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 157 - Community reentry health medication continuity benefits housing transportation and recall"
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

- Reentry health workflows need release, medication, coverage, treatment,
  consent, privacy, appointment, pharmacy, and reviewer receipts.
- Benefit workflows need custody/release status, Medicaid or marketplace path,
  SEP, eligibility, evidence, payer, appeal, and renewal receipts.
- Housing and transportation workflows need housing status, voucher or CoC
  referral, medication storage, appointment, pickup, route support, consent,
  and message-boundary receipts.
- Authorization, adverse-event, messaging, and recall workflows need drug,
  clinical need, payer, FDA source, severity, authorized recipient, opt-out,
  product match, exposure match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No BOP, HealthCare.gov, CMS, HUD, SAMHSA, HHS, FDA, DailyMed, RxNorm,
  MedlinePlus, Twilio, cloud resource, paid API, secret, browser, container,
  reentry provider, housing provider, transportation provider, EHR, pharmacy,
  payer portal, authorization platform, messaging platform, or production care
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 157" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 157

Completed community reentry health medication continuity, benefits, housing,
transportation, authorization, adverse-event, messaging, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit community reentry health, medication, benefit, housing,
transportation, authorization, adverse-event, messaging, and recall candidates:

- `reentryhealth.medication_continuity_plan_packet`
- `reentryhealth.release_coverage_sep_packet`
- `reentryhealth.moud_treatment_handoff_packet`
- `reentryhealth.mental_health_crisis_handoff_packet`
- `communityreentry.primary_care_appointment_handoff_packet`
- `communityreentry.case_manager_consent_release_packet`
- `reentrybenefits.medicaid_reactivation_packet`
- `reentryhousing.coc_homelessness_referral_packet`
- `reentrytransport.appointment_transport_plan_packet`
- `reentryauth.nonformulary_authorization_packet`
- `reentryadverseevent.postrelease_medication_reaction_packet`
- `reentryrecall.postrelease_medication_recall_notice_packet`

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
