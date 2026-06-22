#!/usr/bin/env python3
"""Append Batch 111 behavioral health, psychiatry, therapy, crisis, benefits, authorization, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 111
SLICE = "behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows"
NEXT_SLICE = "pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, prior authorization, and recall workflows"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion",
    "document_conversion",
    "document_decomposition",
    "structured_extraction",
    "web_extraction",
    "browser_automation",
    "api_connector",
    "data_validation",
    "context_verification",
    "context_freshness",
    "search_retrieval",
    "rag_ingestion",
    "embeddings_indexing",
    "compression_context_budgeting",
    "code_intelligence",
    "devops_sre",
    "security_compliance",
    "finance_accounting",
    "hr_payroll",
    "customer_support",
    "sales_marketing_ops",
    "logistics_trade_customs",
    "healthcare_admin",
    "legal_ops",
    "agent_memory_state",
    "agent_sandbox_environment",
    "benchmark_eval_harness",
    "workflow_orchestration",
    "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("samhsa.988_lifeline", "988 Suicide & Crisis Lifeline", "https://988lifeline.org/", "SAMHSA / 988 Lifeline", "Official crisis-support context for 988 routing and safety escalation."),
    ("samhsa.find_help", "SAMHSA Find Help", "https://www.samhsa.gov/find-help", "SAMHSA", "Official SAMHSA context for finding behavioral-health and substance-use help."),
    ("samhsa.national_helpline", "SAMHSA National Helpline", "https://www.samhsa.gov/find-help/national-helpline", "SAMHSA", "Official SAMHSA context for treatment referrals and substance-use support."),
    ("samhsa.part2", "SAMHSA 42 CFR Part 2 Confidentiality FAQs", "https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs", "SAMHSA", "Official SAMHSA context for substance-use-disorder confidentiality boundaries."),
    ("nimh.mental_health_medications", "NIMH Mental Health Medications", "https://www.nimh.nih.gov/health/topics/mental-health-medications", "NIMH", "Official NIMH context for mental-health medication classes and safety caveats."),
    ("nimh.psychotherapies", "NIMH Psychotherapies", "https://www.nimh.nih.gov/health/topics/psychotherapies", "NIMH", "Official NIMH context for psychotherapy modalities and care context."),
    ("nimh.suicide_prevention", "NIMH Suicide Prevention", "https://www.nimh.nih.gov/health/topics/suicide-prevention", "NIMH", "Official NIMH context for suicide prevention and urgent safety boundaries."),
    ("nimh.depression", "NIMH Depression", "https://www.nimh.nih.gov/health/topics/depression", "NIMH", "Official NIMH context for depression symptoms, care, and treatment context."),
    ("nimh.bipolar_disorder", "NIMH Bipolar Disorder", "https://www.nimh.nih.gov/health/topics/bipolar-disorder", "NIMH", "Official NIMH context for bipolar disorder and treatment monitoring context."),
    ("medlineplus.mental_health", "MedlinePlus Mental Health", "https://medlineplus.gov/mentalhealth.html", "National Library of Medicine", "Official MedlinePlus context for mental-health topics."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus context for medication side effects and drug reactions."),
    ("medlineplus.substance_use_disorder", "MedlinePlus Substance Use Disorder", "https://medlineplus.gov/substanceusedisorder.html", "National Library of Medicine", "Official MedlinePlus context for substance-use disorder."),
    ("medicare.mental_health_outpatient", "Medicare Outpatient Mental Health Care", "https://www.medicare.gov/coverage/mental-health-care-outpatient", "Medicare.gov", "Official Medicare context for outpatient mental-health coverage."),
    ("hhs.mental_health_substance_use_insurance_help", "HHS Mental Health And Substance Use Insurance Help", "https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html", "HHS", "Official HHS context for mental-health/substance-use insurance and parity help."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov context for prior authorization."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("fda.drug_safety_communications", "FDA Drug Safety Communications", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-safety-communications", "FDA", "Official FDA context for drug safety communications."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for medication guides and safety information."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("dea.controlled_substances", "DEA Controlled Substances Act", "https://www.dea.gov/drug-information/csa", "DEA", "Official DEA context for controlled-substance scheduling and boundary context."),
]

URLS = {source_id: url for source_id, _, url, _, _ in SOURCES}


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
        "deterministic_first_path": str(spec.get("det", "collect_behavioral_health_psychiatry_therapy_crisis_benefits_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_behavioral_health_psychiatry_therapy_crisis_benefits_authorization_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_consent_crisis_privacy_clinical_financial_or_message_scope_recorded",
            "risk_benefit_medication_therapy_authorization_or_recall_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_encounter_medication_therapy_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_behavioral_health_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_behavioral_health_psychiatry_therapy_crisis_benefits_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_behavioral_health_psychiatry_therapy_crisis_benefits_authorization_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_behavioral_health_substance_use_crisis_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_clinical_crisis_medication_or_benefit_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_encounter_medication_therapy_benefit_authorization_recall_ref",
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
    {"id": "behavioralhealth.intake_screening_packet", "name": "Behavioral Health Intake Screening Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.mental_health", "nimh.depression", "hhs.hipaa_privacy_rule"], "one": "Prepare behavioral-health intake with presenting concern, screening scope, consent, privacy boundary, and receipt.", "problem": "Agents need intake and privacy receipts before routing behavioral-health screening or care-navigation tasks.", "receipts": ["patient_ref", "intake_ref", "screening_scope", "privacy_status", "decision"]},
    {"id": "behavioralhealth.risk_safety_plan_packet", "name": "Behavioral Health Risk Safety Plan Packet", "cat": "human_approval_review", "score": 50, "sources": ["nimh.suicide_prevention", "samhsa.988_lifeline", "twilio.messaging_compliance"], "one": "Route safety-plan packets with risk source, urgent escalation path, authorized message boundary, and receipt.", "problem": "Agents need risk and escalation receipts before summarizing, messaging, or routing safety-plan workflows.", "receipts": ["patient_ref", "risk_ref", "safety_plan_scope", "escalation_status", "decision"]},
    {"id": "behavioralhealth.crisis_followup_packet", "name": "Behavioral Health Crisis Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.988_lifeline", "nimh.suicide_prevention", "twilio.messaging_compliance"], "one": "Prepare crisis follow-up with prior contact source, safety check scope, escalation caveat, recipient authorization, and receipt.", "problem": "Agents need follow-up and escalation receipts before contacting patients after crisis events.", "receipts": ["patient_ref", "crisis_ref", "followup_scope", "message_status", "decision"]},
    {"id": "behavioralhealth.teletherapy_consent_packet", "name": "Teletherapy Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["nimh.psychotherapies", "hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule"], "one": "Assemble teletherapy consent with modality, privacy/security scope, emergency-location caveat, and receipt.", "problem": "Agents need consent, privacy, and location receipts before scheduling or routing teletherapy sessions.", "receipts": ["patient_ref", "consent_ref", "teletherapy_scope", "security_status", "decision"]},
    {"id": "behavioralhealth.care_coordination_packet", "name": "Behavioral Health Care Coordination Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["samhsa.find_help", "medicare.mental_health_outpatient", "hhs.hipaa_privacy_rule"], "one": "Coordinate behavioral-health care with referral/source scope, authorized recipient, handoff status, and receipt.", "problem": "Agents need referral and consent receipts before routing behavioral-health handoffs across providers or programs.", "receipts": ["patient_ref", "coordination_ref", "authorized_recipient", "handoff_status", "decision"]},
    {"id": "psychiatry.initial_evaluation_packet", "name": "Psychiatry Initial Evaluation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nimh.mental_health_medications", "medlineplus.mental_health", "hhs.hipaa_privacy_rule"], "one": "Prepare psychiatry initial evaluation packets with history source, symptom/medication scope, consent, and clinician receipt.", "problem": "Agents need history, medication, and consent receipts before routing psychiatric evaluation support.", "receipts": ["patient_ref", "evaluation_ref", "history_scope", "review_status", "decision"]},
    {"id": "psychiatry.medication_reconciliation_packet", "name": "Psychiatry Medication Reconciliation Packet", "cat": "data_validation", "score": 50, "sources": ["nimh.mental_health_medications", "medlineplus.drug_reactions", "fda.medication_guides"], "one": "Reconcile psychiatric medications with active list, source handle, interaction/side-effect caveat, prescriber review, and receipt.", "problem": "Agents need medication-source receipts before summarizing psychiatric medication lists or routing refill questions.", "receipts": ["patient_ref", "medication_list_ref", "source_status", "prescriber_review_status", "decision"]},
    {"id": "psychiatry.side_effect_monitoring_packet", "name": "Psychiatry Side Effect Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["nimh.mental_health_medications", "medlineplus.drug_reactions", "fda.drug_safety_communications"], "one": "Track psychiatric medication side-effect reports with severity source, urgent caveat, prescriber routing, and receipt.", "problem": "Agents need side-effect and clinical review receipts before triaging psychiatric medication concerns.", "receipts": ["patient_ref", "medication_ref", "side_effect_scope", "routing_status", "decision"]},
    {"id": "psychiatry.lab_monitoring_packet", "name": "Psychiatry Lab Monitoring Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nimh.bipolar_disorder", "nimh.mental_health_medications", "hhs.hipaa_privacy_rule"], "one": "Prepare psychiatry lab-monitoring packets with medication context, due-date/source scope, privacy boundary, and receipt.", "problem": "Agents need medication-monitoring and source receipts before reminding patients or routing lab-follow-up tasks.", "receipts": ["patient_ref", "medication_ref", "lab_monitoring_scope", "review_status", "decision"]},
    {"id": "psychiatry.controlled_substance_boundary_packet", "name": "Psychiatry Controlled Substance Boundary Packet", "cat": "legal_ops", "score": 50, "sources": ["dea.controlled_substances", "samhsa.part2", "hhs.hipaa_privacy_rule"], "one": "Route controlled-substance boundary packets with medication class, confidentiality scope, prescriber review, and receipt.", "problem": "Agents need controlled-substance and confidentiality receipts before acting on psychiatric prescribing, refill, or record requests.", "receipts": ["patient_ref", "medication_ref", "controlled_substance_scope", "prescriber_review_status", "decision"]},
    {"id": "therapy.treatment_plan_packet", "name": "Therapy Treatment Plan Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nimh.psychotherapies", "medicare.mental_health_outpatient", "hhs.hipaa_privacy_rule"], "one": "Prepare therapy treatment-plan packets with goals, modality, session cadence, privacy scope, and therapist receipt.", "problem": "Agents need treatment-plan receipts before summarizing psychotherapy goals or routing session workflows.", "receipts": ["patient_ref", "treatment_plan_ref", "therapy_goal_scope", "review_status", "decision"]},
    {"id": "therapy.progress_note_packet", "name": "Therapy Progress Note Packet", "cat": "data_ingestion", "score": 49, "sources": ["nimh.psychotherapies", "medicare.mental_health_outpatient", "hhs.hipaa_privacy_rule"], "one": "Assemble therapy progress-note evidence with session/source scope, goals, privacy boundary, and therapist review receipt.", "problem": "Agents need progress-note receipts before routing billing, care coordination, or treatment-plan updates.", "receipts": ["patient_ref", "session_ref", "progress_scope", "review_status", "decision"]},
    {"id": "therapy.missed_session_followup_packet", "name": "Therapy Missed Session Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "nimh.psychotherapies", "hhs.hipaa_privacy_rule"], "one": "Send missed-session follow-ups with appointment scope, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need appointment and message-boundary receipts before contacting patients about missed therapy sessions.", "receipts": ["patient_ref", "session_ref", "authorized_recipient", "message_status", "decision"]},
    {"id": "therapy.group_session_privacy_packet", "name": "Therapy Group Session Privacy Packet", "cat": "legal_ops", "score": 49, "sources": ["nimh.psychotherapies", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Prepare group-therapy privacy packets with participant scope, disclosure limits, consent status, and receipt.", "problem": "Agents need group-session privacy receipts before scheduling, messaging, or sharing group-session materials.", "receipts": ["group_ref", "participant_scope", "privacy_boundary", "consent_status", "decision"]},
    {"id": "therapy.discharge_transition_packet", "name": "Therapy Discharge Transition Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.mental_health_outpatient", "samhsa.find_help", "hhs.hipaa_privacy_rule"], "one": "Coordinate therapy discharge with progress summary, referral options, authorized handoff, privacy scope, and receipt.", "problem": "Agents need discharge and referral receipts before closing therapy episodes or routing transitions.", "receipts": ["patient_ref", "discharge_ref", "transition_scope", "handoff_status", "decision"]},
    {"id": "substanceuse.screening_brief_intervention_packet", "name": "Substance Use Screening Brief Intervention Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.national_helpline", "samhsa.part2", "medlineplus.substance_use_disorder"], "one": "Route substance-use screening and brief-intervention packets with consent, confidentiality boundary, referral path, and receipt.", "problem": "Agents need consent, confidentiality, and referral receipts before routing substance-use screening or education.", "receipts": ["patient_ref", "screening_ref", "confidentiality_scope", "referral_status", "decision"]},
    {"id": "substanceuse.medication_assisted_treatment_packet", "name": "Substance Use Medication Assisted Treatment Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.national_helpline", "samhsa.part2", "fda.medication_guides"], "one": "Prepare medication-assisted treatment packets with treatment/source scope, confidentiality boundary, prescriber review, and receipt.", "problem": "Agents need treatment, medication, and confidentiality receipts before routing MAT questions or follow-up.", "receipts": ["patient_ref", "treatment_ref", "medication_scope", "prescriber_review_status", "decision"]},
    {"id": "substanceuse.relapse_prevention_followup_packet", "name": "Substance Use Relapse Prevention Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["samhsa.find_help", "samhsa.part2", "twilio.messaging_compliance"], "one": "Route relapse-prevention follow-up with support plan, confidentiality boundary, escalation path, authorized message, and receipt.", "problem": "Agents need support-plan and confidentiality receipts before messaging substance-use follow-up reminders.", "receipts": ["patient_ref", "support_plan_ref", "confidentiality_scope", "message_status", "decision"]},
    {"id": "crisis.suicide_risk_escalation_packet", "name": "Suicide Risk Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.988_lifeline", "nimh.suicide_prevention", "twilio.messaging_compliance"], "one": "Escalate suicide-risk signals with source, immediacy, emergency path, human-review lock, and receipt.", "problem": "Agents need hard escalation receipts and human-review locks before acting on suicide-risk signals.", "receipts": ["patient_ref", "risk_signal_ref", "immediacy_scope", "human_review_status", "decision"]},
    {"id": "crisis.warm_handoff_packet", "name": "Crisis Warm Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["samhsa.988_lifeline", "samhsa.find_help", "hhs.hipaa_privacy_rule"], "one": "Coordinate crisis warm handoffs with recipient authorization, resource/source scope, safety caveat, and receipt.", "problem": "Agents need handoff and safety receipts before routing crisis support to clinicians, helplines, or programs.", "receipts": ["patient_ref", "handoff_ref", "recipient_scope", "safety_status", "decision"]},
    {"id": "behavioralbenefits.medicare_mental_health_packet", "name": "Medicare Mental Health Benefits Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.mental_health_outpatient", "hhs.mental_health_substance_use_insurance_help", "nimh.psychotherapies"], "one": "Summarize Medicare outpatient mental-health benefit context with service/source scope, financial caveat, and receipt.", "problem": "Agents need payer and service-scope receipts before explaining Medicare mental-health benefits.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "financial_caveat", "decision"]},
    {"id": "behavioralbenefits.medicaid_epsdt_packet", "name": "Medicaid EPSDT Behavioral Health Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.epsdt", "samhsa.find_help", "hhs.mental_health_substance_use_insurance_help"], "one": "Prepare Medicaid EPSDT behavioral-health packets with pediatric service scope, eligibility caveat, source handle, and receipt.", "problem": "Agents need Medicaid and pediatric scope receipts before explaining EPSDT behavioral-health pathways.", "receipts": ["patient_ref", "payer_ref", "pediatric_service_scope", "eligibility_status", "decision"]},
    {"id": "behavioralbenefits.marketplace_parity_packet", "name": "Marketplace Mental Health Parity Packet", "cat": "finance_accounting", "score": 48, "sources": ["hhs.mental_health_substance_use_insurance_help", "healthcaregov.prior_authorization", "nimh.psychotherapies"], "one": "Prepare Marketplace parity packets with plan/source scope, service limits, appeal/prior-auth caveat, and receipt.", "problem": "Agents need parity and plan-scope receipts before explaining behavioral-health insurance options.", "receipts": ["patient_ref", "plan_ref", "parity_scope", "authorization_status", "decision"]},
    {"id": "behavioralauth.prior_authorization_packet", "name": "Behavioral Health Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.mental_health_outpatient", "hhs.mental_health_substance_use_insurance_help"], "one": "Prepare behavioral-health prior-authorization packets with service request, payer/source context, evidence scope, and receipt.", "problem": "Agents need payer and evidence receipts before submitting or tracking behavioral-health authorization requests.", "receipts": ["patient_ref", "authorization_ref", "service_request_scope", "evidence_status", "decision"]},
    {"id": "behavioralrecall.medication_device_recall_notice_packet", "name": "Behavioral Medication Device Recall Notice Packet", "cat": "notification_alerting", "score": 48, "sources": ["fda.drug_safety_communications", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare behavioral medication/device recall notices with product/source scope, prescriber/device-owner routing, and receipt.", "problem": "Agents need FDA source and recipient receipts before notifying patients about behavioral medication or device recalls.", "receipts": ["patient_ref", "product_ref", "recall_scope", "routing_status", "decision"]},
]

QUARANTINE = [
    {"item": "Behavioral-health intake, safety plan, crisis follow-up, teletherapy consent, or care coordination completed without patient consent, risk/escalation boundary, privacy scope, source handles, clinician/reviewer receipt", "url": URLS["samhsa.988_lifeline"], "reason": "Behavioral-health workflows can involve crisis risk, privacy-sensitive facts, care handoffs, messaging, and consent boundaries.", "risk": "privacy", "safe_alternative": "Use behavioral-health intake, risk safety plan, crisis follow-up, teletherapy consent, and care coordination packets."},
    {"item": "Psychiatry evaluation, medication reconciliation, side-effect monitoring, lab monitoring, or controlled-substance boundary action completed without medication/source context, adverse-effect caveat, prescriber review, controlled-substance/privacy boundary, and receipt", "url": URLS["nimh.mental_health_medications"], "reason": "Psychiatry workflows can affect medication safety, controlled-substance handling, monitoring, privacy, and clinical escalation.", "risk": "unsafe", "safe_alternative": "Use psychiatry evaluation, medication reconciliation, side-effect monitoring, lab monitoring, and controlled-substance boundary packets."},
    {"item": "Therapy treatment plan, progress note, missed-session follow-up, group privacy, or discharge transition completed without treatment-plan scope, privacy boundary, authorized recipient, no-sensitive-content message boundary, and therapist receipt", "url": URLS["nimh.psychotherapies"], "reason": "Therapy workflows include sensitive session content, treatment goals, group privacy, attendance messages, and transition referrals.", "risk": "privacy", "safe_alternative": "Use therapy treatment plan, progress note, missed-session follow-up, group privacy, and discharge transition packets."},
    {"item": "Substance-use screening, medication-assisted treatment, relapse prevention, or referral action completed without consent, Part 2/substance-use confidentiality boundary, crisis/escalation path, clinician review, and receipt", "url": URLS["samhsa.part2"], "reason": "Substance-use workflows require heightened confidentiality, consent, support-plan, medication, referral, and safety boundaries.", "risk": "privacy", "safe_alternative": "Use substance-use screening, MAT, and relapse-prevention follow-up packets."},
    {"item": "Behavioral benefits, prior authorization, parity, crisis referral, medication safety, or recall message completed without payer/source context, service/medication/device scope, financial consent, authorized recipient, opt-out, and receipt", "url": URLS["hhs.mental_health_substance_use_insurance_help"], "reason": "Benefits, authorization, parity, recall, and safety messages can misstate coverage, expose sensitive data, or create unsafe care instructions.", "risk": "financial", "safe_alternative": "Use behavioral benefits, prior authorization, crisis handoff, and medication/device recall notice packets."},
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
    marker = "## Batch 111 - Behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for 988/SAMHSA, NIMH medication/psychotherapy/suicide-prevention/depression/bipolar, MedlinePlus mental-health/drug-reaction/substance-use, Medicare outpatient mental-health, HHS parity help, HealthCare.gov prior authorization, Medicaid EPSDT, HHS HIPAA, NIST privacy, Twilio messaging, FDA drug safety/medication guides/device recalls, and DEA controlled-substance contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["behavioral-health intake screening safety-plan crisis-follow-up and care-coordination workflow", "psychiatry evaluation medication reconciliation side-effect lab-monitoring and controlled-substance workflow", "therapy treatment-plan progress-note missed-session group-privacy and discharge workflow", "substance-use screening MAT relapse-prevention and confidentiality workflow", "behavioral benefits parity prior-authorization and recall-notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["behavioral-health intake endpoint", "psychiatry medication reconciliation endpoint", "therapy missed-session follow-up endpoint", "crisis escalation endpoint", "behavioral prior authorization endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["behavioral-health care coordination worker", "psychiatry medication safety monitoring worker", "therapy progress note reconciliation worker", "substance-use confidentiality routing worker", "behavioral medication recall notification worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["behavioral-health intake reviewer", "crisis escalation boundary reviewer", "psychiatry medication safety reviewer", "therapy progress privacy reviewer", "substance-use confidentiality reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["behavioral-health intake MCP tool", "psychiatry medication safety MCP tool", "therapy progress MCP tool", "substance-use confidentiality MCP tool", "behavioral authorization MCP tool"])
    write_json(ROOT / "catalog" / "behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.behavioral_health_medication_management_psychiatry_therapy_crisis_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-worker-actions.md").write_text(f"""# Behavioral Health, Psychiatry, Therapy, Crisis, Benefits, Authorization, And Recall Worker Actions

