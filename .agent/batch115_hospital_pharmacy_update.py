#!/usr/bin/env python3
"""Append Batch 115 hospital pharmacy, ED pharmacy, perioperative pharmacy, med-rec, dispensing, benefits, authorization, and recall actions."""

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
BATCH = 115
SLICE = "hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows"
NEXT_SLICE = "ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows"

SOURCES = [
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "AHRQ Patient Safety Network", "Official AHRQ patient-safety context for medication reconciliation."),
    ("cdc.hospital_antibiotic_stewardship", "CDC Core Elements Of Hospital Antibiotic Stewardship Programs", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html", "CDC", "Official CDC context for hospital antibiotic stewardship programs."),
    ("cdc.sepsis_clinical_care", "CDC Sepsis Clinical Care", "https://www.cdc.gov/sepsis/hcp/clinical-care/index.html", "CDC", "Official CDC context for sepsis clinical care."),
    ("cdc.overdose_prevention", "CDC Overdose Prevention", "https://www.cdc.gov/overdose-prevention/", "CDC", "Official CDC context for overdose prevention."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("cms.emtala", "CMS Emergency Medical Treatment And Labor Act", "https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act", "CMS", "Official CMS context for EMTALA emergency-care requirements."),
    ("medicare.inpatient_hospital_care", "Medicare Inpatient Hospital Care", "https://www.medicare.gov/coverage/inpatient-hospital-care", "Medicare.gov", "Official Medicare context for inpatient hospital care coverage."),
    ("medicare.outpatient_hospital_services", "Medicare Outpatient Hospital Services", "https://www.medicare.gov/coverage/outpatient-hospital-services", "Medicare.gov", "Official Medicare context for outpatient hospital services coverage."),
    ("medicare.surgery", "Medicare Surgery Coverage", "https://www.medicare.gov/coverage/surgery", "Medicare.gov", "Official Medicare context for surgery coverage."),
    ("medicare.ambulatory_surgical_centers", "Medicare Ambulatory Surgical Centers", "https://www.medicare.gov/coverage/ambulatory-surgical-centers", "Medicare.gov", "Official Medicare context for ambulatory surgical center coverage."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare context for Part D drug coverage."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare context for Extra Help and drug costs."),
    ("medicaid.prescription_drugs", "Medicaid Prescription Drugs", "https://www.medicaid.gov/medicaid/prescription-drugs", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid prescription drugs."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("dea.controlled_substances", "DEA Controlled Substances Act", "https://www.dea.gov/drug-information/csa", "DEA", "Official DEA context for controlled-substance scheduling and boundary context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_hospital_ed_perioperative_medrec_dispensing_benefit_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_hospital_ed_perioperative_medrec_dispensing_benefit_authorization_or_recall_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_encounter_order_medication_dispensing_benefit_authorization_or_recall_scope_recorded",
            "clinical_pharmacist_privacy_time_critical_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_encounter_order_medication_dispensing_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_hospital_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_hospital_ed_perioperative_medrec_dispensing_benefit_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_hospital_ed_perioperative_medrec_dispensing_benefit_authorization_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_hospital_ed_surgery_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_hospital_ed_perioperative_medrec_dispensing_benefit_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_encounter_order_medication_dispensing_benefit_authorization_recall_ref",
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
    {"id": "hospitalpharmacy.admission_medication_history_packet", "name": "Hospital Admission Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare hospital admission medication histories with source confidence, patient/caregiver inputs, normalized drug identity, and receipt.", "problem": "Agents need source-backed admission histories before routing inpatient medication orders.", "receipts": ["patient_ref", "encounter_ref", "history_source_scope", "normalization_status", "decision"]},
    {"id": "hospitalpharmacy.antimicrobial_stewardship_review_packet", "name": "Hospital Antimicrobial Stewardship Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.hospital_antibiotic_stewardship", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route antimicrobial stewardship reviews with indication/source scope, culture context, de-escalation caveat, and receipt.", "problem": "Agents need antimicrobial stewardship and pharmacist-review receipts before routing inpatient antibiotic actions.", "receipts": ["patient_ref", "antimicrobial_ref", "indication_scope", "review_status", "decision"]},
    {"id": "hospitalpharmacy.renal_dose_adjustment_packet", "name": "Renal Dose Adjustment Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "cdc.medication_safety", "hhs.hipaa_privacy_rule"], "one": "Prepare renal-dose adjustment packets with medication/source scope, renal-function caveat, pharmacist review, and receipt.", "problem": "Agents need renal-function and medication-label receipts before routing dose adjustment decisions.", "receipts": ["patient_ref", "medication_ref", "renal_scope", "review_status", "decision"]},
    {"id": "hospitalpharmacy.therapeutic_drug_monitoring_packet", "name": "Therapeutic Drug Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "fda.medwatch", "hhs.hipaa_privacy_rule"], "one": "Track therapeutic drug monitoring with level/source scope, timing caveat, pharmacist review, and receipt.", "problem": "Agents need level-timing and review receipts before routing inpatient monitoring actions.", "receipts": ["patient_ref", "drug_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "hospitalpharmacy.high_alert_order_verification_packet", "name": "Hospital High-Alert Order Verification Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.medication_safety", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Verify high-alert inpatient orders with medication/source scope, independent check status, escalation path, and receipt.", "problem": "Agents need high-alert double-check receipts before routing inpatient order verification.", "receipts": ["patient_ref", "order_ref", "high_alert_scope", "double_check_status", "decision"]},
    {"id": "hospitalpharmacy.inpatient_drug_shortage_substitution_packet", "name": "Inpatient Drug Shortage Substitution Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.drug_shortages", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route inpatient shortage substitutions with product/source scope, alternative caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need shortage-source and reviewer receipts before routing inpatient substitution plans.", "receipts": ["patient_ref", "drug_ref", "shortage_status", "review_status", "decision"]},
    {"id": "edpharmacy.emergency_medication_order_packet", "name": "Emergency Medication Order Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.emtala", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route emergency medication orders with encounter/source scope, time-critical caveat, pharmacist review, and receipt.", "problem": "Agents need time-critical and order receipts before supporting ED medication actions.", "receipts": ["patient_ref", "ed_encounter_ref", "order_scope", "review_status", "decision"]},
    {"id": "edpharmacy.sepsis_antibiotic_time_critical_packet", "name": "Sepsis Antibiotic Time-Critical Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.sepsis_clinical_care", "cdc.hospital_antibiotic_stewardship", "dailymed.labels"], "one": "Coordinate sepsis antibiotic timing with source scope, antimicrobial choice caveat, stewardship follow-up, and receipt.", "problem": "Agents need sepsis timing and stewardship receipts before routing ED antibiotic tasks.", "receipts": ["patient_ref", "sepsis_ref", "antibiotic_scope", "timing_status", "decision"]},
    {"id": "edpharmacy.overdose_reversal_medication_packet", "name": "Overdose Reversal Medication Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.overdose_prevention", "dea.controlled_substances", "dailymed.labels"], "one": "Route overdose reversal medication packets with substance/source context, urgent caveat, administration record, and receipt.", "problem": "Agents need emergency and controlled-substance receipts before routing overdose reversal support.", "receipts": ["patient_ref", "overdose_ref", "medication_scope", "administration_status", "decision"]},
    {"id": "edpharmacy.emtala_transfer_medication_packet", "name": "EMTALA Transfer Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cms.emtala", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Prepare transfer medication packets with ED transfer source, active meds, last-dose timing, receiving-facility handoff, and receipt.", "problem": "Agents need transfer and med-rec receipts before routing ED handoffs.", "receipts": ["patient_ref", "transfer_ref", "active_med_scope", "handoff_status", "decision"]},
    {"id": "perioperativepharmacy.preop_anticoagulant_hold_packet", "name": "Preoperative Anticoagulant Hold Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.surgery", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route preop anticoagulant hold packets with procedure/source scope, medication caveat, prescriber/surgeon review, and receipt.", "problem": "Agents need procedure and reviewer receipts before routing perioperative anticoagulant instructions.", "receipts": ["patient_ref", "procedure_ref", "anticoagulant_scope", "review_status", "decision"]},
    {"id": "perioperativepharmacy.surgical_antibiotic_prophylaxis_packet", "name": "Surgical Antibiotic Prophylaxis Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.surgery", "cdc.hospital_antibiotic_stewardship", "dailymed.labels"], "one": "Prepare surgical antibiotic prophylaxis packets with procedure/source scope, timing caveat, stewardship review, and receipt.", "problem": "Agents need procedure, timing, and stewardship receipts before routing prophylaxis actions.", "receipts": ["patient_ref", "procedure_ref", "prophylaxis_scope", "timing_status", "decision"]},
    {"id": "perioperativepharmacy.anesthesia_medication_reconciliation_packet", "name": "Anesthesia Medication Reconciliation Packet", "cat": "data_validation", "score": 49, "sources": ["ahrq.medication_reconciliation", "medicare.surgery", "dailymed.labels"], "one": "Reconcile anesthesia medication context with home meds, perioperative meds, allergy/source scope, and receipt.", "problem": "Agents need medication reconciliation receipts before routing anesthesia medication summaries.", "receipts": ["patient_ref", "anesthesia_ref", "medication_scope", "allergy_status", "decision"]},
    {"id": "perioperativepharmacy.postop_pain_transition_packet", "name": "Postoperative Pain Transition Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.surgery", "dea.controlled_substances", "dailymed.labels"], "one": "Prepare postop pain transition packets with discharge medication scope, controlled-substance caveat, taper/follow-up owner, and receipt.", "problem": "Agents need pain-medication and controlled-substance receipts before routing postop transitions.", "receipts": ["patient_ref", "procedure_ref", "pain_medication_scope", "followup_owner_status", "decision"]},
    {"id": "medreconciliation.admission_med_rec_packet", "name": "Admission Medication Reconciliation Packet", "cat": "data_validation", "score": 50, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "nlm.rxnorm"], "one": "Reconcile admission medications with external history, current orders, normalized identity, discrepancy owner, and receipt.", "problem": "Agents need discrepancy receipts before routing inpatient admission med-rec tasks.", "receipts": ["patient_ref", "admission_ref", "discrepancy_scope", "owner_status", "decision"]},
    {"id": "medreconciliation.transfer_med_rec_packet", "name": "Transfer Medication Reconciliation Packet", "cat": "data_validation", "score": 49, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Reconcile transfer medications with sending/receiving unit scopes, active orders, last-dose timing, and receipt.", "problem": "Agents need transfer med-rec receipts before routing intra-hospital handoffs.", "receipts": ["patient_ref", "transfer_ref", "active_order_scope", "handoff_status", "decision"]},
    {"id": "medreconciliation.discharge_med_rec_packet", "name": "Discharge Medication Reconciliation Packet", "cat": "data_validation", "score": 50, "sources": ["ahrq.medication_reconciliation", "medicare.inpatient_hospital_care", "dailymed.labels"], "one": "Prepare discharge med-rec packets with stop/start/change list, counseling caveat, benefit follow-up, and receipt.", "problem": "Agents need discharge medication receipts before routing patient instructions or outpatient handoffs.", "receipts": ["patient_ref", "discharge_ref", "medication_change_scope", "counseling_status", "decision"]},
    {"id": "medreconciliation.best_possible_medication_history_packet", "name": "Best Possible Medication History Packet", "cat": "data_ingestion", "score": 49, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Assemble best possible medication histories with source confidence, patient/caregiver/pharmacy inputs, and receipt.", "problem": "Agents need source-confidence receipts before using external medication histories.", "receipts": ["patient_ref", "history_ref", "source_confidence_scope", "review_status", "decision"]},
    {"id": "inpatientdispensing.unit_dose_profile_dispense_packet", "name": "Inpatient Unit Dose Profile Dispense Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_security_rule"], "one": "Coordinate inpatient unit-dose profile dispensing with order/source scope, patient-bin match, exception routing, and receipt.", "problem": "Agents need patient/order/bin receipts before routing inpatient dispensing operations.", "receipts": ["patient_ref", "dispense_ref", "patient_bin_scope", "exception_status", "decision"]},
    {"id": "inpatientdispensing.adc_override_review_packet", "name": "Automated Dispensing Cabinet Override Review Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.medication_safety", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Review automated dispensing cabinet overrides with medication/source scope, override reason, pharmacist review, and receipt.", "problem": "Agents need override and reviewer receipts before closing ADC exception workflows.", "receipts": ["patient_ref", "override_ref", "medication_scope", "review_status", "decision"]},
    {"id": "inpatientdispensing.iv_batch_preparation_packet", "name": "Inpatient IV Batch Preparation Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "cdc.medication_safety", "hhs.hipaa_security_rule"], "one": "Track inpatient IV batch preparation with order/source scope, preparation/release boundary, and receipt.", "problem": "Agents need preparation and release receipts before routing IV batch dispensing.", "receipts": ["order_ref", "iv_batch_ref", "preparation_scope", "release_status", "decision"]},
    {"id": "hospitalbenefits.inpatient_part_a_drug_coverage_packet", "name": "Inpatient Part A Drug Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.inpatient_hospital_care", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Summarize inpatient Part A drug coverage context with admission/source scope, payer caveat, and receipt.", "problem": "Agents need inpatient coverage receipts before explaining hospital medication cost responsibility.", "receipts": ["patient_ref", "admission_ref", "coverage_scope", "payer_status", "decision"]},
    {"id": "hospitalbenefits.outpatient_part_b_drug_coverage_packet", "name": "Outpatient Part B Drug Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.outpatient_hospital_services", "medicare.ambulatory_surgical_centers", "medicare.part_d"], "one": "Prepare outpatient hospital drug coverage packets with site-of-care/source scope, Part B/Part D caveat, and receipt.", "problem": "Agents need site-of-care and payer receipts before routing outpatient hospital drug coverage questions.", "receipts": ["patient_ref", "site_of_care_ref", "drug_scope", "coverage_status", "decision"]},
    {"id": "hospitalauth.nonformulary_inpatient_exception_packet", "name": "Inpatient Nonformulary Exception Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "dailymed.labels"], "one": "Prepare inpatient nonformulary exception packets with medication/source scope, clinical evidence, formulary caveat, and receipt.", "problem": "Agents need exception and evidence receipts before routing inpatient nonformulary requests.", "receipts": ["patient_ref", "exception_ref", "medication_scope", "evidence_status", "decision"]},
    {"id": "hospitalrecall.inpatient_medication_recall_sweep_packet", "name": "Inpatient Medication Recall Sweep Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "twilio.messaging_compliance"], "one": "Run inpatient medication recall sweeps with product/source scope, affected patient/inventory match, pharmacist review, and receipt.", "problem": "Agents need recall and match receipts before notifying units or quarantining inpatient stock.", "receipts": ["facility_ref", "product_ref", "recall_scope", "quarantine_status", "decision"]},
]

QUARANTINE = [
    {"item": "Hospital pharmacy admission history, antimicrobial stewardship, renal dosing, therapeutic monitoring, high-alert verification, or shortage substitution completed without patient/encounter scope, source handles, pharmacist or prescriber review, and receipt", "url": URLS["ahrq.medication_reconciliation"], "reason": "Hospital pharmacy workflows directly affect inpatient orders, drug monitoring, stewardship, renal dosing, high-alert medications, and shortage alternatives.", "risk": "unsafe", "safe_alternative": "Use hospital admission medication history, antimicrobial stewardship, renal dose, therapeutic monitoring, high-alert verification, and shortage substitution packets."},
    {"item": "ED emergency medication, sepsis antibiotic, overdose reversal, or EMTALA transfer medication workflow completed without emergency context, time-critical boundary, source handles, pharmacist/clinician review, transfer handoff, and receipt", "url": URLS["cms.emtala"], "reason": "Emergency pharmacy workflows require rapid action but still need source, timing, transfer, medication, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use ED emergency order, sepsis antibiotic, overdose reversal, and EMTALA transfer medication packets."},
    {"item": "Perioperative anticoagulant hold, surgical antibiotic prophylaxis, anesthesia med-rec, or postoperative pain transition completed without procedure/source scope, medication caveat, surgeon/prescriber/pharmacist review, controlled-substance boundary, and receipt", "url": URLS["medicare.surgery"], "reason": "Perioperative workflows can affect bleeding, infection prevention, anesthesia safety, opioid transitions, and discharge handoffs.", "risk": "unsafe", "safe_alternative": "Use preop anticoagulant hold, surgical prophylaxis, anesthesia medication reconciliation, and postop pain transition packets."},
    {"item": "Medication reconciliation, unit-dose dispensing, ADC override, IV batch preparation, nonformulary exception, or hospital recall sweep completed without order/source scope, normalized drug identity, discrepancy owner, reviewer, custody, and receipt", "url": URLS["dailymed.labels"], "reason": "Hospital med-rec and dispensing workflows can create safety or chain-of-custody failures when order, medication, reviewer, or inventory evidence is missing.", "risk": "unsafe", "safe_alternative": "Use admission/transfer/discharge med-rec, best possible medication history, unit-dose, ADC override, IV batch, nonformulary exception, and recall sweep packets."},
    {"item": "Inpatient Part A, outpatient Part B, ambulatory surgery drug coverage, prior authorization, appeal, patient notice, or recall message completed without payer/source context, site-of-care, drug scope, financial consent, authorized recipient, opt-out, and receipt", "url": URLS["medicare.inpatient_hospital_care"], "reason": "Hospital pharmacy benefits and notices vary by admission status, site of care, payer, drug, inventory match, and authorized recipient.", "risk": "financial", "safe_alternative": "Use inpatient Part A coverage, outpatient Part B drug coverage, nonformulary exception, and inpatient recall sweep packets."},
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
    marker = "## Batch 115 - Hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for AHRQ medication reconciliation, CDC hospital antibiotic stewardship, sepsis, overdose prevention and medication safety, CMS EMTALA, Medicare inpatient/outpatient/surgery/ASC/Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, FDA shortages, recalls, MedWatch, Medication Guides, DailyMed, RxNorm, DEA controlled substances, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["hospital pharmacy admission stewardship renal dose monitoring high-alert and shortage workflow", "emergency department pharmacy emergency order sepsis overdose and transfer workflow", "perioperative pharmacy anticoagulant prophylaxis anesthesia med-rec and pain transition workflow", "hospital medication reconciliation admission transfer discharge and BPMH workflow", "inpatient dispensing unit-dose ADC IV batch benefits authorization and recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["hospital admission med-history endpoint", "ED sepsis antibiotic timing endpoint", "perioperative anticoagulant hold endpoint", "discharge medication reconciliation endpoint", "inpatient medication recall sweep endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["hospital antimicrobial stewardship worker", "ED transfer med-rec worker", "perioperative medication reconciliation worker", "ADC override review worker", "inpatient recall inventory sweep worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["hospital admission med-history reviewer", "ED time-critical medication reviewer", "perioperative medication safety reviewer", "discharge med-rec discrepancy reviewer", "hospital recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["hospital med-rec MCP tool", "ED pharmacy MCP tool", "perioperative pharmacy MCP tool", "inpatient dispensing MCP tool", "hospital recall MCP tool"])
    write_json(ROOT / "catalog" / "hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.hospital_emergency_perioperative_medication_reconciliation_dispensing_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md").write_text(f"""# Hospital Pharmacy, Emergency Department Pharmacy, Perioperative Pharmacy, Medication Reconciliation, Dispensing, Benefits, Authorization, And Recall Worker Actions

Batch 115 completed: `{NOW}`

This slice adds hospital admission medication histories, antimicrobial
stewardship review, renal-dose adjustment, therapeutic drug monitoring,
high-alert order verification, inpatient drug-shortage substitution, ED
emergency medication orders, sepsis antibiotic timing, overdose reversal
medication, EMTALA transfer medication handoff, preoperative anticoagulant
holds, surgical antibiotic prophylaxis, anesthesia medication reconciliation,
postoperative pain transition, admission/transfer/discharge medication
reconciliation, best possible medication history, inpatient unit-dose profile
dispensing, ADC override review, inpatient IV batch preparation, inpatient Part
A drug coverage, outpatient Part B drug coverage, inpatient nonformulary
exception, and inpatient medication recall sweeps.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Hospital pharmacy workflows need admission history, stewardship, renal dose,
  therapeutic monitoring, high-alert, shortage, pharmacist, and prescriber
  review receipts.
- ED pharmacy workflows need emergency, time-critical, overdose, EMTALA,
  transfer, last-dose, and handoff receipts.
- Perioperative workflows need procedure, anticoagulant, prophylaxis,
  anesthesia med-rec, pain transition, controlled-substance, surgeon/prescriber,
  and timing receipts.
- Medication reconciliation and dispensing workflows need source-confidence,
  normalized drug identity, discrepancy-owner, order, bin, ADC override, IV
  batch, custody, and reviewer receipts.
- Hospital benefits, authorization, and recall workflows need admission status,
  site of care, payer/source, drug/product, evidence, appeal, affected
  patient/inventory, authorized-recipient, opt-out, and message receipts.

## Honest Gaps

- No package was installed and no AHRQ, CDC, CMS, Medicare, Medicaid,
  HealthCare.gov, FDA, DailyMed, RxNorm, DEA, HHS, NIST, Twilio, cloud
  resource, paid API, secret, browser, container, hospital pharmacy system, ED
  system, surgery system, anesthesia system, eMAR, EHR, e-prescribing network,
  payer portal, authorization platform, dispensing cabinet, IV workflow system,
  inventory system, messaging platform, or production pharmacy system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any hospital, ED, perioperative,
  medication-reconciliation, dispensing, benefit, authorization, messaging,
  recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall.md"
    marker = "## Batch 115 Expansion"
    text = path.read_text() if path.exists() else "# Hospital / Emergency / Perioperative / Medication Reconciliation / Dispensing / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Hospital pharmacy: admission histories, stewardship, renal dosing,
  therapeutic monitoring, high-alert verification, and shortage substitution.
- ED pharmacy: emergency orders, sepsis antibiotic timing, overdose reversal,
  and EMTALA transfer medication handoff.
- Perioperative pharmacy: anticoagulant holds, antibiotic prophylaxis,
  anesthesia med-rec, and postoperative pain transitions.
- Medication reconciliation and dispensing: admission/transfer/discharge
  med-rec, BPMH, unit-dose dispensing, ADC override, and IV batch preparation.
- Benefits and recall: inpatient Part A, outpatient Part B, nonformulary
  exceptions, and inpatient recall sweeps.

Representative Batch 115 action IDs:

{action_ids}

Primary Batch 115 report:

```text
/home/username/code_projects/common-capability-actions/reports/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 115 added hospital pharmacy, emergency department pharmacy, perioperative
pharmacy, medication reconciliation, dispensing, benefits, prior authorization,
and recall workflow actions. High-fit additions include admission medication
histories, antimicrobial stewardship, renal dosing, therapeutic monitoring,
high-alert verification, shortage substitution, ED emergency medication orders,
sepsis antibiotics, overdose reversal, EMTALA transfer med-rec, perioperative
anticoagulant holds, surgical antibiotic prophylaxis, anesthesia med-rec,
postoperative pain transition, admission/transfer/discharge med-rec, best
possible medication history, unit-dose dispensing, ADC override review, IV
batch preparation, inpatient/outpatient coverage packets, nonformulary
exceptions, and inpatient recall sweeps.

Strategic finding:

Teleon should treat hospital pharmacy work as encounter, order, medication,
timing, source-confidence, discrepancy, stewardship, perioperative, dispensing,
coverage, authorization, recall, and pharmacist-review receipt work. Agents need
patient, encounter, order, medication, dose, history, transfer, procedure,
inventory, benefit, appeal, recall, source, review, and message receipts before
summarizing, dispensing, authorizing, escalating, notifying, or closing these
workflows.

No packages were installed. No AHRQ, CDC, CMS, Medicare, Medicaid,
HealthCare.gov, FDA, DailyMed, RxNorm, DEA, HHS, NIST, Twilio, cloud, paid API,
secret, browser, container, hospital pharmacy system, ED system, surgery
system, anesthesia system, eMAR, EHR, e-prescribing network, payer portal,
authorization platform, dispensing cabinet, IV workflow system, inventory
system, messaging platform, or production pharmacy system was used by this
batch.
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
        "AHRQ medication reconciliation, CDC stewardship/sepsis/overdose/medication safety, CMS EMTALA, Medicare inpatient/outpatient/surgery/ASC/Part D, Medicaid prescription drugs, HealthCare.gov prior authorization/appeals, FDA shortages/recalls/MedWatch/Medication Guides, DailyMed, RxNorm, DEA controlled substances, HHS HIPAA, NIST, and Twilio sources",
        "Hospital and ED workflows covering admission histories, stewardship, renal dosing, therapeutic monitoring, high-alert verification, shortage substitution, emergency orders, sepsis antibiotics, overdose reversal, and transfer medication handoffs",
        "Perioperative, med-rec, dispensing, benefits, authorization, and recall workflows covering anticoagulant holds, antibiotic prophylaxis, anesthesia med-rec, pain transitions, admission/transfer/discharge med-rec, BPMH, unit-dose, ADC override, IV batch, coverage, exceptions, and recall sweeps",
    ]
    state["batch_115"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_115"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 115 - Hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows"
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
- Added `catalog/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Hospital pharmacy workflows need admission history, stewardship, renal dose,
  therapeutic monitoring, high-alert, shortage, pharmacist, and prescriber
  review receipts.
- ED pharmacy workflows need emergency, time-critical, overdose, EMTALA,
  transfer, last-dose, and handoff receipts.
- Perioperative workflows need procedure, anticoagulant, prophylaxis,
  anesthesia med-rec, pain transition, controlled-substance, surgeon/prescriber,
  and timing receipts.
- Medication reconciliation and dispensing workflows need source-confidence,
  normalized drug identity, discrepancy-owner, order, bin, ADC override, IV
  batch, custody, and reviewer receipts.
- Hospital benefits, authorization, and recall workflows need admission status,
  site of care, payer/source, drug/product, evidence, appeal, affected
  patient/inventory, authorized-recipient, opt-out, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No AHRQ, CDC, CMS, Medicare, Medicaid, HealthCare.gov, FDA, DailyMed, RxNorm,
  DEA, HHS, NIST, Twilio, cloud resource, paid API, secret, browser, container,
  hospital pharmacy system, ED system, surgery system, anesthesia system, eMAR,
  EHR, e-prescribing network, payer portal, authorization platform, dispensing
  cabinet, IV workflow system, inventory system, messaging platform, or
  production pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 115" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 115

Completed hospital pharmacy, emergency department pharmacy, perioperative
pharmacy, medication reconciliation, dispensing, benefits, authorization, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md
```

New high-fit hospital, ED, perioperative, med-rec, dispensing, benefits,
authorization, and recall candidates:

- `hospitalpharmacy.admission_medication_history_packet`
- `hospitalpharmacy.antimicrobial_stewardship_review_packet`
- `hospitalpharmacy.high_alert_order_verification_packet`
- `edpharmacy.emergency_medication_order_packet`
- `edpharmacy.sepsis_antibiotic_time_critical_packet`
- `perioperativepharmacy.preop_anticoagulant_hold_packet`
- `medreconciliation.admission_med_rec_packet`
- `medreconciliation.discharge_med_rec_packet`
- `inpatientdispensing.adc_override_review_packet`
- `hospitalrecall.inpatient_medication_recall_sweep_packet`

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
