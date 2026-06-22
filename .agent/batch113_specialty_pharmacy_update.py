#!/usr/bin/env python3
"""Append Batch 113 specialty pharmacy, infusion, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall actions."""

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
BATCH = 113
SLICE = "specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows"
NEXT_SLICE = "long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows"

SOURCES = [
    ("cms.home_infusion_therapy", "CMS Home Infusion Therapy Services", "https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy", "CMS", "Official CMS context for Medicare home infusion therapy services."),
    ("fda.precision_medicine", "FDA Precision Medicine", "https://www.fda.gov/medical-devices/in-vitro-diagnostics/precision-medicine", "FDA", "Official FDA context for precision medicine and diagnostics."),
    ("fda.pharmacogenomic_biomarkers", "FDA Table Of Pharmacogenomic Biomarkers In Drug Labeling", "https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling", "FDA", "Official FDA context for pharmacogenomic biomarkers in drug labeling."),
    ("medlineplus.genetic_testing", "MedlinePlus Genetic Testing", "https://medlineplus.gov/genetictesting.html", "National Library of Medicine", "Official MedlinePlus context for genetic testing."),
    ("fda.dscsa", "FDA Drug Supply Chain Security Act", "https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies", "FDA", "Official FDA context for DSCSA law and policies."),
    ("fda.vaccines_blood_biologics", "FDA Vaccines, Blood And Biologics", "https://www.fda.gov/vaccines-blood-biologics", "FDA", "Official FDA context for biologics and related products."),
    ("fda.compounding", "FDA Human Drug Compounding", "https://www.fda.gov/drugs/human-drug-compounding", "FDA", "Official FDA context for human drug compounding."),
    ("fda.rems", "FDA Risk Evaluation And Mitigation Strategies", "https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm", "FDA", "Official FDA REMS lookup and program context."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare context for Part D drug coverage."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare context for Extra Help and drug costs."),
    ("medicaid.prescription_drugs", "Medicaid Prescription Drugs", "https://www.medicaid.gov/medicaid/prescription-drugs", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid prescription drugs."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("cdc.vaccine_storage_handling_toolkit", "CDC Vaccine Storage And Handling Toolkit", "https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf", "CDC", "Official CDC storage and handling toolkit for vaccine cold-chain practices."),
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
        "deterministic_first_path": str(spec.get("det", "collect_specialty_pharmacy_infusion_pharmacogenomics_delivery_cold_chain_benefit_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_specialty_pharmacy_infusion_pharmacogenomics_delivery_cold_chain_benefit_authorization_or_recall_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_drug_infusion_genomic_delivery_cold_chain_benefit_authorization_or_recall_scope_recorded",
            "clinical_pharmacist_privacy_financial_temperature_safety_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_drug_infusion_genomic_delivery_cold_chain_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_specialty_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_specialty_pharmacy_infusion_pharmacogenomics_delivery_cold_chain_benefit_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_specialty_pharmacy_infusion_pharmacogenomics_delivery_cold_chain_benefit_authorization_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_specialty_drug_infusion_genomic_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_specialty_pharmacy_infusion_genomic_delivery_cold_chain_benefit_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_drug_infusion_genomic_delivery_cold_chain_benefit_authorization_recall_ref",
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
    {"id": "specialtypharmacy.patient_onboarding_packet", "name": "Specialty Pharmacy Patient Onboarding Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.medication_guides", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare specialty pharmacy onboarding with therapy source, consent, counseling scope, access barriers, and receipt.", "problem": "Agents need onboarding, counseling, and privacy receipts before routing specialty therapy support.", "receipts": ["patient_ref", "therapy_ref", "onboarding_scope", "counseling_status", "decision"]},
    {"id": "specialtypharmacy.therapy_start_readiness_packet", "name": "Specialty Therapy Start Readiness Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.medication_guides", "fda.rems", "hhs.hipaa_privacy_rule"], "one": "Coordinate specialty therapy starts with REMS/source scope, training status, payer status, shipment readiness, and receipt.", "problem": "Agents need therapy-start receipts before coordinating shipment, education, or prescriber follow-up.", "receipts": ["patient_ref", "therapy_ref", "rems_status", "shipment_readiness", "decision"]},
    {"id": "specialtypharmacy.rems_limited_distribution_packet", "name": "REMS Limited Distribution Packet", "cat": "legal_ops", "score": 50, "sources": ["fda.rems", "fda.medication_guides", "hhs.hipaa_privacy_rule"], "one": "Verify REMS or limited-distribution requirements with drug/source scope, enrollment, prescriber/pharmacy status, and receipt.", "problem": "Agents need restricted-distribution receipts before routing specialty medication fulfillment.", "receipts": ["patient_ref", "drug_ref", "restriction_scope", "enrollment_status", "decision"]},
    {"id": "specialtypharmacy.adverse_event_monitoring_packet", "name": "Specialty Adverse Event Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medication_guides", "dailymed.labels"], "one": "Route specialty adverse-event monitoring with symptom/source scope, severity caveat, pharmacist review, and receipt.", "problem": "Agents need adverse-event and pharmacist-review receipts before triaging specialty medication concerns.", "receipts": ["patient_ref", "drug_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "specialtypharmacy.drug_shortage_continuity_packet", "name": "Specialty Drug Shortage Continuity Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.drug_shortages", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare shortage continuity packets with product/source scope, alternative caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need shortage-source and alternative-review receipts before routing specialty continuity plans.", "receipts": ["patient_ref", "drug_ref", "shortage_status", "review_status", "decision"]},
    {"id": "specialtypharmacy.biosimilar_switch_review_packet", "name": "Biosimilar Switch Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.vaccines_blood_biologics", "dailymed.labels", "healthcaregov.prior_authorization"], "one": "Review biosimilar switch requests with biologic/source scope, payer caveat, prescriber approval, and receipt.", "problem": "Agents need biologic, payer, and prescriber receipts before routing biosimilar switch workflows.", "receipts": ["patient_ref", "biologic_ref", "switch_scope", "prescriber_approval_status", "decision"]},
    {"id": "infusionpharmacy.home_infusion_intake_packet", "name": "Home Infusion Intake Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cms.home_infusion_therapy", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare home-infusion intake with order/source scope, home setting, training needs, consent, and receipt.", "problem": "Agents need infusion-intake receipts before coordinating supplies, nursing, pharmacy, or payer steps.", "receipts": ["patient_ref", "infusion_order_ref", "home_setting_scope", "training_status", "decision"]},
    {"id": "infusionpharmacy.infusion_plan_of_care_packet", "name": "Infusion Plan Of Care Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cms.home_infusion_therapy", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate infusion plans of care with medication/source, administration schedule, monitoring scope, and receipt.", "problem": "Agents need plan-of-care and monitoring receipts before routing home-infusion tasks.", "receipts": ["patient_ref", "plan_of_care_ref", "administration_scope", "monitoring_status", "decision"]},
    {"id": "infusionpharmacy.compounded_sterile_preparation_packet", "name": "Compounded Sterile Preparation Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.compounding", "cms.home_infusion_therapy", "hhs.hipaa_security_rule"], "one": "Track compounded sterile preparation with order/source scope, preparation boundary, release status, and receipt.", "problem": "Agents need compounding and release receipts before coordinating infusion product fulfillment.", "receipts": ["order_ref", "preparation_ref", "release_scope", "review_status", "decision"]},
    {"id": "infusionpharmacy.hazardous_drug_handling_packet", "name": "Hazardous Drug Handling Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.compounding", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Route hazardous-drug handling packets with drug/source scope, handling boundary, trained-user caveat, and receipt.", "problem": "Agents need handling and safety receipts before routing specialty or infusion hazardous-drug workflows.", "receipts": ["drug_ref", "handling_ref", "safety_scope", "review_status", "decision"]},
    {"id": "infusionpharmacy.line_access_supply_packet", "name": "Line Access Supply Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cms.home_infusion_therapy", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate infusion line-access supplies with order/source scope, delivery plan, patient training, and receipt.", "problem": "Agents need supply and training receipts before coordinating infusion access materials.", "receipts": ["patient_ref", "supply_ref", "delivery_scope", "training_status", "decision"]},
    {"id": "infusionpharmacy.infusion_reaction_followup_packet", "name": "Infusion Reaction Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "cms.home_infusion_therapy"], "one": "Route infusion-reaction follow-up with reaction/source scope, severity caveat, clinician escalation, and receipt.", "problem": "Agents need reaction and escalation receipts before contacting patients or prescribers after infusion events.", "receipts": ["patient_ref", "reaction_ref", "severity_scope", "escalation_status", "decision"]},
    {"id": "pharmacogenomics.test_order_consent_packet", "name": "Pharmacogenomics Test Order Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.precision_medicine", "medlineplus.genetic_testing", "hhs.hipaa_privacy_rule"], "one": "Prepare pharmacogenomics test-order consent with purpose/source scope, privacy caveat, ordering clinician, and receipt.", "problem": "Agents need genomic consent and privacy receipts before routing PGx testing workflows.", "receipts": ["patient_ref", "test_order_ref", "consent_scope", "privacy_status", "decision"]},
    {"id": "pharmacogenomics.result_interpretation_packet", "name": "Pharmacogenomics Result Interpretation Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.pharmacogenomic_biomarkers", "medlineplus.genetic_testing", "dailymed.labels"], "one": "Route PGx result interpretation with variant/source scope, drug-label caveat, clinician review, and receipt.", "problem": "Agents need biomarker and clinician-review receipts before summarizing PGx implications.", "receipts": ["patient_ref", "test_result_ref", "biomarker_scope", "review_status", "decision"]},
    {"id": "pharmacogenomics.drug_label_biomarker_match_packet", "name": "Drug Label Biomarker Match Packet", "cat": "data_validation", "score": 50, "sources": ["fda.pharmacogenomic_biomarkers", "dailymed.labels", "nlm.rxnorm"], "one": "Match drug labels to pharmacogenomic biomarkers with normalized medication/source scope and receipt.", "problem": "Agents need label and biomarker receipts before routing PGx decision support.", "receipts": ["drug_ref", "biomarker_ref", "label_match_scope", "normalization_status", "decision"]},
    {"id": "pharmacogenomics.privacy_family_implication_packet", "name": "Pharmacogenomics Privacy Family Implication Packet", "cat": "legal_ops", "score": 49, "sources": ["medlineplus.genetic_testing", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Track PGx privacy boundaries with genetic-data scope, family implication caveat, recipient authorization, and receipt.", "problem": "Agents need genetic-data privacy receipts before sharing or summarizing PGx results.", "receipts": ["patient_ref", "genetic_data_ref", "recipient_scope", "privacy_status", "decision"]},
    {"id": "homedelivery.specialty_delivery_scheduling_packet", "name": "Specialty Delivery Scheduling Packet", "cat": "notification_alerting", "score": 49, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "fda.dscsa"], "one": "Schedule specialty delivery with product/source scope, authorized recipient, no-sensitive-content message, and receipt.", "problem": "Agents need delivery and recipient receipts before messaging patients about specialty shipments.", "receipts": ["patient_ref", "shipment_ref", "authorized_recipient", "message_status", "decision"]},
    {"id": "homedelivery.signature_copay_consent_packet", "name": "Signature Copay Consent Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.part_d", "medicare.extra_help_drug_costs", "hhs.hipaa_privacy_rule"], "one": "Prepare signature and copay consent packets with shipment, cost, benefit caveat, authorized signer, and receipt.", "problem": "Agents need cost and signature receipts before routing high-cost specialty delivery workflows.", "receipts": ["patient_ref", "shipment_ref", "copay_scope", "signature_status", "decision"]},
    {"id": "homedelivery.address_change_privacy_packet", "name": "Specialty Address Change Privacy Packet", "cat": "legal_ops", "score": 48, "sources": ["hhs.hipaa_privacy_rule", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Verify specialty delivery address changes with patient identity, privacy boundary, authorized message, and receipt.", "problem": "Agents need identity and privacy receipts before changing specialty shipment destinations.", "receipts": ["patient_ref", "address_change_ref", "identity_status", "privacy_status", "decision"]},
    {"id": "coldchain.specialty_temperature_lane_packet", "name": "Specialty Temperature Lane Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cdc.vaccine_storage_handling_toolkit", "fda.dscsa", "hhs.hipaa_security_rule"], "one": "Track specialty temperature lanes with product/source scope, logger requirement, release criteria, and receipt.", "problem": "Agents need temperature-lane receipts before scheduling cold-chain specialty shipments.", "receipts": ["product_ref", "lane_ref", "temperature_scope", "release_status", "decision"]},
    {"id": "coldchain.excursion_quarantine_review_packet", "name": "Cold Chain Excursion Quarantine Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.vaccine_storage_handling_toolkit", "fda.dscsa", "fda.medwatch"], "one": "Review cold-chain excursions with temperature evidence, product/source scope, quarantine decision, and receipt.", "problem": "Agents need excursion and quarantine receipts before releasing or replacing cold-chain products.", "receipts": ["product_ref", "excursion_ref", "temperature_evidence", "quarantine_status", "decision"]},
    {"id": "coldchain.returned_product_disposition_packet", "name": "Returned Specialty Product Disposition Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.dscsa", "fda.recalls_market_withdrawals_safety_alerts", "hhs.hipaa_security_rule"], "one": "Route returned specialty product disposition with product/source, custody, temperature, recall, and destruction/return receipt.", "problem": "Agents need chain-of-custody and disposition receipts before processing returned specialty products.", "receipts": ["product_ref", "return_ref", "custody_scope", "disposition_status", "decision"]},
    {"id": "specialtybenefits.benefit_investigation_packet", "name": "Specialty Benefit Investigation Packet", "cat": "finance_accounting", "score": 50, "sources": ["medicare.part_d", "medicaid.prescription_drugs", "healthcaregov.prior_authorization"], "one": "Prepare specialty benefit investigations with payer/source scope, therapy, site-of-care, copay caveat, and receipt.", "problem": "Agents need payer and therapy receipts before routing specialty benefit or access workflows.", "receipts": ["patient_ref", "benefit_ref", "therapy_scope", "payer_status", "decision"]},
    {"id": "specialtyauth.clinical_prior_authorization_packet", "name": "Specialty Clinical Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "dailymed.labels"], "one": "Prepare specialty prior-authorization packets with diagnosis, therapy/source scope, criteria evidence, appeal caveat, and receipt.", "problem": "Agents need clinical evidence and payer receipts before routing specialty prior authorizations.", "receipts": ["patient_ref", "authorization_ref", "therapy_scope", "evidence_status", "decision"]},
    {"id": "specialtyrecall.specialty_product_recall_notice_packet", "name": "Specialty Product Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "twilio.messaging_compliance"], "one": "Prepare specialty recall notices with product/source scope, patient fill or shipment match, pharmacist review, and receipt.", "problem": "Agents need recall, fill-match, and message receipts before notifying patients about specialty product recalls.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Specialty pharmacy onboarding, therapy-start, REMS, limited-distribution, adverse-event, shortage, or biosimilar switch workflow completed without therapy/source scope, patient consent, REMS or restriction status, prescriber/pharmacist review, and receipt", "url": URLS["fda.rems"], "reason": "Specialty pharmacy workflows involve restricted therapies, high-cost products, clinical monitoring, adverse events, shortage continuity, and payer/prescriber dependencies.", "risk": "unsafe", "safe_alternative": "Use specialty onboarding, therapy-start readiness, REMS limited distribution, adverse-event monitoring, shortage continuity, and biosimilar switch review packets."},
    {"item": "Home infusion intake, plan of care, compounded sterile preparation, hazardous-drug handling, line-access supply, or infusion-reaction follow-up completed without order/source scope, compounding/release boundary, training, clinician escalation, and receipt", "url": URLS["cms.home_infusion_therapy"], "reason": "Infusion workflows can affect sterile preparation, administration, line supplies, home care, hazardous handling, and reaction escalation.", "risk": "unsafe", "safe_alternative": "Use home infusion intake, infusion plan of care, compounded sterile preparation, hazardous handling, line access supply, and infusion reaction packets."},
    {"item": "Pharmacogenomics test order, result interpretation, drug-label biomarker match, or genetic-data sharing completed without patient consent, biomarker/source scope, drug-label caveat, genetic privacy boundary, clinician review, and receipt", "url": URLS["fda.pharmacogenomic_biomarkers"], "reason": "Pharmacogenomics workflows involve genetic privacy, family implications, clinical interpretation, and drug-label decision support.", "risk": "privacy", "safe_alternative": "Use PGx test-order consent, result interpretation, drug label biomarker match, and privacy family implication packets."},
    {"item": "Specialty home delivery, signature, copay, address change, cold-chain lane, temperature excursion, returned-product disposition, or chain-of-custody workflow completed without product/source scope, identity or authorized recipient, temperature evidence, custody, opt-out, and receipt", "url": URLS["fda.dscsa"], "reason": "Specialty delivery and cold-chain workflows can leak sensitive data or mishandle expensive temperature-sensitive products.", "risk": "privacy", "safe_alternative": "Use specialty delivery scheduling, signature/copay consent, address change privacy, specialty temperature lane, excursion quarantine review, and returned product disposition packets."},
    {"item": "Specialty benefit investigation, clinical prior authorization, exception, appeal, recall, shortage, or patient notice completed without payer/source context, drug/product scope, evidence, financial consent, fill/shipment match, pharmacist review, authorized recipient, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Specialty benefits, authorization, recall, and notice workflows vary by therapy, payer, product, fill/shipment history, and clinical evidence.", "risk": "financial", "safe_alternative": "Use specialty benefit investigation, clinical prior authorization, and specialty product recall notice packets."},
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
    marker = "## Batch 113 - Specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CMS home infusion therapy, FDA precision medicine, pharmacogenomic biomarkers, DSCSA, biologics, compounding, REMS, drug shortages, MedWatch, recalls, Medication Guides, DailyMed, RxNorm, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, CDC vaccine storage/handling, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["specialty pharmacy onboarding REMS adverse-event shortage and biosimilar workflow", "home infusion intake plan-of-care compounding hazardous-handling and reaction workflow", "pharmacogenomics consent result drug-label biomarker and privacy workflow", "specialty home delivery cold-chain excursion and returned-product workflow", "specialty benefit investigation prior authorization and recall notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["specialty onboarding packet endpoint", "home infusion intake endpoint", "PGx biomarker match endpoint", "cold-chain excursion endpoint", "specialty prior authorization endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["specialty therapy-start readiness worker", "infusion plan-of-care worker", "PGx drug-label match worker", "cold-chain returned-product disposition worker", "specialty recall notice worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["specialty REMS boundary reviewer", "home infusion plan reviewer", "PGx privacy and label reviewer", "cold-chain excursion reviewer", "specialty authorization evidence reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["specialty pharmacy onboarding MCP tool", "home infusion MCP tool", "PGx biomarker MCP tool", "cold-chain excursion MCP tool", "specialty recall MCP tool"])
    write_json(ROOT / "catalog" / "specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.specialty_pharmacy_infusion_pharmacogenomics_home_delivery_cold_chain_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-worker-actions.md").write_text(f"""# Specialty Pharmacy, Infusion Pharmacy, Pharmacogenomics, Home Delivery, Cold Chain, Benefits, Authorization, And Recall Worker Actions

Batch 113 completed: `{NOW}`

This slice adds specialty patient onboarding, therapy-start readiness, REMS
limited-distribution verification, adverse-event monitoring, drug-shortage
continuity, biosimilar switch review, home infusion intake, infusion plans of
care, compounded sterile preparation, hazardous-drug handling, line-access
supplies, infusion reaction follow-up, pharmacogenomics test-order consent,
result interpretation, drug-label biomarker matching, genetic privacy/family
implication review, specialty delivery scheduling, signature/copay consent,
address-change privacy, specialty temperature lanes, excursion quarantine
review, returned-product disposition, specialty benefit investigation, clinical
prior authorization, and specialty product recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Specialty pharmacy workflows need therapy, REMS, limited-distribution,
  adverse-event, shortage, biosimilar, pharmacist, prescriber, and counseling
  receipts.
- Home infusion workflows need order, plan-of-care, compounding, hazardous
  handling, line supply, training, reaction, clinician-escalation, and release
  receipts.
- Pharmacogenomics workflows need consent, biomarker, drug-label, genetic
  privacy, family implication, and clinician-review receipts.
- Home-delivery and cold-chain workflows need identity, authorized-recipient,
  product, temperature, chain-of-custody, returned-product, and disposition
  receipts.
- Specialty benefits, authorization, and recall workflows need payer/source,
  therapy/product scope, evidence, appeal, fill/shipment match, financial
  consent, pharmacist review, and message receipts.

## Honest Gaps

- No package was installed and no CMS, FDA, DailyMed, RxNorm, Medicare,
  Medicaid, HealthCare.gov, CDC, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, specialty pharmacy system, infusion pharmacy
  system, EHR, e-prescribing network, payer portal, authorization platform,
  cold-chain logger, courier system, genetic testing system, messaging platform,
  or production pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any specialty pharmacy, infusion,
  pharmacogenomics, home delivery, cold-chain, benefit, authorization,
  messaging, recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall.md"
    marker = "## Batch 113 Expansion"
    text = path.read_text() if path.exists() else "# Specialty Pharmacy / Infusion / Pharmacogenomics / Home Delivery / Cold Chain / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Specialty pharmacy: onboarding, therapy-start readiness, REMS, limited
  distribution, adverse-event monitoring, shortage continuity, and biosimilar
  switch review.
- Infusion pharmacy: home infusion intake, plan of care, compounded sterile
  preparation, hazardous handling, line-access supplies, and reaction follow-up.
- Pharmacogenomics: test-order consent, result interpretation, drug-label
  biomarker matching, and genetic privacy.
- Home delivery and cold chain: delivery scheduling, signature/copay consent,
  address privacy, temperature lanes, excursions, and returned-product
  disposition.
- Benefits and recall: benefit investigation, clinical prior authorization, and
  specialty product recall notices.

Representative Batch 113 action IDs:

{action_ids}

Primary Batch 113 report:

```text
/home/username/code_projects/common-capability-actions/reports/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 113 added specialty pharmacy, infusion pharmacy, pharmacogenomics, home
delivery, cold chain, benefits, prior authorization, and recall workflow
actions. High-fit additions include specialty onboarding, therapy-start
readiness, REMS limited-distribution, adverse-event monitoring, shortage
continuity, biosimilar switch review, home infusion intake, infusion plan of
care, compounded sterile preparation, hazardous handling, line-access supplies,
infusion reaction follow-up, PGx consent, PGx result interpretation, drug-label
biomarker matching, genetic privacy, specialty delivery scheduling,
signature/copay consent, address privacy, specialty temperature lanes, cold
excursion quarantine, returned-product disposition, benefit investigation,
clinical prior authorization, and specialty recall notices.

Strategic finding:

Teleon should treat specialty pharmacy work as therapy, REMS, infusion,
genomic, delivery, temperature, chain-of-custody, payer, authorization, recall,
authorized-recipient, and pharmacist-review receipt work. Agents need patient,
drug, therapy, infusion, genomic result, shipment, product, temperature,
benefit, authorization, source, review, and message receipts before
summarizing, shipping, authorizing, escalating, dispensing, or closing these
workflows.

No packages were installed. No CMS, FDA, DailyMed, RxNorm, Medicare, Medicaid,
HealthCare.gov, CDC, HHS, NIST, Twilio, cloud, paid API, secret, browser,
container, specialty pharmacy system, infusion pharmacy system, EHR,
e-prescribing network, payer portal, authorization platform, cold-chain logger,
courier system, genetic testing system, messaging platform, or production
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
        "CMS home infusion therapy, FDA precision medicine, pharmacogenomic biomarkers, DSCSA, biologics, compounding, REMS, shortages, MedWatch, recalls, DailyMed, RxNorm, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization/appeals, CDC vaccine storage, HHS HIPAA, NIST, and Twilio sources",
        "Specialty and infusion workflows covering onboarding, therapy starts, REMS, limited distribution, adverse events, shortages, biosimilar switches, home infusion, plans of care, compounding, hazardous handling, supplies, and infusion reactions",
        "Pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows covering PGx consent, biomarker matching, genetic privacy, delivery scheduling, signature/copay consent, address changes, temperature lanes, excursions, returns, benefit investigations, clinical prior authorization, and recall notices",
    ]
    state["batch_113"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_113"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 113 - Specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows"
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
- Added `catalog/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Specialty pharmacy workflows need therapy, REMS, limited-distribution,
  adverse-event, shortage, biosimilar, pharmacist, prescriber, and counseling
  receipts.
- Home infusion workflows need order, plan-of-care, compounding, hazardous
  handling, line supply, training, reaction, clinician-escalation, and release
  receipts.
- Pharmacogenomics workflows need consent, biomarker, drug-label, genetic
  privacy, family implication, and clinician-review receipts.
- Home-delivery and cold-chain workflows need identity, authorized-recipient,
  product, temperature, chain-of-custody, returned-product, and disposition
  receipts.
- Specialty benefits, authorization, and recall workflows need payer/source,
  therapy/product scope, evidence, appeal, fill/shipment match, financial
  consent, pharmacist review, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CMS, FDA, DailyMed, RxNorm, Medicare, Medicaid, HealthCare.gov, CDC, HHS,
  NIST, Twilio, cloud resource, paid API, secret, browser, container,
  specialty pharmacy system, infusion pharmacy system, EHR, e-prescribing
  network, payer portal, authorization platform, cold-chain logger, courier
  system, genetic testing system, messaging platform, or production pharmacy
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 113" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 113

Completed specialty pharmacy, infusion pharmacy, pharmacogenomics, home
delivery, cold chain, benefits, authorization, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-worker-actions.md
```

New high-fit specialty pharmacy, infusion, pharmacogenomics, home delivery,
cold-chain, benefits, authorization, and recall candidates:

- `specialtypharmacy.patient_onboarding_packet`
- `specialtypharmacy.rems_limited_distribution_packet`
- `specialtypharmacy.adverse_event_monitoring_packet`
- `infusionpharmacy.home_infusion_intake_packet`
- `infusionpharmacy.infusion_plan_of_care_packet`
- `infusionpharmacy.infusion_reaction_followup_packet`
- `pharmacogenomics.result_interpretation_packet`
- `pharmacogenomics.drug_label_biomarker_match_packet`
- `coldchain.excursion_quarantine_review_packet`
- `specialtyauth.clinical_prior_authorization_packet`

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