Batch 111 completed: `{NOW}`

This slice adds behavioral-health intake, risk safety planning, crisis
follow-up, teletherapy consent, care coordination, psychiatry initial
evaluation, medication reconciliation, side-effect monitoring, lab monitoring,
controlled-substance boundaries, therapy treatment plans, progress notes,
missed-session follow-up, group privacy, discharge transition, substance-use
screening, medication-assisted treatment, relapse-prevention follow-up, suicide
risk escalation, crisis warm handoff, Medicare mental-health benefits, Medicaid
EPSDT behavioral-health context, Marketplace parity context, behavioral-health
prior authorization, and medication/device recall notice workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Behavioral-health workflows need consent, risk, escalation, privacy,
  authorized-recipient, treatment-plan, and clinician review receipts.
- Psychiatry workflows need medication-list, side-effect, lab-monitoring,
  controlled-substance, prescriber-review, and drug-safety receipts.
- Therapy workflows need treatment-plan, progress-note, session, group privacy,
  discharge, no-sensitive-content messaging, and therapist receipts.
- Substance-use workflows need consent, Part 2/confidentiality, support-plan,
  medication, relapse-prevention, referral, and clinician review receipts.
- Benefits, authorization, parity, crisis, and recall workflows need
  payer/source, service/medication/device scope, financial consent, authorized
  recipient, opt-out, and receipt-backed notices.

