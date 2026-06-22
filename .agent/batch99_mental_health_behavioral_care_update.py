#!/usr/bin/env python3
"""Append Batch 99 mental health, therapy, coaching, peer support, crisis routing, and behavioral-care actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 99
SLICE = "mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows"
NEXT_SLICE = "community social services, shelters, benefits navigation, case management, and resource referral workflows"

SCORE_FIELDS = [
    "frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability",
    "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("samhsa.find_help_988", "SAMHSA 988 Suicide & Crisis Lifeline", "https://www.samhsa.gov/find-help/988", "SAMHSA", "Official SAMHSA context for 988 crisis support."),
    ("fcc.988_lifeline", "FCC 988 Suicide & Crisis Lifeline", "https://www.fcc.gov/988-suicide-and-crisis-lifeline", "FCC", "Official FCC context for 988 dialing and crisis lifeline routing."),
    ("samhsa.national_helpline", "SAMHSA National Helpline", "https://www.samhsa.gov/find-help/national-helpline", "SAMHSA", "Official SAMHSA context for mental health, drug, and alcohol support helpline routing."),
    ("samhsa.findtreatment", "FindTreatment.gov", "https://www.findtreatment.gov/", "SAMHSA", "Official treatment locator for mental health and substance use treatment resources."),
    ("samhsa.cooccurring_disorders", "SAMHSA Co-Occurring Disorders", "https://www.samhsa.gov/find-help/disorders", "SAMHSA", "Official SAMHSA context for co-occurring mental health and substance use conditions."),
    ("samhsa.confidentiality_regulations", "SAMHSA Confidentiality Regulations 42 CFR Part 2", "https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs", "SAMHSA", "Official SAMHSA context for substance use confidentiality regulations."),
    ("samhsa.crisis_care_guidelines", "SAMHSA National Guidelines for Behavioral Health Crisis Care", "https://www.samhsa.gov/resource/dbhis/national-guidelines-behavioral-health-crisis-care", "SAMHSA", "Official SAMHSA resource context for behavioral health crisis-care system design."),
    ("hhs.hipaa_behavioral_health", "HHS HIPAA Behavioral Health Special Topic", "https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA and mental or behavioral health information."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("hhs.hipaa_right_of_access", "HHS HIPAA Right of Access", "https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html", "HHS Office for Civil Rights", "Official HHS context for individual access to health information."),
    ("medicare.outpatient_mental_health", "Medicare Outpatient Mental Health Coverage", "https://www.medicare.gov/coverage/mental-health-care-outpatient", "Medicare.gov", "Official Medicare context for outpatient mental health services."),
    ("medicare.telehealth", "Medicare Telehealth Coverage", "https://www.medicare.gov/coverage/telehealth", "Medicare.gov", "Official Medicare context for telehealth coverage."),
    ("nimh.psychotherapies", "NIMH Psychotherapies", "https://www.nimh.nih.gov/health/topics/psychotherapies", "National Institute of Mental Health", "Official NIMH context for psychotherapy information."),
    ("nimh.suicide_prevention", "NIMH Suicide Prevention", "https://www.nimh.nih.gov/health/topics/suicide-prevention", "National Institute of Mental Health", "Official NIMH context for suicide prevention and support resources."),
    ("cdc.mental_health", "CDC Mental Health", "https://www.cdc.gov/mental-health/", "CDC", "Official CDC context for mental health public-health information."),
    ("ftc.health_products_compliance", "FTC Health Products Compliance Guidance", "https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance", "U.S. Federal Trade Commission", "Official FTC business guidance for health-related advertising claims."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance for endorsements, influencers, and reviews."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative-option programs."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, fees, discounts, refunds, and service-adjacent records."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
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
        "deterministic_first_path": str(spec.get("det", "collect_mental_health_behavioral_care_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_mental_health_therapy_coaching_peer_support_crisis_or_behavioral_care_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "client_patient_session_provider_peer_crisis_or_referral_scope_recorded",
            "consent_privacy_confidentiality_clinical_claim_coverage_or_escalation_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + client_patient_session_provider_peer_crisis_or_referral_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_mental_health_behavioral_care_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_mental_health_therapy_coaching_peer_support_crisis_or_behavioral_care_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_mental_health_behavioral_care_action_without_consent_source_scope_and_reviewer_receipts",
                "expose_client_patient_therapy_peer_crisis_substance_use_payment_or_family_data_without_authorized_recipient_review",
                "treat_unreviewed_clinical_crisis_or_behavioral_health_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "client_patient_session_provider_peer_crisis_or_referral_ref",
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
    {"id": "mentalhealth.intake_triage_consent_packet", "name": "Mental Health Intake Triage Consent Packet", "cat": "healthcare_admin", "score": 50, "sources": ["samhsa.findtreatment", "hhs.hipaa_behavioral_health", "hhs.hipaa_privacy_rule"], "one": "Prepare mental health intake with presenting concern, provider/referral fit, consent, privacy scope, crisis caveat, and receipt.", "problem": "Agents need intake, consent, and privacy receipts before routing a client into behavioral-care workflows.", "receipts": ["client_ref", "intake_ref", "consent_status", "privacy_scope", "decision"]},
    {"id": "mentalhealth.symptom_screener_result_packet", "name": "Mental Health Symptom Screener Result Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.mental_health", "nimh.psychotherapies", "hhs.hipaa_behavioral_health"], "one": "Capture symptom screener outputs with instrument/source, non-diagnostic caveat, escalation flag, privacy scope, and receipt.", "problem": "Agents need screener caveats and escalation receipts before summarizing mental-health screening information.", "receipts": ["client_ref", "screener_ref", "non_diagnostic_caveat", "escalation_status", "decision"]},
    {"id": "mentalhealth.therapy_session_note_boundary_packet", "name": "Mental Health Therapy Session Note Boundary Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_behavioral_health", "hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule"], "one": "Classify therapy session notes with minimum-necessary scope, secure storage caveat, disclosure boundary, and reviewer receipt.", "problem": "Agents need note-boundary receipts before storing, summarizing, or sharing sensitive therapy-session material.", "receipts": ["client_ref", "session_ref", "note_classification", "disclosure_scope", "decision"]},
    {"id": "mentalhealth.teletherapy_privacy_readiness_packet", "name": "Mental Health Teletherapy Privacy Readiness Packet", "cat": "security_compliance", "score": 50, "sources": ["medicare.telehealth", "hhs.hipaa_security_rule", "nist.privacy_framework"], "one": "Review teletherapy readiness with modality, private location, access controls, contingency contact, and security receipt.", "problem": "Agents need privacy and security receipts before starting or changing teletherapy workflows.", "receipts": ["client_ref", "session_ref", "telehealth_mode", "security_status", "decision"]},
    {"id": "mentalhealth.treatment_plan_review_packet", "name": "Mental Health Treatment Plan Review Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nimh.psychotherapies", "medicare.outpatient_mental_health", "hhs.hipaa_behavioral_health"], "one": "Prepare treatment-plan reviews with goals, modality, provider review, coverage caveat, privacy scope, and receipt.", "problem": "Agents need clinician-reviewed plan receipts before summarizing goals or care-plan changes.", "receipts": ["client_ref", "plan_ref", "provider_review_status", "coverage_caveat", "decision"]},
    {"id": "mentalhealth.psychotherapy_notes_access_boundary_packet", "name": "Mental Health Psychotherapy Notes Access Boundary Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_behavioral_health", "hhs.hipaa_right_of_access", "hhs.hipaa_privacy_rule"], "one": "Review behavioral-health record access with requester identity, psychotherapy-note boundary, authorization, and privacy receipt.", "problem": "Agents need access and disclosure receipts before routing mental-health records or summaries.", "receipts": ["client_ref", "requester_ref", "record_scope", "authorization_status", "decision"]},
    {"id": "mentalhealth.medication_prescriber_followup_packet", "name": "Mental Health Medication Prescriber Follow-Up Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.mental_health", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Coordinate medication-related behavioral-health follow-ups with prescriber scope, reminder consent, escalation caveat, and receipt.", "problem": "Agents need prescriber, messaging, and privacy receipts before sending behavioral-health medication follow-ups.", "receipts": ["client_ref", "prescriber_ref", "message_consent_status", "escalation_status", "decision"]},
    {"id": "mentalhealth.group_session_confidentiality_packet", "name": "Mental Health Group Session Confidentiality Packet", "cat": "security_compliance", "score": 49, "sources": ["hhs.hipaa_behavioral_health", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Manage group-session participation with participant scope, confidentiality notice, communication boundary, and receipt.", "problem": "Agents need group confidentiality receipts before messaging, scheduling, or summarizing group therapy participation.", "receipts": ["group_ref", "participant_ref", "confidentiality_notice_status", "message_status", "decision"]},
    {"id": "mentalhealth.outcome_measure_progress_packet", "name": "Mental Health Outcome Measure Progress Packet", "cat": "context_verification", "score": 48, "sources": ["nimh.psychotherapies", "cdc.mental_health", "hhs.hipaa_privacy_rule"], "one": "Track outcome measures with source, interval, non-diagnostic caveat, trend summary, privacy scope, and reviewer receipt.", "problem": "Agents need measurement and caveat receipts before summarizing client progress.", "receipts": ["client_ref", "measure_ref", "interval_status", "trend_review_status", "decision"]},
    {"id": "mentalhealth.referral_stepup_stepdown_packet", "name": "Mental Health Step-Up Step-Down Referral Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["samhsa.findtreatment", "samhsa.cooccurring_disorders", "hhs.hipaa_behavioral_health"], "one": "Route step-up or step-down behavioral-health referrals with care level, receiving program, consent, and review receipt.", "problem": "Agents need referral and consent receipts before moving clients between levels of care.", "receipts": ["client_ref", "referral_ref", "level_of_care_caveat", "consent_status", "decision"]},
    {"id": "therapy.appointment_no_show_reschedule_packet", "name": "Therapy Appointment No-Show Reschedule Packet", "cat": "finance_accounting", "score": 48, "sources": ["twilio.messaging_compliance", "stripe.refunds", "square.orders"], "one": "Handle therapy no-shows, late cancellations, reschedules, fees, refunds, and notice with receipt.", "problem": "Agents need scheduling, payment, and notice receipts before charging or refunding therapy appointment fees.", "receipts": ["client_ref", "appointment_ref", "notice_status", "fee_or_refund_status", "decision"]},
    {"id": "therapy.insurance_benefit_coverage_packet", "name": "Therapy Insurance Benefit Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.outpatient_mental_health", "medicare.telehealth", "hhs.hipaa_privacy_rule"], "one": "Review therapy coverage with service type, modality, benefit caveat, patient notice, privacy scope, and receipt.", "problem": "Agents need coverage and notice receipts before estimating therapy benefits or telehealth costs.", "receipts": ["client_ref", "coverage_ref", "benefit_caveat", "notice_status", "decision"]},
    {"id": "therapy.sliding_scale_payment_packet", "name": "Therapy Sliding Scale Payment Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.refunds", "square.orders", "nist.privacy_framework"], "one": "Manage sliding-scale therapy payment requests with eligibility source, privacy scope, fee decision, and receipt.", "problem": "Agents need financial privacy and fee-policy receipts before changing therapy pricing.", "receipts": ["client_ref", "payment_ref", "eligibility_scope", "fee_decision", "decision"]},
    {"id": "therapy.minor_guardian_consent_packet", "name": "Therapy Minor Guardian Consent Packet", "cat": "human_approval_review", "score": 50, "sources": ["hhs.hipaa_behavioral_health", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Review minor therapy workflows with guardian consent, minor privacy boundary, communication scope, and human receipt.", "problem": "Agents need guardian and privacy receipts before scheduling, messaging, or summarizing minor therapy care.", "receipts": ["minor_ref", "guardian_ref", "consent_status", "privacy_boundary", "decision"]},
    {"id": "therapy.release_of_information_packet", "name": "Therapy Release Of Information Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_right_of_access", "hhs.hipaa_behavioral_health", "nist.privacy_framework"], "one": "Process behavioral-health releases with requester, recipient, record scope, expiration, revocation, and privacy receipt.", "problem": "Agents need release-of-information receipts before sharing therapy or behavioral-health records.", "receipts": ["client_ref", "requester_ref", "recipient_ref", "record_scope", "decision"]},
    {"id": "coaching.scope_claims_boundary_packet", "name": "Coaching Scope Claims Boundary Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.health_products_compliance", "cdc.mental_health", "nist.privacy_framework"], "one": "Review coaching offers with non-clinical scope, outcome-claim caveat, referral boundary, privacy scope, and receipt.", "problem": "Agents need scope receipts before marketing coaching as mental-health, wellness, or behavior-change support.", "receipts": ["client_ref", "offer_ref", "scope_caveat", "claim_review_status", "decision"]},
    {"id": "coaching.package_subscription_cancellation_packet", "name": "Coaching Package Subscription Cancellation Packet", "cat": "finance_accounting", "score": 48, "sources": ["ftc.negative_option_rule", "stripe.refunds", "twilio.messaging_compliance"], "one": "Handle coaching packages and subscriptions with recurring-billing disclosure, cancellation path, refund status, and notice receipt.", "problem": "Agents need subscription and cancellation receipts before billing or refunding coaching packages.", "receipts": ["client_ref", "subscription_ref", "cancellation_path_status", "refund_status", "decision"]},
    {"id": "coaching.client_goal_progress_packet", "name": "Coaching Client Goal Progress Packet", "cat": "context_verification", "score": 48, "sources": ["ftc.health_products_compliance", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Summarize coaching goals and progress with client-approved facts, claim caveat, privacy scope, and receipt.", "problem": "Agents need evidence and privacy receipts before summarizing or messaging coaching progress.", "receipts": ["client_ref", "goal_ref", "approved_fact_status", "message_status", "decision"]},
    {"id": "coaching.testimonial_results_claim_packet", "name": "Coaching Testimonial Results Claim Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["ftc.endorsements", "ftc.health_products_compliance", "nist.privacy_framework"], "one": "Review coaching testimonials with client release, incentive disclosure, typicality/result caveat, privacy scope, and receipt.", "problem": "Agents need endorsement and claim receipts before publishing coaching testimonials.", "receipts": ["client_ref", "testimonial_ref", "release_status", "disclosure_status", "decision"]},
    {"id": "peersupport.peer_match_support_plan_packet", "name": "Peer Support Match Support Plan Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["samhsa.findtreatment", "samhsa.cooccurring_disorders", "hhs.hipaa_behavioral_health"], "one": "Match peer-support requests with support goals, lived-experience boundary, confidentiality caveat, escalation owner, and receipt.", "problem": "Agents need peer-boundary receipts before matching or routing peer-support interactions.", "receipts": ["client_ref", "peer_ref", "support_goal_scope", "escalation_owner", "decision"]},
    {"id": "peersupport.recovery_resource_referral_packet", "name": "Peer Support Recovery Resource Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["samhsa.findtreatment", "samhsa.national_helpline", "samhsa.cooccurring_disorders"], "one": "Route recovery-resource referrals with resource type, client consent, co-occurring caveat, and referral receipt.", "problem": "Agents need resource and consent receipts before sending clients to recovery or behavioral-health supports.", "receipts": ["client_ref", "resource_ref", "referral_status", "consent_status", "decision"]},
    {"id": "peersupport.boundary_escalation_packet", "name": "Peer Support Boundary Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.crisis_care_guidelines", "samhsa.find_help_988", "hhs.hipaa_behavioral_health"], "one": "Escalate peer-support boundary or safety concerns with concern type, crisis caveat, supervisor owner, and receipt.", "problem": "Agents need escalation receipts before a peer-support interaction crosses support, clinical, or crisis boundaries.", "receipts": ["client_ref", "peer_ref", "concern_ref", "escalation_status", "decision"]},
    {"id": "crisisrouting.suicide_risk_988_escalation_packet", "name": "Crisis Routing Suicide Risk 988 Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.find_help_988", "fcc.988_lifeline", "nimh.suicide_prevention"], "one": "Escalate suicide-risk signals with 988/911 caveat, imminent-risk flag, human-review owner, and crisis-routing receipt.", "problem": "Agents need crisis-routing receipts before responding to suicide-risk or self-harm signals.", "receipts": ["client_ref", "crisis_ref", "risk_flag", "routing_status", "decision"]},
    {"id": "crisisrouting.safety_plan_handoff_packet", "name": "Crisis Routing Safety Plan Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.crisis_care_guidelines", "nimh.suicide_prevention", "hhs.hipaa_behavioral_health"], "one": "Create crisis safety-plan handoffs with support contacts, warning signs, lethal-means caveat, provider owner, and receipt.", "problem": "Agents need human-reviewed safety-plan handoff receipts before summarizing or routing crisis follow-up tasks.", "receipts": ["client_ref", "safety_plan_ref", "handoff_status", "provider_owner", "decision"]},
    {"id": "behavioralhealth.substance_use_part2_consent_packet", "name": "Behavioral Health Substance Use Part 2 Consent Packet", "cat": "legal_ops", "score": 50, "sources": ["samhsa.confidentiality_regulations", "samhsa.national_helpline", "hhs.hipaa_behavioral_health"], "one": "Review substance-use information sharing with Part 2 consent, recipient, purpose, expiration, revocation, and receipt.", "problem": "Agents need substance-use confidentiality receipts before routing SUD-related records or referrals.", "receipts": ["client_ref", "record_ref", "recipient_ref", "part2_consent_status", "decision"]},
]

QUARANTINE = [
    {"item": "Mental health intake, screening, therapy notes, treatment plan, teletherapy, medication follow-up, outcome measure, or referral action completed without client consent, non-diagnostic caveat, provider review, privacy/HIPAA scope, and crisis-escalation receipt", "url": URLS["hhs.hipaa_behavioral_health"], "reason": "Mental-health workflows combine sensitive health information, clinical boundaries, record access, telehealth security, and crisis-routing risk.", "risk": "privacy", "safe_alternative": "Use intake triage, screener, session-note boundary, teletherapy readiness, treatment-plan, medication follow-up, outcome, and referral packets."},
    {"item": "Therapy appointment, no-show fee, insurance benefit, sliding-scale payment, minor consent, or release-of-information action completed without authorization, payment/coverage source, guardian/minor privacy boundary, record scope, and reviewer receipt", "url": URLS["medicare.outpatient_mental_health"], "reason": "Therapy operations cross scheduling, payments, coverage, minors, guardians, and sensitive record-release boundaries.", "risk": "privacy", "safe_alternative": "Use therapy appointment/no-show, insurance coverage, sliding-scale payment, minor guardian consent, and release-of-information packets."},
    {"item": "Coaching offer, package, subscription, goal-progress summary, testimonial, or result claim completed without non-clinical scope, claim substantiation caveat, cancellation/refund path, privacy scope, and marketing-review receipt", "url": URLS["ftc.health_products_compliance"], "reason": "Coaching workflows can blur clinical scope, overclaim outcomes, hide recurring billing, or publish sensitive testimonials.", "risk": "privacy", "safe_alternative": "Use coaching scope/claims, package cancellation, goal progress, and testimonial claim packets."},
    {"item": "Peer-support match, recovery referral, support plan, or boundary escalation completed without consent, lived-experience boundary, confidentiality caveat, supervisor/escalation owner, and referral receipt", "url": URLS["samhsa.findtreatment"], "reason": "Peer support workflows can cross into clinical advice, crisis response, substance-use confidentiality, and unsafe escalation handling.", "risk": "unsafe", "safe_alternative": "Use peer match, recovery-resource referral, and boundary escalation packets."},
    {"item": "Crisis routing, 988 escalation, safety plan, disaster-distress support, suicide-risk, or substance-use Part 2 action completed without human review, imminent-risk caveat, 988/911 boundary, consent, confidentiality, recipient, and routing receipt", "url": URLS["samhsa.find_help_988"], "reason": "Crisis and substance-use workflows are high-stakes and require explicit routing, confidentiality, escalation, and human-review boundaries.", "risk": "unsafe", "safe_alternative": "Use suicide-risk 988 escalation, safety-plan handoff, disaster-distress support, and Part 2 consent packets."},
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


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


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
    marker = "## Batch 99 - Mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for SAMHSA 988, National Helpline, FindTreatment.gov, co-occurring disorders, confidentiality regulations, crisis-care guidelines, HHS HIPAA behavioral-health, privacy, security, and right-of-access, Medicare outpatient mental health and telehealth, NIMH psychotherapies and suicide prevention, CDC mental health, FTC health claims, endorsements, and negative-option contexts, Twilio, NIST, Stripe, and Square contexts.\n\n{rows}\n")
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


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["mental health intake triage and treatment workflow", "therapy scheduling record release and coverage workflow", "coaching scope billing and claims workflow", "peer support matching and recovery referral workflow", "crisis routing 988 safety plan and Part 2 confidentiality workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["mental health intake endpoint", "therapy release-of-information endpoint", "coaching cancellation endpoint", "peer support referral endpoint", "988 crisis routing endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["behavioral health referral worker", "therapy coverage review worker", "peer support escalation worker", "crisis handoff review worker", "Part 2 consent review worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["mental health non-diagnostic triage reviewer", "therapy record boundary reviewer", "coaching claim scope reviewer", "peer support escalation reviewer", "988 crisis-routing caveat reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["mental health intake MCP tool", "therapy release MCP tool", "coaching scope MCP tool", "peer support referral MCP tool", "crisis routing MCP tool"])
    write_json(ROOT / "catalog" / "mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-patterns.json", {"schema": "common-capability-actions.mental_health_therapy_coaching_peer_support_crisis_routing_behavioral_care_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-worker-actions.md").write_text(f"""# Mental Health, Therapy, Coaching, Peer Support, Crisis Routing, And Behavioral-Care Worker Actions

