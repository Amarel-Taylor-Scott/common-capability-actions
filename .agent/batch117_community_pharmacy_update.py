#!/usr/bin/env python3
"""Append Batch 117 community, retail, mail-order, medication access, adherence, benefits, authorization, and recall actions."""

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
BATCH = 117
SLICE = "community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows"
NEXT_SLICE = "dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("fda.ndc_directory", "FDA National Drug Code Directory", "https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm", "FDA", "Official FDA National Drug Code directory."),
    ("fda.dscsa", "FDA Drug Supply Chain Security Act", "https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies", "FDA", "Official FDA context for DSCSA law and policies."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.disposal_unused_medicines", "FDA Disposal Of Unused Medicines", "https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know", "FDA", "Official FDA context for safe disposal of unused medicines."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dea.controlled_substances", "DEA Controlled Substances Act", "https://www.dea.gov/drug-information/csa", "DEA", "Official DEA context for controlled-substance scheduling and boundary context."),
    ("dea.take_back_day", "DEA Take Back Day", "https://www.dea.gov/takebackday", "Drug Enforcement Administration", "Official DEA context for prescription drug take-back locations and events."),
    ("cdc.outpatient_antibiotic_stewardship", "CDC Core Elements Of Outpatient Antibiotic Stewardship", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html", "CDC", "Official CDC context for outpatient antibiotic stewardship."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("cdc.immunization_schedules", "CDC Immunization Schedules", "https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html", "CDC", "Official CDC context for child/adolescent and adult immunization schedules."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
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
        "deterministic_first_path": str(spec.get("det", "collect_community_retail_mailorder_access_adherence_benefit_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_community_retail_mailorder_access_adherence_benefit_authorization_or_recall_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_prescription_medication_shipment_benefit_authorization_or_recall_scope_recorded",
            "pharmacist_privacy_controlled_substance_financial_delivery_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_prescription_medication_shipment_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_community_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_community_retail_mailorder_access_adherence_benefit_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_community_retail_mailorder_access_adherence_benefit_authorization_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_prescription_medication_shipment_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_community_retail_mailorder_access_adherence_benefit_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_prescription_medication_shipment_benefit_authorization_recall_ref",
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
    {"id": "communitypharmacy.prescription_intake_triage_packet", "name": "Community Prescription Intake Triage Packet", "cat": "healthcare_admin", "score": 50, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Triage new prescriptions with patient/source match, normalized drug identity, clinical caveats, and pharmacist receipt.", "problem": "Agents need source-backed intake receipts before routing prescription fulfillment or clarification.", "receipts": ["patient_ref", "prescription_ref", "normalization_status", "triage_status", "decision"]},
    {"id": "communitypharmacy.new_prescription_counseling_packet", "name": "New Prescription Counseling Packet", "cat": "healthcare_admin", "score": 49, "sources": ["fda.medication_guides", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare new-prescription counseling with medication guide/source scope, patient questions, pharmacist review, and receipt.", "problem": "Agents need counseling and medication-guide receipts before generating patient-facing prescription support.", "receipts": ["patient_ref", "prescription_ref", "counseling_scope", "review_status", "decision"]},
    {"id": "communitypharmacy.refill_request_resolution_packet", "name": "Refill Request Resolution Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.part_d", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Resolve refill requests with prescription/source scope, remaining refill status, prescriber outreach, and receipt.", "problem": "Agents need refill and prescriber-outreach receipts before routing refill resolution tasks.", "receipts": ["patient_ref", "prescription_ref", "refill_status", "outreach_status", "decision"]},
    {"id": "communitypharmacy.drug_interaction_allergy_review_packet", "name": "Drug Interaction Allergy Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route drug-interaction and allergy reviews with medication/source scope, allergy caveat, pharmacist review, and receipt.", "problem": "Agents need interaction, allergy, and review receipts before routing prescription safety issues.", "receipts": ["patient_ref", "medication_ref", "interaction_scope", "review_status", "decision"]},
    {"id": "communitypharmacy.controlled_substance_due_diligence_packet", "name": "Controlled Substance Due Diligence Packet", "cat": "security_compliance", "score": 50, "sources": ["dea.controlled_substances", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Track controlled-substance due diligence with prescription/source scope, pharmacist review, documentation boundary, and receipt.", "problem": "Agents need controlled-substance and documentation receipts before routing high-risk prescription workflows.", "receipts": ["patient_ref", "prescription_ref", "controlled_substance_scope", "review_status", "decision"]},
    {"id": "communitypharmacy.outpatient_antibiotic_counseling_packet", "name": "Outpatient Antibiotic Counseling Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.outpatient_antibiotic_stewardship", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare outpatient antibiotic counseling with indication/source scope, stewardship caveat, follow-up owner, and receipt.", "problem": "Agents need stewardship and counseling receipts before routing antibiotic patient education.", "receipts": ["patient_ref", "antibiotic_ref", "indication_scope", "counseling_status", "decision"]},
    {"id": "retailpharmacy.vaccine_walkin_screening_packet", "name": "Retail Vaccine Walk-In Screening Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.immunization_schedules", "cdc.vaccine_information_statements", "hhs.hipaa_privacy_rule"], "one": "Screen retail vaccine walk-ins with schedule/source scope, VIS status, consent, contraindication caveat, and receipt.", "problem": "Agents need schedule, VIS, and consent receipts before routing pharmacy vaccine tasks.", "receipts": ["patient_ref", "vaccine_ref", "screening_scope", "consent_status", "decision"]},
    {"id": "retailpharmacy.point_of_sale_reject_triage_packet", "name": "Point Of Sale Reject Triage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "medicaid.prescription_drugs", "healthcaregov.prior_authorization"], "one": "Triage pharmacy point-of-sale rejects with payer/source scope, reject reason, patient cost caveat, and receipt.", "problem": "Agents need payer and reject-reason receipts before routing benefit resolution.", "receipts": ["patient_ref", "claim_ref", "reject_scope", "coverage_status", "decision"]},
    {"id": "retailpharmacy.inventory_substitution_shortage_packet", "name": "Retail Inventory Substitution Shortage Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.drug_shortages", "dailymed.labels", "fda.ndc_directory"], "one": "Route shortage substitutions with product/source scope, inventory caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need shortage and substitution receipts before routing retail alternatives.", "receipts": ["product_ref", "shortage_ref", "substitution_scope", "review_status", "decision"]},
    {"id": "retailpharmacy.medication_disposal_takeback_packet", "name": "Medication Disposal Takeback Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.disposal_unused_medicines", "dea.take_back_day", "hhs.hipaa_privacy_rule"], "one": "Coordinate medication disposal guidance with product/source scope, take-back option, privacy caveat, and receipt.", "problem": "Agents need disposal-source receipts before routing take-back or disposal guidance.", "receipts": ["patient_ref", "product_ref", "disposal_scope", "takeback_status", "decision"]},
    {"id": "retailpharmacy.adverse_event_report_routing_packet", "name": "Retail Adverse Event Report Routing Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route adverse-event reports with medication/source scope, severity caveat, FDA reporting context, and pharmacist receipt.", "problem": "Agents need adverse-event and reporting receipts before routing safety follow-up.", "receipts": ["patient_ref", "medication_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "retailpharmacy.otc_drug_interaction_screening_packet", "name": "OTC Drug Interaction Screening Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.drug_information", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Screen OTC interactions with medication/source scope, condition caveat, pharmacist review, and receipt.", "problem": "Agents need OTC and medication-list receipts before routing nonprescription counseling.", "receipts": ["patient_ref", "otc_product_ref", "interaction_scope", "review_status", "decision"]},
    {"id": "mailorderpharmacy.enrollment_address_verification_packet", "name": "Mail-Order Enrollment Address Verification Packet", "cat": "legal_ops", "score": 49, "sources": ["hhs.hipaa_privacy_rule", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Verify mail-order enrollment and address changes with identity, authorized recipient, privacy boundary, and receipt.", "problem": "Agents need identity and address receipts before routing mail-order pharmacy shipments.", "receipts": ["patient_ref", "enrollment_ref", "address_scope", "verification_status", "decision"]},
    {"id": "mailorderpharmacy.shipment_temperature_exception_packet", "name": "Mail-Order Shipment Temperature Exception Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.dscsa", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Review mail-order temperature exceptions with product/source scope, exposure evidence, pharmacist release decision, and receipt.", "problem": "Agents need shipment-temperature and release receipts before replacing or releasing mailed medications.", "receipts": ["shipment_ref", "product_ref", "temperature_scope", "release_status", "decision"]},
    {"id": "mailorderpharmacy.lost_delayed_package_resolution_packet", "name": "Lost Delayed Package Resolution Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "fda.dscsa"], "one": "Resolve lost or delayed packages with shipment/source scope, medication urgency, authorized message, and receipt.", "problem": "Agents need shipment and message receipts before routing mail-order replacement or follow-up.", "receipts": ["patient_ref", "shipment_ref", "urgency_scope", "message_status", "decision"]},
    {"id": "mailorderpharmacy.ninety_day_supply_alignment_packet", "name": "Ninety-Day Supply Alignment Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.part_d", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Align 90-day supplies with medication/source scope, benefit caveat, patient consent, and receipt.", "problem": "Agents need supply, benefit, and consent receipts before changing mail-order fulfillment cadence.", "receipts": ["patient_ref", "medication_ref", "supply_scope", "consent_status", "decision"]},
    {"id": "medaccess.patient_assistance_screening_packet", "name": "Patient Assistance Screening Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.extra_help_drug_costs", "medicaid.prescription_drugs", "hhs.hipaa_privacy_rule"], "one": "Screen patient assistance options with medication/source scope, eligibility caveat, consent, and receipt.", "problem": "Agents need assistance and consent receipts before routing medication access support.", "receipts": ["patient_ref", "medication_ref", "eligibility_scope", "consent_status", "decision"]},
    {"id": "medaccess.copay_savings_eligibility_packet", "name": "Copay Savings Eligibility Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.part_d", "medicare.extra_help_drug_costs", "medicaid.prescription_drugs"], "one": "Prepare copay savings eligibility packets with payer/source scope, assistance caveat, patient consent, and receipt.", "problem": "Agents need payer and eligibility receipts before routing cost-support options.", "receipts": ["patient_ref", "payer_ref", "savings_scope", "consent_status", "decision"]},
    {"id": "medaccess.prior_fill_bridge_packet", "name": "Prior Fill Bridge Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "dailymed.labels"], "one": "Prepare prior-fill bridge packets with medication/source scope, coverage delay caveat, days-supply plan, and receipt.", "problem": "Agents need coverage-delay and bridge-plan receipts before routing access gaps.", "receipts": ["patient_ref", "medication_ref", "bridge_scope", "coverage_status", "decision"]},
    {"id": "retailadherence.refill_gap_outreach_packet", "name": "Retail Refill Gap Outreach Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.medication_safety", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare refill-gap outreach with medication/source scope, authorized recipient, no-sensitive-content message, and receipt.", "problem": "Agents need adherence and message-boundary receipts before contacting patients.", "receipts": ["patient_ref", "medication_ref", "gap_scope", "message_status", "decision"]},
    {"id": "retailadherence.synchronization_followup_packet", "name": "Retail Synchronization Follow-Up Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.part_d", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate retail med-sync follow-up with aligned refill scope, patient consent, benefit caveat, and receipt.", "problem": "Agents need med-sync and consent receipts before routing synchronized refill follow-up.", "receipts": ["patient_ref", "medsync_ref", "alignment_scope", "consent_status", "decision"]},
    {"id": "retailadherence.medication_pickup_reminder_packet", "name": "Medication Pickup Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medicare.part_d"], "one": "Send pickup reminders with prescription scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need recipient and message receipts before sending retail pickup reminders.", "receipts": ["patient_ref", "prescription_ref", "authorized_recipient", "message_status", "decision"]},
    {"id": "retailbenefits.part_d_formulary_cost_review_packet", "name": "Part D Formulary Cost Review Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "medicare.extra_help_drug_costs", "dailymed.labels"], "one": "Review Part D formulary and cost context with drug/source scope, Extra Help caveat, patient consent, and receipt.", "problem": "Agents need payer and cost receipts before explaining retail medication options.", "receipts": ["patient_ref", "drug_ref", "coverage_scope", "cost_support_status", "decision"]},
    {"id": "retailauth.prior_authorization_followup_packet", "name": "Retail Prior Authorization Follow-Up Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "dailymed.labels"], "one": "Track retail prior-authorization follow-up with medication/source scope, payer status, appeal caveat, and receipt.", "problem": "Agents need payer-status and evidence receipts before routing authorization follow-up.", "receipts": ["patient_ref", "authorization_ref", "medication_scope", "payer_status", "decision"]},
    {"id": "retailrecall.patient_lot_recall_notice_packet", "name": "Patient Lot Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "twilio.messaging_compliance"], "one": "Prepare patient lot-recall notices with product/source scope, affected fill match, authorized message, and pharmacist receipt.", "problem": "Agents need lot and patient-match receipts before notifying patients about retail recalls.", "receipts": ["patient_ref", "lot_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Community prescription intake, counseling, refill, interaction, controlled-substance, antibiotic, vaccine, OTC, or adverse-event workflow completed without prescription/source scope, patient identity, counseling caveat, pharmacist review, controlled-substance boundary, and receipt", "url": URLS["dailymed.labels"], "reason": "Community pharmacy workflows can affect medication safety, counseling, controlled substances, immunization screening, OTC interactions, and adverse-event routing.", "risk": "unsafe", "safe_alternative": "Use prescription intake, new-prescription counseling, refill resolution, interaction/allergy review, controlled-substance due diligence, outpatient antibiotic counseling, vaccine walk-in screening, OTC screening, and adverse-event routing packets."},
    {"item": "Retail point-of-sale reject, shortage substitution, disposal/take-back, or inventory workflow completed without payer/source context, product/NDC scope, shortage or disposal source, pharmacist review, and receipt", "url": URLS["fda.drug_shortages"], "reason": "Retail benefit and inventory workflows can misroute patients or products when payer, product, shortage, disposal, or pharmacist-review evidence is missing.", "risk": "financial", "safe_alternative": "Use POS reject triage, inventory substitution shortage, and medication disposal take-back packets."},
    {"item": "Mail-order enrollment, address change, temperature exception, lost/delayed package, replacement, or 90-day supply alignment completed without identity verification, shipment/product scope, temperature evidence, patient consent, authorized recipient, and receipt", "url": URLS["fda.dscsa"], "reason": "Mail-order workflows can expose PHI or mishandle shipped medication when address, shipment, product, temperature, consent, or recipient evidence is missing.", "risk": "privacy", "safe_alternative": "Use mail-order enrollment address verification, temperature exception, lost/delayed package resolution, and 90-day supply alignment packets."},
    {"item": "Medication access, patient assistance, copay savings, prior-fill bridge, refill gap outreach, synchronization follow-up, or pickup reminder completed without payer/source context, patient consent, authorized message boundary, financial caveat, and receipt", "url": URLS["medicare.extra_help_drug_costs"], "reason": "Medication access and adherence workflows require payer, eligibility, consent, cost, and messaging boundaries before outreach or plan changes.", "risk": "financial", "safe_alternative": "Use patient assistance, copay savings, prior-fill bridge, refill gap outreach, synchronization follow-up, and pickup reminder packets."},
    {"item": "Retail formulary review, prior authorization follow-up, appeal, drug recall, lot recall, or patient notice completed without payer/source context, affected fill or lot match, evidence, authorized recipient, opt-out, pharmacist review, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Retail benefits, authorizations, and recall notices vary by payer, drug, lot, fill history, appeal status, and authorized recipient.", "risk": "financial", "safe_alternative": "Use Part D formulary cost review, retail prior authorization follow-up, and patient lot recall notice packets."},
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
    marker = "## Batch 117 - Community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for FDA NDC, DSCSA, drug shortages, recalls, MedWatch, Medication Guides, unused medicine disposal, DailyMed, RxNorm, MedlinePlus drug information, DEA controlled substances and take-back day, CDC outpatient antibiotic stewardship, medication safety, immunization schedules and VIS, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["community pharmacy intake counseling refill interaction controlled-substance antibiotic vaccine OTC and adverse-event workflow", "retail pharmacy POS reject shortage substitution disposal take-back and inventory workflow", "mail-order pharmacy enrollment address verification temperature exception package resolution and 90-day alignment workflow", "medication access assistance copay bridge adherence outreach sync and pickup workflow", "retail benefits formulary prior authorization appeal recall and lot-notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["community prescription intake endpoint", "retail POS reject triage endpoint", "mail-order shipment exception endpoint", "refill gap outreach endpoint", "patient lot recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["community refill resolution worker", "retail shortage substitution worker", "mail-order package resolution worker", "retail adherence outreach worker", "retail recall notice worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["community prescription counseling reviewer", "retail benefit reject reviewer", "mail-order shipment exception reviewer", "medication access eligibility reviewer", "retail recall patient notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["community prescription intake MCP tool", "retail POS reject MCP tool", "mail-order shipment MCP tool", "retail adherence MCP tool", "retail recall MCP tool"])
    write_json(ROOT / "catalog" / "community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.community_retail_mailorder_medication_access_adherence_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-worker-actions.md").write_text(f"""# Community Pharmacy, Retail Pharmacy, Mail-Order Pharmacy, Medication Access, Adherence, Benefits, Authorization, And Recall Worker Actions

Batch 117 completed: `{NOW}`

This slice adds community prescription intake triage, new-prescription
counseling, refill request resolution, drug-interaction/allergy review,
controlled-substance due diligence, outpatient antibiotic counseling, retail
vaccine walk-in screening, point-of-sale reject triage, inventory substitution
for shortages, medication disposal/take-back, adverse-event routing, OTC drug
interaction screening, mail-order enrollment/address verification, shipment
temperature exception review, lost/delayed package resolution, 90-day supply
alignment, patient assistance screening, copay savings eligibility, prior-fill
bridges, refill-gap outreach, synchronization follow-up, pickup reminders, Part
D formulary cost review, prior-authorization follow-up, and patient lot-recall
notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Community pharmacy workflows need prescription, patient match, counseling,
  allergy/interaction, controlled-substance, antibiotic, vaccine, OTC,
  adverse-event, and pharmacist receipts.
- Retail workflows need payer reject, product/NDC, shortage, substitution,
  disposal/take-back, inventory, and pharmacist-review receipts.
- Mail-order workflows need identity, address, shipment, product, temperature,
  delivery exception, consent, authorized-recipient, and release receipts.
- Medication access and adherence workflows need eligibility, payer, copay,
  bridge supply, refill gap, synchronization, pickup, consent, and message
  receipts.
- Retail benefits, authorization, and recall workflows need payer/source,
  formulary, appeal, drug/product, lot/fill match, authorized-recipient,
  opt-out, and pharmacist-review receipts.

## Honest Gaps

- No package was installed and no FDA, DailyMed, RxNorm, MedlinePlus, DEA, CDC,
  Medicare, Medicaid, HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid
  API, secret, browser, container, community pharmacy system, retail pharmacy
  system, mail-order pharmacy system, payer portal, authorization platform,
  dispensing system, inventory system, shipping system, messaging platform, or
  production pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any community, retail, mail-order,
  medication-access, adherence, benefit, authorization, messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "community-retail-mailorder-medication-access-adherence-benefits-authorization-recall.md"
    marker = "## Batch 117 Expansion"
    text = path.read_text() if path.exists() else "# Community / Retail / Mail-Order / Medication Access / Adherence / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Community pharmacy: prescription intake, counseling, refill resolution,
  interaction/allergy review, controlled-substance due diligence, antibiotic
  counseling, vaccine screening, adverse-event routing, and OTC screening.
- Retail pharmacy: point-of-sale rejects, shortage substitution, disposal and
  take-back, inventory, and patient pickup.
- Mail-order pharmacy: enrollment/address verification, temperature exceptions,
  lost/delayed package resolution, and 90-day supply alignment.
- Medication access and adherence: patient assistance, copay savings, prior-fill
  bridges, refill-gap outreach, med-sync follow-up, and pickup reminders.
- Benefits and recall: Part D formulary/cost review, prior-authorization
  follow-up, and patient lot-recall notices.

Representative Batch 117 action IDs:

{action_ids}

Primary Batch 117 report:

```text
/home/username/code_projects/common-capability-actions/reports/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred seventeen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 117 added community pharmacy, retail pharmacy, mail-order pharmacy,
medication access, adherence, benefits, prior authorization, and recall workflow
actions. High-fit additions include prescription intake triage, new-prescription
counseling, refill resolution, interaction/allergy review, controlled-substance
due diligence, outpatient antibiotic counseling, vaccine walk-in screening, POS
reject triage, shortage substitution, medication disposal/take-back,
adverse-event routing, OTC interaction screening, mail-order enrollment/address
verification, shipment temperature exceptions, lost/delayed package resolution,
90-day supply alignment, patient assistance, copay savings, prior-fill bridges,
refill-gap outreach, synchronization follow-up, pickup reminders, formulary
cost review, prior-authorization follow-up, and lot-recall notices.

Strategic finding:

Teleon should treat community and retail pharmacy work as prescription,
patient, medication, product, shipment, payer, adherence, authorization, recall,
authorized-recipient, and pharmacist-review receipt work. Agents need patient,
prescription, medication, product, shipment, benefit, authorization, recall,
source, review, and message receipts before summarizing, dispensing, messaging,
shipping, authorizing, notifying, or closing these workflows.

No packages were installed. No FDA, DailyMed, RxNorm, MedlinePlus, DEA, CDC,
Medicare, Medicaid, HealthCare.gov, HHS, NIST, Twilio, cloud, paid API, secret,
browser, container, community pharmacy system, retail pharmacy system,
mail-order pharmacy system, payer portal, authorization platform, dispensing
system, inventory system, shipping system, messaging platform, or production
pharmacy system was used by this batch.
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
        "FDA NDC, DSCSA, shortages, recalls, MedWatch, Medication Guides, disposal, DailyMed, RxNorm, MedlinePlus drug information, DEA controlled substances and take-back, CDC outpatient stewardship, medication safety, immunization schedules and VIS, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization/appeals, HHS HIPAA, NIST, and Twilio sources",
        "Community and retail workflows covering prescription intake, counseling, refill resolution, interaction/allergy review, controlled-substance due diligence, antibiotic counseling, vaccine screening, POS rejects, shortages, disposal, adverse events, and OTC screening",
        "Mail-order, medication access, adherence, benefits, authorization, and recall workflows covering enrollment/address verification, temperature exceptions, delayed packages, 90-day supply, assistance, copay savings, fill bridges, refill outreach, med-sync, pickup reminders, formulary/cost review, prior authorization, and lot-recall notices",
    ]
    state["batch_117"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_117"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 117 - Community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows"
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
- Added `catalog/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Community pharmacy workflows need prescription, patient match, counseling,
  allergy/interaction, controlled-substance, antibiotic, vaccine, OTC,
  adverse-event, and pharmacist receipts.
- Retail workflows need payer reject, product/NDC, shortage, substitution,
  disposal/take-back, inventory, and pharmacist-review receipts.
- Mail-order workflows need identity, address, shipment, product, temperature,
  delivery exception, consent, authorized-recipient, and release receipts.
- Medication access and adherence workflows need eligibility, payer, copay,
  bridge supply, refill gap, synchronization, pickup, consent, and message
  receipts.
- Retail benefits, authorization, and recall workflows need payer/source,
  formulary, appeal, drug/product, lot/fill match, authorized-recipient,
  opt-out, and pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FDA, DailyMed, RxNorm, MedlinePlus, DEA, CDC, Medicare, Medicaid,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, community pharmacy system, retail pharmacy system, mail-order
  pharmacy system, payer portal, authorization platform, dispensing system,
  inventory system, shipping system, messaging platform, or production pharmacy
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 117" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 117

Completed community pharmacy, retail pharmacy, mail-order pharmacy, medication
access, adherence, benefits, authorization, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-worker-actions.md
```

New high-fit community, retail, mail-order, access, adherence, benefits,
authorization, and recall candidates:

- `communitypharmacy.prescription_intake_triage_packet`
- `communitypharmacy.drug_interaction_allergy_review_packet`
- `communitypharmacy.controlled_substance_due_diligence_packet`
- `retailpharmacy.vaccine_walkin_screening_packet`
- `retailpharmacy.point_of_sale_reject_triage_packet`
- `mailorderpharmacy.enrollment_address_verification_packet`
- `mailorderpharmacy.shipment_temperature_exception_packet`
- `medaccess.patient_assistance_screening_packet`
- `retailauth.prior_authorization_followup_packet`
- `retailrecall.patient_lot_recall_notice_packet`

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