## Honest Gaps

- No package was installed and no SAMHSA, 988, NIMH, MedlinePlus, Medicare,
  Medicaid, HHS, HealthCare.gov, HIPAA, NIST, Twilio, FDA, DEA, cloud resource,
  paid API, secret, browser, container, EHR, practice-management system, payer
  portal, authorization platform, messaging platform, crisis system, pharmacy
  system, or production behavioral-health system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any behavioral-health, psychiatry,
  therapy, substance-use, crisis, benefits, authorization, messaging, recall, or
  production care integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall.md"
    marker = "## Batch 111 Expansion"
    text = path.read_text() if path.exists() else "# Behavioral Health / Psychiatry / Therapy / Crisis / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Behavioral health: intake, safety planning, crisis follow-up, teletherapy
  consent, and care coordination.
- Psychiatry: initial evaluation, medication reconciliation, side-effect
  monitoring, lab monitoring, and controlled-substance boundaries.
- Therapy: treatment plans, progress notes, missed-session follow-up, group
  privacy, and discharge transition.
- Substance use and crisis: screening, MAT, relapse prevention, suicide-risk
  escalation, and warm handoff.
- Benefits and recall: Medicare, Medicaid, Marketplace parity, prior
  authorization, and medication/device recall notice packets.

Representative Batch 111 action IDs:

{action_ids}

Primary Batch 111 report:

```text
/home/username/code_projects/common-capability-actions/reports/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred eleven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 111 added behavioral-health medication management, psychiatry, therapy,
crisis follow-up, benefits, authorization, and recall workflow actions.
High-fit additions include behavioral-health intake, safety plans, crisis
follow-up, teletherapy consent, care coordination, psychiatry evaluation,
medication reconciliation, side-effect monitoring, lab monitoring,
controlled-substance boundaries, therapy treatment plans, progress notes,
missed-session follow-up, group privacy, discharge transition, substance-use
screening, MAT, relapse-prevention follow-up, suicide-risk escalation, crisis
warm handoff, Medicare mental-health benefits, Medicaid EPSDT behavioral-health
context, Marketplace parity, behavioral prior authorization, and
medication/device recall notices.

Strategic finding:

Teleon should treat behavioral-health work as consent, privacy,
confidentiality, crisis/escalation, medication, therapy, support-plan, payer,
authorization, recall, authorized-recipient, and reviewer-receipt work. Agents
need patient, encounter, medication, session, risk, support-plan, benefit,
authorization, product, source, review, and message receipts before
summarizing, messaging, escalating, authorizing, or closing these workflows.

No packages were installed. No SAMHSA, 988, NIMH, MedlinePlus, Medicare,
Medicaid, HHS, HealthCare.gov, HIPAA, NIST, Twilio, FDA, DEA, cloud, paid API,
secret, browser, container, EHR, practice-management system, payer portal,
authorization platform, messaging platform, crisis system, pharmacy system, or
production behavioral-health system was used by this batch.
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
        "SAMHSA/988, NIMH, MedlinePlus, Medicare, Medicaid EPSDT, HHS parity help, HealthCare.gov prior authorization, HHS HIPAA, NIST, Twilio, FDA, and DEA sources",
        "Behavioral-health and psychiatry workflows covering intake, safety planning, crisis follow-up, teletherapy consent, care coordination, evaluation, medication reconciliation, side effects, lab monitoring, and controlled-substance boundaries",
        "Therapy, substance-use, crisis, benefits, authorization, and recall workflows covering treatment plans, progress notes, missed sessions, group privacy, discharge, screening, MAT, relapse prevention, suicide-risk escalation, warm handoffs, coverage, prior authorization, and recall notices",
    ]
    state["batch_111"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_111"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 111 - Behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows"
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
- Added `catalog/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Behavioral-health workflows need consent, risk, escalation, privacy,
  authorized-recipient, treatment-plan, and clinician review receipts.