Batch 99 completed: `{NOW}`

This slice adds mental-health intake, symptom screening, therapy note
boundaries, teletherapy privacy readiness, treatment-plan review, psychotherapy
record access boundaries, medication/prescriber follow-up, group-session
confidentiality, outcome-measure progress, step-up/step-down referral, therapy
no-show/reschedule, benefit coverage, sliding-scale payment, minor/guardian
consent, release of information, coaching scope/claims, package cancellation,
goal progress, testimonials, peer-support matching, recovery-resource referral,
peer boundary escalation, 988 suicide-risk escalation, safety-plan handoff, and
substance-use Part 2 consent workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Mental-health and therapy workflows need consent, non-diagnostic caveats,
  provider review, record-scope boundaries, HIPAA privacy/security, coverage,
  messaging, and escalation receipts.
- Coaching workflows need non-clinical scope, claims substantiation, testimonial
  release, subscription/cancellation, refund, privacy, and marketing-review
  receipts.
- Peer-support workflows need consent, peer/lived-experience boundaries,
  confidentiality, recovery-resource, supervisor, and escalation receipts.
- Crisis-routing workflows need 988/911 boundary, imminent-risk caveat,
  human-review owner, safety-plan handoff, Part 2
  confidentiality, and routing receipts.

## Honest Gaps

