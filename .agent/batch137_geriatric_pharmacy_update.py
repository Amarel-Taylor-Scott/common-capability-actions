#!/usr/bin/env python3
"""Append Batch 137 geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefit, authorization, dispensing, adverse-event, caregiver messaging, and recall actions."""

from __future__ import annotations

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
BATCH = 137
SLICE = "geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
NEXT_SLICE = "palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
REPORT = "geriatric-pharmacy-polypharmacy-deprescribing-fall-risk-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-worker-actions.md"
PATTERNS = "geriatric-pharmacy-polypharmacy-deprescribing-fall-risk-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-patterns.json"
USE_CASE = "geriatric-pharmacy-polypharmacy-deprescribing-fall-risk-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall.md"

SOURCES = [
    ("nia.medicines_safely_age", "NIA Taking Medicines Safely As You Age", "https://www.nia.nih.gov/health/medicines-and-medication-management/taking-medicines-safely-you-age", "National Institute on Aging", "Official NIA context for safe medicine use while aging."),
    ("medlineplus.older_adult_health", "MedlinePlus Older Adult Health", "https://medlineplus.gov/olderadulthealth.html", "National Library of Medicine", "Official MedlinePlus older adult health context."),
    ("medlineplus.falls", "MedlinePlus Falls", "https://medlineplus.gov/falls.html", "National Library of Medicine", "Official MedlinePlus falls context."),
    ("cdc.steadi", "CDC STEADI", "https://www.cdc.gov/steadi/", "CDC", "Official CDC STEADI older adult fall-prevention context."),
    ("cdc.older_adult_falls", "CDC Older Adult Fall Prevention", "https://www.cdc.gov/falls/", "CDC", "Official CDC older adult falls context."),
    ("acl.national_family_caregiver_support", "ACL National Family Caregiver Support Program", "https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program", "Administration for Community Living", "Official ACL family caregiver support context."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare Extra Help drug-cost context."),
    ("medicare.chronic_care_management", "Medicare Chronic Care Management", "https://www.medicare.gov/coverage/chronic-care-management-services", "Medicare.gov", "Official Medicare chronic care management coverage context."),
    ("medicare.home_health_services", "Medicare Home Health Services", "https://www.medicare.gov/coverage/home-health-services", "Medicare.gov", "Official Medicare home health services coverage context."),
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare durable medical equipment coverage context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("cms.ehb", "CMS Essential Health Benefits", "https://www.cms.gov/marketplace/resources/data/essential-health-benefits", "Centers for Medicare & Medicaid Services", "Official CMS essential-health-benefits data context."),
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
        "deterministic_first_path": "collect_geriatric_pharmacy_polypharmacy_deprescribing_fall_risk_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_geriatric_pharmacy_polypharmacy_deprescribing_fall_risk_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_decision_to_pharmacist_care_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_medication_polypharmacy_fall_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "caregiver_consent_clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + geriatric_patient_medication_polypharmacy_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_geriatric_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_geriatric_pharmacy_polypharmacy_deprescribing_fall_risk_benefit_authorization_dispensing_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_geriatric_pharmacy_polypharmacy_deprescribing_fall_risk_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_older_adult_medication_caregiver_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_geriatric_polypharmacy_benefit_authorization_dispensing_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "geriatric_patient_medication_polypharmacy_benefit_authorization_message_recall_ref",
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
    {"id": "geriatricpharmacy.comprehensive_medication_review_packet", "name": "Geriatric Comprehensive Medication Review Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nia.medicines_safely_age", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Prepare geriatric comprehensive medication reviews with active list/source scope, patient goals, caregiver authority, pharmacist review, and receipt.", "problem": "Agents need medication-list, goal, caregiver, and reviewer receipts before summarizing older-adult medication issues.", "receipts": ["patient_ref", "medication_list_ref", "goal_scope", "review_status", "decision"]},
    {"id": "geriatricpharmacy.caregiver_goal_of_care_medication_packet", "name": "Caregiver Goal Of Care Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["acl.national_family_caregiver_support", "hhs.hipaa_privacy_rule", "nia.medicines_safely_age"], "one": "Route goal-of-care medication packets with caregiver/source scope, consent caveat, care-team review, and receipt.", "problem": "Agents need caregiver authority and goal-of-care receipts before routing older-adult medication changes.", "receipts": ["patient_ref", "caregiver_ref", "goal_scope", "review_status", "decision"]},
    {"id": "geriatricpharmacy.high_risk_medication_review_packet", "name": "Geriatric High Risk Medication Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["nia.medicines_safely_age", "dailymed.labels", "fda.medwatch"], "one": "Review high-risk geriatric medicines with drug/source scope, age/fall/cognition caveat, pharmacist review, and receipt.", "problem": "Agents need age, risk, and reviewer receipts before routing high-risk medication interventions.", "receipts": ["patient_ref", "drug_ref", "risk_scope", "review_status", "decision"]},
    {"id": "polypharmacy.duplicate_therapy_reconciliation_packet", "name": "Duplicate Therapy Reconciliation Packet", "cat": "data_validation", "score": 49, "sources": ["nia.medicines_safely_age", "nlm.rxnorm", "dailymed.labels"], "one": "Reconcile duplicate therapies with RxNorm/source scope, therapeutic-class caveat, pharmacist review, and receipt.", "problem": "Agents need terminology and reviewer receipts before flagging duplicate medication therapy.", "receipts": ["patient_ref", "therapy_class_ref", "duplicate_scope", "review_status", "decision"]},
    {"id": "polypharmacy.prescribing_cascade_detection_packet", "name": "Prescribing Cascade Detection Packet", "cat": "human_approval_review", "score": 49, "sources": ["nia.medicines_safely_age", "medlineplus.drug_information", "dailymed.labels"], "one": "Detect possible prescribing cascades with symptom/source scope, medication-start caveat, clinician review, and receipt.", "problem": "Agents need symptom, timeline, and reviewer receipts before routing prescribing-cascade concerns.", "receipts": ["patient_ref", "symptom_ref", "cascade_scope", "review_status", "decision"]},
    {"id": "polypharmacy.medication_burden_score_packet", "name": "Medication Burden Score Packet", "cat": "data_validation", "score": 48, "sources": ["nia.medicines_safely_age", "medlineplus.older_adult_health", "hhs.hipaa_privacy_rule"], "one": "Prepare medication-burden score packets with active list/source scope, limitations caveat, pharmacist review, and receipt.", "problem": "Agents need medication-list and scoring-boundary receipts before ranking polypharmacy risk.", "receipts": ["patient_ref", "medication_list_ref", "burden_scope", "review_status", "decision"]},
    {"id": "deprescribing.benzodiazepine_taper_review_packet", "name": "Benzodiazepine Taper Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["nia.medicines_safely_age", "dailymed.labels", "fda.medwatch"], "one": "Route benzodiazepine taper reviews with drug/source scope, withdrawal and fall-risk caveats, prescriber review, and receipt.", "problem": "Agents need drug, withdrawal, fall-risk, and prescriber receipts before routing deprescribing support.", "receipts": ["patient_ref", "benzodiazepine_ref", "taper_scope", "review_status", "decision"]},
    {"id": "deprescribing.anticholinergic_burden_review_packet", "name": "Anticholinergic Burden Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nia.medicines_safely_age", "medlineplus.older_adult_health", "dailymed.labels"], "one": "Review anticholinergic burden with medication/source scope, cognition/fall caveat, pharmacist review, and receipt.", "problem": "Agents need cognition/fall and reviewer receipts before routing anticholinergic deprescribing tasks.", "receipts": ["patient_ref", "anticholinergic_ref", "burden_scope", "review_status", "decision"]},
    {"id": "deprescribing.ppi_long_term_review_packet", "name": "Long-Term PPI Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["nia.medicines_safely_age", "dailymed.labels", "medlineplus.drug_information"], "one": "Review long-term PPI therapy with indication/source scope, rebound and risk caveats, clinician review, and receipt.", "problem": "Agents need indication and reviewer receipts before routing long-term acid-suppression deprescribing.", "receipts": ["patient_ref", "ppi_ref", "indication_scope", "review_status", "decision"]},
    {"id": "deprescribing.diabetes_hypoglycemia_risk_review_packet", "name": "Diabetes Hypoglycemia Risk Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.older_adult_health", "dailymed.labels", "fda.medwatch"], "one": "Review older-adult diabetes therapy with hypoglycemia/source scope, fall-risk caveat, clinician review, and receipt.", "problem": "Agents need hypoglycemia, fall-risk, and reviewer receipts before routing geriatric diabetes medication changes.", "receipts": ["patient_ref", "diabetes_med_ref", "hypoglycemia_scope", "review_status", "decision"]},
    {"id": "fallrisk.medications_linked_to_falls_review_packet", "name": "Medications Linked To Falls Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.steadi", "cdc.older_adult_falls", "medlineplus.falls"], "one": "Review medications linked to falls with fall/source scope, timing caveat, pharmacist review, and receipt.", "problem": "Agents need fall event, medication timing, and reviewer receipts before routing fall-risk medication changes.", "receipts": ["patient_ref", "fall_ref", "medication_scope", "review_status", "decision"]},
    {"id": "fallrisk.orthostatic_hypotension_medication_packet", "name": "Orthostatic Hypotension Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.steadi", "medlineplus.falls", "dailymed.labels"], "one": "Review orthostatic hypotension medication risks with vital/source scope, dizziness caveat, clinician review, and receipt.", "problem": "Agents need vital-sign and reviewer receipts before routing dizziness/fall medication work.", "receipts": ["patient_ref", "orthostatic_ref", "vital_scope", "review_status", "decision"]},
    {"id": "fallrisk.post_fall_medication_handoff_packet", "name": "Post-Fall Medication Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cdc.steadi", "medlineplus.falls", "hhs.hipaa_privacy_rule"], "one": "Prepare post-fall medication handoffs with fall/source scope, urgent boundary, care-team recipient, and receipt.", "problem": "Agents need fall, urgency, and recipient receipts before routing post-fall medication reviews.", "receipts": ["patient_ref", "fall_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "geriatricdispensing.large_print_label_packet", "name": "Large Print Label Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.older_adult_health", "nia.medicines_safely_age", "hhs.hipaa_privacy_rule"], "one": "Prepare large-print label requests with medication/source scope, accessibility caveat, pharmacy owner, and receipt.", "problem": "Agents need accessibility and pharmacy-owner receipts before routing label accommodation work.", "receipts": ["patient_ref", "label_ref", "accessibility_scope", "owner_status", "decision"]},
    {"id": "geriatricdispensing.blister_pack_med_sync_packet", "name": "Blister Pack Medication Sync Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nia.medicines_safely_age", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Coordinate blister-pack med-sync with active list/source scope, schedule caveat, consent, pharmacy owner, and receipt.", "problem": "Agents need schedule, consent, and owner receipts before changing older-adult packaging workflows.", "receipts": ["patient_ref", "packaging_ref", "sync_scope", "owner_status", "decision"]},
    {"id": "geriatricdispensing.renal_dose_adjustment_packet", "name": "Geriatric Renal Dose Adjustment Packet", "cat": "human_approval_review", "score": 50, "sources": ["nia.medicines_safely_age", "dailymed.labels", "fda.medwatch"], "one": "Review renal dose adjustments with lab/source scope, age and medication caveat, pharmacist review, and receipt.", "problem": "Agents need renal function, age, drug, and reviewer receipts before routing geriatric dose adjustment tasks.", "receipts": ["patient_ref", "renal_lab_ref", "adjustment_scope", "review_status", "decision"]},
    {"id": "geriatriccaregivermessaging.authorized_caregiver_contact_packet", "name": "Authorized Geriatric Caregiver Contact Packet", "cat": "legal_ops", "score": 50, "sources": ["acl.national_family_caregiver_support", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Validate authorized caregiver contact with consent/source scope, no-sensitive-content message rule, opt-out, and receipt.", "problem": "Agents need caregiver authority and messaging receipts before contacting caregivers about older-adult medicines.", "receipts": ["patient_ref", "caregiver_ref", "consent_scope", "message_status", "decision"]},
    {"id": "geriatriccaregivermessaging.medication_schedule_message_packet", "name": "Geriatric Medication Schedule Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["nia.medicines_safely_age", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare medication-schedule messages with authorized recipient, no-sensitive-content boundary, adherence caveat, and receipt.", "problem": "Agents need message-boundary and recipient receipts before sending older-adult medication schedule reminders.", "receipts": ["patient_ref", "schedule_ref", "message_scope", "message_status", "decision"]},
    {"id": "dementia.medication_adherence_caregiver_handoff_packet", "name": "Dementia Medication Adherence Caregiver Handoff Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.older_adult_health", "acl.national_family_caregiver_support", "hhs.hipaa_privacy_rule"], "one": "Route dementia-context adherence handoffs with caregiver/source scope, capacity caveat, care-team review, and receipt.", "problem": "Agents need caregiver, capacity, and care-team receipts before routing adherence work for cognitively vulnerable patients.", "receipts": ["patient_ref", "caregiver_ref", "adherence_scope", "review_status", "decision"]},
    {"id": "geriatricbenefits.part_d_mtm_benefit_packet", "name": "Part D MTM Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "medicare.extra_help_drug_costs", "healthcaregov.prior_authorization"], "one": "Prepare Part D medication therapy management benefit packets with plan/source scope, cost caveat, consent, and receipt.", "problem": "Agents need plan, eligibility, and consent receipts before explaining MTM or drug benefit actions.", "receipts": ["patient_ref", "benefit_ref", "mtm_scope", "coverage_status", "decision"]},
    {"id": "geriatricbenefits.home_health_medication_support_packet", "name": "Home Health Medication Support Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.home_health_services", "medicare.chronic_care_management", "cms.ehb"], "one": "Prepare home-health medication support benefit packets with service/source scope, payer caveat, care-plan owner, and receipt.", "problem": "Agents need service and payer receipts before routing home medication support benefits.", "receipts": ["patient_ref", "benefit_ref", "home_health_scope", "coverage_status", "decision"]},
    {"id": "geriatricauth.high_risk_medication_prior_authorization_packet", "name": "High Risk Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medicare.part_d"], "one": "Prepare high-risk medication authorizations with drug/source scope, geriatric risk evidence, payer caveat, and receipt.", "problem": "Agents need drug, risk, evidence, and payer receipts before routing high-risk geriatric authorizations.", "receipts": ["patient_ref", "authorization_ref", "risk_scope", "evidence_status", "decision"]},
    {"id": "geriatricauth.home_infusion_dme_drug_supply_packet", "name": "Home Infusion DME Drug Supply Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.dme", "medicare.home_health_services", "healthcaregov.prior_authorization"], "one": "Prepare home infusion/DME drug supply authorizations with service/source scope, device and payer caveat, and receipt.", "problem": "Agents need device, service, and payer receipts before routing home drug supply authorizations.", "receipts": ["patient_ref", "authorization_ref", "dme_supply_scope", "evidence_status", "decision"]},
    {"id": "geriatricadverseevent.older_adult_drug_event_packet", "name": "Older Adult Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "nia.medicines_safely_age", "dailymed.labels"], "one": "Route older-adult drug adverse events with product/source scope, fall/cognition severity caveat, FDA context, and receipt.", "problem": "Agents need product, symptom, severity, fall/cognition, and reviewer receipts before routing geriatric safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "geriatricrecall.older_adult_drug_device_recall_notice_packet", "name": "Older Adult Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare older-adult drug/device recall notices with product/device source scope, affected patient match, caregiver message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient match, caregiver-recipient, and opt-out receipts before sending geriatric recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Geriatric medication review, high-risk medication review, duplicate therapy, prescribing cascade, medication burden scoring, renal adjustment, or deprescribing workflow completed without active-list/source/age/lab/symptom/timeline/reviewer receipt", "url": URLS["nia.medicines_safely_age"], "reason": "Older-adult medication workflows can affect falls, cognition, kidney function, withdrawal risk, adherence, and prescriber coordination.", "risk": "unsafe", "safe_alternative": "Use comprehensive review, high-risk review, duplicate therapy, cascade detection, burden score, renal adjustment, and deprescribing review packets."},
    {"item": "Fall-risk medication review, orthostatic hypotension review, post-fall handoff, or hypoglycemia risk review completed without fall/source/vital/lab/timing/urgent-recipient/reviewer receipt", "url": URLS["cdc.steadi"], "reason": "Medication-related falls and hypoglycemia workflows may be urgent and need timing, vital, lab, symptom, and care-team review boundaries.", "risk": "unsafe", "safe_alternative": "Use falls medication review, orthostatic hypotension, post-fall handoff, and hypoglycemia risk review packets."},
    {"item": "Caregiver contact, medication schedule message, dementia adherence handoff, or goal-of-care medication workflow completed without consent/capacity/authorized-recipient/no-sensitive-content/opt-out/reviewer receipt", "url": URLS["hhs.hipaa_privacy_rule"], "reason": "Geriatric caregiver workflows require authority, capacity, privacy, message-content, and care-team review boundaries before outreach.", "risk": "privacy", "safe_alternative": "Use authorized caregiver contact, medication schedule message, dementia adherence handoff, and goal-of-care medication packets."},
    {"item": "MTM benefit, home-health support, high-risk medication authorization, home infusion/DME drug supply, or Extra Help workflow completed without plan/source/payer/drug/device/financial consent/evidence receipt", "url": URLS["medicare.part_d"], "reason": "Older-adult benefit and authorization workflows can create financial or access risk when plan, payer, device, drug, and evidence scopes are unclear.", "risk": "financial", "safe_alternative": "Use Part D MTM, home-health medication support, high-risk authorization, and home infusion/DME drug supply packets."},
    {"item": "Older-adult adverse-event, shortage, recall, device notice, or safety message completed without FDA/source/product/device/severity/affected-patient/caregiver-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Geriatric safety notices require product matching, severity review, affected-patient matching, caregiver authority, and authorized messaging boundaries.", "risk": "unsafe", "safe_alternative": "Use older-adult drug adverse-event and drug/device recall notice packets with FDA source, reviewer, caregiver, opt-out, and message receipts."},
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
    marker = "## Batch 137 - Geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIA safe medicines while aging; MedlinePlus older adult health, falls and drug information; CDC STEADI and older adult falls; ACL family caregiver support; Medicare Part D, Extra Help, chronic care, home health and DME; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls, shortages and medical devices; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "geriatric comprehensive medication review polypharmacy and deprescribing workflow",
        "older adult fall risk orthostatic hypotension post fall and hypoglycemia medication workflow",
        "geriatric caregiver consent dementia adherence and schedule messaging workflow",
        "geriatric benefit authorization adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "geriatric medication review endpoint",
        "polypharmacy duplicate therapy endpoint",
        "post fall medication handoff endpoint",
        "authorized caregiver contact endpoint",
        "older adult recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "geriatric medication review worker",
        "polypharmacy deprescribing worker",
        "fall risk medication worker",
        "caregiver messaging policy worker",
        "geriatric adverse event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "geriatric medication review summarizer",
        "polypharmacy risk reviewer",
        "deprescribing boundary reviewer",
        "fall risk medication reviewer",
        "geriatric recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "geriatric pharmacy MCP tool",
        "polypharmacy review MCP tool",
        "deprescribing MCP tool",
        "fall risk medication MCP tool",
        "geriatric recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.geriatric_pharmacy_polypharmacy_deprescribing_fall_risk_benefits_authorization_dispensing_adverse_event_caregiver_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Geriatric Pharmacy, Polypharmacy, Deprescribing, Fall-Risk, Benefits, Authorization, Dispensing, Adverse-Event, Caregiver Messaging, And Recall Worker Actions

Batch 137 completed: `{NOW}`

This slice adds geriatric comprehensive medication reviews, goal-of-care
medication packets, high-risk medication reviews, duplicate therapy
reconciliation, prescribing cascade detection, medication burden scoring,
benzodiazepine taper reviews, anticholinergic burden review, long-term PPI
review, hypoglycemia risk review, medication-linked fall review, orthostatic
hypotension review, post-fall handoffs, large-print labels, blister-pack
med-sync, renal dose adjustments, authorized caregiver contact, medication
schedule messaging, dementia adherence handoffs, Part D MTM benefits, home
health medication support, high-risk medication authorizations, home
infusion/DME drug supply authorizations, older-adult adverse events, and
older-adult drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Geriatric medication workflows need active-list, age, lab, symptom, timeline,
  risk, goal-of-care, caregiver authority, and pharmacist/care-team review
  receipts.
- Polypharmacy and deprescribing workflows need source, drug/class, indication,
  duplicate therapy, withdrawal, fall/cognition, and prescriber-review receipts.
- Fall-risk workflows need fall event, timing, vitals, orthostasis,
  hypoglycemia, urgency, recipient, and post-fall handoff receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need plan/source, payer, product/device, severity, affected-patient
  match, caregiver authority, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no NIA, MedlinePlus, CDC, ACL, Medicare,
  DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, geriatric EHR, pharmacy system, caregiver
  portal, payer portal, authorization platform, home-health system, inventory
  system, messaging platform, or production care system was executed or called
  by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any geriatric pharmacy, polypharmacy,
  deprescribing, fall-risk, benefit, authorization, dispensing, adverse-event,
  caregiver messaging, recall, or production care integration is configured or
  healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 137 Expansion"
    text = path.read_text() if path.exists() else "# Geriatric Pharmacy / Polypharmacy / Deprescribing / Fall Risk / Benefits / Authorization / Caregiver Messaging / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Geriatric medication review: comprehensive medication reviews, goal-of-care
  packets, high-risk medication review, duplicate therapy, prescribing cascades,
  medication burden, renal adjustment, and deprescribing reviews.
- Fall-risk and adherence support: medications linked to falls, orthostatic
  hypotension, post-fall handoffs, hypoglycemia risk, large-print labels,
  blister-pack med-sync, authorized caregiver contact, medication schedule
  messages, and dementia adherence handoffs.
- Benefits, authorization, adverse events, and recalls: Part D MTM, home-health
  medication support, high-risk medication authorizations, home infusion/DME
  supplies, older-adult adverse events, and drug/device recall notices.

Representative Batch 137 action IDs:

{action_ids}

Primary Batch 137 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 137 added geriatric pharmacy, polypharmacy, deprescribing, fall-risk,
benefit, authorization, dispensing, adverse-event, caregiver messaging, and
recall workflow actions. High-fit additions include comprehensive medication
reviews, goal-of-care medication packets, high-risk medication review, duplicate
therapy reconciliation, prescribing cascade detection, medication burden score,
benzodiazepine taper review, anticholinergic burden, long-term PPI review,
hypoglycemia risk review, fall-risk medication reviews, orthostatic hypotension,
post-fall handoffs, large-print labels, blister-pack med-sync, renal dose
adjustment, caregiver contact validation, medication schedule messages, dementia
adherence handoffs, MTM benefits, home-health medication support, high-risk
authorizations, home infusion/DME supply authorizations, adverse events, and
drug/device recall notices.

Strategic finding:

Teleon should treat geriatric pharmacy as active medication list, age, labs,
falls, cognition, caregiver authority, goals of care, benefit, authorization,
adverse-event, recall, affected-patient match, and pharmacist/care-team-review
receipt work. Agents need source, product/device, payer, reviewer, urgency,
caregiver, fall timing, vital/lab data, opt-out, and message receipts before
summarizing, messaging, authorizing, dispensing, notifying, deprescribing,
escalating, or closing these workflows.

No packages were installed. No NIA, MedlinePlus, CDC, ACL, Medicare, DailyMed,
RxNorm, FDA, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, geriatric EHR, pharmacy system, caregiver portal, payer portal,
authorization platform, home-health system, inventory system, messaging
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
        "NIA safe medicines while aging; MedlinePlus older adult health, falls and drug information; CDC STEADI and older adult falls; ACL family caregiver support; Medicare Part D, Extra Help, chronic care, home health and DME; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls, shortages and devices; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Geriatric medication, polypharmacy, deprescribing, and fall-risk workflows covering medication reviews, high-risk drugs, duplicate therapy, prescribing cascades, benzodiazepines, anticholinergic burden, PPI review, hypoglycemia, orthostasis, post-fall handoffs, renal dosing, and packaging",
        "Caregiver messaging, benefits, authorization, adverse-event, and recall workflows covering caregiver authority, dementia adherence, Part D MTM, home health support, home infusion/DME, adverse events, and drug/device recall notices",
    ]
    state["batch_137"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_137"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 137 - Geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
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

- Geriatric medication workflows need active-list, age, lab, symptom, timeline,
  risk, goal-of-care, caregiver authority, and pharmacist/care-team review
  receipts.
- Polypharmacy and deprescribing workflows need source, drug/class, indication,
  duplicate therapy, withdrawal, fall/cognition, and prescriber-review receipts.
- Fall-risk workflows need fall event, timing, vitals, orthostasis,
  hypoglycemia, urgency, recipient, and post-fall handoff receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need plan/source, payer, product/device, severity, affected-patient
  match, caregiver authority, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIA, MedlinePlus, CDC, ACL, Medicare, DailyMed, RxNorm, FDA,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, geriatric EHR, pharmacy system, caregiver portal, payer portal,
  authorization platform, home-health system, inventory system, messaging
  platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 137" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 137

Completed geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits,
authorization, dispensing, adverse-event, caregiver messaging, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit geriatric pharmacy, polypharmacy, deprescribing, fall-risk,
benefit, authorization, dispensing, adverse-event, caregiver messaging, and
recall candidates:

- `geriatricpharmacy.comprehensive_medication_review_packet`
- `geriatricpharmacy.high_risk_medication_review_packet`
- `polypharmacy.duplicate_therapy_reconciliation_packet`
- `deprescribing.benzodiazepine_taper_review_packet`
- `fallrisk.medications_linked_to_falls_review_packet`
- `fallrisk.post_fall_medication_handoff_packet`
- `geriatricdispensing.renal_dose_adjustment_packet`
- `geriatriccaregivermessaging.authorized_caregiver_contact_packet`
- `geriatricadverseevent.older_adult_drug_event_packet`
- `geriatricrecall.older_adult_drug_device_recall_notice_packet`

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

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_top_reports(actions)
    write_quarantine_report()
    write_batch_report()
    write_use_case_page()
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
