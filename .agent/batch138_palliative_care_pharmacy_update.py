#!/usr/bin/env python3
"""Append Batch 138 palliative care pharmacy, hospice medication, symptom control, benefit, authorization, dispensing, adverse-event, caregiver messaging, and recall actions."""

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
BATCH = 138
SLICE = "palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
NEXT_SLICE = "behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows"
REPORT = "palliative-care-pharmacy-hospice-medications-symptom-control-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-worker-actions.md"
PATTERNS = "palliative-care-pharmacy-hospice-medications-symptom-control-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-patterns.json"
USE_CASE = "palliative-care-pharmacy-hospice-medications-symptom-control-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall.md"

SOURCES = [
    ("medlineplus.palliative_care", "MedlinePlus Palliative Care", "https://medlineplus.gov/palliativecare.html", "National Library of Medicine", "Official MedlinePlus palliative care context."),
    ("medlineplus.hospice_care", "MedlinePlus Hospice Care", "https://medlineplus.gov/hospicecare.html", "National Library of Medicine", "Official MedlinePlus hospice care context."),
    ("nci.palliative_care", "NCI Palliative Care In Cancer", "https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet", "National Cancer Institute", "Official NCI palliative care context."),
    ("nia.end_of_life_care", "NIA Providing Care And Comfort At The End Of Life", "https://www.nia.nih.gov/health/end-life/providing-care-and-comfort-end-life", "National Institute on Aging", "Official NIA end-of-life care context."),
    ("medicare.hospice_care", "Medicare Hospice Care", "https://www.medicare.gov/coverage/hospice-care", "Medicare.gov", "Official Medicare hospice coverage context."),
    ("cms.hospice", "CMS Hospice", "https://www.cms.gov/medicare/coverage/hospice", "Centers for Medicare & Medicaid Services", "Official CMS hospice coverage context."),
    ("medlineplus.pain", "MedlinePlus Pain", "https://medlineplus.gov/pain.html", "National Library of Medicine", "Official MedlinePlus pain context."),
    ("medlineplus.constipation", "MedlinePlus Constipation", "https://medlineplus.gov/constipation.html", "National Library of Medicine", "Official MedlinePlus constipation context."),
    ("medlineplus.nausea_vomiting", "MedlinePlus Nausea And Vomiting", "https://medlineplus.gov/nauseaandvomiting.html", "National Library of Medicine", "Official MedlinePlus nausea and vomiting context."),
    ("medlineplus.delirium", "MedlinePlus Delirium", "https://medlineplus.gov/delirium.html", "National Library of Medicine", "Official MedlinePlus delirium context."),
    ("fda.opioid_medications", "FDA Opioid Medications", "https://www.fda.gov/drugs/information-drug-class/opioid-medications", "FDA", "Official FDA opioid medication information."),
    ("fda.naloxone", "FDA Naloxone", "https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts", "FDA", "Official FDA naloxone drug facts context."),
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
        "deterministic_first_path": "collect_palliative_care_pharmacy_hospice_medication_symptom_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_palliative_care_pharmacy_hospice_medication_symptom_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_decision_to_palliative_pharmacist_hospice_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_symptom_medication_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "caregiver_consent_clinical_privacy_financial_controlled_substance_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + palliative_patient_symptom_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_palliative_care_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_palliative_care_pharmacy_hospice_medication_symptom_benefit_authorization_dispensing_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_palliative_care_pharmacy_hospice_medication_symptom_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_palliative_patient_medication_caregiver_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_palliative_symptom_control_benefit_authorization_dispensing_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "palliative_patient_symptom_medication_benefit_authorization_message_recall_ref",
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
    {"id": "palliativepharmacy.serious_illness_medication_history_packet", "name": "Serious Illness Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.palliative_care", "nci.palliative_care", "hhs.hipaa_privacy_rule"], "one": "Prepare serious-illness medication histories with diagnosis/source scope, goals-of-care caveat, palliative pharmacist review, and receipt.", "problem": "Agents need diagnosis, goals, medication, and reviewer receipts before routing palliative pharmacy support.", "receipts": ["patient_ref", "serious_illness_ref", "medication_scope", "review_status", "decision"]},
    {"id": "palliativepharmacy.goals_aligned_medication_review_packet", "name": "Goals-Aligned Medication Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["nia.end_of_life_care", "medlineplus.palliative_care", "hhs.hipaa_privacy_rule"], "one": "Route goals-aligned medication reviews with patient goals/source scope, benefit-burden caveat, care-team review, and receipt.", "problem": "Agents need goal, burden, and care-team receipts before routing palliative medication changes.", "receipts": ["patient_ref", "goal_ref", "medication_review_scope", "review_status", "decision"]},
    {"id": "palliativepharmacy.advance_care_plan_medication_handoff_packet", "name": "Advance Care Plan Medication Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nia.end_of_life_care", "medlineplus.hospice_care", "hhs.hipaa_privacy_rule"], "one": "Prepare medication handoffs with advance-care-plan source scope, authorized recipient, care-team review, and receipt.", "problem": "Agents need care-plan and recipient receipts before moving palliative medication context.", "receipts": ["patient_ref", "advance_care_plan_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "palliativecomfortkit.medication_reconciliation_packet", "name": "Palliative Comfort Kit Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.hospice_care", "cms.hospice", "dailymed.labels"], "one": "Reconcile palliative comfort-kit medications with product/source scope, indication and access caveats, pharmacist review, and receipt.", "problem": "Agents need kit, product, indication, and reviewer receipts before routing comfort-kit work.", "receipts": ["patient_ref", "comfort_kit_ref", "medication_scope", "review_status", "decision"]},
    {"id": "palliativesymptom.pain_score_medication_review_packet", "name": "Pain Score Medication Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.pain", "nci.palliative_care", "dailymed.labels"], "one": "Review pain-score medication packets with symptom/source scope, opioid/nonopioid caveat, pharmacist review, and receipt.", "problem": "Agents need symptom, product, and reviewer receipts before routing pain medication support.", "receipts": ["patient_ref", "pain_ref", "medication_scope", "review_status", "decision"]},
    {"id": "palliativesymptom.breakthrough_pain_rescue_dose_review_packet", "name": "Breakthrough Pain Rescue Dose Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.opioid_medications", "medlineplus.pain", "dailymed.labels"], "one": "Review breakthrough pain rescue-dose packets with opioid/source scope, sedation and frequency caveats, prescriber review, and receipt.", "problem": "Agents need opioid, frequency, sedation, and prescriber receipts before routing rescue-dose support.", "receipts": ["patient_ref", "breakthrough_pain_ref", "dose_scope", "review_status", "decision"]},
    {"id": "palliativesymptom.dyspnea_medication_handoff_packet", "name": "Dyspnea Medication Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.palliative_care", "nci.palliative_care", "twilio.messaging_compliance"], "one": "Route dyspnea medication handoffs with symptom/source scope, urgent boundary, hospice or palliative-team recipient, and receipt.", "problem": "Agents need dyspnea, urgency, and recipient receipts before routing symptom-control messages.", "receipts": ["patient_ref", "dyspnea_ref", "symptom_scope", "handoff_status", "decision"]},
    {"id": "palliativesymptom.nausea_vomiting_antiemetic_review_packet", "name": "Nausea Vomiting Antiemetic Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.nausea_vomiting", "dailymed.labels", "fda.medwatch"], "one": "Review nausea/vomiting antiemetic packets with symptom/source scope, constipation/sedation caveat, pharmacist review, and receipt.", "problem": "Agents need symptom and reviewer receipts before routing antiemetic support.", "receipts": ["patient_ref", "nausea_vomiting_ref", "antiemetic_scope", "review_status", "decision"]},
    {"id": "palliativesymptom.constipation_bowel_regimen_packet", "name": "Constipation Bowel Regimen Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.constipation", "fda.opioid_medications", "dailymed.labels"], "one": "Prepare constipation bowel-regimen packets with symptom/source scope, opioid exposure caveat, pharmacist review, and receipt.", "problem": "Agents need constipation, opioid, and reviewer receipts before routing bowel-regimen tasks.", "receipts": ["patient_ref", "constipation_ref", "bowel_regimen_scope", "review_status", "decision"]},
    {"id": "palliativesymptom.delirium_agitation_medication_review_packet", "name": "Delirium Agitation Medication Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.delirium", "nia.end_of_life_care", "dailymed.labels"], "one": "Review delirium/agitation medication packets with symptom/source scope, reversible-cause caveat, clinician review, and receipt.", "problem": "Agents need delirium, urgency, and reviewer receipts before routing agitation medication support.", "receipts": ["patient_ref", "delirium_ref", "medication_scope", "review_status", "decision"]},
    {"id": "palliativesymptom.terminal_secretions_medication_review_packet", "name": "Terminal Secretions Medication Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["nia.end_of_life_care", "medlineplus.hospice_care", "dailymed.labels"], "one": "Review terminal-secretion medication packets with end-of-life/source scope, caregiver education caveat, clinician review, and receipt.", "problem": "Agents need symptom, caregiver, and reviewer receipts before routing terminal-secretion medication support.", "receipts": ["patient_ref", "terminal_secretions_ref", "medication_scope", "review_status", "decision"]},
    {"id": "opioidsafety.renal_hepatic_opioid_rotation_review_packet", "name": "Renal Hepatic Opioid Rotation Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.opioid_medications", "dailymed.labels", "fda.medwatch"], "one": "Review opioid rotation with renal/hepatic source scope, equianalgesic caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need organ-function, dose-conversion, and reviewer receipts before routing opioid rotation tasks.", "receipts": ["patient_ref", "opioid_rotation_ref", "organ_function_scope", "review_status", "decision"]},
    {"id": "opioidsafety.sedation_respiratory_depression_escalation_packet", "name": "Sedation Respiratory Depression Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.opioid_medications", "fda.naloxone", "twilio.messaging_compliance"], "one": "Escalate sedation or respiratory-depression concerns with opioid/source scope, urgent boundary, clinician/caregiver recipient, and receipt.", "problem": "Agents need symptom, opioid, urgency, and recipient receipts before routing opioid safety escalations.", "receipts": ["patient_ref", "opioid_safety_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "opioidsafety.naloxone_caregiver_education_packet", "name": "Naloxone Caregiver Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["fda.naloxone", "fda.opioid_medications", "twilio.messaging_compliance"], "one": "Prepare naloxone caregiver education with product/source scope, authorized recipient, emergency-use caveat, and receipt.", "problem": "Agents need product, caregiver, and message receipts before closing naloxone education tasks.", "receipts": ["patient_ref", "naloxone_ref", "education_scope", "message_status", "decision"]},
    {"id": "palliativedispensing.after_hours_stat_delivery_packet", "name": "Palliative After-Hours Stat Delivery Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.hospice_care", "cms.hospice", "hhs.hipaa_privacy_rule"], "one": "Coordinate after-hours stat delivery with medication/source scope, hospice benefit caveat, delivery owner, and receipt.", "problem": "Agents need benefit, product, delivery, and owner receipts before routing urgent palliative delivery work.", "receipts": ["patient_ref", "delivery_ref", "medication_scope", "owner_status", "decision"]},
    {"id": "palliativedispensing.compounded_liquid_beyond_use_packet", "name": "Palliative Compounded Liquid Beyond-Use Packet", "cat": "security_compliance", "score": 48, "sources": ["dailymed.labels", "hhs.hipaa_security_rule", "fda.drug_recalls"], "one": "Track palliative compounded liquid beyond-use dates with product/source scope, storage caveat, pharmacy owner, and receipt.", "problem": "Agents need compound, storage, beyond-use, and owner receipts before routing liquid medication follow-up.", "receipts": ["patient_ref", "compound_ref", "beyond_use_scope", "owner_status", "decision"]},
    {"id": "palliativecaregivermessaging.authorized_caregiver_contact_packet", "name": "Palliative Authorized Caregiver Contact Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "medlineplus.hospice_care", "twilio.messaging_compliance"], "one": "Validate authorized caregiver contact with hospice/palliative source scope, no-sensitive-content rule, opt-out, and receipt.", "problem": "Agents need caregiver authority and messaging receipts before contacting caregivers about palliative medications.", "receipts": ["patient_ref", "caregiver_ref", "consent_scope", "message_status", "decision"]},
    {"id": "palliativecaregivermessaging.symptom_escalation_message_packet", "name": "Palliative Symptom Escalation Message Packet", "cat": "notification_alerting", "score": 50, "sources": ["medlineplus.palliative_care", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare symptom escalation messages with symptom/source scope, urgency boundary, authorized recipient, opt-out, and receipt.", "problem": "Agents need symptom, urgency, and recipient receipts before sending palliative escalation messages.", "receipts": ["patient_ref", "symptom_ref", "message_scope", "message_status", "decision"]},
    {"id": "palliativebenefits.hospice_medication_coverage_packet", "name": "Hospice Medication Coverage Packet", "cat": "finance_accounting", "score": 50, "sources": ["medicare.hospice_care", "cms.hospice", "medlineplus.hospice_care"], "one": "Prepare hospice medication coverage packets with benefit/source scope, relatedness caveat, payer status, and receipt.", "problem": "Agents need benefit and relatedness receipts before explaining hospice medication coverage.", "receipts": ["patient_ref", "benefit_ref", "hospice_medication_scope", "coverage_status", "decision"]},
    {"id": "palliativebenefits.palliative_care_service_benefit_packet", "name": "Palliative Care Service Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["nci.palliative_care", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare palliative care service benefit packets with service/source scope, payer caveat, care-plan owner, and receipt.", "problem": "Agents need service and payer receipts before routing palliative benefit support.", "receipts": ["patient_ref", "benefit_ref", "palliative_service_scope", "coverage_status", "decision"]},
    {"id": "palliativeauth.non_hospice_palliative_medication_authorization_packet", "name": "Non-Hospice Palliative Medication Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medlineplus.palliative_care", "dailymed.labels"], "one": "Prepare non-hospice palliative medication authorizations with indication/source scope, prior therapy and payer evidence, and receipt.", "problem": "Agents need indication, evidence, and payer receipts before routing non-hospice palliative authorizations.", "receipts": ["patient_ref", "authorization_ref", "medication_scope", "evidence_status", "decision"]},
    {"id": "palliativeauth.home_infusion_symptom_medication_authorization_packet", "name": "Home Infusion Symptom Medication Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "cms.ehb", "medlineplus.palliative_care"], "one": "Prepare home-infusion symptom medication authorizations with service/source scope, device and payer caveat, and receipt.", "problem": "Agents need service, device, medication, and payer receipts before routing home infusion symptom-control work.", "receipts": ["patient_ref", "authorization_ref", "home_infusion_scope", "evidence_status", "decision"]},
    {"id": "palliativeadverseevent.palliative_drug_event_packet", "name": "Palliative Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.opioid_medications", "dailymed.labels"], "one": "Route palliative drug adverse events with product/source scope, sedation or symptom severity caveat, FDA context, and receipt.", "problem": "Agents need product, symptom, severity, and reviewer receipts before routing palliative medication safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "palliativerecall.palliative_drug_device_recall_notice_packet", "name": "Palliative Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare palliative drug/device recall notices with product/device source scope, affected patient match, caregiver message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient match, caregiver-recipient, and opt-out receipts before sending palliative recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
    {"id": "endoflife.medication_discontinuation_reconciliation_packet", "name": "End-Of-Life Medication Discontinuation Reconciliation Packet", "cat": "human_approval_review", "score": 49, "sources": ["nia.end_of_life_care", "medlineplus.hospice_care", "dailymed.labels"], "one": "Reconcile end-of-life medication discontinuation with goals/source scope, withdrawal and symptom caveats, care-team review, and receipt.", "problem": "Agents need goal, discontinuation, withdrawal, and care-team receipts before routing end-of-life medication changes.", "receipts": ["patient_ref", "discontinuation_ref", "medication_scope", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Serious-illness history, goals-aligned medication review, advance-care handoff, comfort-kit reconciliation, pain or breakthrough-pain review, dyspnea handoff, antiemetic review, bowel regimen, delirium/agitation review, terminal-secretion review, or end-of-life discontinuation completed without source/symptom/goals/medication/reviewer receipt", "url": URLS["medlineplus.palliative_care"], "reason": "Palliative pharmacy workflows can affect urgent symptom control, goals-of-care alignment, caregiver communication, controlled substances, and end-of-life care-team coordination.", "risk": "unsafe", "safe_alternative": "Use serious-illness history, goals-aligned review, advance-care handoff, comfort-kit, pain, dyspnea, antiemetic, bowel regimen, delirium, secretion, and discontinuation packets."},
    {"item": "Opioid rotation, rescue dose, sedation, respiratory depression, naloxone education, after-hours stat delivery, or controlled-substance message completed without opioid/source/dose/urgency/caregiver/prescriber/pharmacist receipt", "url": URLS["fda.opioid_medications"], "reason": "Palliative opioid workflows require explicit dose, urgency, sedation, respiratory-risk, caregiver, and prescriber/pharmacist review boundaries.", "risk": "unsafe", "safe_alternative": "Use opioid rotation, breakthrough dose, sedation/respiratory escalation, naloxone education, and after-hours delivery packets."},
    {"item": "Hospice medication coverage, palliative care service benefit, non-hospice palliative medication authorization, or home-infusion authorization completed without benefit/source/relatedness/service/payer/evidence/financial receipt", "url": URLS["medicare.hospice_care"], "reason": "Hospice and palliative benefit workflows can create access or billing risk when relatedness, service, product, payer, and evidence scopes are unclear.", "risk": "financial", "safe_alternative": "Use hospice medication coverage, palliative service benefit, non-hospice authorization, and home-infusion authorization packets."},
    {"item": "Caregiver contact or symptom escalation message sent without authorized recipient, consent, urgency, opt-out, no-sensitive-content rule, and palliative/hospice team review receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Palliative messaging can be urgent, sensitive, and emotionally high-stakes, and may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use authorized caregiver contact and symptom escalation message packets with consent, urgency, opt-out, and reviewer receipts."},
    {"item": "Palliative adverse-event, shortage, compounded liquid, recall, device notice, or medication safety message completed without FDA/source/product/device/severity/affected-patient/caregiver-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Palliative drug/device safety notices require product matching, severity review, affected-patient matching, caregiver authority, and authorized messaging boundaries.", "risk": "unsafe", "safe_alternative": "Use palliative drug adverse-event, compounded liquid beyond-use, and recall notice packets with FDA source, reviewer, caregiver, opt-out, and message receipts."},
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
    marker = "## Batch 138 - Palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for MedlinePlus palliative care, hospice care, pain, constipation, nausea/vomiting, delirium and drug information; NCI palliative care; NIA end-of-life care; Medicare and CMS hospice coverage; FDA opioid medications, naloxone, Medication Guides, MedWatch, recalls, shortages and medical devices; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "palliative goals aligned medication review and comfort kit reconciliation workflow",
        "palliative pain dyspnea nausea constipation delirium and terminal secretion workflow",
        "palliative opioid safety naloxone caregiver education and after hours delivery workflow",
        "palliative hospice benefit authorization adverse-event caregiver messaging and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "palliative symptom medication review endpoint",
        "breakthrough pain rescue dose review endpoint",
        "opioid safety escalation endpoint",
        "hospice medication coverage endpoint",
        "palliative recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "palliative symptom control review worker",
        "palliative opioid safety worker",
        "hospice medication benefit worker",
        "palliative caregiver messaging policy worker",
        "palliative adverse event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "palliative medication goals reviewer",
        "palliative symptom-control reviewer",
        "opioid safety boundary reviewer",
        "hospice coverage reviewer",
        "palliative recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "palliative care pharmacy MCP tool",
        "palliative symptom control MCP tool",
        "opioid safety MCP tool",
        "hospice benefit MCP tool",
        "palliative recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.palliative_care_pharmacy_hospice_medications_symptom_control_benefits_authorization_dispensing_adverse_event_caregiver_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Palliative Care Pharmacy, Hospice Medications, Symptom Control, Benefits, Authorization, Dispensing, Adverse-Event, Caregiver Messaging, And Recall Worker Actions

Batch 138 completed: `{NOW}`

This slice adds serious-illness medication histories, goals-aligned medication
reviews, advance-care medication handoffs, comfort-kit reconciliation, pain
score reviews, breakthrough pain rescue-dose review, dyspnea handoffs,
nausea/vomiting antiemetic review, constipation bowel regimens,
delirium/agitation review, terminal secretion medication review, opioid
rotation, sedation/respiratory-depression escalation, naloxone caregiver
education, after-hours stat delivery, compounded liquid beyond-use checks,
authorized caregiver contact, symptom escalation messages, hospice medication
coverage, palliative service benefits, non-hospice medication authorizations,
home-infusion symptom medication authorizations, palliative drug adverse
events, recall notices, and end-of-life medication discontinuation.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Palliative medication workflows need diagnosis, goals of care, symptom,
  product, benefit-burden, caregiver, and care-team/pharmacist review receipts.
- Symptom-control workflows need pain, dyspnea, nausea, constipation, delirium,
  terminal secretions, opioid exposure, urgency, and reviewer receipts.
- Opioid safety workflows need dose, frequency, renal/hepatic context,
  sedation/respiratory risk, naloxone education, caregiver recipient, and
  prescriber/pharmacist review receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need hospice relatedness, service scope, payer, product/device,
  severity, affected-patient match, caregiver authority, opt-out, and
  human-review receipts.

## Honest Gaps

- No package was installed and no MedlinePlus, NCI, NIA, Medicare, CMS, FDA,
  DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, palliative EHR, hospice system, pharmacy system,
  caregiver portal, payer portal, authorization platform, home-infusion system,
  inventory system, messaging platform, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any palliative care pharmacy, hospice
  medication, symptom-control, benefit, authorization, dispensing,
  adverse-event, caregiver messaging, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 138 Expansion"
    text = path.read_text() if path.exists() else "# Palliative Care Pharmacy / Hospice Medications / Symptom Control / Benefits / Authorization / Caregiver Messaging / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Palliative medication review: serious-illness histories, goals-aligned review,
  advance-care handoffs, comfort-kit reconciliation, and end-of-life medication
  discontinuation.
- Symptom control and opioid safety: pain, breakthrough pain, dyspnea, nausea,
  constipation, delirium, terminal secretions, opioid rotation,
  sedation/respiratory-depression escalation, and naloxone education.
- Benefits, authorization, dispensing, adverse events, and recalls: after-hours
  delivery, compounded liquid beyond-use, caregiver contact, symptom escalation,
  hospice coverage, palliative benefits, authorizations, adverse events, and
  recall notices.

Representative Batch 138 action IDs:

{action_ids}

Primary Batch 138 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 138 added palliative care pharmacy, hospice medication, symptom-control,
benefit, prior authorization, dispensing, adverse-event, caregiver messaging,
and recall workflow actions. High-fit additions include serious-illness
medication histories, goals-aligned medication review, advance-care handoffs,
comfort-kit reconciliation, pain reviews, breakthrough-pain rescue-dose review,
dyspnea handoffs, nausea/vomiting antiemetic review, constipation bowel
regimens, delirium/agitation review, terminal secretion review, opioid rotation,
sedation/respiratory-depression escalation, naloxone education, after-hours stat
delivery, compounded liquid beyond-use, caregiver contact, symptom escalation
messages, hospice medication coverage, palliative care benefits, authorizations,
adverse events, recalls, and end-of-life discontinuation reconciliation.

Strategic finding:

Teleon should treat palliative care pharmacy as goals-of-care, symptom,
caregiver authority, opioid safety, hospice relatedness, benefit,
authorization, adverse-event, recall, affected-patient match, and
palliative-team/pharmacist-review receipt work. Agents need source, product,
symptom severity, payer, reviewer, urgency, caregiver, opt-out, and message
receipts before summarizing, messaging, authorizing, dispensing, notifying,
escalating, or closing these workflows.

No packages were installed. No MedlinePlus, NCI, NIA, Medicare, CMS, FDA,
DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud, paid API, secret, browser,
container, palliative EHR, hospice system, pharmacy system, caregiver portal,
payer portal, authorization platform, home-infusion system, inventory system,
messaging platform, or production care system was used by this batch.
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
        "MedlinePlus palliative care, hospice care, pain, constipation, nausea/vomiting, delirium and drug information; NCI palliative care; NIA end-of-life care; Medicare and CMS hospice coverage; FDA opioid medications, naloxone, Medication Guides, MedWatch, recalls, shortages and devices; DailyMed; RxNorm; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Palliative medication review and symptom-control workflows covering serious illness histories, goals alignment, comfort kits, pain, breakthrough pain, dyspnea, nausea, constipation, delirium, terminal secretions, opioid rotation, sedation/respiratory risk, and naloxone education",
        "Palliative dispensing, caregiver messaging, benefit, authorization, adverse-event, and recall workflows covering after-hours delivery, compounded liquids, caregiver contact, symptom escalation, hospice coverage, non-hospice authorizations, home infusion, adverse events, recalls, and discontinuation reconciliation",
    ]
    state["batch_138"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_138"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 138 - Palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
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

- Palliative medication workflows need diagnosis, goals of care, symptom,
  product, benefit-burden, caregiver, and care-team/pharmacist review receipts.
- Symptom-control workflows need pain, dyspnea, nausea, constipation, delirium,
  terminal secretions, opioid exposure, urgency, and reviewer receipts.
- Opioid safety workflows need dose, frequency, renal/hepatic context,
  sedation/respiratory risk, naloxone education, caregiver recipient, and
  prescriber/pharmacist review receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need hospice relatedness, service scope, payer, product/device,
  severity, affected-patient match, caregiver authority, opt-out, and
  human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No MedlinePlus, NCI, NIA, Medicare, CMS, FDA, DailyMed, RxNorm,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, palliative EHR, hospice system, pharmacy system, caregiver portal,
  payer portal, authorization platform, home-infusion system, inventory system,
  messaging platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 138" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 138

Completed palliative care pharmacy, hospice medications, symptom control,
benefits, authorization, dispensing, adverse-event, caregiver messaging, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit palliative care pharmacy, hospice medication, symptom-control,
benefit, authorization, dispensing, adverse-event, caregiver messaging, and
recall candidates:

- `palliativepharmacy.serious_illness_medication_history_packet`
- `palliativepharmacy.goals_aligned_medication_review_packet`
- `palliativesymptom.pain_score_medication_review_packet`
- `palliativesymptom.breakthrough_pain_rescue_dose_review_packet`
- `palliativesymptom.dyspnea_medication_handoff_packet`
- `opioidsafety.sedation_respiratory_depression_escalation_packet`
- `palliativebenefits.hospice_medication_coverage_packet`
- `palliativecaregivermessaging.authorized_caregiver_contact_packet`
- `palliativeadverseevent.palliative_drug_event_packet`
- `palliativerecall.palliative_drug_device_recall_notice_packet`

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