- No package was installed and no SAMHSA, HHS, FCC, Medicare, NIMH, CDC, FTC,
  Twilio, NIST, Stripe, Square, cloud resource, paid API, secret, browser,
  container, EHR, therapy practice system, telehealth platform, crisis line,
  peer support system, coaching platform, payment system, messaging system, or
  production behavioral-care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any mental health, therapy, coaching,
  peer support, crisis, substance-use, clinical, coverage, payment, record,
  messaging, or production behavioral-care integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care.md"
    marker = "## Batch 99 Expansion"
    text = path.read_text() if path.exists() else "# Mental Health / Therapy / Coaching / Peer Support / Crisis Routing / Behavioral-Care Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Mental health and therapy: intake, screening, therapy notes, teletherapy,
  treatment plans, record access, medication follow-up, group confidentiality,
  outcome tracking, referrals, coverage, minors, and releases.
- Coaching: non-clinical scope, claims, package/subscription billing, goal
  progress, testimonials, release, privacy, and refund boundaries.
- Peer support: matching, recovery resources, support plans, confidentiality,
  supervisor ownership, and boundary escalation.
- Crisis routing: 988/911 escalation, safety-plan handoffs, suicide-risk
  signals, and Part 2 substance-use confidentiality.

Representative Batch 99 action IDs:

