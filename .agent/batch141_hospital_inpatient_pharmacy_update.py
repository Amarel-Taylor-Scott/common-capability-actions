#!/usr/bin/env python3
"""Append Batch 141 hospital inpatient pharmacy, medication administration, sterile compounding, formulary, transition, benefit, authorization, adverse-event, patient messaging, and recall actions."""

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
BATCH = 141
SLICE = "hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.inpatient_hospital_care", "Medicare Inpatient Hospital Care", "https://www.medicare.gov/coverage/inpatient-hospital-care", "Medicare.gov", "Official Medicare inpatient hospital coverage context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
    ("ahrq.care_coordination", "AHRQ Care Coordination", "https://www.ahrq.gov/ncepcr/care/coordination.html", "Agency for Healthcare Research and Quality", "Official AHRQ care-coordination context."),
    ("ahrq.red_toolkit", "AHRQ Re-Engineered Discharge Toolkit", "https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html", "Agency for Healthcare Research and Quality", "Official AHRQ discharge toolkit context."),
    ("jointcommission.national_patient_safety_goals", "The Joint Commission National Patient Safety Goals", "https://www.jointcommission.org/standards/national-patient-safety-goals/", "The Joint Commission", "Official Joint Commission National Patient Safety Goals context."),
    ("ismp.high_alert_medications_acute_care", "ISMP High-Alert Medications In Acute Care Settings", "https://home.ecri.org/blogs/ismp-resources/high-alert-medications-in-acute-care-settings", "Institute for Safe Medication Practices / ECRI", "Primary ISMP/ECRI high-alert medication context for acute care settings."),
    ("usp.chapter_797", "USP General Chapter 797", "https://www.usp.org/compounding/general-chapter-797", "United States Pharmacopeia", "Official USP context for sterile compounding chapter 797."),
    ("usp.chapter_800", "USP General Chapter 800", "https://www.usp.org/compounding/general-chapter-800", "United States Pharmacopeia", "Official USP context for hazardous drug handling chapter 800."),
    ("fda.compounding", "FDA Human Drug Compounding", "https://www.fda.gov/drugs/human-drug-compounding", "FDA", "Official FDA human drug compounding context."),
    ("cdc.niosh_hazardous_drugs_2024", "NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings", "https://www.cdc.gov/niosh/docs/2025-103/default.html", "CDC / NIOSH", "Official current NIOSH hazardous drugs list context."),
    ("cdc.hospital_antibiotic_stewardship", "CDC Core Elements Of Hospital Antibiotic Stewardship Programs", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html", "CDC", "Official CDC hospital antibiotic stewardship context."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.dscsa", "FDA Drug Supply Chain Security Act", "https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies", "FDA", "Official FDA DSCSA law and policies context."),
    ("fda.ndc_directory", "FDA National Drug Code Directory", "https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm", "FDA", "Official FDA NDC Directory context."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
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
        "deterministic_first_path": "collect_hospital_inpatient_pharmacy_med_admin_sterile_compounding_formulary_transition_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_hospital_inpatient_pharmacy_med_admin_sterile_compounding_formulary_transition_benefit_authorization_adverse_event_message_or_recall_decision_to_inpatient_pharmacist_clinician_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_order_marevent_compounding_formulary_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_sterility_hazardous_drug_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + inpatient_patient_order_mar_compounding_formulary_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_hospital_inpatient_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_hospital_inpatient_pharmacy_med_admin_sterile_compounding_formulary_transition_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_hospital_inpatient_pharmacy_med_admin_sterile_compounding_formulary_transition_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_inpatient_patient_medication_administration_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_inpatient_pharmacy_med_admin_compounding_formulary_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "inpatient_patient_order_mar_compounding_formulary_benefit_authorization_message_recall_ref",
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
    {"id": "inpatientpharmacy.admission_medication_reconciliation_packet", "name": "Admission Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ahrq.medication_reconciliation", "medicare.inpatient_hospital_care", "hhs.hipaa_privacy_rule"], "one": "Prepare inpatient admission medication reconciliation with source scope, home-medication uncertainty flags, inpatient order handoff, and pharmacist review receipt.", "problem": "Agents need admission, home-medication, source, order-handoff, and reviewer receipts before routing inpatient medication reconciliation.", "receipts": ["patient_ref", "admission_ref", "home_medication_scope", "order_handoff_status", "review_status", "decision"]},
    {"id": "inpatientpharmacy.transfer_medication_handoff_packet", "name": "Inpatient Transfer Medication Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ahrq.care_coordination", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Route inpatient transfer medication handoffs with unit/source scope, active orders, held medications, receiving-team owner, and receipt.", "problem": "Agents need unit, active-order, held-medication, receiving-team, and privacy receipts before moving inpatient medication context.", "receipts": ["patient_ref", "transfer_ref", "active_order_scope", "receiving_team_owner", "decision"]},
    {"id": "inpatientpharmacy.discharge_medication_reconciliation_packet", "name": "Inpatient Discharge Medication Reconciliation Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["ahrq.red_toolkit", "ahrq.medication_reconciliation", "medicare.inpatient_hospital_care"], "one": "Prepare inpatient discharge medication reconciliation with continued/stopped/new medication scope, instructions, follow-up owner, and receipt.", "problem": "Agents need discharge medication-change, instruction, and follow-up receipts before closing inpatient transition workflows.", "receipts": ["patient_ref", "discharge_ref", "medication_change_scope", "instruction_status", "followup_owner", "decision"]},
    {"id": "inpatientpharmacy.renal_dose_review_packet", "name": "Inpatient Renal Dose Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "ahrq.medication_reconciliation"], "one": "Review inpatient renal dose packets with product/source scope, renal-function evidence, dose-change caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need product, renal-function, dose-change, and reviewer receipts before routing inpatient dose adjustments.", "receipts": ["patient_ref", "product_ref", "renal_function_scope", "dose_change_scope", "review_status", "decision"]},
    {"id": "inpatientpharmacy.therapeutic_drug_monitoring_followup_packet", "name": "Therapeutic Drug Monitoring Follow-Up Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_security_rule"], "one": "Coordinate therapeutic-drug-monitoring follow-up with product/source scope, level timing, toxicity caveat, lab owner, and receipt.", "problem": "Agents need product, level timing, toxicity, lab, and owner receipts before routing inpatient drug-monitoring tasks.", "receipts": ["patient_ref", "product_ref", "level_timing_scope", "monitoring_owner", "decision"]},
    {"id": "medicationadministration.barcode_admin_exception_packet", "name": "Barcode Medication Administration Exception Packet", "cat": "human_approval_review", "score": 50, "sources": ["jointcommission.national_patient_safety_goals", "ahrq.medication_reconciliation", "hhs.hipaa_security_rule"], "one": "Route barcode medication administration exceptions with MAR/source scope, patient-medication mismatch caveat, override reason, and review receipt.", "problem": "Agents need MAR, barcode, mismatch, override, and reviewer receipts before closing medication-administration exceptions.", "receipts": ["patient_ref", "mar_ref", "barcode_exception_scope", "override_reason", "review_status", "decision"]},
    {"id": "medicationadministration.high_alert_double_check_packet", "name": "High-Alert Double Check Packet", "cat": "human_approval_review", "score": 50, "sources": ["ismp.high_alert_medications_acute_care", "jointcommission.national_patient_safety_goals", "dailymed.labels"], "one": "Prepare high-alert double-check packets with product/source scope, dose/route/patient checks, independent verifier, and receipt.", "problem": "Agents need high-alert, dose, route, patient, and independent-check receipts before closing inpatient administration workflows.", "receipts": ["patient_ref", "product_ref", "dose_route_scope", "independent_verifier_status", "decision"]},
    {"id": "medicationadministration.missed_dose_variance_packet", "name": "Missed Dose Variance Packet", "cat": "human_approval_review", "score": 49, "sources": ["jointcommission.national_patient_safety_goals", "ahrq.care_coordination", "hhs.hipaa_privacy_rule"], "one": "Route missed-dose variance packets with MAR/source scope, reason, clinical-impact caveat, nurse/pharmacist review, and receipt.", "problem": "Agents need MAR, reason, impact, and reviewer receipts before routing missed-dose follow-up.", "receipts": ["patient_ref", "mar_ref", "missed_dose_scope", "impact_scope", "review_status", "decision"]},
    {"id": "medicationadministration.prn_indication_effectiveness_packet", "name": "PRN Indication Effectiveness Packet", "cat": "data_validation", "score": 48, "sources": ["jointcommission.national_patient_safety_goals", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Validate PRN medication administration with indication/source scope, effectiveness documentation, repeat-dose caveat, and receipt.", "problem": "Agents need indication, administration, effectiveness, and repeat-dose receipts before closing PRN MAR tasks.", "receipts": ["patient_ref", "mar_ref", "prn_indication_scope", "effectiveness_status", "decision"]},
    {"id": "smartpump.infusion_library_guardrail_packet", "name": "Smart Pump Infusion Library Guardrail Packet", "cat": "security_compliance", "score": 49, "sources": ["ismp.high_alert_medications_acute_care", "fda.medical_devices", "dailymed.labels"], "one": "Validate smart-pump guardrail packets with drug-library/source scope, dose-range caveat, pump profile, reviewer, and receipt.", "problem": "Agents need library, profile, dose-range, device, and reviewer receipts before routing smart-pump guardrail exceptions.", "receipts": ["patient_ref", "infusion_ref", "library_scope", "pump_profile", "review_status", "decision"]},
    {"id": "smartpump.infusion_rate_dose_exception_packet", "name": "Smart Pump Infusion Rate Dose Exception Packet", "cat": "human_approval_review", "score": 50, "sources": ["ismp.high_alert_medications_acute_care", "fda.medical_devices", "dailymed.labels"], "one": "Route infusion rate/dose exceptions with product/source scope, pump alert, clinical override reason, independent review, and receipt.", "problem": "Agents need infusion, alert, dose/rate, override, and independent-review receipts before closing pump exception workflows.", "receipts": ["patient_ref", "infusion_ref", "dose_rate_scope", "override_reason", "review_status", "decision"]},
    {"id": "sterilecompounding.usp797_batch_record_packet", "name": "USP 797 Batch Record Packet", "cat": "security_compliance", "score": 50, "sources": ["usp.chapter_797", "fda.compounding", "hhs.hipaa_security_rule"], "one": "Prepare USP 797 sterile-compounding batch records with preparation/source scope, personnel, lot, environment, and pharmacist verification receipt.", "problem": "Agents need preparation, lot, environment, personnel, sterility, and pharmacist receipts before closing sterile-compounding records.", "receipts": ["compound_ref", "preparation_scope", "lot_scope", "environment_scope", "verification_status", "decision"]},
    {"id": "sterilecompounding.beyond_use_date_assignment_packet", "name": "Sterile Compounding Beyond-Use Date Assignment Packet", "cat": "data_validation", "score": 49, "sources": ["usp.chapter_797", "fda.compounding", "dailymed.labels"], "one": "Validate sterile-compounding beyond-use dates with preparation/source scope, storage condition, stability caveat, pharmacist review, and receipt.", "problem": "Agents need BUD, storage, preparation, and review receipts before routing compounded sterile preparation labels.", "receipts": ["compound_ref", "bud_scope", "storage_condition", "review_status", "decision"]},
    {"id": "sterilecompounding.environmental_monitoring_excursion_packet", "name": "Environmental Monitoring Excursion Packet", "cat": "human_approval_review", "score": 49, "sources": ["usp.chapter_797", "fda.compounding", "hhs.hipaa_security_rule"], "one": "Route sterile-compounding environmental excursions with room/source scope, excursion evidence, quarantine decision, owner, and receipt.", "problem": "Agents need room, excursion, quarantine, and owner receipts before routing sterile-compounding remediation tasks.", "receipts": ["room_ref", "excursion_scope", "quarantine_status", "owner_status", "decision"]},
    {"id": "sterilecompounding.hazardous_drug_handling_packet", "name": "Hazardous Drug Handling Packet", "cat": "security_compliance", "score": 50, "sources": ["usp.chapter_800", "cdc.niosh_hazardous_drugs_2024", "hhs.hipaa_security_rule"], "one": "Prepare hazardous-drug handling packets with drug/source scope, containment and PPE caveats, exposure boundary, reviewer, and receipt.", "problem": "Agents need hazardous-drug, containment, PPE, exposure, and reviewer receipts before routing inpatient hazardous-drug work.", "receipts": ["drug_ref", "hazardous_drug_scope", "containment_scope", "ppe_scope", "review_status", "decision"]},
    {"id": "ivroom.aseptic_technique_observation_packet", "name": "Aseptic Technique Observation Packet", "cat": "human_approval_review", "score": 48, "sources": ["usp.chapter_797", "fda.compounding", "jointcommission.national_patient_safety_goals"], "one": "Route aseptic-technique observations with personnel/source scope, observation finding, retraining owner, and receipt.", "problem": "Agents need personnel, observation, remediation, and owner receipts before closing aseptic-technique quality tasks.", "receipts": ["personnel_ref", "observation_scope", "finding_status", "retraining_owner", "decision"]},
    {"id": "hospitalformulary.nonformulary_request_packet", "name": "Hospital Nonformulary Request Packet", "cat": "finance_accounting", "score": 49, "sources": ["dailymed.labels", "medicare.inpatient_hospital_care", "hhs.hipaa_privacy_rule"], "one": "Prepare hospital nonformulary requests with medication/source scope, indication, formulary alternatives, payer caveat, and receipt.", "problem": "Agents need indication, formulary-alternative, payer, and reviewer receipts before routing nonformulary inpatient requests.", "receipts": ["patient_ref", "medication_ref", "indication_scope", "alternative_scope", "review_status", "decision"]},
    {"id": "hospitalformulary.therapeutic_interchange_packet", "name": "Hospital Therapeutic Interchange Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "ahrq.medication_reconciliation"], "one": "Route hospital therapeutic interchange packets with product/source scope, equivalence caveat, contraindication screen, and pharmacist review receipt.", "problem": "Agents need product, equivalence, contraindication, and reviewer receipts before routing therapeutic interchanges.", "receipts": ["patient_ref", "original_product_ref", "interchange_scope", "contraindication_scope", "review_status", "decision"]},
    {"id": "hospitalformulary.drug_shortage_substitution_packet", "name": "Hospital Drug Shortage Substitution Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["fda.drug_shortages", "dailymed.labels", "cdc.hospital_antibiotic_stewardship"], "one": "Coordinate inpatient drug-shortage substitutions with shortage/source scope, alternative, affected patients, communication owner, and receipt.", "problem": "Agents need shortage, alternative, affected-patient, stewardship, and communication receipts before routing inpatient substitutions.", "receipts": ["shortage_ref", "product_ref", "alternative_scope", "affected_patient_scope", "owner_status", "decision"]},
    {"id": "inpatientbenefits.inpatient_drug_coverage_packet", "name": "Inpatient Drug Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.inpatient_hospital_care", "medicare.part_d", "healthcaregov.prior_authorization"], "one": "Prepare inpatient drug coverage packets with benefit/source scope, inpatient versus outpatient caveat, cost/appeal boundary, and receipt.", "problem": "Agents need benefit, setting, payer, cost, and appeal receipts before explaining inpatient medication coverage.", "receipts": ["patient_ref", "coverage_ref", "drug_scope", "setting_scope", "decision"]},
    {"id": "inpatientauth.specialty_inpatient_medication_authorization_packet", "name": "Specialty Inpatient Medication Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medicare.inpatient_hospital_care"], "one": "Prepare specialty inpatient medication authorization packets with drug/source scope, indication evidence, payer caveat, pharmacist review, and receipt.", "problem": "Agents need drug, indication, evidence, payer, and reviewer receipts before routing specialty inpatient authorizations.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "review_status", "decision"]},
    {"id": "inpatientadverseevent.medication_administration_event_packet", "name": "Medication Administration Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "jointcommission.national_patient_safety_goals", "dailymed.labels"], "one": "Route inpatient medication administration events with MAR/source scope, product, severity, disclosure boundary, FDA context, and review receipt.", "problem": "Agents need MAR, product, event, severity, disclosure, and reviewer receipts before routing medication-administration safety events.", "receipts": ["patient_ref", "mar_ref", "product_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "inpatientmessaging.discharge_medication_instruction_packet", "name": "Discharge Medication Instruction Message Packet", "cat": "notification_alerting", "score": 49, "sources": ["ahrq.red_toolkit", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare discharge medication instruction messages with medication-change/source scope, authorized recipient, no-sensitive-content rule, opt-out, and receipt.", "problem": "Agents need instruction, recipient, privacy, and opt-out receipts before sending inpatient discharge medication messages.", "receipts": ["patient_ref", "discharge_ref", "message_scope", "authorized_recipient", "opt_out_status", "decision"]},
    {"id": "inpatientrecall.bedside_medication_device_recall_notice_packet", "name": "Bedside Medication Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare bedside medication/device recall notices with product/device source scope, inpatient exposure match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, inpatient exposure, recipient, and opt-out receipts before sending inpatient recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "exposure_match_status", "message_status", "decision"]},
    {"id": "inpatienttrace.dscsa_lot_product_verification_packet", "name": "DSCSA Lot Product Verification Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.dscsa", "fda.ndc_directory", "dailymed.labels"], "one": "Validate inpatient product traceability with DSCSA/source scope, NDC and lot evidence, quarantine decision, and receipt.", "problem": "Agents need DSCSA, NDC, lot, quarantine, and product receipts before routing inpatient product-traceability exceptions.", "receipts": ["product_ref", "ndc_ref", "lot_scope", "traceability_status", "quarantine_status", "decision"]},
]

QUARANTINE = [
    {"item": "Admission, transfer, discharge, renal-dose, or therapeutic drug monitoring workflow completed without source/order/lab/transition/reviewer receipt", "url": URLS["ahrq.medication_reconciliation"], "reason": "Inpatient pharmacy reconciliation and monitoring workflows can create medication errors when source, order, lab, transition, and reviewer scopes are unclear.", "risk": "unsafe", "safe_alternative": "Use admission reconciliation, transfer handoff, discharge reconciliation, renal dose review, and therapeutic drug monitoring packets."},
    {"item": "Medication administration, barcode exception, high-alert double check, missed dose, PRN effectiveness, or smart-pump exception completed without MAR/product/dose/route/device/override/reviewer receipt", "url": URLS["jointcommission.national_patient_safety_goals"], "reason": "Medication administration and smart-pump workflows require patient, medication, dose, route, device, override, and independent review boundaries.", "risk": "unsafe", "safe_alternative": "Use barcode exception, high-alert double check, missed dose variance, PRN effectiveness, pump guardrail, and infusion exception packets."},
    {"item": "Sterile compounding, beyond-use date, environmental excursion, hazardous-drug handling, or aseptic observation completed without USP/source/lot/environment/PPE/quarantine/pharmacist receipt", "url": URLS["usp.chapter_797"], "reason": "Sterile compounding and hazardous-drug work requires sterility, environmental, lot, containment, PPE, quarantine, and pharmacist verification receipts.", "risk": "unsafe", "safe_alternative": "Use USP 797 batch record, beyond-use date, environmental excursion, hazardous-drug handling, and aseptic observation packets."},
    {"item": "Nonformulary request, therapeutic interchange, shortage substitution, inpatient coverage, or inpatient authorization completed without product/source/alternative/payer/evidence/reviewer receipt", "url": URLS["fda.drug_shortages"], "reason": "Inpatient formulary, shortage, benefit, and authorization workflows can create clinical or financial risk when product, alternative, payer, and evidence scopes are unclear.", "risk": "financial", "safe_alternative": "Use nonformulary request, therapeutic interchange, shortage substitution, coverage, and specialty authorization packets."},
    {"item": "Medication administration adverse event, discharge message, recall, device recall, or product traceability notice completed without FDA/source/product/device/lot/exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Inpatient safety notices and product traceability workflows require FDA source, product/device/lot matching, exposure matching, authorized messaging, and review receipts.", "risk": "unsafe", "safe_alternative": "Use medication administration event, discharge instruction message, bedside recall notice, and DSCSA lot product verification packets."},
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
    marker = "## Batch 141 - Hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare inpatient hospital care and Part D; AHRQ medication reconciliation, care coordination and RED discharge toolkit; Joint Commission National Patient Safety Goals; ISMP/ECRI acute-care high-alert medications; USP chapters 797 and 800; FDA compounding, drug shortages, DSCSA, NDC Directory, Medication Guides, MedWatch, recalls and medical devices; current NIOSH hazardous-drug list; CDC hospital antibiotic stewardship; DailyMed; RxNorm; MedlinePlus drug information; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "hospital inpatient medication reconciliation transfer discharge renal dose and TDM workflow",
        "inpatient MAR barcode high-alert missed dose PRN and smart-pump exception workflow",
        "sterile compounding USP 797 USP 800 hazardous drug and environmental monitoring workflow",
        "hospital formulary shortage benefit authorization adverse-event messaging recall and DSCSA workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "inpatient medication reconciliation endpoint",
        "MAR exception review endpoint",
        "sterile compounding batch record endpoint",
        "drug shortage formulary substitution endpoint",
        "inpatient recall traceability endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "inpatient medication reconciliation worker",
        "MAR barcode smart-pump exception worker",
        "sterile compounding environmental monitoring worker",
        "formulary drug shortage substitution worker",
        "inpatient adverse-event recall DSCSA worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "inpatient medication reconciliation reviewer",
        "MAR high-alert exception reviewer",
        "sterile compounding receipt reviewer",
        "formulary shortage authorization reviewer",
        "inpatient recall traceability reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "hospital inpatient pharmacy MCP tool",
        "medication administration record MCP tool",
        "sterile compounding MCP tool",
        "hospital formulary MCP tool",
        "inpatient recall DSCSA MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.hospital_inpatient_pharmacy_medication_administration_sterile_compounding_formulary_transitions_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Hospital Inpatient Pharmacy, Medication Administration, Sterile Compounding, Formulary, Transitions, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 141 completed: `{NOW}`

This slice adds inpatient admission, transfer, discharge, renal-dose, and
therapeutic-drug-monitoring workflows; medication administration barcode
exceptions, high-alert double checks, missed-dose variances, PRN effectiveness
documentation, smart-pump library guardrails, and infusion rate/dose
exceptions; sterile-compounding USP 797 batch records, beyond-use date
assignment, environmental monitoring excursions, hazardous-drug handling, and
aseptic-technique observations; hospital nonformulary requests, therapeutic
interchanges, drug-shortage substitutions, inpatient drug coverage,
authorization, medication-administration adverse events, discharge medication
messages, bedside drug/device recalls, and DSCSA lot/product verification.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Inpatient pharmacy workflows need admission, transfer, discharge, active
  order, home medication, renal/lab, TDM, prescriber, pharmacist, and transition
  receipts.
- Medication administration workflows need MAR, barcode, high-alert,
  dose/route/time, independent verification, missed-dose, PRN effectiveness,
  pump-library, device, override, and reviewer receipts.
- Sterile compounding workflows need USP, preparation, lot, beyond-use date,
  environmental, quarantine, hazardous-drug, containment, PPE, personnel, and
  pharmacist-verification receipts.
- Formulary, benefit, authorization, adverse-event, message, recall, and DSCSA
  workflows need product, alternative, shortage, payer, evidence, FDA source,
  lot, exposure-match, authorized-recipient, opt-out, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, AHRQ, Joint Commission, ISMP/ECRI,
  USP, FDA, CDC/NIOSH, DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS,
  Twilio, cloud resource, paid API, secret, browser, container, inpatient EHR,
  hospital pharmacy system, MAR/eMAR system, smart pump, IV room system,
  compounding platform, dispensing cabinet, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any hospital inpatient pharmacy,
  medication administration, sterile compounding, formulary, transition,
  benefit, authorization, adverse-event, patient messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 141 Expansion"
    text = path.read_text() if path.exists() else "# Hospital Inpatient Pharmacy / Medication Administration / Sterile Compounding / Formulary / Transitions / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Inpatient medication reconciliation and monitoring: admission, transfer,
  discharge, renal dosing, and therapeutic drug monitoring.
- Medication administration: barcode exceptions, high-alert double checks,
  missed-dose variances, PRN effectiveness, smart-pump library guardrails, and
  infusion rate/dose exceptions.
- Sterile compounding and IV room controls: USP 797 batch records, beyond-use
  dates, environmental excursions, hazardous-drug handling, and aseptic
  observation.
- Formulary, benefit, authorization, and safety: nonformulary requests,
  therapeutic interchange, shortage substitution, inpatient coverage,
  authorizations, adverse events, patient messages, recalls, and DSCSA lot
  verification.

Representative Batch 141 action IDs:

{action_ids}

Primary Batch 141 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 141 added hospital inpatient pharmacy, medication administration,
sterile compounding, formulary, transition, benefit, authorization,
adverse-event, patient messaging, and recall workflow actions. High-fit
additions include admission, transfer, discharge, renal-dose, TDM, barcode
exception, high-alert double check, missed-dose variance, PRN effectiveness,
smart-pump guardrail, infusion exception, USP 797 batch record, beyond-use
date, environmental monitoring excursion, hazardous-drug handling, aseptic
observation, nonformulary request, therapeutic interchange, shortage
substitution, inpatient coverage, authorization, medication-administration
event, discharge message, bedside recall, and DSCSA lot/product verification.

Strategic finding:

Teleon should treat inpatient pharmacy as admission, transfer, discharge,
MAR/eMAR, barcode, high-alert, pump, sterile compounding, hazardous-drug,
formulary, shortage, benefit, authorization, adverse-event, message, recall,
lot, traceability, exposure-match, authorized-recipient, opt-out, and
pharmacist/clinician-review receipt work. Agents need these receipts before
summarizing, messaging, authorizing, dispensing, administering, compounding,
substituting, notifying, or closing inpatient medication workflows.

No packages were installed. No Medicare, AHRQ, Joint Commission, ISMP/ECRI,
USP, FDA, CDC/NIOSH, DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS,
Twilio, cloud, paid API, secret, browser, container, inpatient EHR, hospital
pharmacy system, MAR/eMAR system, smart pump, IV room system, compounding
platform, dispensing cabinet, payer portal, authorization platform, messaging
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
        "Medicare inpatient hospital care and Part D; AHRQ medication reconciliation, care coordination and RED discharge toolkit; Joint Commission National Patient Safety Goals; ISMP/ECRI acute-care high-alert medications; USP chapters 797 and 800; FDA compounding, drug shortages, DSCSA, NDC Directory, Medication Guides, MedWatch, recalls and devices; current NIOSH hazardous-drug list; CDC hospital antibiotic stewardship; DailyMed; RxNorm; MedlinePlus drug information; HealthCare.gov prior authorization; HHS HIPAA; and Twilio sources",
        "Hospital inpatient pharmacy workflows covering admission, transfer, discharge, renal-dose review, therapeutic drug monitoring, MAR/eMAR barcode exceptions, high-alert checks, missed-dose variances, PRN effectiveness and smart-pump exceptions",
        "Hospital sterile compounding, formulary, transition, benefit, authorization, adverse-event, message, recall and traceability workflows covering USP 797/800, beyond-use dates, environmental excursions, hazardous-drug handling, nonformulary requests, therapeutic interchange, shortages, DSCSA, recalls and patient messaging",
    ]
    state["batch_141"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_141"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 141 - Hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Inpatient pharmacy workflows need admission, transfer, discharge, active
  order, home medication, renal/lab, TDM, prescriber, pharmacist, and transition
  receipts.
- Medication administration workflows need MAR, barcode, high-alert,
  dose/route/time, independent verification, missed-dose, PRN effectiveness,
  pump-library, device, override, and reviewer receipts.
- Sterile compounding workflows need USP, preparation, lot, beyond-use date,
  environmental, quarantine, hazardous-drug, containment, PPE, personnel, and
  pharmacist-verification receipts.
- Formulary, benefit, authorization, adverse-event, message, recall, and DSCSA
  workflows need product, alternative, shortage, payer, evidence, FDA source,
  lot, exposure-match, authorized-recipient, opt-out, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, AHRQ, Joint Commission, ISMP/ECRI, USP, FDA, CDC/NIOSH,
  DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, inpatient EHR, hospital pharmacy
  system, MAR/eMAR system, smart pump, IV room system, compounding platform,
  dispensing cabinet, payer portal, authorization platform, messaging platform,
  or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 141" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 141

Completed hospital inpatient pharmacy, medication administration records,
sterile compounding, formulary, transitions, benefits, authorization,
adverse-event, patient messaging, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit hospital inpatient pharmacy, medication administration, sterile
compounding, formulary, transition, benefit, authorization, adverse-event,
patient messaging, and recall candidates:

- `inpatientpharmacy.admission_medication_reconciliation_packet`
- `inpatientpharmacy.discharge_medication_reconciliation_packet`
- `medicationadministration.barcode_admin_exception_packet`
- `medicationadministration.high_alert_double_check_packet`
- `smartpump.infusion_rate_dose_exception_packet`
- `sterilecompounding.usp797_batch_record_packet`
- `sterilecompounding.hazardous_drug_handling_packet`
- `hospitalformulary.drug_shortage_substitution_packet`
- `inpatientadverseevent.medication_administration_event_packet`
- `inpatienttrace.dscsa_lot_product_verification_packet`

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
