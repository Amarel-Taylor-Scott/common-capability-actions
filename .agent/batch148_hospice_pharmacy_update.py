#!/usr/bin/env python3
"""Append Batch 148 hospice pharmacy, palliative medication, comfort-kit, benefit, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 148
SLICE = "hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "hospice-pharmacy-palliative-medication-management-comfort-kit-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "hospice-pharmacy-palliative-medication-management-comfort-kit-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "hospice-pharmacy-palliative-medication-management-comfort-kit-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.hospice_care", "Medicare Hospice Care", "https://www.medicare.gov/coverage/hospice-care", "Medicare.gov", "Official Medicare hospice care coverage context."),
    ("cms.hospices", "CMS Hospices", "https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/hospices", "Centers for Medicare & Medicaid Services", "Official CMS hospice health, safety, and oversight context."),
    ("cms.hospice_quality_reporting", "CMS Hospice Quality Reporting Program", "https://www.cms.gov/medicare/quality/hospice", "Centers for Medicare & Medicaid Services", "Official CMS hospice quality reporting context."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
    ("nci.palliative_care", "NCI Palliative Care In Cancer", "https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet", "National Cancer Institute", "Official NCI palliative-care context."),
    ("nci.end_of_life_care", "NCI End-Of-Life Care", "https://www.cancer.gov/about-cancer/advanced-cancer/caregivers/planning/end-of-life-pdq", "National Cancer Institute", "Official NCI end-of-life care context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("fda.drug_safety_availability", "FDA Drug Safety And Availability", "https://www.fda.gov/drugs/drug-safety-and-availability", "FDA", "Official FDA drug safety and availability context."),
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
        "deterministic_first_path": "collect_hospice_pharmacy_palliative_medication_comfort_kit_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_hospice_pharmacy_palliative_medication_comfort_kit_benefit_authorization_adverse_event_message_or_recall_decision_to_hospice_pharmacist_nurse_prescriber_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_hospice_episode_medication_comfort_kit_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_controlled_substance_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_hospice_episode_medication_comfort_kit_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_hospice_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_hospice_pharmacy_palliative_medication_comfort_kit_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_hospice_pharmacy_palliative_medication_comfort_kit_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_hospice_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_hospice_pharmacy_palliative_medication_comfort_kit_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_hospice_episode_medication_comfort_kit_benefit_authorization_message_recall_ref",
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
    {"id": "hospice.episode_election_medication_scope_packet", "name": "Hospice Election Medication Scope Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.hospice_care", "cms.hospices", "hhs.hipaa_privacy_rule"], "one": "Prepare hospice election medication-scope packets with episode/source scope, terminal diagnosis context, related-medication caveat, and receipt.", "problem": "Agents need hospice episode, terminal-condition, medication-scope, and reviewer receipts before routing hospice pharmacy work.", "receipts": ["patient_ref", "hospice_episode_ref", "terminal_condition_scope", "related_medication_scope", "review_status", "decision"]},
    {"id": "hospice.initial_medication_reconciliation_packet", "name": "Hospice Initial Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ahrq.medication_reconciliation", "medicare.hospice_care", "dailymed.labels"], "one": "Prepare hospice initial medication reconciliation with active list, deprescribing candidates, comfort-medication scope, and pharmacist/nurse review receipt.", "problem": "Agents need active-list, hospice-goal, deprescribing, comfort-medication, and reviewer receipts before routing hospice medication plans.", "receipts": ["patient_ref", "medication_list_ref", "deprescribing_scope", "comfort_medication_scope", "review_status", "decision"]},
    {"id": "hospice.related_unrelated_drug_determination_packet", "name": "Hospice Related / Unrelated Drug Determination Packet", "cat": "finance_accounting", "score": 50, "sources": ["medicare.hospice_care", "medicare.part_d", "healthcaregov.appeal_insurance_decision"], "one": "Prepare related/unrelated hospice drug determination packets with terminal-condition source scope, drug indication, payer caveat, and appeal boundary receipt.", "problem": "Agents need condition, indication, payer, and appeal-boundary receipts before routing hospice drug coverage decisions.", "receipts": ["patient_ref", "drug_ref", "terminal_condition_scope", "indication_scope", "payer_boundary_scope", "appeal_boundary_scope", "decision"]},
    {"id": "palliative.symptom_medication_goal_alignment_packet", "name": "Palliative Symptom Medication Goal Alignment Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.palliative_care", "nci.end_of_life_care", "dailymed.labels"], "one": "Align palliative symptom medications with patient goals using symptom/source scope, medication burden caveat, and clinician/pharmacist receipt.", "problem": "Agents need goal, symptom, medication-burden, and reviewer receipts before routing palliative medication changes.", "receipts": ["patient_ref", "goal_ref", "symptom_scope", "medication_burden_scope", "review_status", "decision"]},
    {"id": "palliative.pain_opioid_rotation_packet", "name": "Palliative Pain Opioid Rotation Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medwatch"], "one": "Route palliative opioid-rotation packets with pain/source scope, current opioid, tolerance caveat, bowel-regimen status, and review receipt.", "problem": "Agents need opioid, pain, tolerance, bowel-regimen, and clinician/pharmacist receipts before routing opioid changes.", "receipts": ["patient_ref", "opioid_ref", "pain_scope", "tolerance_scope", "bowel_regimen_status", "review_status", "decision"]},
    {"id": "palliative.dyspnea_medication_packet", "name": "Palliative Dyspnea Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.palliative_care", "dailymed.labels", "medlineplus.drug_reactions"], "one": "Route palliative dyspnea medication packets with symptom/source scope, medication option caveat, severity, and review receipt.", "problem": "Agents need symptom, severity, medication, and reviewer receipts before routing dyspnea medication support.", "receipts": ["patient_ref", "dyspnea_scope", "medication_option_scope", "severity_scope", "review_status", "decision"]},
    {"id": "palliative.agitation_delirium_medication_packet", "name": "Palliative Agitation Delirium Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.end_of_life_care", "dailymed.labels", "medlineplus.drug_reactions"], "one": "Route agitation/delirium medication packets with symptom/source scope, reversible-cause caveat, medication risk, and reviewer receipt.", "problem": "Agents need symptom, reversible-cause, medication-risk, and reviewer receipts before routing agitation or delirium medications.", "receipts": ["patient_ref", "symptom_scope", "reversible_cause_scope", "medication_risk_scope", "review_status", "decision"]},
    {"id": "palliative.nausea_vomiting_medication_packet", "name": "Palliative Nausea Vomiting Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.palliative_care", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare palliative nausea/vomiting medication packets with symptom/source scope, suspected cause, route caveat, and review receipt.", "problem": "Agents need symptom, cause, route, medication, and reviewer receipts before routing antiemetic support.", "receipts": ["patient_ref", "symptom_scope", "suspected_cause_scope", "route_scope", "review_status", "decision"]},
    {"id": "palliative.secretions_medication_packet", "name": "Palliative Secretions Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.end_of_life_care", "dailymed.labels", "medlineplus.drug_information"], "one": "Route palliative secretion medication packets with symptom/source scope, anticholinergic-risk caveat, caregiver education status, and receipt.", "problem": "Agents need symptom, medication-risk, caregiver-education, and reviewer receipts before routing secretion-management medications.", "receipts": ["patient_ref", "symptom_scope", "anticholinergic_risk_scope", "caregiver_education_status", "review_status", "decision"]},
    {"id": "palliative.seizure_emergency_medication_packet", "name": "Palliative Seizure Emergency Medication Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare palliative seizure emergency medication packets with indication/source scope, route, caregiver instruction, escalation boundary, and receipt.", "problem": "Agents need indication, medication, route, caregiver, and escalation receipts before routing seizure rescue-medication support.", "receipts": ["patient_ref", "seizure_plan_ref", "medication_route_scope", "caregiver_instruction_status", "escalation_boundary", "decision"]},
    {"id": "comfortkit.kit_readiness_audit_packet", "name": "Comfort Kit Readiness Audit Packet", "cat": "security_compliance", "score": 50, "sources": ["medicare.hospice_care", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Audit comfort-kit readiness with patient/source scope, medication list, expiration, storage, seal/access status, and pharmacist receipt.", "problem": "Agents need medication, expiration, storage, access, and pharmacist receipts before closing comfort-kit readiness work.", "receipts": ["patient_ref", "comfort_kit_ref", "medication_list_scope", "expiration_status", "storage_scope", "access_status", "decision"]},
    {"id": "comfortkit.stat_delivery_triage_packet", "name": "Comfort Kit STAT Delivery Triage Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.hospice_care", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Coordinate comfort-kit STAT delivery with symptom/source scope, authorized recipient, delivery urgency, privacy boundary, and receipt.", "problem": "Agents need symptom, recipient, urgency, delivery, and privacy receipts before routing hospice STAT deliveries.", "receipts": ["patient_ref", "delivery_ref", "symptom_scope", "authorized_recipient", "urgency_scope", "message_status", "decision"]},
    {"id": "comfortkit.caregiver_open_instruction_packet", "name": "Comfort Kit Caregiver Open Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["medicare.hospice_care", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare caregiver comfort-kit open instructions with nurse authorization, medication/source scope, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need nurse authorization, caregiver, medication, privacy, and opt-out receipts before sending comfort-kit instructions.", "receipts": ["patient_ref", "comfort_kit_ref", "nurse_authorization_status", "authorized_caregiver", "message_status", "opt_out_status", "decision"]},
    {"id": "endoflife.deprescribing_goal_concordance_packet", "name": "End-Of-Life Deprescribing Goal Concordance Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.end_of_life_care", "ahrq.medication_reconciliation", "dailymed.labels"], "one": "Prepare end-of-life deprescribing goal-concordance packets with medication/source scope, patient goals, symptom risk, and clinician/pharmacist receipt.", "problem": "Agents need medication, goal, symptom-risk, and reviewer receipts before routing deprescribing recommendations.", "receipts": ["patient_ref", "medication_ref", "goal_scope", "symptom_risk_scope", "review_status", "decision"]},
    {"id": "endoflife.swallowing_route_conversion_packet", "name": "End-Of-Life Swallowing Route Conversion Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.end_of_life_care", "dailymed.labels", "fda.medication_errors"], "one": "Route swallowing/route-conversion packets with medication/source scope, formulation caveat, aspiration or administration boundary, and receipt.", "problem": "Agents need route, formulation, administration, and reviewer receipts before routing end-of-life medication conversions.", "receipts": ["patient_ref", "medication_ref", "route_scope", "formulation_scope", "administration_boundary", "review_status", "decision"]},
    {"id": "hospicepharmacy.controlled_substance_disposal_packet", "name": "Hospice Controlled Substance Disposal Packet", "cat": "security_compliance", "score": 50, "sources": ["dailymed.labels", "hhs.hipaa_security_rule", "cdc.medication_safety"], "one": "Track hospice controlled-substance disposal with patient/source scope, medication count, witness status, documentation, and receipt.", "problem": "Agents need medication, count, witness, disposal, and documentation receipts before closing hospice controlled-substance tasks.", "receipts": ["patient_ref", "controlled_substance_ref", "count_scope", "witness_status", "disposal_status", "documentation_status", "decision"]},
    {"id": "hospicepharmacy.refill_timing_symptom_burden_packet", "name": "Hospice Refill Timing Symptom Burden Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.hospice_care", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate hospice medication refills with symptom-burden/source scope, supply remaining, caregiver availability, message boundary, and receipt.", "problem": "Agents need symptom, supply, caregiver, message, and reviewer receipts before routing hospice refill timing.", "receipts": ["patient_ref", "refill_ref", "symptom_burden_scope", "supply_remaining_scope", "caregiver_status", "message_status", "decision"]},
    {"id": "hospicebenefits.hospice_medication_coverage_packet", "name": "Hospice Medication Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.hospice_care", "medicare.part_d", "healthcaregov.appeal_insurance_decision"], "one": "Prepare hospice medication coverage packets with drug/source scope, relatedness determination, payer boundary, and appeal caveat receipt.", "problem": "Agents need drug, relatedness, payer, and appeal receipts before explaining hospice medication coverage.", "receipts": ["patient_ref", "coverage_ref", "drug_scope", "relatedness_status", "payer_boundary_scope", "appeal_boundary_scope", "decision"]},
    {"id": "hospicebenefits.revocation_transition_medication_packet", "name": "Hospice Revocation Transition Medication Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.hospice_care", "medicare.part_d", "ahrq.medication_reconciliation"], "one": "Prepare hospice revocation medication transition packets with episode/source scope, active medication list, payer transition caveat, and receipt.", "problem": "Agents need episode, medication-list, payer, and transition receipts before routing hospice revocation medication handoffs.", "receipts": ["patient_ref", "hospice_episode_ref", "active_medication_scope", "payer_transition_scope", "handoff_status", "decision"]},
    {"id": "hospiceauth.nonformulary_comfort_med_authorization_packet", "name": "Hospice Nonformulary Comfort Medication Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.hospice_care", "dailymed.labels"], "one": "Prepare nonformulary comfort-medication authorization packets with drug/source scope, symptom evidence, formulary caveat, and receipt.", "problem": "Agents need drug, symptom, evidence, formulary, and payer receipts before routing hospice nonformulary requests.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "symptom_evidence_status", "formulary_scope", "decision"]},
    {"id": "hospiceadverseevent.oversedation_respiratory_concern_packet", "name": "Hospice Oversedation Respiratory Concern Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route oversedation or respiratory-concern packets with medication/source scope, symptom severity, caregiver observation, escalation owner, and receipt.", "problem": "Agents need medication, symptom, severity, caregiver, and escalation receipts before routing hospice safety concerns.", "receipts": ["patient_ref", "event_ref", "medication_exposure_scope", "severity_scope", "caregiver_observation_scope", "escalation_owner", "decision"]},
    {"id": "hospiceadverseevent.medication_error_after_hours_packet", "name": "Hospice Medication Error After-Hours Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medication_errors", "fda.medwatch", "twilio.messaging_compliance"], "one": "Route hospice after-hours medication-error packets with product/source scope, error type, harm caveat, on-call owner, and receipt.", "problem": "Agents need error, harm, product, on-call, and message receipts before routing hospice medication-error follow-up.", "receipts": ["patient_ref", "error_ref", "product_scope", "error_type_scope", "harm_status", "on_call_owner", "decision"]},
    {"id": "hospicemessaging.caregiver_symptom_checkin_packet", "name": "Hospice Caregiver Symptom Check-In Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "nci.end_of_life_care"], "one": "Prepare hospice caregiver symptom check-ins with authorized caregiver, symptom/source scope, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need caregiver, symptom, privacy, and opt-out receipts before sending hospice check-ins.", "receipts": ["patient_ref", "caregiver_ref", "symptom_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "hospicemessaging.bereavement_medication_return_notice_packet", "name": "Bereavement Medication Return Notice Packet", "cat": "notification_alerting", "score": 48, "sources": ["hhs.hipaa_privacy_rule", "twilio.messaging_compliance", "cdc.medication_safety"], "one": "Prepare bereavement medication-return notices with authorized representative, medication-safety scope, privacy boundary, opt-out, and receipt.", "problem": "Agents need representative, medication-safety, privacy, and opt-out receipts before sending bereavement medication-return messages.", "receipts": ["patient_ref", "representative_ref", "medication_return_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "hospicerecall.comfort_medication_recall_notice_packet", "name": "Hospice Comfort Medication Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare hospice comfort-medication recall notices with FDA source scope, patient exposure match, kit inventory match, authorized recipient, and receipt.", "problem": "Agents need recall, exposure, kit inventory, recipient, and opt-out receipts before notifying hospice patients or caregivers.", "receipts": ["patient_ref", "product_ref", "recall_scope", "exposure_match_status", "kit_inventory_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Hospice election, initial reconciliation, related/unrelated drug determination, or coverage workflow completed without episode/source/terminal-condition/medication/payer/reviewer receipt", "url": URLS["medicare.hospice_care"], "reason": "Hospice pharmacy workflows depend on episode, terminal-condition, medication relatedness, payer, and pharmacist/nurse review boundaries.", "risk": "financial", "safe_alternative": "Use hospice election medication scope, initial medication reconciliation, related/unrelated drug determination, and hospice coverage packets."},
    {"item": "Palliative pain, dyspnea, agitation, delirium, nausea, secretions, seizure, deprescribing, or route-conversion workflow completed without symptom/source/goal/route/medication-risk/reviewer receipt", "url": URLS["nci.palliative_care"], "reason": "Palliative medication workflows require patient goals, symptom severity, route/formulation, medication risk, caregiver instruction, and clinician/pharmacist review.", "risk": "unsafe", "safe_alternative": "Use palliative symptom alignment, pain opioid rotation, dyspnea, agitation/delirium, nausea, secretions, seizure, deprescribing, and route-conversion packets."},
    {"item": "Comfort-kit readiness, STAT delivery, caregiver open instruction, refill timing, or controlled-substance disposal completed without kit/source/recipient/access/count/witness/reviewer receipt", "url": URLS["dailymed.labels"], "reason": "Comfort-kit and controlled-substance operations need kit inventory, medication list, expiration, access, delivery, caregiver authorization, counts, witness, and review receipts.", "risk": "unsafe", "safe_alternative": "Use comfort-kit readiness audit, STAT delivery triage, caregiver open instruction, refill timing, and controlled-substance disposal packets."},
    {"item": "Hospice nonformulary authorization, revocation medication transition, caregiver message, bereavement notice, or symptom check-in completed without drug/source/payer/authorized-recipient/privacy/opt-out receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Hospice authorization, transition, and messaging workflows can create financial or privacy risk when payer, recipient, privacy, and opt-out scopes are unverified.", "risk": "privacy", "safe_alternative": "Use nonformulary comfort medication authorization, revocation transition, caregiver symptom check-in, and bereavement medication-return notice packets."},
    {"item": "Hospice oversedation, respiratory concern, medication-error, adverse-event, or comfort-medication recall workflow completed without product/source/severity/exposure/on-call/FDA/recipient/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Hospice safety and recall workflows require product, medication exposure, severity, FDA source, on-call owner, authorized recipient, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use oversedation respiratory concern, after-hours medication-error, and comfort-medication recall notice packets."},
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
    marker = "## Batch 148 - Hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare hospice care and Part D, CMS hospice oversight and quality reporting, NCI palliative and end-of-life care, AHRQ medication reconciliation, CDC medication safety, FDA drug safety, medication errors, MedWatch and recalls, DailyMed, RxNorm, MedlinePlus, HealthCare.gov prior authorization and appeals, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
        "hospice election medication relatedness coverage and revocation workflow",
        "palliative pain dyspnea agitation nausea secretion seizure and route-conversion workflow",
        "comfort-kit readiness STAT delivery caregiver instruction and refill workflow",
        "hospice controlled-substance disposal and medication-error workflow",
        "hospice caregiver messaging bereavement notice adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "hospice medication-scope endpoint",
        "palliative symptom medication endpoint",
        "comfort-kit readiness endpoint",
        "hospice related-unrelated coverage endpoint",
        "hospice medication recall endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "hospice medication reconciliation worker",
        "palliative symptom medication review worker",
        "comfort-kit STAT delivery worker",
        "hospice medication-error after-hours worker",
        "hospice comfort-medication recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "hospice relatedness reviewer",
        "palliative symptom medication reviewer",
        "comfort-kit instruction reviewer",
        "hospice controlled-substance disposal reviewer",
        "hospice adverse-event recall reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "hospice pharmacy MCP tool",
        "palliative medication MCP tool",
        "comfort-kit MCP tool",
        "hospice coverage MCP tool",
        "hospice recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.hospice_pharmacy_palliative_medication_management_comfort_kit_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Hospice Pharmacy, Palliative Medication Management, Comfort-Kit Operations, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 148 completed: `{NOW}`

This slice adds hospice election medication-scope, initial medication
reconciliation, related/unrelated drug determination, palliative symptom goal
alignment, pain opioid rotation, dyspnea,
agitation/delirium, nausea/vomiting, secretions, seizure emergency medication,
comfort-kit readiness, STAT delivery, caregiver open instructions,
end-of-life deprescribing, swallowing/route conversion, controlled-substance
disposal, refill timing, hospice medication coverage, revocation transition,
nonformulary comfort-medication authorization, oversedation/respiratory
concerns, after-hours medication errors, caregiver symptom check-ins,
bereavement medication-return notices, and comfort-medication recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Hospice pharmacy workflows need episode, terminal-condition, relatedness,
  medication list, payer, revocation, authorization, and pharmacist/nurse
  review receipts.
- Palliative medication workflows need patient goals, symptom severity,
  route/formulation, medication risk, caregiver instruction, escalation, and
  clinician/pharmacist review receipts.
- Comfort-kit workflows need kit inventory, medication list, expiration,
  storage, access, delivery, caregiver authorization, controlled-substance
  count, witness, and review receipts.
- Messaging, adverse-event, medication-error, and recall workflows need
  authorized caregiver or representative, privacy boundary, opt-out, product
  exposure, FDA source, severity, on-call owner, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, NCI, AHRQ, CDC, FDA, DailyMed,
  RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, hospice pharmacy system, EHR, hospice agency
  platform, payer portal, authorization platform, messaging platform, or
  production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any hospice pharmacy, palliative
  medication, comfort-kit, benefit, authorization, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 148 Expansion"
    text = path.read_text() if path.exists() else "# Hospice Pharmacy / Palliative Medication / Comfort-Kit / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Hospice pharmacy operations: episode medication scope, initial
  reconciliation, related/unrelated drug determinations, coverage, revocation
  transitions, and authorization.
- Palliative medication management: symptom-goal alignment, opioid rotation,
  dyspnea, agitation/delirium, nausea, secretions, seizure emergencies,
  deprescribing, and route conversions.
- Comfort-kit operations: readiness audits, STAT delivery, caregiver
  instructions, refill timing, and controlled-substance disposal.
- Messaging and safety: caregiver symptom check-ins, bereavement medication
  return notices, oversedation/respiratory concerns, medication errors, and
  comfort-medication recalls.

Representative Batch 148 action IDs:

{action_ids}

Primary Batch 148 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 148 added hospice pharmacy, palliative medication management,
comfort-kit operations, benefit, authorization, adverse-event, patient
messaging, and recall workflow actions. High-fit additions include hospice
episode medication scope, initial reconciliation, related/unrelated drug
determination, palliative symptom alignment, opioid rotation, dyspnea,
agitation/delirium, nausea, secretions, seizure
emergency medication, comfort-kit readiness, STAT delivery, caregiver
instructions, end-of-life deprescribing, route conversion, controlled-substance
disposal, refill timing, coverage, revocation transition, nonformulary comfort
medication authorization, oversedation/respiratory concern, medication-error
after-hours follow-up, caregiver symptom check-ins, bereavement medication
return notices, and comfort-medication recalls.

Strategic finding:

Teleon should treat hospice pharmacy as episode, terminal-condition,
relatedness, symptom goal, comfort-kit, caregiver, controlled-substance,
coverage, authorization, adverse-event, medication-error, recall,
authorized-recipient, opt-out, and pharmacist/nurse/prescriber review receipt
work. Agents need these receipts before summarizing, messaging, reconciling,
authorizing, delivering, instructing, disposing, escalating, notifying, or
closing hospice and palliative medication workflows.

No packages were installed. No Medicare, CMS, NCI, AHRQ, CDC, FDA, DailyMed,
RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud, paid API, secret,
browser, container, hospice pharmacy system, EHR, hospice agency platform,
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
        "Medicare hospice care and Part D; CMS hospice oversight and quality reporting; NCI palliative and end-of-life care; AHRQ medication reconciliation; CDC medication safety; FDA drug safety, medication errors, MedWatch and recalls; DailyMed; RxNorm; MedlinePlus; HealthCare.gov prior authorization and appeals; HHS HIPAA; and Twilio messaging sources",
        "Hospice pharmacy workflows covering episode medication scope, initial reconciliation, related/unrelated drug determinations, coverage, revocation transition and nonformulary authorization",
        "Palliative medication, comfort-kit, adverse-event, messaging and recall workflows covering symptom goals, opioids, dyspnea, agitation, nausea, secretions, seizures, route conversions, controlled-substance disposal, medication errors and comfort-medication recalls",
    ]
    state["batch_148"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_148"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 148 - Hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Hospice pharmacy workflows need episode, terminal-condition, relatedness,
  medication list, payer, revocation, authorization, and pharmacist/nurse
  review receipts.
- Palliative medication workflows need patient goals, symptom severity,
  route/formulation, medication risk, caregiver instruction, escalation, and
  clinician/pharmacist review receipts.
- Comfort-kit workflows need kit inventory, medication list, expiration,
  storage, access, delivery, caregiver authorization, controlled-substance
  count, witness, and review receipts.
- Messaging, adverse-event, medication-error, and recall workflows need
  authorized caregiver or representative, privacy boundary, opt-out, product
  exposure, FDA source, severity, on-call owner, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, NCI, AHRQ, CDC, FDA, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, hospice pharmacy system, EHR, hospice agency platform, payer
  portal, authorization platform, messaging platform, or production care system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 148" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 148

Completed hospice pharmacy, palliative medication management, comfort-kit
operations, benefits, authorization, adverse-event, patient messaging, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit hospice pharmacy, palliative medication, comfort-kit, benefit,
authorization, adverse-event, messaging, and recall candidates:

- `hospice.episode_election_medication_scope_packet`
- `hospice.related_unrelated_drug_determination_packet`
- `palliative.symptom_medication_goal_alignment_packet`
- `palliative.pain_opioid_rotation_packet`
- `comfortkit.kit_readiness_audit_packet`
- `comfortkit.stat_delivery_triage_packet`
- `endoflife.deprescribing_goal_concordance_packet`
- `hospicepharmacy.controlled_substance_disposal_packet`
- `hospiceadverseevent.medication_error_after_hours_packet`
- `hospicerecall.comfort_medication_recall_notice_packet`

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