{action_ids}

Primary Batch 99 report:

```text
/home/username/code_projects/common-capability-actions/reports/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 99 added mental health, therapy, coaching, peer support, crisis routing,
and behavioral-care workflow actions. High-fit additions include mental-health
intake, symptom screening, therapy note boundary, teletherapy readiness,
treatment-plan review, psychotherapy-note access boundary, medication follow-up,
group confidentiality, outcome-measure progress, step-up/step-down referrals,
therapy scheduling/payment/coverage/minor/release workflows, coaching
scope/subscription/progress/testimonial workflows, peer support match/resource
referral/boundary escalation, 988 suicide-risk escalation, safety-plan handoff,
and substance-use Part 2 consent.

Strategic finding:

Teleon should treat behavioral-care automation as consent, confidentiality,
non-diagnostic caveat, provider review, crisis routing, record release,
peer-boundary, claims, subscription, and human-review boundary work. Agents need
client, patient, provider, session, screener, record, referral, peer, crisis,
payment, coverage, message, and source receipts before scheduling, messaging,
summarizing, marketing, escalating, routing, sharing records, or changing care
status.

No packages were installed. No SAMHSA, HHS, FCC, Medicare, NIMH, CDC, FTC,
Twilio, NIST, Stripe, Square, cloud, paid API, secret, browser, container, EHR,
therapy practice system, telehealth platform, crisis line, peer support system,
coaching platform, payment system, messaging system, or production
behavioral-care system was used by this batch.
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
        "SAMHSA 988, National Helpline, FindTreatment.gov, co-occurring disorders, confidentiality regulations, crisis-care guidelines, HHS HIPAA behavioral-health/privacy/security/right-of-access, Medicare outpatient mental health and telehealth, NIMH psychotherapies and suicide prevention, CDC mental health, FTC health claims/endorsements/negative-option, Twilio, NIST, Stripe, and Square sources",
        "Mental health and therapy workflows covering intake, screening, notes, teletherapy, treatment plans, record access, medication follow-up, group confidentiality, outcome measures, referrals, scheduling, coverage, minors, payments, and releases",
        "Coaching, peer support, crisis routing, and substance-use workflows covering scope, claims, subscriptions, testimonials, peer matching, recovery referrals, boundary escalation, 988 routing, safety plans, and Part 2 consent",
    ]
    state["batch_99"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_99"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 99 - Mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows"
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
- Added `catalog/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-worker-actions.md`.
- Added `use-cases/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Mental-health and therapy workflows need consent, non-diagnostic caveats,
  provider review, record-scope boundaries, HIPAA privacy/security, coverage,
  messaging, and escalation receipts.