- Psychiatry workflows need medication-list, side-effect, lab-monitoring,
  controlled-substance, prescriber-review, and drug-safety receipts.
- Therapy workflows need treatment-plan, progress-note, session, group privacy,
  discharge, no-sensitive-content messaging, and therapist receipts.
- Substance-use workflows need consent, Part 2/confidentiality, support-plan,
  medication, relapse-prevention, referral, and clinician review receipts.
- Benefits, authorization, parity, crisis, and recall workflows need
  payer/source, service/medication/device scope, financial consent, authorized
  recipient, opt-out, and receipt-backed notices.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No SAMHSA, 988, NIMH, MedlinePlus, Medicare, Medicaid, HHS, HealthCare.gov,
  HIPAA, NIST, Twilio, FDA, DEA, cloud resource, paid API, secret, browser,
  container, EHR, practice-management system, payer portal, authorization
  platform, messaging platform, crisis system, pharmacy system, or production
  behavioral-health system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 111" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 111

Completed behavioral-health medication management, psychiatry, therapy, crisis
follow-up, benefits, authorization, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-worker-actions.md
```

New high-fit behavioral-health, psychiatry, therapy, crisis, benefits,
authorization, and recall candidates:

- `behavioralhealth.intake_screening_packet`
- `behavioralhealth.risk_safety_plan_packet`
- `behavioralhealth.crisis_followup_packet`
- `psychiatry.medication_reconciliation_packet`
- `psychiatry.side_effect_monitoring_packet`
- `psychiatry.controlled_substance_boundary_packet`
- `substanceuse.screening_brief_intervention_packet`
- `crisis.suicide_risk_escalation_packet`
- `crisis.warm_handoff_packet`
- `behavioralauth.prior_authorization_packet`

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
