#!/usr/bin/env python3
"""Append Batch 151 telehealth, virtual visit, e-prescribing, benefits, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 151
SLICE = "telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "retail clinic medication management, urgent care pharmacy workflows, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.telehealth", "Medicare Telehealth", "https://www.medicare.gov/coverage/telehealth", "Medicare.gov", "Official Medicare telehealth coverage context."),
    ("hhs.telehealth", "HHS Telehealth", "https://telehealth.hhs.gov/", "HHS", "Official HHS telehealth context."),
    ("hhs.telehealth_policy", "HHS Telehealth Policy", "https://telehealth.hhs.gov/providers/telehealth-policy", "HHS", "Official HHS telehealth policy context."),
    ("healthit.interoperability", "HealthIT.gov Interoperability", "https://www.healthit.gov/topic/interoperability", "Office of the National Coordinator for Health IT", "Official HealthIT.gov interoperability context."),
    ("healthit.certification", "Health IT Certification Program", "https://www.healthit.gov/topic/certification-ehrs/certification-health-it", "Office of the National Coordinator for Health IT", "Official HealthIT.gov certification context."),
    ("hhs.health_it_privacy_security", "HealthIT.gov Privacy, Security, And HIPAA", "https://www.healthit.gov/topic/privacy-security-and-hipaa", "Office of the National Coordinator for Health IT", "Official HealthIT.gov privacy, security, and HIPAA context for health information technology."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("federalregister.dea_epcs", "Federal Register DEA Electronic Prescriptions For Controlled Substances", "https://www.federalregister.gov/documents/2010/03/31/2010-6687/electronic-prescriptions-for-controlled-substances", "Federal Register / Drug Enforcement Administration", "Federal Register context for DEA electronic prescriptions for controlled substances."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("medicare.chronic_care_management", "Medicare Chronic Care Management Services", "https://www.medicare.gov/coverage/chronic-care-management-services", "Medicare.gov", "Official Medicare chronic care management services coverage context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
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
        "deterministic_first_path": "collect_telehealth_virtual_visit_e_prescribing_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_telehealth_virtual_visit_e_prescribing_benefit_authorization_adverse_event_message_or_recall_decision_to_clinician_pharmacist_prescriber_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_visit_prescription_medication_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_prescribing_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_visit_prescription_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_telehealth_medication_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_telehealth_virtual_visit_e_prescribing_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_telehealth_virtual_visit_e_prescribing_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_patient_visit_prescription_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_telehealth_medication_e_prescribing_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_visit_prescription_medication_benefit_authorization_message_recall_ref",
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
    {"id": "telehealth.visit_medication_intake_packet", "name": "Telehealth Visit Medication Intake Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.telehealth", "hhs.telehealth", "hhs.hipaa_privacy_rule"], "one": "Prepare telehealth medication intake packets with patient, visit, active medication, consent, and privacy receipts.", "problem": "Agents need visit, medication, consent, and privacy receipts before summarizing medication issues in a virtual visit.", "receipts": ["patient_ref", "visit_ref", "medication_scope", "consent_status", "privacy_scope", "decision"]},
    {"id": "telehealth.patient_identity_location_packet", "name": "Telehealth Patient Identity Location Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.telehealth_policy", "hhs.hipaa_security_rule", "nist.privacy_framework"], "one": "Validate telehealth identity and location packets with patient, jurisdiction, emergency-contact, access-control, and review receipts.", "problem": "Agents need identity, location, access, and reviewer receipts before routing telehealth prescribing or care tasks.", "receipts": ["patient_ref", "identity_status", "location_scope", "access_control_scope", "review_status", "decision"]},
    {"id": "telehealth.audio_video_platform_privacy_packet", "name": "Telehealth Audio Video Platform Privacy Packet", "cat": "security_compliance", "score": 49, "sources": ["hhs.health_it_privacy_security", "hhs.hipaa_security_rule", "hhs.telehealth"], "one": "Review telehealth audio/video platform privacy with platform, session, data-sharing, minimum-necessary, and security receipts.", "problem": "Agents need platform privacy and security receipts before connecting visit, medication, and patient-message workflows.", "receipts": ["platform_ref", "session_ref", "data_sharing_scope", "minimum_necessary_scope", "security_review_status", "decision"]},
    {"id": "virtualvisit.medication_reconciliation_packet", "name": "Virtual Visit Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Reconcile virtual-visit medication lists with RxNorm/label source scope, patient-reported changes, reviewer status, and receipt.", "problem": "Agents need vocabulary, label, patient-reported, and reviewer receipts before changing telehealth medication context.", "receipts": ["patient_ref", "visit_ref", "medication_list_ref", "rxnorm_scope", "label_scope", "review_status", "decision"]},
    {"id": "virtualvisit.symptom_medication_triage_packet", "name": "Virtual Visit Symptom Medication Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.drug_reactions", "dailymed.labels", "fda.medwatch"], "one": "Route virtual-visit symptom/medication triage with symptom, drug exposure, severity, adverse-event caveat, and reviewer receipt.", "problem": "Agents need symptom, drug exposure, severity, adverse-event, and reviewer receipts before routing virtual medication concerns.", "receipts": ["patient_ref", "symptom_scope", "medication_exposure_scope", "severity_scope", "adverse_event_caveat", "review_status", "decision"]},
    {"id": "virtualvisit.chronic_medication_followup_packet", "name": "Virtual Visit Chronic Medication Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.chronic_care_management", "medlineplus.drug_information", "twilio.messaging_compliance"], "one": "Coordinate chronic medication follow-up from virtual visits with condition, medication, care-plan, message boundary, and receipt.", "problem": "Agents need chronic-care, medication, care-plan, and compliant-message receipts before routing telehealth follow-up.", "receipts": ["patient_ref", "condition_ref", "medication_scope", "care_plan_status", "message_boundary", "decision"]},
    {"id": "virtualvisit.controlled_substance_prescribing_review_packet", "name": "Virtual Visit Controlled Substance Prescribing Review Packet", "cat": "legal_ops", "score": 50, "sources": ["federalregister.dea_epcs", "dailymed.labels", "hhs.telehealth_policy"], "one": "Route virtual controlled-substance prescribing review with prescription, identity, EPCS source scope, prescriber review, and receipt.", "problem": "Agents need EPCS, identity, prescription, jurisdiction, and prescriber-review receipts before routing controlled-substance telehealth prescribing.", "receipts": ["patient_ref", "prescription_ref", "identity_status", "epcs_scope", "prescriber_review_status", "decision"]},
    {"id": "eprescribing.prescription_payload_validation_packet", "name": "E-Prescribing Prescription Payload Validation Packet", "cat": "data_validation", "score": 50, "sources": ["healthit.interoperability", "nlm.rxnorm", "dailymed.labels"], "one": "Validate e-prescribing payloads with medication vocabulary, dose, route, quantity, pharmacy routing, and source receipts.", "problem": "Agents need structured prescription and vocabulary receipts before routing e-prescribing requests or corrections.", "receipts": ["prescription_ref", "rxnorm_scope", "label_scope", "dose_route_quantity_scope", "pharmacy_routing_status", "decision"]},
    {"id": "eprescribing.drug_allergy_interaction_review_packet", "name": "E-Prescribing Drug Allergy Interaction Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_reactions", "fda.medwatch"], "one": "Route e-prescribing drug/allergy/interaction reviews with medication, allergy, reaction, severity, and clinician receipt.", "problem": "Agents need drug, allergy, reaction, severity, and reviewer receipts before routing e-prescribing medication safety concerns.", "receipts": ["patient_ref", "prescription_ref", "allergy_scope", "reaction_scope", "severity_scope", "review_status", "decision"]},
    {"id": "eprescribing.controlled_substance_identity_proofing_packet", "name": "E-Prescribing Controlled Substance Identity Proofing Packet", "cat": "legal_ops", "score": 50, "sources": ["federalregister.dea_epcs", "hhs.hipaa_security_rule", "hhs.telehealth_policy"], "one": "Prepare controlled-substance e-prescribing identity proofing packets with prescriber, patient, authentication, audit, and review receipts.", "problem": "Agents need identity-proofing, authentication, audit, and reviewer receipts before controlled-substance e-prescribing workflows.", "receipts": ["prescriber_ref", "patient_ref", "identity_proofing_status", "authentication_scope", "audit_scope", "review_status", "decision"]},
    {"id": "eprescribing.pharmacy_routing_failure_packet", "name": "E-Prescribing Pharmacy Routing Failure Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["healthit.interoperability", "nlm.rxnorm", "twilio.messaging_compliance"], "one": "Route pharmacy e-prescribing failures with prescription, pharmacy, error, retry, patient-message boundary, and receipt.", "problem": "Agents need error, retry, pharmacy, prescription, and message-boundary receipts before resolving e-prescribing routing failures.", "receipts": ["prescription_ref", "pharmacy_ref", "error_scope", "retry_status", "message_boundary", "decision"]},
    {"id": "eprescribing.refill_renewal_request_packet", "name": "E-Prescribing Refill Renewal Request Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.telehealth", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare refill renewal requests with prescription, visit, medication label, patient consent, prescriber routing, and receipt.", "problem": "Agents need refill, medication, visit, consent, and prescriber-routing receipts before telehealth refill renewal work.", "receipts": ["patient_ref", "prescription_ref", "visit_ref", "label_scope", "consent_status", "prescriber_routing_status", "decision"]},
    {"id": "eprescribing.prescription_change_cancel_packet", "name": "E-Prescribing Prescription Change Cancel Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["healthit.interoperability", "nlm.rxnorm", "fda.medication_errors"], "one": "Route e-prescription change/cancel packets with prescription version, reason, medication-error caveat, pharmacy status, and receipt.", "problem": "Agents need version, reason, error-caveat, and pharmacy receipts before change/cancel e-prescribing actions.", "receipts": ["prescription_ref", "version_scope", "change_cancel_reason", "medication_error_caveat", "pharmacy_status", "decision"]},
    {"id": "eprescribing.medication_error_correction_packet", "name": "E-Prescribing Medication Error Correction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medication_errors", "fda.medwatch", "dailymed.labels"], "one": "Route e-prescribing medication-error corrections with error type, drug label, patient impact, reporting caveat, and reviewer receipt.", "problem": "Agents need medication-error, label, impact, reporting, and reviewer receipts before correcting e-prescribing errors.", "receipts": ["patient_ref", "prescription_ref", "error_type", "label_scope", "patient_impact_scope", "reporting_caveat", "review_status", "decision"]},
    {"id": "telepharmacy.virtual_pharmacist_counseling_packet", "name": "Virtual Pharmacist Counseling Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.telehealth", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare virtual pharmacist counseling packets with medication, patient questions, education source, privacy boundary, and receipt.", "problem": "Agents need counseling, medication, education-source, and privacy receipts before routing virtual pharmacist tasks.", "receipts": ["patient_ref", "medication_ref", "counseling_scope", "education_source_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "telepharmacy.virtual_mtm_action_plan_packet", "name": "Virtual MTM Action Plan Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.chronic_care_management", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare virtual MTM action plans with medication problems, goal, recommendation, prescriber handoff, consent, and receipt.", "problem": "Agents need medication-problem, goal, recommendation, consent, and handoff receipts before virtual MTM follow-up.", "receipts": ["patient_ref", "mtm_ref", "medication_problem_scope", "goal_scope", "recommendation_scope", "handoff_status", "decision"]},
    {"id": "telehealthbenefits.telehealth_medication_visit_coverage_packet", "name": "Telehealth Medication Visit Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.telehealth", "healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision"], "one": "Prepare telehealth medication-visit coverage packets with service, payer, authorization, appeal caveat, and receipt.", "problem": "Agents need service, payer, authorization, cost, and appeal receipts before explaining or routing telehealth benefit work.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "payer_scope", "authorization_status", "appeal_caveat", "decision"]},
    {"id": "telehealthbenefits.virtual_visit_copay_estimate_packet", "name": "Virtual Visit Copay Estimate Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.telehealth", "healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule"], "one": "Prepare virtual-visit copay estimate packets with service, coverage source, plan caveat, privacy boundary, and receipt.", "problem": "Agents need service, coverage, plan, and privacy receipts before estimating telehealth medication visit costs.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "plan_caveat", "privacy_scope", "decision"]},
    {"id": "telehealthauth.virtual_medication_prior_authorization_packet", "name": "Virtual Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medicare.telehealth"], "one": "Prepare virtual medication prior-authorization packets with drug, visit, medical-necessity evidence, payer status, and receipt.", "problem": "Agents need drug, visit, evidence, payer, and authorization receipts before routing virtual medication prior authorizations.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "visit_ref", "medical_necessity_scope", "payer_status", "decision"]},
    {"id": "telehealthauth.e_prescribing_formulary_exception_packet", "name": "E-Prescribing Formulary Exception Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "healthcaregov.appeal_insurance_decision"], "one": "Prepare e-prescribing formulary exception packets with drug, alternatives, prior therapy evidence, appeal caveat, and receipt.", "problem": "Agents need drug, formulary, evidence, alternative, and appeal receipts before routing e-prescribing benefit exceptions.", "receipts": ["patient_ref", "exception_ref", "drug_scope", "alternative_scope", "prior_therapy_evidence_status", "appeal_caveat", "decision"]},
    {"id": "telehealthadverseevent.virtual_visit_adverse_drug_event_packet", "name": "Virtual Visit Adverse Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route virtual-visit adverse drug events with exposure, symptom, severity, FDA reporting context, clinician review, and receipt.", "problem": "Agents need drug exposure, symptom, severity, FDA context, and reviewer receipts before routing adverse-event tasks.", "receipts": ["patient_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "fda_reporting_context", "review_status", "decision"]},
    {"id": "telehealthadverseevent.remote_prescribing_medication_error_packet", "name": "Remote Prescribing Medication Error Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medication_errors", "fda.medwatch", "healthit.certification"], "one": "Route remote-prescribing medication errors with system/source scope, prescription version, patient impact, and reviewer receipt.", "problem": "Agents need system, prescription, version, patient-impact, and reviewer receipts before resolving remote prescribing errors.", "receipts": ["patient_ref", "prescription_ref", "system_scope", "version_scope", "patient_impact_scope", "review_status", "decision"]},
    {"id": "telehealthmessaging.virtual_visit_aftercare_instruction_packet", "name": "Virtual Visit Aftercare Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Prepare virtual-visit aftercare instructions with education source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need education-source, recipient, privacy, and opt-out receipts before sending virtual visit aftercare messages.", "receipts": ["patient_ref", "visit_ref", "education_source_scope", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "telehealthmessaging.prescription_ready_pickup_delivery_packet", "name": "Prescription Ready Pickup Delivery Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "dailymed.labels"], "one": "Prepare prescription-ready pickup/delivery messages with prescription, authorized recipient, privacy boundary, opt-out, and receipt.", "problem": "Agents need prescription, recipient, privacy, and opt-out receipts before sending pickup or delivery messages.", "receipts": ["patient_ref", "prescription_ref", "authorized_recipient", "message_boundary", "opt_out_status", "decision"]},
    {"id": "telehealthrecall.e_prescribed_drug_recall_notice_packet", "name": "E-Prescribed Drug Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare e-prescribed drug recall notices with FDA recall source, drug/fill match, authorized recipient, pharmacist review, and receipt.", "problem": "Agents need recall, drug, fill, recipient, and reviewer receipts before notifying telehealth patients about e-prescribed recalls.", "receipts": ["patient_ref", "prescription_ref", "recall_scope", "drug_match_status", "fill_match_status", "authorized_recipient", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Telehealth intake, patient identity, location, or platform privacy workflow completed without patient/source/location/consent/privacy/reviewer receipt", "url": URLS["hhs.telehealth"], "reason": "Telehealth medication workflows require patient identity, location, consent, platform privacy, source, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use telehealth medication intake, patient identity/location, and audio/video platform privacy packets."},
    {"item": "Virtual medication reconciliation, symptom triage, chronic follow-up, controlled-substance review, pharmacist counseling, or MTM plan completed without medication/source/symptom/identity/prescriber or pharmacist review receipt", "url": URLS["medicare.telehealth"], "reason": "Virtual medication workflows can affect clinical decisions, prescribing, counseling, and follow-up without verified medication, symptom, identity, and reviewer scope.", "risk": "unsafe", "safe_alternative": "Use virtual visit medication reconciliation, symptom triage, chronic medication follow-up, controlled-substance prescribing review, virtual pharmacist counseling, and virtual MTM packets."},
    {"item": "E-prescribing validation, allergy interaction, controlled-substance identity proofing, pharmacy routing, refill renewal, change/cancel, or medication-error correction completed without RxNorm/DailyMed/source/prescriber/pharmacy/audit receipt", "url": URLS["healthit.interoperability"], "reason": "E-prescribing workflows need structured prescription, vocabulary, label, pharmacy, prescriber, audit, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use e-prescribing payload validation, allergy/interaction review, controlled-substance identity proofing, routing failure, refill renewal, change/cancel, and medication-error correction packets."},
    {"item": "Telehealth benefit, copay, prior authorization, or e-prescribing formulary exception workflow completed without service/drug/source/payer/evidence/appeal-boundary receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Telehealth benefit and authorization workflows create financial and access risk without payer, evidence, service, drug, and appeal boundaries.", "risk": "financial", "safe_alternative": "Use telehealth coverage, copay estimate, virtual medication prior authorization, and e-prescribing formulary exception packets."},
    {"item": "Telehealth adverse-event, medication-error, aftercare message, prescription-ready message, or recall notice completed without FDA/source/product/exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Telehealth safety and messaging workflows require FDA source, product/exposure, recipient, opt-out, no-sensitive-content, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use virtual adverse drug event, remote prescribing medication error, aftercare instruction, prescription pickup/delivery, and e-prescribed drug recall packets."},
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
    marker = "## Batch 151 - Telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare telehealth and chronic care management; HHS telehealth and telehealth policy; HealthIT.gov interoperability, certification, privacy, security, and HIPAA; HHS HIPAA; Federal Register/DEA EPCS rule context; FDA medication errors, MedWatch, drug recalls, and safety alerts; DailyMed; RxNorm; MedLinePlus; CDC medication safety; HealthCare.gov prior authorization and appeals; Twilio messaging; and NIST privacy context.\n\n{rows}\n")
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
        "Telehealth medication intake identity location and platform privacy workflow",
        "Virtual visit medication reconciliation triage chronic follow-up controlled-substance review and telepharmacy workflow",
        "E-prescribing payload validation safety review identity proofing routing refill change cancel and error correction workflow",
        "Telehealth medication benefit copay prior authorization and formulary exception workflow",
        "Telehealth adverse-event aftercare prescription-ready and drug-recall messaging workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "telehealth medication intake endpoint",
        "virtual visit medication triage endpoint",
        "e-prescribing validation endpoint",
        "telehealth prior authorization endpoint",
        "telehealth drug recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "telehealth visit evidence worker",
        "virtual medication reconciliation worker",
        "e-prescribing safety and routing worker",
        "telehealth benefit authorization worker",
        "telehealth adverse-event and recall messaging worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "telehealth medication intake reviewer",
        "virtual visit symptom medication triage reviewer",
        "e-prescribing payload reviewer",
        "telehealth benefit authorization reviewer",
        "telehealth safety message reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "telehealth medication MCP tool",
        "virtual visit medication reconciliation MCP tool",
        "e-prescribing validation MCP tool",
        "telehealth prior authorization MCP tool",
        "telehealth recall notification MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.telehealth_medication_management_virtual_visits_e_prescribing_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Telehealth Medication Management, Virtual Visits, E-Prescribing, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 151 completed: `{NOW}`

This slice adds telehealth medication intake, patient identity/location,
audio/video platform privacy, virtual visit medication reconciliation, symptom
triage, chronic medication follow-up, controlled-substance prescribing review,
e-prescribing payload validation, drug/allergy/interaction review,
controlled-substance identity proofing, pharmacy routing failure, refill
renewal, prescription change/cancel, medication-error correction, virtual
pharmacist counseling, virtual MTM action plans, telehealth visit coverage,
copay estimates, virtual medication prior authorization, e-prescribing
formulary exceptions, adverse drug events, remote prescribing medication
errors, aftercare instructions, prescription pickup/delivery messages, and
e-prescribed drug recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Telehealth visit setup needs patient, identity, location, consent, platform,
  privacy, and reviewer receipts before medication work begins.
- Virtual medication and telepharmacy workflows need medication-source,
  symptom, severity, chronic-care, controlled-substance, pharmacist, MTM, and
  prescriber-review receipts.
- E-prescribing workflows need prescription payload, RxNorm, DailyMed,
  allergy, interaction, identity-proofing, routing, refill, change/cancel,
  medication-error, pharmacy, audit, and reviewer receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, evidence, appeal, FDA source, authorized-recipient, opt-out, product
  match, and pharmacist/clinician review receipts.

## Honest Gaps

- No package was installed and no Medicare, HHS, HealthIT.gov, HHS OCR, Federal
  Register, DEA, FDA, DailyMed, RxNorm, MedLinePlus, CDC, HealthCare.gov,
  Twilio, NIST, cloud resource, paid API, secret, browser, container,
  telehealth platform, EHR, e-prescribing network, pharmacy, payer portal,
  authorization platform, messaging platform, or production care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any telehealth, e-prescribing, benefit,
  authorization, adverse-event, messaging, recall, or production care
  integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 151 Expansion"
    text = path.read_text() if path.exists() else "# Telehealth / Virtual Visit / E-Prescribing / Medication / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Telehealth setup and privacy: medication intake, identity/location, and
  audio/video platform privacy.
- Virtual visit medication management: reconciliation, symptom triage, chronic
  follow-up, controlled-substance review, counseling, and MTM action plans.
- E-prescribing: payload validation, drug/allergy review, identity proofing,
  pharmacy routing failures, refill renewal, change/cancel, and error
  correction.
- Benefits and safety: coverage, copay estimate, prior authorization,
  formulary exception, adverse drug event, remote prescribing medication error,
  aftercare messages, pickup/delivery messages, and drug recall notices.

Representative Batch 151 action IDs:

{action_ids}

Primary Batch 151 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 151 added telehealth medication management, virtual visit,
e-prescribing, benefit, authorization, adverse-event, patient messaging, and
drug recall workflow actions. High-fit additions include telehealth medication
intake, identity/location, audio/video privacy, virtual medication
reconciliation, symptom triage, chronic follow-up, controlled-substance
review, e-prescribing payload validation, drug/allergy review, EPCS identity
proofing, pharmacy routing failures, refill renewal, change/cancel,
medication-error correction, virtual pharmacist counseling, virtual MTM,
coverage, copay estimates, prior authorization, formulary exceptions, adverse
drug events, remote prescribing medication errors, aftercare messaging,
pickup/delivery messaging, and e-prescribed drug recall notices.

Strategic finding:

Teleon should treat telehealth and e-prescribing medication management as
patient, visit, identity, location, platform privacy, medication-source,
prescription payload, vocabulary, clinical review, prescriber/pharmacist
review, payer evidence, FDA source, authorized-recipient, opt-out, product
match, and recall receipt work. Agents need these receipts before summarizing,
messaging, prescribing, changing, canceling, authorizing, correcting, or
notifying patients about telehealth medication actions.

No packages were installed. No Medicare, HHS, HealthIT.gov, HHS OCR, Federal
Register, DEA, FDA, DailyMed, RxNorm, MedLinePlus, CDC, HealthCare.gov,
Twilio, NIST, cloud, paid API, secret, browser, container, telehealth
platform, EHR, e-prescribing network, pharmacy, payer portal, authorization
platform, messaging platform, or production care system was used by this batch.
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
        "Medicare telehealth and chronic care; HHS telehealth and policy; HealthIT.gov interoperability, certification, and privacy/security; HHS HIPAA; Federal Register/DEA EPCS; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedLinePlus; CDC medication safety; HealthCare.gov authorization and appeals; Twilio messaging; and NIST privacy sources",
        "Telehealth setup covering medication intake, patient identity/location, platform privacy, virtual medication reconciliation, symptom triage, chronic medication follow-up, controlled-substance review, counseling, and MTM",
        "E-prescribing, benefit, authorization, adverse-event, messaging, and recall workflows covering payload validation, allergy review, identity proofing, routing, refill, change/cancel, errors, coverage, prior authorization, formulary exceptions, aftercare, pickup/delivery, and recalls",
    ]
    state["batch_151"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_151"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 151 - Telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Telehealth setup needs patient, identity, location, consent, platform,
  privacy, and reviewer receipts.
- Virtual medication and telepharmacy workflows need medication-source,
  symptom, severity, chronic-care, controlled-substance, pharmacist, MTM, and
  prescriber-review receipts.
- E-prescribing workflows need prescription payload, RxNorm, DailyMed,
  allergy, interaction, identity-proofing, routing, refill, change/cancel,
  medication-error, pharmacy, audit, and reviewer receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, evidence, appeal, FDA source, authorized-recipient, opt-out, product
  match, and pharmacist/clinician review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, HHS, HealthIT.gov, HHS OCR, Federal Register, DEA, FDA,
  DailyMed, RxNorm, MedLinePlus, CDC, HealthCare.gov, Twilio, NIST, cloud
  resource, paid API, secret, browser, container, telehealth platform, EHR,
  e-prescribing network, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 151" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 151

Completed telehealth medication management, virtual visits, e-prescribing,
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

New high-fit telehealth, e-prescribing, benefit, authorization, adverse-event,
messaging, and recall candidates:

- `telehealth.visit_medication_intake_packet`
- `telehealth.patient_identity_location_packet`
- `virtualvisit.medication_reconciliation_packet`
- `virtualvisit.controlled_substance_prescribing_review_packet`
- `eprescribing.prescription_payload_validation_packet`
- `eprescribing.controlled_substance_identity_proofing_packet`
- `eprescribing.medication_error_correction_packet`
- `telepharmacy.virtual_pharmacist_counseling_packet`
- `telehealthauth.virtual_medication_prior_authorization_packet`
- `telehealthadverseevent.virtual_visit_adverse_drug_event_packet`
- `telehealthrecall.e_prescribed_drug_recall_notice_packet`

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