- Coaching workflows need non-clinical scope, claims substantiation, testimonial
  release, subscription/cancellation, refund, privacy, and marketing-review
  receipts.
- Peer-support workflows need consent, peer/lived-experience boundaries,
  confidentiality, recovery-resource, supervisor, and escalation receipts.
- Crisis-routing workflows need 988/911 boundary, imminent-risk caveat,
  human-review owner, safety-plan handoff, Part 2
  confidentiality, and routing receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No SAMHSA, HHS, FCC, Medicare, NIMH, CDC, FTC, Twilio, NIST, Stripe, Square,
  cloud resource, paid API, secret, browser, container, EHR, therapy practice
  system, telehealth platform, crisis line, peer support system, coaching
  platform, payment system, messaging system, or production behavioral-care
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 99" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 99

Completed mental health, therapy, coaching, peer support, crisis routing, and
behavioral-care workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-worker-actions.md
```

New high-fit mental health, therapy, coaching, peer support, crisis routing,
and behavioral-care candidates:

- `mentalhealth.intake_triage_consent_packet`
- `mentalhealth.therapy_session_note_boundary_packet`
- `mentalhealth.teletherapy_privacy_readiness_packet`
- `mentalhealth.psychotherapy_notes_access_boundary_packet`
- `mentalhealth.referral_stepup_stepdown_packet`
- `therapy.minor_guardian_consent_packet`
- `therapy.release_of_information_packet`
- `coaching.scope_claims_boundary_packet`
- `peersupport.peer_match_support_plan_packet`
- `peersupport.boundary_escalation_packet`
- `crisisrouting.suicide_risk_988_escalation_packet`
- `crisisrouting.safety_plan_handoff_packet`
- `behavioralhealth.substance_use_part2_consent_packet`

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
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
