#!/usr/bin/env python3
"""Append Batch 114 LTC, hospice, correctional, medication administration, dispensing, benefits, authorization, and recall actions."""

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
BATCH = 114
SLICE = "long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows"
NEXT_SLICE = "hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows"

SOURCES = [
    ("cms.nursing_homes", "CMS Nursing Homes", "https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes", "CMS", "Official CMS context for nursing-home standards and oversight."),
    ("medicare.skilled_nursing_facility_care", "Medicare Skilled Nursing Facility Care", "https://www.medicare.gov/coverage/skilled-nursing-facility-care", "Medicare.gov", "Official Medicare context for skilled nursing facility care coverage."),
    ("medicare.hospice_care", "Medicare Hospice Care", "https://www.medicare.gov/coverage/hospice-care", "Medicare.gov", "Official Medicare context for hospice care coverage."),
    ("cms.hospice", "CMS Hospice", "https://www.cms.gov/medicare/payment/fee-for-service-providers/hospice", "CMS", "Official CMS context for Medicare hospice payment and provider policy."),
    ("medicaid.long_term_services_supports", "Medicaid Long-Term Services And Supports", "https://www.medicaid.gov/medicaid/long-term-services-supports", "Centers for Medicare & Medicaid Services", "Official Medicaid context for long-term services and supports."),
    ("bop.health_care", "Federal Bureau Of Prisons Health Care", "https://www.bop.gov/inmates/custody_and_care/health_care.jsp", "Federal Bureau of Prisons", "Official BOP context for health care in federal correctional custody."),
    ("dea.controlled_substances", "DEA Controlled Substances Act", "https://www.dea.gov/drug-information/csa", "DEA", "Official DEA context for controlled-substance scheduling and boundary context."),
    ("fda.dscsa", "FDA Drug Supply Chain Security Act", "https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies", "FDA", "Official FDA context for DSCSA law and policies."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare context for Part D drug coverage."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare context for Extra Help and drug costs."),
    ("medicaid.prescription_drugs", "Medicaid Prescription Drugs", "https://www.medicaid.gov/medicaid/prescription-drugs", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid prescription drugs."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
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
        "deterministic_first_path": str(spec.get("det", "collect_ltc_hospice_correctional_medadmin_dispensing_benefit_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_ltc_hospice_correctional_medadmin_dispensing_benefit_authorization_or_recall_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "resident_patient_inmate_medication_administration_dispensing_benefit_authorization_or_recall_scope_recorded",
            "clinical_pharmacist_privacy_controlled_substance_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + resident_patient_inmate_medication_administration_dispensing_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_ltc_hospice_correctional_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_ltc_hospice_correctional_medadmin_dispensing_benefit_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_ltc_hospice_correctional_medadmin_dispensing_benefit_authorization_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_resident_patient_inmate_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_ltc_hospice_correctional_medadmin_dispensing_benefit_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "resident_patient_inmate_medication_administration_dispensing_benefit_authorization_recall_ref",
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
    {"id": "ltcpharmacy.medication_regimen_review_packet", "name": "LTC Medication Regimen Review Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cms.nursing_homes", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare long-term-care medication regimen reviews with resident profile, drug/source scope, pharmacist findings, and receipt.", "problem": "Agents need regimen-review receipts before routing long-term-care medication recommendations.", "receipts": ["resident_ref", "regimen_review_ref", "drug_scope", "pharmacist_review_status", "decision"]},
    {"id": "ltcpharmacy.consultant_pharmacist_monthly_review_packet", "name": "Consultant Pharmacist Monthly Review Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cms.nursing_homes", "medicaid.long_term_services_supports", "hhs.hipaa_privacy_rule"], "one": "Coordinate monthly consultant pharmacist review packets with facility/resident scope, findings, follow-up owners, and receipt.", "problem": "Agents need consultant-review and owner receipts before tracking LTC pharmacy follow-up.", "receipts": ["facility_ref", "resident_ref", "review_scope", "owner_status", "decision"]},
    {"id": "ltcpharmacy.antipsychotic_psychotropic_review_packet", "name": "Antipsychotic Psychotropic Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.nursing_homes", "dailymed.labels", "cdc.medication_safety"], "one": "Route psychotropic medication reviews with indication/source scope, monitoring caveat, prescriber review, and receipt.", "problem": "Agents need psychotropic review and prescriber receipts before routing LTC medication changes.", "receipts": ["resident_ref", "medication_ref", "indication_scope", "prescriber_review_status", "decision"]},
    {"id": "ltcpharmacy.controlled_substance_shift_count_packet", "name": "Controlled Substance Shift Count Packet", "cat": "security_compliance", "score": 50, "sources": ["dea.controlled_substances", "cms.nursing_homes", "hhs.hipaa_security_rule"], "one": "Track controlled-substance shift counts with inventory/source scope, discrepancy routing, witness status, and receipt.", "problem": "Agents need controlled-substance count and discrepancy receipts before escalating LTC inventory issues.", "receipts": ["facility_ref", "inventory_ref", "count_scope", "witness_status", "decision"]},
    {"id": "ltcpharmacy.emergency_kit_restock_packet", "name": "LTC Emergency Kit Restock Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cms.nursing_homes", "dea.controlled_substances", "fda.dscsa"], "one": "Coordinate emergency-kit restock with medication/source scope, controlled-substance boundary, custody, and receipt.", "problem": "Agents need emergency-kit and custody receipts before routing LTC restock requests.", "receipts": ["facility_ref", "kit_ref", "medication_scope", "custody_status", "decision"]},
    {"id": "hospicepharmacy.comfort_kit_order_packet", "name": "Hospice Comfort Kit Order Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.hospice_care", "cms.hospice", "dailymed.labels"], "one": "Prepare hospice comfort-kit order packets with plan-of-care/source scope, symptom intent, caregiver instructions, and receipt.", "problem": "Agents need hospice plan and medication receipts before coordinating comfort-kit fulfillment.", "receipts": ["patient_ref", "comfort_kit_ref", "plan_of_care_scope", "caregiver_instruction_status", "decision"]},
    {"id": "hospicepharmacy.opioid_bowel_regimen_monitor_packet", "name": "Hospice Opioid Bowel Regimen Monitor Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.hospice_care", "dea.controlled_substances", "dailymed.labels"], "one": "Monitor hospice opioid and bowel-regimen packets with medication/source scope, symptom caveat, clinician review, and receipt.", "problem": "Agents need opioid and symptom-monitoring receipts before routing hospice medication follow-up.", "receipts": ["patient_ref", "opioid_ref", "bowel_regimen_scope", "review_status", "decision"]},
    {"id": "hospicepharmacy.deprescribing_reconciliation_packet", "name": "Hospice Deprescribing Reconciliation Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.hospice_care", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route hospice deprescribing reconciliation with goals-of-care scope, medication list, prescriber review, and receipt.", "problem": "Agents need goals-of-care and prescriber-review receipts before routing hospice deprescribing support.", "receipts": ["patient_ref", "medication_list_ref", "goals_of_care_scope", "review_status", "decision"]},
    {"id": "hospicepharmacy.after_hours_stat_delivery_packet", "name": "Hospice After-Hours STAT Delivery Packet", "cat": "notification_alerting", "score": 48, "sources": ["medicare.hospice_care", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Coordinate after-hours hospice STAT delivery with order/source scope, authorized recipient, no-sensitive-content message, and receipt.", "problem": "Agents need order and message-boundary receipts before contacting caregivers or couriers after hours.", "receipts": ["patient_ref", "order_ref", "delivery_scope", "message_status", "decision"]},
    {"id": "correctionalpharmacy.intake_medication_continuity_packet", "name": "Correctional Intake Medication Continuity Packet", "cat": "healthcare_admin", "score": 50, "sources": ["bop.health_care", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare correctional intake medication continuity packets with medication/source scope, custody context, clinician review, and receipt.", "problem": "Agents need intake and custody-context receipts before routing correctional medication continuation.", "receipts": ["inmate_ref", "intake_ref", "medication_scope", "clinician_review_status", "decision"]},
    {"id": "correctionalpharmacy.keep_on_person_medication_packet", "name": "Keep-On-Person Medication Packet", "cat": "security_compliance", "score": 49, "sources": ["bop.health_care", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Review keep-on-person medication requests with drug/source scope, safety/custody boundary, approval status, and receipt.", "problem": "Agents need custody and approval receipts before routing keep-on-person medication decisions.", "receipts": ["inmate_ref", "medication_ref", "custody_scope", "approval_status", "decision"]},
    {"id": "correctionalpharmacy.directly_observed_therapy_packet", "name": "Correctional Directly Observed Therapy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bop.health_care", "cdc.medication_safety", "hhs.hipaa_privacy_rule"], "one": "Coordinate directly observed therapy with medication/source scope, administration schedule, missed-dose routing, and receipt.", "problem": "Agents need DOT schedule and administration receipts before routing correctional medication workflows.", "receipts": ["inmate_ref", "therapy_ref", "schedule_scope", "administration_status", "decision"]},
    {"id": "correctionalpharmacy.release_bridge_medication_packet", "name": "Release Bridge Medication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bop.health_care", "medicaid.prescription_drugs", "hhs.hipaa_privacy_rule"], "one": "Prepare release bridge medication packets with transition date, medication/source scope, coverage caveat, and receipt.", "problem": "Agents need transition and benefit receipts before routing correctional release medication continuity.", "receipts": ["inmate_ref", "release_ref", "medication_scope", "transition_status", "decision"]},
    {"id": "medadmin.mar_transcription_verification_packet", "name": "MAR Transcription Verification Packet", "cat": "data_validation", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Verify medication administration record transcription with order/source scope, normalized drug identity, reviewer, and receipt.", "problem": "Agents need MAR and normalization receipts before routing administration records.", "receipts": ["patient_ref", "order_ref", "mar_scope", "review_status", "decision"]},
    {"id": "medadmin.missed_dose_exception_packet", "name": "Missed Dose Exception Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route missed-dose exceptions with medication/source scope, reason, clinical caveat, follow-up owner, and receipt.", "problem": "Agents need exception and owner receipts before escalating missed medication administrations.", "receipts": ["patient_ref", "dose_ref", "exception_scope", "owner_status", "decision"]},
    {"id": "medadmin.high_alert_medication_double_check_packet", "name": "High-Alert Medication Double-Check Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.medication_safety", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Coordinate high-alert medication double checks with drug/source scope, independent check status, and receipt.", "problem": "Agents need double-check receipts before routing high-risk medication administration support.", "receipts": ["patient_ref", "medication_ref", "double_check_scope", "review_status", "decision"]},
    {"id": "medadmin.insulin_sliding_scale_admin_packet", "name": "Insulin Sliding Scale Administration Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "cdc.medication_safety", "hhs.hipaa_privacy_rule"], "one": "Prepare insulin sliding-scale administration packets with order/source scope, measured value, caveat, and reviewer receipt.", "problem": "Agents need insulin order and value receipts before routing administration decisions.", "receipts": ["patient_ref", "insulin_order_ref", "measurement_scope", "review_status", "decision"]},
    {"id": "dispensing.unit_dose_cart_fill_packet", "name": "Unit Dose Cart Fill Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_security_rule"], "one": "Coordinate unit-dose cart fills with medication/source scope, bin/resident match, exception routing, and receipt.", "problem": "Agents need unit-dose and resident-match receipts before routing dispensing operations.", "receipts": ["facility_ref", "cart_fill_ref", "resident_match_scope", "exception_status", "decision"]},
    {"id": "dispensing.controlled_substance_perpetual_inventory_packet", "name": "Controlled Substance Perpetual Inventory Packet", "cat": "security_compliance", "score": 50, "sources": ["dea.controlled_substances", "fda.dscsa", "hhs.hipaa_security_rule"], "one": "Track controlled-substance perpetual inventory with product/source scope, custody, discrepancy routing, and receipt.", "problem": "Agents need chain-of-custody and discrepancy receipts before escalating dispensing inventory issues.", "receipts": ["inventory_ref", "product_ref", "custody_scope", "discrepancy_status", "decision"]},
    {"id": "dispensing.expiration_lot_recall_sweep_packet", "name": "Expiration Lot Recall Sweep Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "fda.dscsa"], "one": "Run expiration, lot, and recall sweeps with product/source scope, affected stock, quarantine decision, and receipt.", "problem": "Agents need lot and quarantine receipts before removing, dispensing, or returning affected stock.", "receipts": ["facility_ref", "lot_ref", "recall_scope", "quarantine_status", "decision"]},
    {"id": "dispensing.dscsa_traceability_packet", "name": "DSCSA Traceability Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.dscsa", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Prepare DSCSA traceability packets with product/source scope, transaction evidence, suspect-product caveat, and receipt.", "problem": "Agents need traceability and suspect-product receipts before routing dispensing supply-chain exceptions.", "receipts": ["product_ref", "transaction_ref", "traceability_scope", "suspect_status", "decision"]},
    {"id": "ltcbenefits.snf_part_a_pharmacy_coverage_packet", "name": "SNF Part A Pharmacy Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.skilled_nursing_facility_care", "medicare.part_d", "medicaid.long_term_services_supports"], "one": "Summarize SNF pharmacy coverage context with stay/source scope, payer caveat, medication responsibility, and receipt.", "problem": "Agents need SNF and payer receipts before explaining pharmacy coverage responsibility.", "receipts": ["resident_ref", "stay_ref", "coverage_scope", "payer_status", "decision"]},
    {"id": "ltcbenefits.hospice_medication_coverage_packet", "name": "Hospice Medication Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.hospice_care", "cms.hospice", "medicare.part_d"], "one": "Prepare hospice medication coverage packets with terminal-condition relatedness, payer/source caveat, and receipt.", "problem": "Agents need hospice relatedness and payer receipts before routing medication coverage questions.", "receipts": ["patient_ref", "hospice_ref", "relatedness_scope", "coverage_status", "decision"]},
    {"id": "ltcauth.nonformulary_exception_appeal_packet", "name": "LTC Nonformulary Exception Appeal Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "medicare.part_d"], "one": "Prepare LTC nonformulary exception appeals with medication/source scope, clinical evidence, payer caveat, and receipt.", "problem": "Agents need evidence and appeal receipts before routing nonformulary medication requests.", "receipts": ["resident_ref", "appeal_ref", "medication_scope", "evidence_status", "decision"]},
    {"id": "ltcrecall.facility_resident_drug_recall_notice_packet", "name": "Facility Resident Drug Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "twilio.messaging_compliance"], "one": "Prepare facility resident drug recall notices with product/source scope, affected resident match, pharmacist review, and receipt.", "problem": "Agents need recall and resident-match receipts before notifying facilities, residents, or representatives.", "receipts": ["facility_ref", "resident_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Long-term-care medication regimen review, consultant review, psychotropic review, controlled-substance shift count, or emergency-kit restock completed without resident/facility scope, source handles, pharmacist or prescriber review, controlled-substance boundary, and receipt", "url": URLS["cms.nursing_homes"], "reason": "LTC pharmacy workflows involve vulnerable residents, facility accountability, medication safety, emergency stock, and controlled-substance custody.", "risk": "unsafe", "safe_alternative": "Use LTC medication regimen review, consultant pharmacist monthly review, psychotropic review, controlled-substance shift count, and emergency-kit restock packets."},
    {"item": "Hospice comfort kit, opioid bowel regimen, deprescribing, or after-hours STAT delivery completed without plan-of-care scope, medication source, caregiver authorization, clinician review, controlled-substance boundary, and receipt", "url": URLS["medicare.hospice_care"], "reason": "Hospice pharmacy workflows can affect end-of-life symptom control, opioids, caregiver instructions, after-hours delivery, and medication coverage.", "risk": "unsafe", "safe_alternative": "Use hospice comfort kit, opioid bowel regimen, deprescribing reconciliation, and after-hours STAT delivery packets."},
    {"item": "Correctional medication continuity, keep-on-person, directly observed therapy, or release bridge medication workflow completed without custody context, medication source, clinician review, privacy boundary, transition owner, and receipt", "url": URLS["bop.health_care"], "reason": "Correctional pharmacy workflows combine custody, safety, continuity, medication possession, observed therapy, and release transition risks.", "risk": "privacy", "safe_alternative": "Use correctional intake continuity, keep-on-person, directly observed therapy, and release bridge medication packets."},
    {"item": "Medication administration, MAR transcription, missed dose, high-alert double check, insulin sliding scale, unit-dose cart fill, controlled-substance inventory, DSCSA traceability, lot sweep, or recall workflow completed without order/source scope, reviewer, custody, lot/product, and receipt", "url": URLS["fda.dscsa"], "reason": "Medication administration and dispensing workflows can cause patient-safety or chain-of-custody failures when order, product, or reviewer evidence is missing.", "risk": "unsafe", "safe_alternative": "Use MAR transcription, missed-dose exception, high-alert double-check, insulin administration, unit-dose, controlled-substance inventory, lot recall sweep, and DSCSA traceability packets."},
    {"item": "SNF pharmacy coverage, hospice medication coverage, nonformulary exception, appeal, facility recall, or resident notice completed without payer/source context, clinical evidence, relatedness, affected-resident match, authorized recipient, opt-out, and receipt", "url": URLS["medicare.skilled_nursing_facility_care"], "reason": "Long-term-care pharmacy benefits and recall notices vary by payer, stay, hospice relatedness, formulary, product lot, and authorized representative.", "risk": "financial", "safe_alternative": "Use SNF pharmacy coverage, hospice medication coverage, nonformulary exception appeal, and facility resident recall notice packets."},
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
    marker = "## Batch 114 - Long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CMS nursing homes, Medicare SNF and hospice care, CMS hospice, Medicaid LTSS, BOP health care, DEA controlled substances, FDA DSCSA, FDA recalls and MedWatch, DailyMed, RxNorm, CDC medication safety, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["long-term-care pharmacy regimen review consultant review psychotropic controlled-substance and emergency-kit workflow", "hospice pharmacy comfort-kit opioid deprescribing and after-hours delivery workflow", "correctional pharmacy intake keep-on-person DOT and release bridge workflow", "medication administration MAR missed-dose high-alert insulin unit-dose and dispensing workflow", "LTC pharmacy benefits exception appeal and facility resident recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["LTC medication regimen review endpoint", "hospice comfort kit order endpoint", "correctional medication continuity endpoint", "MAR transcription verification endpoint", "facility resident drug recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["LTC consultant pharmacist review worker", "hospice after-hours delivery worker", "correctional release bridge worker", "unit-dose cart fill worker", "DSCSA traceability worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["LTC regimen-review summarizer", "hospice medication coverage reviewer", "correctional medication continuity reviewer", "MAR exception reviewer", "facility recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["LTC medication review MCP tool", "hospice comfort kit MCP tool", "correctional medication continuity MCP tool", "medication administration exception MCP tool", "facility recall notice MCP tool"])
    write_json(ROOT / "catalog" / "long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.long_term_care_hospice_correctional_medication_administration_dispensing_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-worker-actions.md").write_text(f"""# Long-Term Care Pharmacy, Hospice Pharmacy, Correctional Pharmacy, Medication Administration, Dispensing, Benefits, Authorization, And Recall Worker Actions

Batch 114 completed: `{NOW}`

This slice adds LTC medication regimen review, consultant pharmacist monthly
review, psychotropic medication review, controlled-substance shift count,
emergency-kit restock, hospice comfort kits, hospice opioid/bowel monitoring,
hospice deprescribing, after-hours STAT delivery, correctional medication
continuity, keep-on-person medication, directly observed therapy, release
bridge medications, MAR transcription verification, missed-dose exceptions,
high-alert double checks, insulin sliding-scale administration, unit-dose cart
fill, controlled-substance perpetual inventory, expiration/lot/recall sweeps,
DSCSA traceability, SNF Part A pharmacy coverage, hospice medication coverage,
nonformulary exception appeals, and facility resident recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- LTC pharmacy workflows need resident, facility, regimen, consultant review,
  psychotropic, controlled-substance, emergency-kit, and pharmacist receipts.
- Hospice pharmacy workflows need plan-of-care, symptom, opioid, bowel regimen,
  deprescribing, caregiver, after-hours delivery, and clinician receipts.
- Correctional pharmacy workflows need custody-context, medication continuity,
  keep-on-person, directly observed therapy, release transition, and clinician
  review receipts.
- Medication administration and dispensing workflows need order, MAR, dose,
  double-check, unit-dose, controlled-substance, lot, recall, DSCSA, custody,
  and reviewer receipts.
- Benefits, authorization, and recall workflows need payer/source, stay,
  hospice relatedness, formulary, appeal evidence, affected resident,
  authorized-recipient, opt-out, and message receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, Medicaid, BOP, DEA, FDA,
  DailyMed, RxNorm, CDC, HealthCare.gov, HHS, NIST, Twilio, cloud resource,
  paid API, secret, browser, container, LTC pharmacy system, hospice pharmacy
  system, correctional health system, eMAR, EHR, e-prescribing network, payer
  portal, authorization platform, dispensing system, inventory system, messaging
  platform, or production pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any LTC, hospice, correctional,
  medication-administration, dispensing, benefit, authorization, messaging,
  recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall.md"
    marker = "## Batch 114 Expansion"
    text = path.read_text() if path.exists() else "# Long-Term Care / Hospice / Correctional / Medication Administration / Dispensing / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- LTC pharmacy: medication regimen review, consultant pharmacist review,
  psychotropic review, controlled-substance shift counts, and emergency-kit
  restock.
- Hospice pharmacy: comfort kits, opioid/bowel monitoring, deprescribing, and
  after-hours STAT delivery.
- Correctional pharmacy: intake continuity, keep-on-person medication, directly
  observed therapy, and release bridge medications.
- Administration and dispensing: MAR verification, missed-dose exceptions,
  high-alert double checks, insulin administration, unit-dose cart fill,
  controlled-substance inventory, lot/recall sweeps, and DSCSA traceability.
- Benefits and recall: SNF pharmacy coverage, hospice medication coverage,
  nonformulary appeals, and facility resident recall notices.

Representative Batch 114 action IDs:

{action_ids}

Primary Batch 114 report:

```text
/home/username/code_projects/common-capability-actions/reports/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fourteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 114 added long-term-care pharmacy, hospice pharmacy, correctional
pharmacy, medication administration, dispensing, benefits, prior authorization,
and recall workflow actions. High-fit additions include LTC medication regimen
review, consultant pharmacist review, psychotropic review, controlled-substance
shift counts, emergency-kit restock, hospice comfort kits, opioid/bowel
monitoring, deprescribing, after-hours STAT delivery, correctional intake
continuity, keep-on-person medication, directly observed therapy, release
bridge medications, MAR transcription verification, missed-dose exceptions,
high-alert double checks, insulin administration, unit-dose cart fill,
controlled-substance inventory, lot/recall sweeps, DSCSA traceability, SNF
pharmacy coverage, hospice medication coverage, nonformulary appeals, and
facility resident recall notices.

Strategic finding:

Teleon should treat LTC, hospice, correctional, administration, and dispensing
work as resident/patient/inmate, facility, medication, MAR, custody, coverage,
authorization, recall, authorized-recipient, and pharmacist-review receipt work.
Agents need resident, facility, medication, order, dose, inventory, custody,
benefit, appeal, recall, source, review, and message receipts before
summarizing, administering, dispensing, authorizing, escalating, notifying, or
closing these workflows.

No packages were installed. No CMS, Medicare, Medicaid, BOP, DEA, FDA,
DailyMed, RxNorm, CDC, HealthCare.gov, HHS, NIST, Twilio, cloud, paid API,
secret, browser, container, LTC pharmacy system, hospice pharmacy system,
correctional health system, eMAR, EHR, e-prescribing network, payer portal,
authorization platform, dispensing system, inventory system, messaging
platform, or production pharmacy system was used by this batch.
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
        "CMS nursing homes, Medicare SNF/hospice, CMS hospice, Medicaid LTSS, BOP health care, DEA controlled substances, FDA DSCSA/recalls/MedWatch, DailyMed, RxNorm, CDC medication safety, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization/appeals, HHS HIPAA, NIST, and Twilio sources",
        "LTC, hospice, and correctional workflows covering regimen review, consultant review, psychotropic review, controlled-substance shift counts, emergency kits, comfort kits, opioid/bowel monitoring, deprescribing, after-hours delivery, correctional intake, keep-on-person medication, directly observed therapy, and release bridge medications",
        "Medication administration, dispensing, benefits, authorization, and recall workflows covering MAR transcription, missed doses, high-alert double checks, insulin administration, unit dose, controlled-substance inventory, expiration/lot sweeps, DSCSA traceability, SNF/hospice coverage, nonformulary appeals, and facility resident recall notices",
    ]
    state["batch_114"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_114"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 114 - Long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows"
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
- Added `catalog/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- LTC pharmacy workflows need resident, facility, regimen, consultant review,
  psychotropic, controlled-substance, emergency-kit, and pharmacist receipts.
- Hospice pharmacy workflows need plan-of-care, symptom, opioid, bowel regimen,
  deprescribing, caregiver, after-hours delivery, and clinician receipts.
- Correctional pharmacy workflows need custody-context, medication continuity,
  keep-on-person, directly observed therapy, release transition, and clinician
  review receipts.
- Medication administration and dispensing workflows need order, MAR, dose,
  double-check, unit-dose, controlled-substance, lot, recall, DSCSA, custody,
  and reviewer receipts.
- Benefits, authorization, and recall workflows need payer/source, stay,
  hospice relatedness, formulary, appeal evidence, affected resident,
  authorized-recipient, opt-out, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CMS, Medicare, Medicaid, BOP, DEA, FDA, DailyMed, RxNorm, CDC,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, LTC pharmacy system, hospice pharmacy system, correctional health
  system, eMAR, EHR, e-prescribing network, payer portal, authorization
  platform, dispensing system, inventory system, messaging platform, or
  production pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 114" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 114

Completed long-term care pharmacy, hospice pharmacy, correctional pharmacy,
medication administration, dispensing, benefits, authorization, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-worker-actions.md
```

New high-fit LTC, hospice, correctional, medication-administration, dispensing,
benefits, authorization, and recall candidates:

- `ltcpharmacy.medication_regimen_review_packet`
- `ltcpharmacy.antipsychotic_psychotropic_review_packet`
- `ltcpharmacy.controlled_substance_shift_count_packet`
- `hospicepharmacy.comfort_kit_order_packet`
- `correctionalpharmacy.intake_medication_continuity_packet`
- `medadmin.mar_transcription_verification_packet`
- `medadmin.high_alert_medication_double_check_packet`
- `dispensing.controlled_substance_perpetual_inventory_packet`
- `dispensing.expiration_lot_recall_sweep_packet`
- `ltcrecall.facility_resident_drug_recall_notice_packet`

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
