#!/usr/bin/env python3
"""Append Batch 158 homeless shelter health, medication, benefits, housing, transportation, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 158
SLICE = "homeless shelter health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows"
NEXT_SLICE = "street outreach health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows"
REPORT = "homeless-shelter-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-worker-actions.md"
PATTERNS = "homeless-shelter-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-patterns.json"
USE_CASE = "homeless-shelter-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall.md"

SOURCES = [
    ("hud.continuum_of_care", "HUD Continuum Of Care Program", "https://www.hud.gov/program_offices/comm_planning/coc", "HUD", "Official HUD Continuum of Care Program context."),
    ("hud.housing_choice_vouchers", "HUD Housing Choice Voucher Program", "https://www.hud.gov/topics/housing_choice_voucher_program_section_8", "HUD", "Official HUD Housing Choice Voucher Program context."),
    ("hrsa.find_health_center", "HRSA Find A Health Center", "https://findahealthcenter.hrsa.gov/", "Health Resources & Services Administration", "Official HRSA health-center locator context."),
    ("samhsa.homelessness_programs_resources", "SAMHSA Homelessness Programs And Resources", "https://www.samhsa.gov/communities/homelessness-programs-resources", "SAMHSA", "Official SAMHSA homelessness programs and resources context."),
    ("samhsa.path_homelessness", "SAMHSA PATH Program", "https://www.samhsa.gov/communities/homelessness-programs-resources/grants/path", "SAMHSA", "Official SAMHSA PATH homelessness program context."),
    ("samhsa.find_help", "SAMHSA Find Help", "https://www.samhsa.gov/find-help", "SAMHSA", "Official SAMHSA find-help context."),
    ("samhsa.988", "SAMHSA 988", "https://www.samhsa.gov/mental-health/988", "SAMHSA", "Official SAMHSA 988 context."),
    ("samhsa.medications_substance_use_disorders", "SAMHSA Substance Use Treatment Options", "https://www.samhsa.gov/substance-use/treatment/options", "SAMHSA", "Official SAMHSA treatment options context for substance use."),
    ("cms.non_emergency_medical_transportation", "CMS Non-Emergency Medical Transportation", "https://www.cms.gov/medicare/medicaid-coordination/states/non-emergency-medical-transportation", "Centers for Medicare & Medicaid Services", "Official CMS NEMT context."),
    ("healthcaregov.special_enrollment_period", "HealthCare.gov Special Enrollment Period", "https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/", "HealthCare.gov", "Official HealthCare.gov special enrollment period context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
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
        "deterministic_first_path": "collect_homeless_shelter_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_homeless_shelter_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_decision_to_clinician_case_manager_shelter_partner_housing_partner_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "person_shelter_medication_benefit_housing_transport_authorization_message_or_recall_scope_recorded",
            "clinical_privacy_housing_transport_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + person_shelter_medication_benefit_housing_transport_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_homeless_shelter_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_homeless_shelter_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_homeless_shelter_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_person_shelter_medication_benefit_housing_transport_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_homeless_shelter_health_medication_benefit_housing_transport_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "person_shelter_medication_benefit_housing_transport_authorization_message_recall_ref",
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
    {"id": "homelesshealth.shelter_intake_health_needs_packet", "name": "Shelter Intake Health Needs Packet", "cat": "healthcare_admin", "score": 50, "sources": ["hud.continuum_of_care", "samhsa.homelessness_programs_resources", "hhs.hipaa_privacy_rule"], "one": "Prepare shelter intake health-needs packets with housing status, care needs, consent, minimum-necessary boundary, and receipt.", "problem": "Agents need housing, health-need, consent, and privacy receipts before routing shelter intake health work.", "receipts": ["person_ref", "shelter_ref", "housing_status_scope", "health_need_scope", "consent_status", "privacy_scope", "decision"]},
    {"id": "homelesshealth.community_health_center_referral_packet", "name": "Homeless Community Health Center Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hrsa.find_health_center", "samhsa.homelessness_programs_resources", "hhs.hipaa_privacy_rule"], "one": "Prepare health-center referral packets with shelter location, care need, clinic candidate, consent, and receipt.", "problem": "Agents need location, need, provider, consent, and privacy receipts before routing shelter residents to health centers.", "receipts": ["person_ref", "shelter_location_scope", "care_need_scope", "health_center_ref", "consent_status", "decision"]},
    {"id": "homelesshealth.behavioral_health_crisis_resource_packet", "name": "Homeless Behavioral Health Crisis Resource Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.988", "samhsa.find_help", "hhs.hipaa_privacy_rule"], "one": "Route shelter behavioral-health crisis resources with risk signal, crisis resource, privacy boundary, and review receipt.", "problem": "Agents need risk, resource, privacy, and reviewer receipts before routing crisis support for shelter residents.", "receipts": ["person_ref", "risk_signal_scope", "crisis_resource_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "homelesshealth.substance_use_treatment_referral_packet", "name": "Homeless Substance Use Treatment Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.medications_substance_use_disorders", "samhsa.find_help", "samhsa.homelessness_programs_resources"], "one": "Prepare substance-use treatment referrals with treatment need, provider pathway, shelter handoff, consent, and receipt.", "problem": "Agents need treatment, provider, shelter handoff, consent, and reviewer receipts before routing substance-use support.", "receipts": ["person_ref", "treatment_need_scope", "provider_pathway_scope", "shelter_handoff_status", "consent_status", "review_status", "decision"]},
    {"id": "homelesshealth.infectious_disease_followup_packet", "name": "Homeless Infectious Disease Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hrsa.find_health_center", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare infectious-disease follow-up packets with condition, medication, health-center referral, privacy, and receipt.", "problem": "Agents need condition, medication, referral, consent, and privacy receipts before routing follow-up from shelter settings.", "receipts": ["person_ref", "condition_ref", "medication_scope", "health_center_ref", "privacy_scope", "decision"]},
    {"id": "shelterhealth.consent_release_minimum_necessary_packet", "name": "Shelter Health Consent Release Minimum-Necessary Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule", "hud.continuum_of_care"], "one": "Review shelter consent-release packets with data scope, authorized recipient, minimum-necessary boundary, and receipt.", "problem": "Agents need consent, recipient, data-scope, and minimum-necessary receipts before sharing shelter health context.", "receipts": ["person_ref", "authorized_recipient", "data_scope", "consent_status", "minimum_necessary_scope", "decision"]},
    {"id": "shelterhealth.care_gap_escalation_packet", "name": "Shelter Care Gap Escalation Packet", "cat": "human_approval_review", "score": 49, "sources": ["samhsa.homelessness_programs_resources", "hrsa.find_health_center", "hhs.hipaa_privacy_rule"], "one": "Route shelter care-gap escalations with missed appointment, medication gap, risk signal, privacy, and reviewer receipt.", "problem": "Agents need appointment, medication, risk, privacy, and reviewer receipts before escalating shelter care gaps.", "receipts": ["person_ref", "care_gap_ref", "missed_appointment_scope", "medication_gap_scope", "risk_signal_scope", "review_status", "decision"]},
    {"id": "shelterhealth.discharge_warm_handoff_packet", "name": "Shelter Health Discharge Warm Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hrsa.find_health_center", "hud.continuum_of_care", "hhs.hipaa_privacy_rule"], "one": "Prepare shelter discharge warm handoffs with next location, health-center follow-up, medication, consent, and receipt.", "problem": "Agents need discharge, location, follow-up, medication, and consent receipts before routing shelter exits.", "receipts": ["person_ref", "shelter_ref", "next_location_scope", "health_center_followup_ref", "medication_scope", "consent_status", "decision"]},
    {"id": "homelessmedication.medication_list_reconciliation_packet", "name": "Homeless Medication List Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Prepare shelter medication reconciliation packets with active list, RxNorm mapping, label source, privacy, and receipt.", "problem": "Agents need medication-list, vocabulary, label, privacy, and reviewer receipts before reconciling shelter medication context.", "receipts": ["person_ref", "medication_list_ref", "rxnorm_mapping_status", "label_source_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "homelessmedication.medication_continuity_storage_packet", "name": "Homeless Medication Continuity Storage Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["dailymed.labels", "hud.continuum_of_care", "medlineplus.drug_information"], "one": "Prepare medication continuity and storage packets with drug, storage requirement, shelter constraint, pharmacy handoff, and receipt.", "problem": "Agents need drug, storage, shelter, pharmacy, and reviewer receipts before routing shelter medication-continuity work.", "receipts": ["person_ref", "medication_ref", "storage_requirement_scope", "shelter_constraint_scope", "pharmacy_handoff_status", "decision"]},
    {"id": "homelessmedication.refill_bridge_pharmacy_packet", "name": "Homeless Refill Bridge Pharmacy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "hrsa.find_health_center", "healthcaregov.special_enrollment_period"], "one": "Prepare refill bridge packets with drug, refill due date, health-center or pharmacy handoff, coverage caveat, and receipt.", "problem": "Agents need drug, refill, provider/pharmacy, coverage, and reviewer receipts before bridging shelter medication access.", "receipts": ["person_ref", "medication_ref", "refill_due_scope", "provider_or_pharmacy_ref", "coverage_caveat", "decision"]},
    {"id": "homelessmedication.high_risk_medication_monitoring_packet", "name": "Homeless High-Risk Medication Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "fda.medication_errors", "medlineplus.drug_reactions"], "one": "Route high-risk medication monitoring packets with label, risk concern, follow-up interval, shelter contact boundary, and receipt.", "problem": "Agents need label, risk, monitoring, contact-boundary, and reviewer receipts before routing high-risk medication follow-up.", "receipts": ["person_ref", "medication_ref", "label_scope", "risk_concern_scope", "monitoring_interval_scope", "contact_boundary", "review_status", "decision"]},
    {"id": "homelessbenefits.medicaid_marketplace_coverage_packet", "name": "Homeless Medicaid Marketplace Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.special_enrollment_period", "samhsa.homelessness_programs_resources", "hrsa.find_health_center"], "one": "Prepare coverage navigation packets with homelessness context, SEP caveat, Medicaid/marketplace pathway, clinic referral, and receipt.", "problem": "Agents need coverage, SEP, clinic, homelessness-context, and reviewer receipts before routing shelter benefits work.", "receipts": ["person_ref", "housing_status_scope", "coverage_pathway_scope", "sep_caveat", "clinic_ref", "decision"]},
    {"id": "homelessbenefits.coverage_appeal_evidence_packet", "name": "Homeless Coverage Appeal Evidence Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.appeal_insurance_decision", "hhs.hipaa_privacy_rule", "hrsa.find_health_center"], "one": "Prepare coverage appeal evidence packets with denial, medical need, shelter contact, privacy boundary, and receipt.", "problem": "Agents need denial, medical need, contact, privacy, and reviewer receipts before routing coverage appeals.", "receipts": ["person_ref", "appeal_ref", "denial_scope", "medical_need_scope", "shelter_contact_boundary", "privacy_scope", "decision"]},
    {"id": "homelessbenefits.prior_authorization_evidence_packet", "name": "Homeless Prior Authorization Evidence Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "healthcaregov.appeal_insurance_decision"], "one": "Prepare prior-authorization evidence packets with medication/service, medical necessity, shelter continuity risk, payer status, and receipt.", "problem": "Agents need medication/service, necessity, continuity, payer, and appeal receipts before routing shelter prior authorizations.", "receipts": ["person_ref", "authorization_ref", "service_or_medication_scope", "medical_necessity_scope", "shelter_continuity_risk", "payer_status", "decision"]},
    {"id": "homelesshousing.coc_referral_housing_status_packet", "name": "Homeless CoC Referral Housing Status Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hud.continuum_of_care", "samhsa.homelessness_programs_resources", "hhs.hipaa_privacy_rule"], "one": "Prepare CoC referral packets with housing status, health need, consent, privacy boundary, and referral receipt.", "problem": "Agents need housing, health, consent, privacy, and referral receipts before routing CoC homelessness support.", "receipts": ["person_ref", "housing_status_scope", "health_need_scope", "consent_status", "privacy_scope", "referral_status", "decision"]},
    {"id": "homelesshousing.housing_choice_voucher_navigation_packet", "name": "Homeless Housing Choice Voucher Navigation Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["hud.housing_choice_vouchers", "hud.continuum_of_care", "hhs.hipaa_privacy_rule"], "one": "Prepare housing-choice voucher navigation packets with eligibility caveat, housing status, document gap, privacy, and receipt.", "problem": "Agents need housing, eligibility, documents, privacy, and reviewer receipts before routing voucher navigation.", "receipts": ["person_ref", "housing_status_scope", "eligibility_caveat", "document_gap_status", "privacy_scope", "decision"]},
    {"id": "homelesshousing.path_outreach_service_packet", "name": "Homeless PATH Outreach Service Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["samhsa.path_homelessness", "samhsa.homelessness_programs_resources", "samhsa.find_help"], "one": "Prepare PATH outreach service packets with behavioral-health need, outreach contact, service path, consent, and receipt.", "problem": "Agents need outreach, behavioral-health, service-path, consent, and reviewer receipts before routing PATH-related support.", "receipts": ["person_ref", "outreach_contact_scope", "behavioral_health_need_scope", "service_path_scope", "consent_status", "decision"]},
    {"id": "sheltertransport.health_center_transport_plan_packet", "name": "Shelter Health Center Transportation Plan Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cms.non_emergency_medical_transportation", "hrsa.find_health_center", "twilio.messaging_compliance"], "one": "Prepare health-center transportation plans with appointment, pickup point, NEMT caveat, reminder boundary, and receipt.", "problem": "Agents need appointment, pickup, transport, coverage caveat, and messaging receipts before routing shelter transportation.", "receipts": ["person_ref", "appointment_ref", "pickup_point_scope", "transport_caveat", "message_boundary", "decision"]},
    {"id": "sheltertransport.pharmacy_pickup_transport_packet", "name": "Shelter Pharmacy Pickup Transportation Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cms.non_emergency_medical_transportation", "dailymed.labels", "twilio.messaging_compliance"], "one": "Prepare pharmacy pickup transportation packets with medication urgency, pickup window, route support, reminder boundary, and receipt.", "problem": "Agents need medication, pickup, route, reminder, and consent receipts before routing shelter pharmacy transport.", "receipts": ["person_ref", "medication_ref", "pickup_window_scope", "route_support_scope", "message_boundary", "decision"]},
    {"id": "homelessauth.specialty_referral_authorization_packet", "name": "Homeless Specialty Referral Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "hhs.hipaa_privacy_rule"], "one": "Prepare specialty referral authorizations with clinical need, shelter continuity risk, payer status, appeal caveat, and receipt.", "problem": "Agents need clinical need, continuity, payer, appeal, and privacy receipts before routing specialty referral authorizations.", "receipts": ["person_ref", "authorization_ref", "clinical_need_scope", "shelter_continuity_risk", "payer_status", "appeal_caveat", "decision"]},
    {"id": "homelessadverseevent.medication_reaction_medwatch_packet", "name": "Homeless Medication Reaction MedWatch Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route medication reactions with drug exposure, symptom severity, FDA reporting context, shelter contact boundary, and review receipt.", "problem": "Agents need drug, symptom, severity, FDA, contact-boundary, and reviewer receipts before routing adverse-event reports.", "receipts": ["person_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "fda_reporting_context", "contact_boundary", "review_status", "decision"]},
    {"id": "homelessmessaging.appointment_medication_reminder_packet", "name": "Homeless Appointment Medication Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Prepare appointment and medication reminders with authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need recipient, privacy, opt-out, and message-boundary receipts before sending shelter reminders.", "receipts": ["person_ref", "appointment_ref", "medication_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "homelessrecall.medication_recall_shelter_notice_packet", "name": "Homeless Medication Recall Shelter Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare shelter medication recall notices with FDA source, product match, exposed person match, authorized recipient, and receipt.", "problem": "Agents need recall, product, exposure, recipient, privacy, and reviewer receipts before notifying shelter residents about medication recalls.", "receipts": ["person_ref", "medication_ref", "recall_scope", "product_match_status", "exposure_match_status", "authorized_recipient", "review_status", "decision"]},
    {"id": "homelesshealth.shelter_outbreak_notice_packet", "name": "Shelter Outbreak Notice Packet", "cat": "notification_alerting", "score": 48, "sources": ["hrsa.find_health_center", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare shelter outbreak-related notices with health-center source, affected group, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need source, group, privacy, recipient, and opt-out receipts before sending shelter health notices.", "receipts": ["shelter_ref", "source_scope", "affected_group_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
]

QUARANTINE = [
    {"item": "Homeless shelter intake, health-center referral, crisis, treatment, infectious-disease follow-up, consent release, care-gap, or discharge workflow completed without source, shelter, consent, privacy, and reviewer receipt", "url": URLS["samhsa.homelessness_programs_resources"], "reason": "Shelter health workflows can expose housing, health, behavioral-health, and contact status without consent, privacy, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use shelter intake, health-center referral, behavioral-health crisis, substance-use treatment, infectious-disease follow-up, consent release, care-gap, and discharge warm-handoff packets."},
    {"item": "Homeless medication reconciliation, continuity, refill bridge, or high-risk medication workflow completed without medication, label, vocabulary, storage, coverage, and reviewer receipt", "url": URLS["dailymed.labels"], "reason": "Medication workflows in shelter contexts need drug, label, storage, pharmacy, coverage, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use medication reconciliation, continuity storage, refill bridge, and high-risk monitoring packets."},
    {"item": "Homeless Medicaid, marketplace, appeal, prior authorization, CoC, voucher, or PATH workflow completed without eligibility, source, consent, payer, housing, and privacy receipt", "url": URLS["hud.continuum_of_care"], "reason": "Benefits and housing workflows require eligibility, housing, source, consent, payer, referral, and privacy receipts.", "risk": "financial", "safe_alternative": "Use coverage navigation, appeal evidence, prior authorization, CoC referral, voucher navigation, and PATH outreach service packets."},
    {"item": "Shelter transport, specialty authorization, medication reaction, or care escalation completed without appointment, transport, payer, drug, severity, FDA, and reviewer receipt", "url": URLS["cms.non_emergency_medical_transportation"], "reason": "Transportation, authorization, and adverse-event workflows need appointment, NEMT, payer, drug, severity, FDA, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use health-center transport, pharmacy transport, specialty authorization, and medication reaction MedWatch packets."},
    {"item": "Shelter reminder, medication recall, or outbreak notice completed without authorized-recipient, opt-out, FDA/source, product/exposure, privacy, and reviewer receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Shelter messaging and recall workflows require authorized recipients, opt-out, source, product/exposure match, privacy, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use appointment/medication reminder, medication recall shelter notice, and outbreak notice packets."},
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
    marker = "## Batch 158 - Homeless shelter health medication continuity benefits housing transportation and recall"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for HUD CoC and HCV; HRSA Find a Health Center; SAMHSA homelessness programs, PATH, Find Help, 988 and treatment options; CMS NEMT; HealthCare.gov special enrollment, prior authorization and appeals; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging contexts.\n\n{rows}\n")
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
        "Homeless shelter intake health-center crisis treatment infectious-disease consent care-gap and discharge workflow",
        "Homeless shelter medication reconciliation continuity storage refill bridge and high-risk monitoring workflow",
        "Homeless shelter Medicaid marketplace coverage appeal prior authorization CoC voucher and PATH workflow",
        "Homeless shelter transport specialty authorization adverse-event reminder and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "homeless shelter intake endpoint",
        "homeless medication continuity endpoint",
        "homeless benefits and housing referral endpoint",
        "shelter transport authorization endpoint",
        "shelter medication recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "homeless shelter health referral worker",
        "shelter medication continuity worker",
        "shelter benefits housing transport worker",
        "shelter adverse-event and authorization worker",
        "shelter messaging and recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "shelter health intake reviewer",
        "shelter medication continuity reviewer",
        "homeless benefits and housing evidence reviewer",
        "shelter transport and authorization reviewer",
        "shelter recall message reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "homeless shelter health MCP tool",
        "homeless medication continuity MCP tool",
        "homeless benefits housing MCP tool",
        "shelter transport authorization MCP tool",
        "shelter recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.homeless_shelter_health_medication_continuity_benefits_housing_transportation_authorization_adverse_event_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Homeless Shelter Health Medication Continuity, Benefits, Housing, Transportation, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 158 completed: `{NOW}`

This slice adds homeless shelter health intake, health-center referrals,
behavioral-health crisis resources, substance-use treatment referrals,
infectious-disease follow-up, consent release, care-gap escalation, discharge
handoffs, medication reconciliation, medication continuity/storage, refill
bridges, high-risk medication monitoring, Medicaid/marketplace coverage,
coverage appeals, prior authorization evidence, CoC and voucher navigation,
PATH outreach services, health-center and pharmacy transport, specialty
authorization, medication reactions, reminders, recall notices, and shelter
outbreak notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Shelter health workflows need housing status, shelter location, care need,
  consent, privacy, referral, and reviewer receipts.
- Shelter medication workflows need label, RxNorm, storage, pharmacy, coverage,
  monitoring, and contact-boundary receipts.
- Benefits and housing workflows need SEP, payer, eligibility, appeal, CoC,
  voucher, PATH, document, consent, and privacy receipts.
- Transportation, authorization, adverse-event, messaging, and recall workflows
  need appointment, pickup, NEMT caveat, payer, FDA source, severity,
  authorized recipient, opt-out, product match, exposure match, and reviewer
  receipts.

## Honest Gaps

- No package was installed and no HUD, HRSA, SAMHSA, CMS, HealthCare.gov, HHS,
  FDA, DailyMed, RxNorm, MedlinePlus, Twilio, cloud resource, paid API, secret,
  browser, container, shelter, housing provider, transportation provider, EHR,
  pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any homeless shelter health,
  medication, benefit, housing, transportation, authorization, adverse-event,
  messaging, recall, or production shelter integration is configured or
  healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 158 Expansion"
    text = path.read_text() if path.exists() else "# Homeless Shelter Health / Medication / Benefits / Housing / Transportation Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Shelter health: intake, health-center referral, crisis resources,
  substance-use treatment referral, infectious-disease follow-up, consent
  release, care-gap escalation, and discharge warm handoff.
- Medication continuity: reconciliation, storage, refill bridge, and high-risk
  medication monitoring.
- Benefits and housing: Medicaid/marketplace coverage, appeals, prior
  authorization, CoC referral, voucher navigation, and PATH outreach service.
- Transportation, safety, and messaging: health-center transport, pharmacy
  pickup, specialty authorization, medication reactions, reminders, medication
  recalls, and outbreak notices.

Representative Batch 158 action IDs:

{action_ids}

Primary Batch 158 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 158 added homeless shelter health medication continuity, benefits,
housing, transportation, authorization, adverse-event, messaging, and recall
workflow actions. High-fit additions include shelter intake, health-center
referral, behavioral-health crisis resources, substance-use treatment referral,
infectious-disease follow-up, consent release, care-gap escalation, discharge
warm handoff, medication reconciliation, medication continuity/storage, refill
bridge, high-risk medication monitoring, Medicaid/marketplace coverage,
coverage appeals, prior authorization evidence, CoC referral, voucher
navigation, PATH outreach service, health-center transport, pharmacy pickup,
specialty authorization, medication reaction, reminders, recall notices, and
outbreak notices.

Strategic finding:

Teleon should treat homeless shelter workflows as housing-status, shelter,
care-need, consent, privacy, medication, label, storage, pharmacy, coverage,
transport, payer, FDA source, authorized-recipient, opt-out, product match,
exposure match, and clinical review receipt work.

No packages were installed. No HUD, HRSA, SAMHSA, CMS, HealthCare.gov, HHS,
FDA, DailyMed, RxNorm, MedlinePlus, Twilio, cloud, paid API, secret, browser,
container, shelter, housing provider, transportation provider, EHR, pharmacy,
payer portal, authorization platform, messaging platform, or production care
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
        "HUD CoC and HCV; HRSA Find a Health Center; SAMHSA homelessness programs, PATH, Find Help, 988 and treatment options; CMS NEMT; HealthCare.gov special enrollment, prior authorization and appeals; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging sources",
        "Homeless shelter health workflows covering intake, health-center referral, crisis resources, treatment referral, infectious-disease follow-up, consent release, care-gap escalation, and discharge handoff",
        "Shelter medication, benefit, housing, transportation, authorization, adverse-event, messaging and recall workflows covering medication reconciliation, storage, refill, Medicaid/marketplace, CoC, voucher, PATH, transport, specialty auth, medication reactions, reminders, recalls and outbreak notices",
    ]
    state["batch_158"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_158"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 158 - Homeless shelter health medication continuity benefits housing transportation and recall"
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

- Shelter health workflows need housing status, shelter location, care need,
  consent, privacy, referral, and reviewer receipts.
- Shelter medication workflows need label, RxNorm, storage, pharmacy, coverage,
  monitoring, and contact-boundary receipts.
- Benefits and housing workflows need SEP, payer, eligibility, appeal, CoC,
  voucher, PATH, document, consent, and privacy receipts.
- Transportation, authorization, adverse-event, messaging, and recall workflows
  need appointment, pickup, NEMT caveat, payer, FDA source, severity,
  authorized recipient, opt-out, product match, exposure match, and reviewer
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No HUD, HRSA, SAMHSA, CMS, HealthCare.gov, HHS, FDA, DailyMed, RxNorm,
  MedlinePlus, Twilio, cloud resource, paid API, secret, browser, container,
  shelter, housing provider, transportation provider, EHR, pharmacy, payer
  portal, authorization platform, messaging platform, or production care system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 158" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 158

Completed homeless shelter health medication continuity, benefits, housing,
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

New high-fit homeless shelter health, medication, benefit, housing,
transportation, authorization, adverse-event, messaging, and recall candidates:

- `homelesshealth.shelter_intake_health_needs_packet`
- `homelesshealth.community_health_center_referral_packet`
- `homelesshealth.behavioral_health_crisis_resource_packet`
- `homelesshealth.substance_use_treatment_referral_packet`
- `shelterhealth.consent_release_minimum_necessary_packet`
- `homelessmedication.medication_list_reconciliation_packet`
- `homelessmedication.medication_continuity_storage_packet`
- `homelessbenefits.medicaid_marketplace_coverage_packet`
- `homelesshousing.coc_referral_housing_status_packet`
- `homelesshousing.path_outreach_service_packet`
- `sheltertransport.health_center_transport_plan_packet`
- `homelessadverseevent.medication_reaction_medwatch_packet`
- `homelessrecall.medication_recall_shelter_notice_packet`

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
