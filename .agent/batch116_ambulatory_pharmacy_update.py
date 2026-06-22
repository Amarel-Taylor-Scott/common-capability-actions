#!/usr/bin/env python3
"""Append Batch 116 ambulatory pharmacy, primary care, transitions, remote monitoring, benefits, authorization, and recall actions."""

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
BATCH = 116
SLICE = "ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows"
NEXT_SLICE = "community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows"

SOURCES = [
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "AHRQ Patient Safety Network", "Official AHRQ patient-safety context for medication reconciliation."),
    ("ahrq.red_toolkit", "AHRQ Re-Engineered Discharge Toolkit", "https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html", "AHRQ", "Official AHRQ context for discharge and post-discharge transitions."),
    ("cdc.outpatient_antibiotic_stewardship", "CDC Core Elements Of Outpatient Antibiotic Stewardship", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html", "CDC", "Official CDC context for outpatient antibiotic stewardship."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("cdc.immunization_schedules", "CDC Immunization Schedules", "https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html", "CDC", "Official CDC context for child/adolescent and adult immunization schedules."),
    ("fda.digital_health_center", "FDA Digital Health Center Of Excellence", "https://www.fda.gov/medical-devices/digital-health-center-excellence", "FDA", "Official FDA context for digital health technologies."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medicare.chronic_care_management", "Medicare Chronic Care Management Services", "https://www.medicare.gov/coverage/chronic-care-management-services", "Medicare.gov", "Official Medicare context for chronic care management services."),
    ("medicare.telehealth", "Medicare Telehealth", "https://www.medicare.gov/coverage/telehealth", "Medicare.gov", "Official Medicare context for telehealth services."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare context for Part D drug coverage."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare context for Extra Help and drug costs."),
    ("medicaid.prescription_drugs", "Medicaid Prescription Drugs", "https://www.medicaid.gov/medicaid/prescription-drugs", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid prescription drugs."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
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
        "deterministic_first_path": str(spec.get("det", "collect_ambulatory_primarycare_transition_remote_monitoring_benefit_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_ambulatory_primarycare_transition_remote_monitoring_benefit_authorization_or_recall_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_encounter_medication_monitoring_benefit_authorization_or_recall_scope_recorded",
            "clinical_pharmacist_privacy_financial_remote_monitoring_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_encounter_medication_monitoring_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_ambulatory_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_ambulatory_primarycare_transition_remote_monitoring_benefit_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_ambulatory_primarycare_transition_remote_monitoring_benefit_authorization_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_clinic_medication_monitoring_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_ambulatory_primarycare_transition_remote_monitoring_benefit_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_encounter_medication_monitoring_benefit_authorization_recall_ref",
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
    {"id": "ambulatorypharmacy.clinic_medication_review_packet", "name": "Ambulatory Clinic Medication Review Packet", "cat": "healthcare_admin", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Prepare ambulatory clinic medication reviews with active list, indication/source scope, pharmacist findings, and receipt.", "problem": "Agents need source-backed medication-review receipts before routing clinic medication recommendations.", "receipts": ["patient_ref", "clinic_encounter_ref", "medication_scope", "pharmacist_review_status", "decision"]},
    {"id": "ambulatorypharmacy.collaborative_practice_protocol_packet", "name": "Collaborative Practice Protocol Packet", "cat": "legal_ops", "score": 49, "sources": ["medicare.chronic_care_management", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route collaborative-practice protocol actions with medication/source scope, protocol boundary, prescriber oversight, and receipt.", "problem": "Agents need protocol and prescriber-oversight receipts before routing pharmacist-managed medication changes.", "receipts": ["patient_ref", "protocol_ref", "medication_scope", "oversight_status", "decision"]},
    {"id": "ambulatorypharmacy.outpatient_antibiotic_stewardship_packet", "name": "Outpatient Antibiotic Stewardship Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.outpatient_antibiotic_stewardship", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review outpatient antibiotic decisions with indication/source scope, stewardship caveat, follow-up owner, and receipt.", "problem": "Agents need stewardship and follow-up receipts before routing outpatient antibiotic recommendations.", "receipts": ["patient_ref", "antibiotic_ref", "indication_scope", "review_status", "decision"]},
    {"id": "ambulatorypharmacy.lab_followup_medication_packet", "name": "Ambulatory Lab Follow-Up Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "cdc.medication_safety", "hhs.hipaa_privacy_rule"], "one": "Route lab-follow-up medication packets with result/source scope, medication caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need lab and medication receipts before routing clinic dose or monitoring follow-up.", "receipts": ["patient_ref", "lab_ref", "medication_scope", "review_status", "decision"]},
    {"id": "ambulatorypharmacy.immunization_medication_screening_packet", "name": "Immunization Medication Screening Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.immunization_schedules", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Screen medication and immunization context with schedule/source scope, contraindication caveat, consent, and receipt.", "problem": "Agents need medication and immunization receipts before routing vaccine or medication-screening tasks.", "receipts": ["patient_ref", "screening_ref", "schedule_scope", "consent_status", "decision"]},
    {"id": "primarycarepharmacy.chronic_care_management_medication_packet", "name": "Chronic Care Management Medication Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medicare.chronic_care_management", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate chronic-care medication management with care-plan/source scope, patient consent, pharmacist follow-up, and receipt.", "problem": "Agents need chronic-care and consent receipts before routing medication-management follow-up.", "receipts": ["patient_ref", "care_plan_ref", "medication_scope", "consent_status", "decision"]},
    {"id": "primarycarepharmacy.diabetes_medication_followup_packet", "name": "Diabetes Medication Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.chronic_care_management", "dailymed.labels", "cdc.medication_safety"], "one": "Prepare diabetes medication follow-up with medication/source scope, monitoring caveat, pharmacist review, and receipt.", "problem": "Agents need diabetes medication and monitoring receipts before routing follow-up tasks.", "receipts": ["patient_ref", "condition_ref", "medication_scope", "monitoring_status", "decision"]},
    {"id": "primarycarepharmacy.hypertension_medication_followup_packet", "name": "Hypertension Medication Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.chronic_care_management", "dailymed.labels", "cdc.medication_safety"], "one": "Route hypertension medication follow-up with home/clinic reading source, medication scope, review caveat, and receipt.", "problem": "Agents need reading and medication receipts before routing hypertension follow-up.", "receipts": ["patient_ref", "reading_ref", "medication_scope", "review_status", "decision"]},
    {"id": "primarycarepharmacy.polypharmacy_deprescribing_packet", "name": "Primary Care Polypharmacy Deprescribing Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.medication_safety", "dailymed.labels", "ahrq.medication_reconciliation"], "one": "Route deprescribing packets with medication list/source scope, risk-benefit caveat, prescriber review, and receipt.", "problem": "Agents need list, risk, and prescriber receipts before routing deprescribing support.", "receipts": ["patient_ref", "medication_list_ref", "deprescribing_scope", "review_status", "decision"]},
    {"id": "primarycarepharmacy.adherence_care_plan_packet", "name": "Primary Care Adherence Care Plan Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.chronic_care_management", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare adherence care plans with patient-stated barrier, medication scope, authorized message boundary, and receipt.", "problem": "Agents need adherence and messaging receipts before outreach or prescriber handoff.", "receipts": ["patient_ref", "barrier_ref", "care_plan_scope", "message_status", "decision"]},
    {"id": "transitionpharmacy.post_discharge_med_rec_packet", "name": "Post-Discharge Medication Reconciliation Packet", "cat": "data_validation", "score": 50, "sources": ["ahrq.red_toolkit", "ahrq.medication_reconciliation", "dailymed.labels"], "one": "Reconcile post-discharge medications with discharge list, home list, pharmacy fill context, discrepancy owner, and receipt.", "problem": "Agents need discharge discrepancy receipts before routing transition-of-care follow-up.", "receipts": ["patient_ref", "discharge_ref", "discrepancy_scope", "owner_status", "decision"]},
    {"id": "transitionpharmacy.discharge_followup_call_medication_packet", "name": "Discharge Follow-Up Call Medication Packet", "cat": "notification_alerting", "score": 49, "sources": ["ahrq.red_toolkit", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare discharge follow-up calls with medication-question scope, authorized recipient, no-sensitive-content boundary, and receipt.", "problem": "Agents need follow-up and message receipts before contacting patients after discharge.", "receipts": ["patient_ref", "discharge_ref", "authorized_recipient", "message_status", "decision"]},
    {"id": "transitionpharmacy.ed_to_primarycare_medication_packet", "name": "ED To Primary Care Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate ED-to-primary-care medication handoffs with active changes, last-dose timing, follow-up owner, and receipt.", "problem": "Agents need ED medication handoff receipts before routing clinic follow-up.", "receipts": ["patient_ref", "ed_ref", "medication_change_scope", "handoff_status", "decision"]},
    {"id": "transitionpharmacy.referral_prescription_handoff_packet", "name": "Referral Prescription Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ahrq.medication_reconciliation", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route referral prescription handoffs with medication/source scope, specialist/primary-care owner, and receipt.", "problem": "Agents need referral and owner receipts before routing prescription handoffs.", "receipts": ["patient_ref", "referral_ref", "prescription_scope", "owner_status", "decision"]},
    {"id": "remotemonitoring.bp_medication_alert_packet", "name": "Blood Pressure Medication Alert Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.digital_health_center", "medicare.telehealth", "dailymed.labels"], "one": "Route remote blood-pressure medication alerts with device/source scope, threshold caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need device and threshold receipts before routing BP medication alerts.", "receipts": ["patient_ref", "device_ref", "reading_scope", "review_status", "decision"]},
    {"id": "remotemonitoring.glucose_medication_alert_packet", "name": "Glucose Medication Alert Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.digital_health_center", "medicare.telehealth", "dailymed.labels"], "one": "Route remote glucose medication alerts with device/source scope, threshold caveat, medication context, and receipt.", "problem": "Agents need remote glucose and medication receipts before escalating therapy follow-up.", "receipts": ["patient_ref", "device_ref", "glucose_scope", "review_status", "decision"]},
    {"id": "remotemonitoring.device_data_medication_review_packet", "name": "Device Data Medication Review Packet", "cat": "data_validation", "score": 49, "sources": ["fda.digital_health_center", "medicare.telehealth", "hhs.hipaa_security_rule"], "one": "Validate remote device data for medication review with device/source scope, data-quality caveat, reviewer, and receipt.", "problem": "Agents need device-data quality receipts before using remote readings for medication decisions.", "receipts": ["patient_ref", "device_ref", "data_quality_scope", "review_status", "decision"]},
    {"id": "remotemonitoring.telehealth_medication_checkin_packet", "name": "Telehealth Medication Check-In Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.telehealth", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Coordinate telehealth medication check-ins with appointment/source scope, authorized message, patient consent, and receipt.", "problem": "Agents need telehealth and message receipts before scheduling or messaging medication check-ins.", "receipts": ["patient_ref", "appointment_ref", "medication_scope", "message_status", "decision"]},
    {"id": "ambulatorydispensing.sample_medication_log_packet", "name": "Sample Medication Log Packet", "cat": "security_compliance", "score": 48, "sources": ["dailymed.labels", "hhs.hipaa_security_rule", "fda.medication_guides"], "one": "Track clinic sample medication logs with product/source scope, patient assignment, custody, counseling caveat, and receipt.", "problem": "Agents need product and custody receipts before routing clinic sample workflows.", "receipts": ["clinic_ref", "sample_ref", "product_scope", "custody_status", "decision"]},
    {"id": "ambulatorydispensing.clinic_administered_medication_packet", "name": "Clinic Administered Medication Packet", "cat": "healthcare_admin", "score": 49, "sources": ["dailymed.labels", "medicare.chronic_care_management", "hhs.hipaa_privacy_rule"], "one": "Prepare clinic-administered medication packets with order/source scope, administration record, consent, and receipt.", "problem": "Agents need order and administration receipts before routing clinic medication administration support.", "receipts": ["patient_ref", "administration_ref", "medication_scope", "consent_status", "decision"]},
    {"id": "ambulatorybenefits.part_b_part_d_site_of_care_packet", "name": "Part B Part D Site Of Care Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "medicare.chronic_care_management", "medicaid.prescription_drugs"], "one": "Review Part B/Part D site-of-care context with medication/source scope, payer caveat, administration setting, and receipt.", "problem": "Agents need payer and site-of-care receipts before explaining outpatient medication benefits.", "receipts": ["patient_ref", "coverage_ref", "site_of_care_scope", "payer_status", "decision"]},
    {"id": "ambulatorybenefits.chronic_care_management_consent_packet", "name": "Chronic Care Management Consent Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.chronic_care_management", "medicare.extra_help_drug_costs", "hhs.hipaa_privacy_rule"], "one": "Prepare CCM consent packets with service/source scope, cost-sharing caveat, patient consent, and receipt.", "problem": "Agents need consent and cost receipts before routing chronic-care medication management services.", "receipts": ["patient_ref", "ccm_ref", "cost_scope", "consent_status", "decision"]},
    {"id": "ambulatoryauth.outpatient_prior_authorization_packet", "name": "Outpatient Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "dailymed.labels"], "one": "Prepare outpatient medication prior authorizations with drug/source scope, clinical evidence, payer caveat, and receipt.", "problem": "Agents need evidence and payer receipts before routing outpatient prior authorizations.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "ambulatoryauth.quantity_limit_exception_packet", "name": "Quantity Limit Exception Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "dailymed.labels"], "one": "Prepare quantity-limit exceptions with dose/source scope, clinical rationale, payer caveat, and receipt.", "problem": "Agents need quantity and rationale receipts before routing outpatient exception requests.", "receipts": ["patient_ref", "exception_ref", "quantity_scope", "rationale_status", "decision"]},
    {"id": "ambulatoryrecall.outpatient_medication_recall_notice_packet", "name": "Outpatient Medication Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "twilio.messaging_compliance"], "one": "Prepare outpatient recall notices with product/source scope, affected patient match, authorized message, pharmacist review, and receipt.", "problem": "Agents need recall and recipient receipts before notifying ambulatory patients about medication recalls.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Ambulatory medication review, collaborative-practice protocol, outpatient antibiotic stewardship, lab follow-up, or immunization medication screening completed without medication/source scope, protocol boundary, patient consent, pharmacist/prescriber review, and receipt", "url": URLS["cdc.outpatient_antibiotic_stewardship"], "reason": "Ambulatory pharmacy workflows can change outpatient therapy, monitoring, stewardship, vaccine screening, and prescriber follow-up.", "risk": "unsafe", "safe_alternative": "Use ambulatory medication review, collaborative practice, outpatient stewardship, lab follow-up, and immunization medication screening packets."},
    {"item": "Primary-care medication management, diabetes or hypertension follow-up, deprescribing, or adherence intervention completed without care-plan/source context, monitoring caveat, patient consent, authorized message boundary, clinician/pharmacist review, and receipt", "url": URLS["medicare.chronic_care_management"], "reason": "Primary-care medication workflows require ongoing monitoring, medication-list accuracy, consent, care-plan context, and safe messaging.", "risk": "unsafe", "safe_alternative": "Use chronic care management medication, diabetes follow-up, hypertension follow-up, deprescribing, and adherence care-plan packets."},
    {"item": "Transition-of-care med-rec, post-discharge call, ED-to-primary-care handoff, or referral prescription handoff completed without discharge/source context, medication discrepancy owner, authorized recipient, no-sensitive-content message boundary, and receipt", "url": URLS["ahrq.red_toolkit"], "reason": "Transition workflows can break medication continuity when discharge lists, last-dose timing, handoffs, or recipients are not verified.", "risk": "privacy", "safe_alternative": "Use post-discharge med-rec, discharge follow-up call, ED-to-primary-care medication, and referral prescription handoff packets."},
    {"item": "Remote monitoring alert, device data medication review, telehealth check-in, clinic sample log, or clinic-administered medication completed without device/data-quality source, order/product scope, patient consent, privacy/security boundary, reviewer, and receipt", "url": URLS["fda.digital_health_center"], "reason": "Remote and clinic-administered medication workflows require device quality, order evidence, product custody, consent, and reviewer safeguards.", "risk": "privacy", "safe_alternative": "Use BP alert, glucose alert, device data medication review, telehealth check-in, sample medication log, and clinic-administered medication packets."},
    {"item": "Ambulatory benefits, Part B/Part D site-of-care review, CCM consent, prior authorization, quantity-limit exception, or recall notice completed without payer/source context, drug/product scope, financial consent, affected patient match, authorized recipient, opt-out, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Ambulatory benefits, authorization, and recall notices vary by payer, site of care, quantity limits, clinical evidence, product lot, and recipient.", "risk": "financial", "safe_alternative": "Use Part B/Part D site-of-care, CCM consent, outpatient prior authorization, quantity-limit exception, and outpatient recall notice packets."},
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
    marker = "## Batch 116 - Ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for AHRQ medication reconciliation and RED toolkit, CDC outpatient antibiotic stewardship, medication safety and immunization schedules, FDA digital health, recalls, MedWatch and Medication Guides, DailyMed, RxNorm, Medicare chronic care management, telehealth, Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, DEA controlled substances, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["ambulatory clinic pharmacy medication review protocol stewardship lab-follow-up and immunization screening workflow", "primary-care pharmacy chronic-care diabetes hypertension deprescribing and adherence workflow", "transition pharmacy post-discharge ED primary-care referral prescription handoff workflow", "remote monitoring BP glucose device data telehealth and clinic-administered medication workflow", "ambulatory benefits prior authorization quantity-limit exception and recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["ambulatory medication review endpoint", "primary-care adherence care-plan endpoint", "post-discharge medication reconciliation endpoint", "remote BP medication alert endpoint", "outpatient medication recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["ambulatory stewardship review worker", "primary-care chronic medication follow-up worker", "transition med-rec discrepancy worker", "remote-monitoring alert review worker", "ambulatory prior authorization worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["ambulatory medication review summarizer", "primary-care deprescribing reviewer", "transition med-rec discrepancy reviewer", "remote-monitoring medication alert reviewer", "ambulatory benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["ambulatory medication review MCP tool", "primary-care chronic care medication MCP tool", "transition medication reconciliation MCP tool", "remote monitoring medication MCP tool", "ambulatory recall notice MCP tool"])
    write_json(ROOT / "catalog" / "ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.ambulatory_primarycare_transitions_remote_monitoring_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md").write_text(f"""# Ambulatory Clinic Pharmacy, Primary Care Medication Management, Transitions Of Care, Remote Monitoring, Benefits, Authorization, And Recall Worker Actions

Batch 116 completed: `{NOW}`

This slice adds ambulatory clinic medication review, collaborative-practice
protocols, outpatient antibiotic stewardship, lab-follow-up medication review,
immunization medication screening, chronic-care medication management, diabetes
and hypertension medication follow-up, polypharmacy deprescribing, adherence
care planning, post-discharge medication reconciliation, discharge follow-up
calls, ED-to-primary-care medication handoff, referral prescription handoff,
remote BP/glucose medication alerts, remote device-data medication review,
telehealth medication check-in, sample medication logs, clinic-administered
medications, Part B/Part D site-of-care review, CCM consent, outpatient prior
authorization, quantity-limit exceptions, and outpatient recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Ambulatory pharmacy workflows need medication-list, protocol, stewardship,
  lab, immunization, consent, pharmacist, and prescriber receipts.
- Primary-care medication workflows need chronic-care plan, condition,
  monitoring, deprescribing, adherence, barrier, consent, and message receipts.
- Transition workflows need discharge, ED, referral, medication discrepancy,
  last-dose, owner, authorized-recipient, and handoff receipts.
- Remote monitoring workflows need device/source, data-quality, threshold,
  reading, telehealth, privacy/security, and reviewer receipts.
- Ambulatory benefits, authorization, and recall workflows need payer/source,
  site of care, quantity, evidence, affected patient/product, financial consent,
  authorized-recipient, opt-out, and pharmacist-review receipts.

## Honest Gaps

- No package was installed and no AHRQ, CDC, FDA, DailyMed, RxNorm, Medicare,
  Medicaid, HealthCare.gov, DEA, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, ambulatory pharmacy system, primary-care EHR,
  remote-monitoring platform, device cloud, payer portal, authorization
  platform, dispensing system, messaging platform, or production pharmacy system
  was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any ambulatory, primary-care,
  transition, remote-monitoring, benefit, authorization, messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall.md"
    marker = "## Batch 116 Expansion"
    text = path.read_text() if path.exists() else "# Ambulatory / Primary Care / Transitions / Remote Monitoring / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Ambulatory pharmacy: medication review, collaborative protocols, outpatient
  stewardship, lab follow-up, and immunization medication screening.
- Primary care: chronic-care medication management, diabetes/hypertension
  follow-up, deprescribing, and adherence care planning.
- Transitions: post-discharge med-rec, discharge calls, ED-to-primary-care
  handoffs, and referral prescription handoffs.
- Remote monitoring and clinic dispensing: BP/glucose alerts, device-data
  medication review, telehealth check-ins, sample logs, and clinic-administered
  medications.
- Benefits and recall: Part B/Part D site-of-care review, CCM consent,
  outpatient prior authorization, quantity-limit exceptions, and recall notices.

Representative Batch 116 action IDs:

{action_ids}

Primary Batch 116 report:

```text
/home/username/code_projects/common-capability-actions/reports/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred sixteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 116 added ambulatory clinic pharmacy, primary care medication management,
transitions of care, remote monitoring, benefits, prior authorization, and
recall workflow actions. High-fit additions include ambulatory medication
review, collaborative-practice protocols, outpatient antibiotic stewardship,
lab-follow-up medication review, chronic care medication management,
deprescribing, adherence care planning, post-discharge med-rec, ED-to-primary
care handoffs, remote BP/glucose medication alerts, device-data medication
review, telehealth medication check-ins, clinic-administered medications, site
of care benefit review, CCM consent, outpatient prior authorization,
quantity-limit exceptions, and outpatient recall notices.

Strategic finding:

Teleon should treat ambulatory and primary-care pharmacy work as medication,
clinic encounter, care-plan, transition, remote device, benefit, authorization,
recall, authorized-recipient, and pharmacist-review receipt work. Agents need
patient, encounter, medication, lab, device, reading, transition, benefit,
authorization, product, source, review, and message receipts before
summarizing, messaging, authorizing, escalating, notifying, or closing these
workflows.

No packages were installed. No AHRQ, CDC, FDA, DailyMed, RxNorm, Medicare,
Medicaid, HealthCare.gov, DEA, HHS, NIST, Twilio, cloud, paid API, secret,
browser, container, ambulatory pharmacy system, primary-care EHR,
remote-monitoring platform, device cloud, payer portal, authorization platform,
dispensing system, messaging platform, or production pharmacy system was used
by this batch.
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
        "AHRQ medication reconciliation and RED toolkit, CDC outpatient antibiotic stewardship, medication safety and immunization schedules, FDA digital health/recalls/MedWatch/Medication Guides, DailyMed, RxNorm, Medicare chronic care management, telehealth, Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization/appeals, DEA controlled substances, HHS HIPAA, NIST, and Twilio sources",
        "Ambulatory and primary-care workflows covering medication review, collaborative protocols, outpatient stewardship, lab follow-up, immunization screening, chronic care medication management, diabetes/hypertension follow-up, deprescribing, and adherence care planning",
        "Transitions, remote monitoring, clinic dispensing, benefits, authorization, and recall workflows covering post-discharge med-rec, follow-up calls, ED-to-primary-care handoffs, referral prescription handoffs, BP/glucose alerts, device-data review, telehealth check-ins, sample logs, clinic-administered medications, site-of-care review, CCM consent, prior authorization, quantity-limit exceptions, and recall notices",
    ]
    state["batch_116"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_116"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 116 - Ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows"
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
- Added `catalog/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Ambulatory pharmacy workflows need medication-list, protocol, stewardship,
  lab, immunization, consent, pharmacist, and prescriber receipts.
- Primary-care medication workflows need chronic-care plan, condition,
  monitoring, deprescribing, adherence, barrier, consent, and message receipts.
- Transition workflows need discharge, ED, referral, medication discrepancy,
  last-dose, owner, authorized-recipient, and handoff receipts.
- Remote monitoring workflows need device/source, data-quality, threshold,
  reading, telehealth, privacy/security, and reviewer receipts.
- Ambulatory benefits, authorization, and recall workflows need payer/source,
  site of care, quantity, evidence, affected patient/product, financial consent,
  authorized-recipient, opt-out, and pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No AHRQ, CDC, FDA, DailyMed, RxNorm, Medicare, Medicaid, HealthCare.gov, DEA,
  HHS, NIST, Twilio, cloud resource, paid API, secret, browser, container,
  ambulatory pharmacy system, primary-care EHR, remote-monitoring platform,
  device cloud, payer portal, authorization platform, dispensing system,
  messaging platform, or production pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 116" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 116

Completed ambulatory clinic pharmacy, primary care medication management,
transitions of care, remote monitoring, benefits, authorization, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md
```

New high-fit ambulatory, primary-care, transition, remote-monitoring, benefits,
authorization, and recall candidates:

- `ambulatorypharmacy.clinic_medication_review_packet`
- `ambulatorypharmacy.outpatient_antibiotic_stewardship_packet`
- `primarycarepharmacy.chronic_care_management_medication_packet`
- `primarycarepharmacy.polypharmacy_deprescribing_packet`
- `transitionpharmacy.post_discharge_med_rec_packet`
- `remotemonitoring.bp_medication_alert_packet`
- `remotemonitoring.glucose_medication_alert_packet`
- `remotemonitoring.device_data_medication_review_packet`
- `ambulatoryauth.outpatient_prior_authorization_packet`
- `ambulatoryrecall.outpatient_medication_recall_notice_packet`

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
