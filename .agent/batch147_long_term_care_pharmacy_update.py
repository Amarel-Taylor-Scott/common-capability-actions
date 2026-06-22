#!/usr/bin/env python3
"""Append Batch 147 long-term care pharmacy, skilled nursing medication management, transitions, benefits, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 147
SLICE = "long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "long-term-care-pharmacy-skilled-nursing-medication-management-transitions-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "long-term-care-pharmacy-skilled-nursing-medication-management-transitions-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "long-term-care-pharmacy-skilled-nursing-medication-management-transitions-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("cms.nursing_homes", "CMS Nursing Homes", "https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes", "Centers for Medicare & Medicaid Services", "Official CMS nursing homes quality, safety, oversight, and standards context."),
    ("medicare.skilled_nursing_facility_care", "Medicare Skilled Nursing Facility Care", "https://www.medicare.gov/coverage/skilled-nursing-facility-care", "Medicare.gov", "Official Medicare skilled nursing facility care coverage context."),
    ("cms.snf_pps", "CMS Skilled Nursing Facility PPS", "https://www.cms.gov/medicare/payment/prospective-payment-systems/skilled-nursing-facility-snf", "Centers for Medicare & Medicaid Services", "Official CMS skilled nursing facility prospective payment context."),
    ("cms.mds_3_technical_information", "CMS Minimum Data Set Technical Information", "https://www.cms.gov/medicare/quality/nursing-home-improvement/minimum-data-set-technical-information", "Centers for Medicare & Medicaid Services", "Official CMS Minimum Data Set technical information context."),
    ("medicare.care_compare_nursing_home", "Medicare Care Compare Nursing Home Resources", "https://www.medicare.gov/care-compare/resources/nursing-home/overall-star-rating", "Medicare.gov", "Official Medicare Care Compare nursing home quality resource context."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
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
        "deterministic_first_path": "collect_long_term_care_pharmacy_skilled_nursing_medication_transition_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_long_term_care_pharmacy_skilled_nursing_medication_transition_benefit_authorization_adverse_event_message_or_recall_decision_to_consultant_pharmacist_nurse_prescriber_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "resident_facility_medication_transition_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_facility_quality_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + facility_resident_medication_transition_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_long_term_care_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_long_term_care_pharmacy_skilled_nursing_medication_transition_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_long_term_care_pharmacy_skilled_nursing_medication_transition_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_resident_medication_facility_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_long_term_care_pharmacy_skilled_nursing_transition_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "facility_resident_medication_transition_benefit_authorization_message_recall_ref",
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
    {"id": "skillednursing.admission_medication_reconciliation_packet", "name": "SNF Admission Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.skilled_nursing_facility_care", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Prepare SNF admission medication reconciliation with hospital discharge list, resident active orders, allergy status, and pharmacist review receipt.", "problem": "Agents need admission, discharge-list, resident-order, allergy, and reviewer receipts before routing SNF medication starts.", "receipts": ["resident_ref", "admission_ref", "discharge_medication_scope", "active_order_scope", "allergy_status", "review_status", "decision"]},
    {"id": "skillednursing.part_a_consolidated_billing_medication_packet", "name": "SNF Part A Consolidated Billing Medication Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.skilled_nursing_facility_care", "cms.snf_pps", "medicare.part_d"], "one": "Prepare SNF Part A medication billing packets with stay/source scope, drug responsibility caveat, payer status, and receipt.", "problem": "Agents need stay, payer, Part A/Part D boundary, and medication receipts before routing SNF billing or coverage work.", "receipts": ["resident_ref", "stay_ref", "medication_scope", "payer_boundary_scope", "review_status", "decision"]},
    {"id": "skillednursing.discharge_medication_handoff_packet", "name": "SNF Discharge Medication Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["ahrq.medication_reconciliation", "medicare.skilled_nursing_facility_care", "hhs.hipaa_privacy_rule"], "one": "Prepare SNF discharge medication handoff with resident/source scope, current orders, discontinued medications, caregiver recipient, and receipt.", "problem": "Agents need discharge, order-change, caregiver, and privacy receipts before messaging medication handoffs.", "receipts": ["resident_ref", "discharge_ref", "active_order_scope", "discontinued_medication_scope", "authorized_recipient", "decision"]},
    {"id": "skillednursing.mds_medication_assessment_packet", "name": "MDS Medication Assessment Packet", "cat": "data_validation", "score": 49, "sources": ["cms.mds_3_technical_information", "cms.nursing_homes", "dailymed.labels"], "one": "Prepare MDS medication assessment packets with resident/source scope, active medication categories, assessment reference date, and receipt.", "problem": "Agents need MDS, assessment-date, medication-category, and reviewer receipts before routing SNF assessment support.", "receipts": ["resident_ref", "mds_assessment_ref", "assessment_date_scope", "medication_category_scope", "review_status", "decision"]},
    {"id": "skillednursing.pdpm_nta_medication_evidence_packet", "name": "PDPM NTA Medication Evidence Packet", "cat": "finance_accounting", "score": 48, "sources": ["cms.snf_pps", "cms.mds_3_technical_information", "dailymed.labels"], "one": "Prepare PDPM/NTA medication evidence packets with resident/source scope, diagnosis or treatment caveat, medication support, and receipt.", "problem": "Agents need assessment, diagnosis/treatment, medication, and payer-boundary receipts before routing PDPM-related evidence tasks.", "receipts": ["resident_ref", "stay_ref", "assessment_scope", "medication_evidence_scope", "payer_boundary_scope", "decision"]},
    {"id": "longtermcare.resident_medication_profile_packet", "name": "Resident Medication Profile Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cms.nursing_homes", "dailymed.labels", "nlm.rxnorm"], "one": "Build resident medication profile packets with facility/source scope, active orders, indications, allergies, administration route, and receipt.", "problem": "Agents need source-normalized resident medication profiles before routing long-term-care pharmacy actions.", "receipts": ["resident_ref", "facility_ref", "active_order_scope", "indication_scope", "allergy_status", "decision"]},
    {"id": "longtermcare.fall_risk_medication_review_packet", "name": "Fall-Risk Medication Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "medlineplus.drug_information", "cms.nursing_homes"], "one": "Route fall-risk medication reviews with resident/source scope, high-risk medication caveat, fall event context, and pharmacist review receipt.", "problem": "Agents need medication, fall-event, high-risk, and pharmacist receipts before routing fall-risk medication changes.", "receipts": ["resident_ref", "fall_event_ref", "medication_risk_scope", "review_status", "decision"]},
    {"id": "longtermcare.renal_dose_monitor_packet", "name": "Long-Term Care Renal Dose Monitor Packet", "cat": "data_validation", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Validate renal-dose monitoring with resident/source scope, renal lab timing, medication dose caveat, and pharmacist review receipt.", "problem": "Agents need renal lab, medication, timing, and pharmacist receipts before routing dose-adjustment tasks.", "receipts": ["resident_ref", "medication_ref", "renal_lab_scope", "dose_scope", "review_status", "decision"]},
    {"id": "consultantpharmacist.monthly_medication_regimen_review_packet", "name": "Consultant Pharmacist Monthly MRR Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.nursing_homes", "dailymed.labels", "cdc.medication_safety"], "one": "Prepare consultant pharmacist monthly medication regimen review packets with resident/source scope, irregularities, recommendations, and receipt.", "problem": "Agents need regimen, irregularity, recommendation, and pharmacist receipts before closing monthly MRR work.", "receipts": ["resident_ref", "mrr_ref", "irregularity_scope", "recommendation_status", "review_status", "decision"]},
    {"id": "consultantpharmacist.irregularity_recommendation_followup_packet", "name": "Consultant Pharmacist Irregularity Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cms.nursing_homes", "dailymed.labels", "twilio.messaging_compliance"], "one": "Track consultant pharmacist irregularity follow-up with recommendation/source scope, prescriber response, facility owner, and receipt.", "problem": "Agents need recommendation, prescriber-response, facility-owner, and message receipts before closing irregularity follow-up.", "receipts": ["resident_ref", "recommendation_ref", "prescriber_response_status", "facility_owner", "message_status", "decision"]},
    {"id": "consultantpharmacist.gdr_psychotropic_review_packet", "name": "Gradual Dose Reduction Psychotropic Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.nursing_homes", "dailymed.labels", "medlineplus.drug_information"], "one": "Route psychotropic gradual-dose-reduction reviews with resident/source scope, indication, contraindication caveat, behavior notes, and receipt.", "problem": "Agents need psychotropic, indication, contraindication, behavior, and pharmacist/prescriber receipts before routing GDR work.", "receipts": ["resident_ref", "psychotropic_ref", "indication_scope", "contraindication_scope", "behavior_note_scope", "review_status", "decision"]},
    {"id": "ltcmedication.anticoagulant_monitoring_packet", "name": "LTC Anticoagulant Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medwatch"], "one": "Route anticoagulant monitoring packets with resident/source scope, lab or bleeding symptom caveat, medication dose, and pharmacist review receipt.", "problem": "Agents need anticoagulant, lab/symptom, dose, and reviewer receipts before routing anticoagulant follow-up.", "receipts": ["resident_ref", "anticoagulant_ref", "lab_or_symptom_scope", "dose_scope", "review_status", "decision"]},
    {"id": "ltcmedication.antibiotic_stewardship_review_packet", "name": "LTC Antibiotic Stewardship Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "dailymed.labels", "cms.nursing_homes"], "one": "Prepare antibiotic stewardship reviews with resident/source scope, indication, culture or duration caveat, stop/review date, and receipt.", "problem": "Agents need indication, culture/duration, stop-date, and reviewer receipts before routing antibiotic continuation tasks.", "receipts": ["resident_ref", "antibiotic_ref", "indication_scope", "duration_scope", "stop_review_date", "decision"]},
    {"id": "ltcmedication.pain_opioid_bowel_regimen_packet", "name": "Pain Opioid Bowel Regimen Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "cdc.medication_safety"], "one": "Route opioid and bowel-regimen packets with pain/source scope, opioid dose, constipation prevention caveat, and pharmacist review receipt.", "problem": "Agents need opioid, pain, bowel-regimen, safety, and reviewer receipts before routing LTC pain-medication workflows.", "receipts": ["resident_ref", "opioid_ref", "pain_scope", "bowel_regimen_scope", "review_status", "decision"]},
    {"id": "ltcmedication.crushing_alternative_formulation_packet", "name": "Crush / Alternative Formulation Packet", "cat": "data_validation", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medication_errors"], "one": "Validate medication crushing or alternative formulation requests with product/source scope, administration route, do-not-crush caveat, and receipt.", "problem": "Agents need product-label, route, do-not-crush, and pharmacist receipts before routing formulation changes.", "receipts": ["resident_ref", "medication_ref", "administration_route_scope", "do_not_crush_status", "review_status", "decision"]},
    {"id": "ltcpharmacy.emergency_box_audit_packet", "name": "LTC Emergency Box Audit Packet", "cat": "security_compliance", "score": 49, "sources": ["cms.nursing_homes", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Audit long-term-care emergency boxes with facility/source scope, medication list, expiration, access log, and pharmacist receipt.", "problem": "Agents need inventory, expiration, access-log, and pharmacist receipts before closing emergency-box audits.", "receipts": ["facility_ref", "emergency_box_ref", "inventory_scope", "expiration_status", "access_log_scope", "decision"]},
    {"id": "ltcpharmacy.controlled_substance_reconciliation_packet", "name": "LTC Controlled Substance Reconciliation Packet", "cat": "security_compliance", "score": 50, "sources": ["cms.nursing_homes", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Reconcile long-term-care controlled substances with resident/facility source scope, administration record, count discrepancy, escalation owner, and receipt.", "problem": "Agents need resident, count, administration, discrepancy, and escalation receipts before routing controlled-substance discrepancies.", "receipts": ["resident_ref", "facility_ref", "controlled_substance_scope", "count_discrepancy_scope", "escalation_owner", "decision"]},
    {"id": "ltcbenefits.part_d_transition_fill_packet", "name": "LTC Part D Transition Fill Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "healthcaregov.prior_authorization", "dailymed.labels"], "one": "Prepare LTC Part D transition fill packets with drug/source scope, resident plan status, transition supply caveat, and receipt.", "problem": "Agents need Part D, plan, drug, and transition-supply receipts before routing LTC fill support.", "receipts": ["resident_ref", "plan_ref", "drug_scope", "transition_supply_scope", "payer_status", "decision"]},
    {"id": "ltcbenefits.snf_discharge_coverage_transition_packet", "name": "SNF Discharge Coverage Transition Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.skilled_nursing_facility_care", "medicare.part_d", "healthcaregov.appeal_insurance_decision"], "one": "Prepare SNF discharge medication coverage transitions with stay/source scope, discharge medication list, plan caveat, appeal boundary, and receipt.", "problem": "Agents need stay, discharge, payer, and appeal-boundary receipts before routing post-SNF medication coverage tasks.", "receipts": ["resident_ref", "discharge_ref", "medication_scope", "payer_scope", "appeal_boundary_scope", "decision"]},
    {"id": "ltcauth.noncovered_drug_prior_authorization_packet", "name": "LTC Noncovered Drug Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "dailymed.labels"], "one": "Prepare noncovered LTC drug prior authorization packets with drug/source scope, diagnosis/evidence, payer status, and receipt.", "problem": "Agents need drug, evidence, payer, and authorization receipts before routing LTC noncovered-drug requests.", "receipts": ["resident_ref", "authorization_ref", "drug_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "ltcadverseevent.suspected_adverse_drug_event_packet", "name": "LTC Suspected Adverse Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route suspected LTC adverse drug events with resident/source scope, symptom severity, medication exposure, reporting context, and reviewer receipt.", "problem": "Agents need symptom, medication exposure, severity, and reviewer receipts before routing adverse-drug-event follow-up.", "receipts": ["resident_ref", "event_ref", "medication_exposure_scope", "severity_scope", "reporting_context", "review_status", "decision"]},
    {"id": "ltcadverseevent.medication_error_root_cause_packet", "name": "LTC Medication Error Root-Cause Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medication_errors", "fda.medwatch", "cms.nursing_homes"], "one": "Route LTC medication-error root-cause packets with resident/source scope, error type, harm status, facility process caveat, and receipt.", "problem": "Agents need medication-error, harm, facility-process, and review receipts before routing RCA tasks.", "receipts": ["resident_ref", "error_ref", "error_type_scope", "harm_status", "facility_process_scope", "review_status", "decision"]},
    {"id": "ltcmessaging.family_medication_change_notice_packet", "name": "Family Medication Change Notice Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "dailymed.labels"], "one": "Prepare family medication-change notices with resident/source scope, authorized representative, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need resident, representative, privacy, message, and opt-out receipts before sending family medication notices.", "receipts": ["resident_ref", "medication_change_ref", "authorized_representative", "message_status", "opt_out_status", "decision"]},
    {"id": "ltcmessaging.facility_prescriber_clarification_request_packet", "name": "Facility Prescriber Clarification Request Packet", "cat": "notification_alerting", "score": 49, "sources": ["hhs.hipaa_privacy_rule", "twilio.messaging_compliance", "dailymed.labels"], "one": "Prepare facility-to-prescriber clarification requests with order/source scope, ambiguity caveat, authorized recipient, and receipt.", "problem": "Agents need order, ambiguity, prescriber-recipient, and privacy receipts before sending medication clarification requests.", "receipts": ["resident_ref", "order_ref", "ambiguity_scope", "authorized_recipient", "message_status", "decision"]},
    {"id": "ltcrecall.unit_dose_cart_recall_packet", "name": "LTC Unit-Dose Cart Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare unit-dose cart recall packets with FDA source scope, facility inventory match, resident exposure match, quarantine status, and receipt.", "problem": "Agents need recall, inventory, resident-exposure, quarantine, and reviewer receipts before routing LTC drug recall actions.", "receipts": ["facility_ref", "product_ref", "recall_scope", "inventory_match_status", "resident_exposure_match_status", "quarantine_status", "decision"]},
]

QUARANTINE = [
    {"item": "SNF admission, discharge, MDS, PDPM/NTA, or Part A/Part D medication workflow completed without resident/source/stay/assessment/payer/reviewer receipt", "url": URLS["medicare.skilled_nursing_facility_care"], "reason": "Skilled nursing medication workflows need resident, stay, assessment, payer, discharge, and pharmacist/nurse review boundaries.", "risk": "financial", "safe_alternative": "Use SNF admission reconciliation, Part A consolidated billing, discharge handoff, MDS medication assessment, and PDPM/NTA medication evidence packets."},
    {"item": "Consultant pharmacist MRR, irregularity follow-up, psychotropic GDR, fall-risk review, renal-dose monitor, or resident medication profile completed without resident/facility/source/indication/recommendation/reviewer receipt", "url": URLS["cms.nursing_homes"], "reason": "Long-term-care medication reviews affect resident safety, facility quality, prescriber follow-up, dose changes, and psychotropic management.", "risk": "unsafe", "safe_alternative": "Use resident medication profile, fall-risk review, renal-dose monitor, monthly MRR, irregularity follow-up, and GDR packets."},
    {"item": "Anticoagulant, antibiotic stewardship, opioid/bowel-regimen, crush/formulation, emergency-box, or controlled-substance workflow completed without medication/source/lab/route/inventory/count/reviewer receipt", "url": URLS["dailymed.labels"], "reason": "LTC medication operations need product label, lab, indication, route, inventory, controlled-substance, and pharmacist review boundaries.", "risk": "unsafe", "safe_alternative": "Use anticoagulant monitoring, antibiotic stewardship, opioid/bowel-regimen, crush/formulation, emergency-box audit, and controlled-substance reconciliation packets."},
    {"item": "LTC benefit, transition fill, discharge coverage transition, or noncovered-drug prior authorization completed without drug/source/stay/payer/evidence/appeal-boundary receipt", "url": URLS["medicare.part_d"], "reason": "LTC pharmacy coverage changes can create financial and access risk without payer, plan, drug, evidence, stay, and appeal context.", "risk": "financial", "safe_alternative": "Use Part D transition fill, SNF discharge coverage transition, and noncovered-drug prior authorization packets."},
    {"item": "LTC adverse drug event, medication-error RCA, family notice, prescriber clarification, or unit-dose cart recall completed without source/product/resident-exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Safety, error, messaging, and recall workflows require product, resident-exposure, authorized-recipient, privacy, opt-out, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use suspected adverse-drug-event, medication-error RCA, family medication-change notice, prescriber clarification, and unit-dose cart recall packets."},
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
    marker = "## Batch 147 - Long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CMS nursing homes, SNF PPS, MDS technical information, Medicare skilled nursing facility care and Care Compare nursing home resources, Medicare Part D, AHRQ medication reconciliation, CDC medication safety, FDA drug safety, medication errors, MedWatch and recalls, DailyMed, RxNorm, MedlinePlus, HealthCare.gov prior authorization and appeals, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
        "SNF admission discharge MDS PDPM and payer medication workflow",
        "long-term care consultant pharmacist MRR GDR and irregularity workflow",
        "LTC anticoagulant antibiotic opioid crushing emergency-box and controlled-substance workflow",
        "LTC Part D transition fill prior authorization and discharge coverage workflow",
        "LTC adverse-event medication-error family message clarification and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "SNF medication reconciliation endpoint",
        "consultant pharmacist MRR endpoint",
        "LTC high-risk medication review endpoint",
        "LTC Part D transition fill endpoint",
        "LTC drug recall resident notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "SNF discharge medication handoff worker",
        "consultant pharmacist irregularity follow-up worker",
        "LTC controlled-substance reconciliation worker",
        "LTC medication-error RCA worker",
        "LTC unit-dose recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "SNF admission medication reconciler",
        "consultant pharmacist MRR reviewer",
        "psychotropic GDR reviewer",
        "LTC coverage transition reviewer",
        "LTC medication-error and recall reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "long-term care pharmacy MCP tool",
        "skilled nursing medication MCP tool",
        "consultant pharmacist MCP tool",
        "LTC benefit authorization MCP tool",
        "LTC recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.long_term_care_pharmacy_skilled_nursing_medication_management_transitions_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Long-Term Care Pharmacy, Skilled Nursing Medication Management, Transitions, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 147 completed: `{NOW}`

This slice adds skilled nursing admission reconciliation, Part A consolidated
billing medication boundaries, SNF discharge medication handoff, MDS medication
assessment, PDPM/NTA medication evidence, resident medication profiles,
fall-risk review, renal-dose monitoring, consultant pharmacist monthly MRR,
irregularity recommendation follow-up, psychotropic gradual dose reduction,
anticoagulant monitoring, antibiotic stewardship, pain/opioid/bowel-regimen
review, crush/alternative formulation validation, emergency-box audits,
controlled-substance reconciliation, Part D transition fills, SNF discharge
coverage transition, noncovered drug prior authorization, suspected adverse
drug events, medication-error root-cause packets, family medication-change
notices, prescriber clarification requests, and unit-dose cart recall packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- SNF workflows need resident, stay, admission, discharge, MDS, PDPM,
  medication, payer, and pharmacist/nurse review receipts.
- Consultant pharmacist workflows need regimen, irregularity, recommendation,
  psychotropic, GDR, indication, contraindication, behavior-note, and
  prescriber response receipts.
- LTC medication operations need product label, route, lab, indication,
  anticoagulant, antibiotic, opioid, bowel-regimen, emergency-box, controlled
  substance, count, and pharmacist review receipts.
- Benefit, authorization, messaging, adverse-event, medication-error, and
  recall workflows need payer, evidence, appeal boundary, medication exposure,
  resident exposure, authorized representative, opt-out, FDA source, and review
  receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, FDA, AHRQ, CDC, DailyMed,
  RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, long-term care pharmacy system, EHR, eMAR,
  facility quality system, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any long-term care pharmacy, skilled
  nursing medication management, transition, benefit, authorization,
  adverse-event, messaging, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 147 Expansion"
    text = path.read_text() if path.exists() else "# Long-Term Care Pharmacy / Skilled Nursing / Transitions / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- SNF medication management: admission reconciliation, Part A/Part D boundaries,
  discharge handoff, MDS medication assessment, and PDPM/NTA medication
  evidence.
- Consultant pharmacist work: monthly MRR, irregularity follow-up,
  psychotropic gradual dose reduction, fall-risk review, and renal-dose
  monitoring.
- LTC medication operations: anticoagulants, antibiotics, opioid/bowel
  regimens, crush/formulation checks, emergency-box audits, and
  controlled-substance reconciliation.
- Finance, messaging, and safety: Part D transition fills, discharge coverage
  transitions, noncovered-drug authorization, adverse-drug events, medication
  errors, family notices, prescriber clarifications, and unit-dose recalls.

Representative Batch 147 action IDs:

{action_ids}

Primary Batch 147 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 147 added long-term care pharmacy, skilled nursing medication
management, transition-of-care, benefit, authorization, adverse-event, patient
messaging, and recall workflow actions. High-fit additions include SNF
admission reconciliation, Part A medication billing boundaries, discharge
handoffs, MDS medication assessment, PDPM/NTA evidence, resident medication
profiles, fall-risk reviews, renal-dose monitoring, consultant pharmacist MRR,
irregularity follow-up, psychotropic GDR, anticoagulant monitoring, antibiotic
stewardship, pain/opioid/bowel-regimen review, crush/formulation checks,
emergency-box audits, controlled-substance reconciliation, Part D transition
fills, SNF discharge coverage transitions, noncovered-drug authorization,
suspected adverse drug events, medication-error RCA, family medication-change
notices, prescriber clarifications, and unit-dose recalls.

Strategic finding:

Teleon should treat long-term care pharmacy as resident, facility, stay,
assessment, medication profile, consultant pharmacist, MRR, irregularity,
recommendation, high-risk medication, controlled-substance, Part A/Part D,
transition-fill, discharge coverage, adverse-event, medication-error, recall,
authorized-representative, opt-out, and pharmacist/nurse/prescriber review
receipt work. Agents need these receipts before summarizing, messaging,
reconciling, recommending, authorizing, billing, escalating, notifying, or
closing LTC and SNF medication workflows.

No packages were installed. No CMS, Medicare, FDA, AHRQ, CDC, DailyMed, RxNorm,
MedlinePlus, HealthCare.gov, HHS, Twilio, cloud, paid API, secret, browser,
container, long-term care pharmacy system, EHR, eMAR, facility quality system,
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
        "CMS nursing homes, SNF PPS and MDS technical information; Medicare skilled nursing facility care, Care Compare and Part D; AHRQ medication reconciliation; CDC medication safety; FDA drug safety, medication errors, MedWatch and recalls; DailyMed; RxNorm; MedlinePlus; HealthCare.gov prior authorization and appeals; HHS HIPAA; and Twilio messaging sources",
        "Skilled nursing medication management covering admission reconciliation, Part A/Part D boundaries, discharge handoffs, MDS medication assessment and PDPM/NTA evidence",
        "Consultant pharmacist, LTC medication operations, benefit, authorization, adverse-event, messaging and recall workflows covering MRR, irregularity follow-up, GDR, high-risk medication reviews, controlled substances, transition fills, medication errors and unit-dose recalls",
    ]
    state["batch_147"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_147"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 147 - Long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- SNF workflows need resident, stay, admission, discharge, MDS, PDPM,
  medication, payer, and pharmacist/nurse review receipts.
- Consultant pharmacist workflows need regimen, irregularity, recommendation,
  psychotropic, GDR, indication, contraindication, behavior-note, and
  prescriber response receipts.
- LTC medication operations need product label, route, lab, indication,
  anticoagulant, antibiotic, opioid, bowel-regimen, emergency-box, controlled
  substance, count, and pharmacist review receipts.
- Benefit, authorization, messaging, adverse-event, medication-error, and
  recall workflows need payer, evidence, appeal boundary, medication exposure,
  resident exposure, authorized representative, opt-out, FDA source, and review
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CMS, Medicare, FDA, AHRQ, CDC, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, long-term care pharmacy system, EHR, eMAR, facility quality
  system, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 147" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 147

Completed long-term care pharmacy, skilled nursing medication management,
transitions of care, benefits, authorization, adverse-event, patient messaging,
and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit long-term-care pharmacy, skilled nursing, transition, benefit,
authorization, adverse-event, messaging, and recall candidates:

- `skillednursing.admission_medication_reconciliation_packet`
- `skillednursing.discharge_medication_handoff_packet`
- `consultantpharmacist.monthly_medication_regimen_review_packet`
- `consultantpharmacist.gdr_psychotropic_review_packet`
- `ltcmedication.anticoagulant_monitoring_packet`
- `ltcmedication.crushing_alternative_formulation_packet`
- `ltcpharmacy.controlled_substance_reconciliation_packet`
- `ltcbenefits.part_d_transition_fill_packet`
- `ltcadverseevent.medication_error_root_cause_packet`
- `ltcrecall.unit_dose_cart_recall_packet`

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
