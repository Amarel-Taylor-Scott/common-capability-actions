#!/usr/bin/env python3
"""Append Batch 135 rare disease specialty pharmacy, orphan drug, genetic testing benefit, authorization, dispensing, adverse-event, access support, and recall actions."""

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
BATCH = 135
SLICE = "rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows"
NEXT_SLICE = "pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
REPORT = "rare-disease-specialty-pharmacy-orphan-drugs-genetic-testing-benefits-authorization-dispensing-adverse-event-access-support-recall-worker-actions.md"
PATTERNS = "rare-disease-specialty-pharmacy-orphan-drugs-genetic-testing-benefits-authorization-dispensing-adverse-event-access-support-recall-patterns.json"
USE_CASE = "rare-disease-specialty-pharmacy-orphan-drugs-genetic-testing-benefits-authorization-dispensing-adverse-event-access-support-recall.md"

SOURCES = [
    ("nih.gard", "NIH Genetic And Rare Diseases Information Center", "https://rarediseases.info.nih.gov/", "NIH / NCATS", "Official NIH GARD rare disease information resource."),
    ("fda.rare_diseases_medical_products", "FDA Developing Products For Rare Diseases And Conditions", "https://www.fda.gov/industry/developing-products-rare-diseases-conditions", "FDA", "Official FDA rare disease medical product development context."),
    ("fda.orphan_products", "FDA Office Of Orphan Products Development", "https://www.fda.gov/about-fda/office-clinical-policy-and-programs/office-orphan-products-development", "FDA", "Official FDA Office of Orphan Products Development context."),
    ("fda.orphan_drug_designations_approvals", "FDA Orphan Drug Designations And Approvals", "https://www.accessdata.fda.gov/scripts/opdlisting/oopd/", "FDA", "Official FDA orphan drug designation and approval database."),
    ("fda.expanded_access", "FDA Expanded Access", "https://www.fda.gov/news-events/public-health-focus/expanded-access", "FDA", "Official FDA expanded access context."),
    ("medlineplus.genetic_testing", "MedlinePlus Genetic Testing", "https://medlineplus.gov/genetictesting.html", "National Library of Medicine", "Official MedlinePlus genetic testing context."),
    ("ncbi.genetic_testing_registry", "NCBI Genetic Testing Registry", "https://www.ncbi.nlm.nih.gov/gtr/", "National Library of Medicine", "Official NCBI Genetic Testing Registry context."),
    ("clinicaltrials.data_api", "ClinicalTrials.gov Data API", "https://clinicaltrials.gov/data-api/about-api", "National Library of Medicine", "Official ClinicalTrials.gov API context."),
    ("clinicaltrials.search", "ClinicalTrials.gov Search", "https://clinicaltrials.gov/", "National Library of Medicine", "Official ClinicalTrials.gov trial search context."),
    ("fda.pharmacogenomic_biomarkers", "FDA Pharmacogenomic Biomarkers In Drug Labeling", "https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling", "FDA", "Official FDA pharmacogenomic biomarker labeling context."),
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
        "deterministic_first_path": "collect_rare_disease_specialty_pharmacy_orphan_drug_genetic_testing_benefit_authorization_dispensing_adverse_event_access_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_rare_disease_specialty_pharmacy_orphan_drug_genetic_testing_benefit_authorization_dispensing_adverse_event_access_or_recall_decision_to_specialty_pharmacist_genetics_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_rare_disease_orphan_drug_genetic_testing_benefit_authorization_access_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_genetic_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_rare_disease_orphan_drug_genetic_testing_benefit_authorization_access_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_rare_disease_specialty_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_rare_disease_specialty_pharmacy_orphan_drug_genetic_testing_benefit_authorization_access_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_rare_disease_orphan_drug_genetic_testing_benefit_authorization_dispensing_access_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_rare_disease_genetic_testing_or_orphan_drug_data_without_authorized_recipient_review",
                "treat_unreviewed_rare_disease_orphan_drug_genetic_testing_benefit_authorization_access_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_rare_disease_orphan_drug_genetic_testing_benefit_authorization_access_recall_ref",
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
    {"id": "rarediseasepharmacy.rare_disease_diagnosis_context_packet", "name": "Rare Disease Diagnosis Context Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nih.gard", "medlineplus.genetic_testing", "hhs.hipaa_privacy_rule"], "one": "Prepare rare-disease diagnosis context packets with source scope, phenotype caveat, specialty reviewer, and receipt.", "problem": "Agents need diagnosis, phenotype, source, and reviewer receipts before routing rare disease pharmacy support.", "receipts": ["patient_ref", "rare_disease_ref", "diagnosis_scope", "review_status", "decision"]},
    {"id": "rarediseasepharmacy.orphan_drug_medication_history_packet", "name": "Orphan Drug Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.orphan_drug_designations_approvals", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare orphan-drug medication histories with disease/source scope, product status caveat, specialty pharmacist review, and receipt.", "problem": "Agents need disease, product, indication, and reviewer receipts before routing orphan drug support.", "receipts": ["patient_ref", "orphan_drug_ref", "medication_scope", "review_status", "decision"]},
    {"id": "rarediseasepharmacy.patient_support_resource_packet", "name": "Rare Disease Patient Support Resource Packet", "cat": "customer_support", "score": 48, "sources": ["nih.gard", "fda.rare_diseases_medical_products", "hhs.hipaa_privacy_rule"], "one": "Prepare rare-disease support resource packets with source scope, no-diagnosis-substitution caveat, authorized recipient, and receipt.", "problem": "Agents need source and recipient receipts before sending rare disease resource lists.", "receipts": ["patient_ref", "support_resource_ref", "resource_scope", "recipient_status", "decision"]},
    {"id": "rarediseasepharmacy.clinical_trial_referral_context_packet", "name": "Rare Disease Clinical Trial Referral Context Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["clinicaltrials.search", "clinicaltrials.data_api", "nih.gard"], "one": "Prepare rare-disease clinical-trial referral context with trial/source scope, eligibility caveat, clinician review, and receipt.", "problem": "Agents need trial, eligibility, and reviewer receipts before routing clinical trial referrals.", "receipts": ["patient_ref", "trial_ref", "eligibility_scope", "review_status", "decision"]},
    {"id": "orphandrug.designation_status_check_packet", "name": "Orphan Drug Designation Status Check Packet", "cat": "context_verification", "score": 49, "sources": ["fda.orphan_drug_designations_approvals", "fda.orphan_products", "fda.rare_diseases_medical_products"], "one": "Check orphan drug designation status with FDA/source scope, approval-not-equivalence caveat, and receipt.", "problem": "Agents need designation and approval-boundary receipts before treating an orphan designation as therapeutic availability.", "receipts": ["product_ref", "designation_ref", "source_scope", "review_status", "decision"]},
    {"id": "orphandrug.approval_label_alignment_packet", "name": "Orphan Drug Approval Label Alignment Packet", "cat": "context_verification", "score": 50, "sources": ["fda.orphan_drug_designations_approvals", "dailymed.labels", "nlm.rxnorm"], "one": "Align orphan-drug approval and label context with product/source scope, indication caveat, and receipt.", "problem": "Agents need approval, label, indication, and terminology receipts before routing orphan-drug actions.", "receipts": ["product_ref", "label_ref", "indication_scope", "review_status", "decision"]},
    {"id": "orphandrug.rems_or_safety_program_packet", "name": "Orphan Drug REMS Safety Program Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.medication_guides", "fda.medwatch", "dailymed.labels"], "one": "Review orphan-drug REMS or safety-program context with product/source scope, dispensing boundary, reviewer, and receipt.", "problem": "Agents need safety-program receipts before routing restricted orphan drug dispensing.", "receipts": ["patient_ref", "product_ref", "safety_program_scope", "review_status", "decision"]},
    {"id": "orphandrug.shortage_access_packet", "name": "Orphan Drug Shortage Access Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["fda.drug_shortages", "fda.drug_recalls", "twilio.messaging_compliance"], "one": "Coordinate orphan-drug shortage access with FDA/source scope, continuity caveat, authorized message, and receipt.", "problem": "Agents need shortage, continuity, and recipient receipts before routing rare medication access work.", "receipts": ["patient_ref", "shortage_ref", "access_scope", "message_status", "decision"]},
    {"id": "raredispensing.orphan_drug_cold_chain_delivery_packet", "name": "Orphan Drug Cold Chain Delivery Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "fda.drug_shortages", "hhs.hipaa_security_rule"], "one": "Coordinate orphan-drug cold-chain delivery with product/source scope, temperature and delivery owner, and receipt.", "problem": "Agents need product, storage, delivery, and owner receipts before closing rare drug shipping tasks.", "receipts": ["patient_ref", "delivery_ref", "cold_chain_scope", "owner_status", "decision"]},
    {"id": "raredispensing.specialty_pharmacy_onboarding_packet", "name": "Rare Disease Specialty Pharmacy Onboarding Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nih.gard", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare specialty pharmacy onboarding with disease/source scope, consent and medication access caveats, and receipt.", "problem": "Agents need consent, disease, medication, and access receipts before onboarding rare disease specialty pharmacy support.", "receipts": ["patient_ref", "onboarding_ref", "access_scope", "consent_status", "decision"]},
    {"id": "rareaccess.manufacturer_patient_assistance_packet", "name": "Manufacturer Patient Assistance Packet", "cat": "finance_accounting", "score": 48, "sources": ["fda.rare_diseases_medical_products", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Prepare manufacturer patient-assistance packets with product/source scope, consent, financial-data boundary, and receipt.", "problem": "Agents need consent and financial-boundary receipts before routing rare drug assistance workflows.", "receipts": ["patient_ref", "assistance_ref", "financial_scope", "consent_status", "decision"]},
    {"id": "rareaccess.copay_foundation_grant_packet", "name": "Rare Disease Copay Foundation Grant Packet", "cat": "finance_accounting", "score": 48, "sources": ["cms.ehb", "healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule"], "one": "Prepare rare-disease copay/grant packets with benefit/source scope, eligibility caveat, financial consent, and receipt.", "problem": "Agents need eligibility and financial-consent receipts before routing copay support.", "receipts": ["patient_ref", "grant_ref", "eligibility_scope", "consent_status", "decision"]},
    {"id": "genetictesting.rare_disease_test_order_context_packet", "name": "Rare Disease Genetic Test Order Context Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.genetic_testing", "ncbi.genetic_testing_registry", "hhs.hipaa_privacy_rule"], "one": "Prepare genetic-test order context with disease/source scope, genetic-counseling caveat, ordering clinician review, and receipt.", "problem": "Agents need test, disease, and counseling receipts before routing genetic testing tasks.", "receipts": ["patient_ref", "genetic_test_ref", "order_scope", "review_status", "decision"]},
    {"id": "genetictesting.gtr_test_listing_review_packet", "name": "GTR Test Listing Review Packet", "cat": "context_verification", "score": 49, "sources": ["ncbi.genetic_testing_registry", "medlineplus.genetic_testing", "hhs.hipaa_privacy_rule"], "one": "Review Genetic Testing Registry listings with test/source scope, listing-not-validation caveat, reviewer, and receipt.", "problem": "Agents need registry-boundary receipts before treating GTR listings as test suitability or coverage proof.", "receipts": ["test_ref", "gtr_listing_ref", "source_scope", "review_status", "decision"]},
    {"id": "genetictesting.prior_authorization_packet", "name": "Rare Disease Genetic Testing Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medlineplus.genetic_testing", "cms.ehb"], "one": "Prepare genetic-testing authorizations with disease/source scope, medical-necessity evidence, payer caveat, and receipt.", "problem": "Agents need test, evidence, and payer receipts before routing genetic testing authorizations.", "receipts": ["patient_ref", "authorization_ref", "genetic_test_scope", "evidence_status", "decision"]},
    {"id": "genetictesting.sample_collection_kit_tracking_packet", "name": "Genetic Testing Sample Collection Kit Tracking Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.genetic_testing", "hhs.hipaa_security_rule", "twilio.messaging_compliance"], "one": "Track genetic-testing sample kits with test/source scope, chain-of-custody and privacy boundary, authorized message, and receipt.", "problem": "Agents need sample, custody, privacy, and recipient receipts before routing kit reminders.", "receipts": ["patient_ref", "sample_kit_ref", "custody_scope", "message_status", "decision"]},
    {"id": "genetictesting.result_handoff_genetic_counseling_packet", "name": "Genetic Test Result Handoff Counseling Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.genetic_testing", "ncbi.genetic_testing_registry", "hhs.hipaa_privacy_rule"], "one": "Route genetic-test result handoffs with result/source scope, counseling boundary, authorized clinician recipient, and receipt.", "problem": "Agents need result, recipient, and counseling receipts before moving genetic testing results.", "receipts": ["patient_ref", "result_ref", "handoff_scope", "review_status", "decision"]},
    {"id": "genomicmedicine.variant_reclassification_notice_packet", "name": "Variant Reclassification Notice Packet", "cat": "notification_alerting", "score": 49, "sources": ["medlineplus.genetic_testing", "ncbi.genetic_testing_registry", "twilio.messaging_compliance"], "one": "Prepare variant reclassification notices with result/source scope, counseling caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need variant, counseling, and recipient receipts before sending genetic result updates.", "receipts": ["patient_ref", "variant_ref", "notice_scope", "message_status", "decision"]},
    {"id": "rarebenefits.orphan_drug_benefit_packet", "name": "Orphan Drug Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["fda.orphan_drug_designations_approvals", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare orphan-drug benefit packets with product/source scope, indication and payer caveats, coverage status, and receipt.", "problem": "Agents need product, indication, and payer receipts before explaining orphan drug benefits.", "receipts": ["patient_ref", "benefit_ref", "orphan_drug_scope", "coverage_status", "decision"]},
    {"id": "rarebenefits.genetic_testing_benefit_packet", "name": "Genetic Testing Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.genetic_testing", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare genetic-testing benefit packets with test/source scope, medical-necessity caveat, payer status, and receipt.", "problem": "Agents need test and payer receipts before explaining genetic testing coverage.", "receipts": ["patient_ref", "benefit_ref", "genetic_test_scope", "coverage_status", "decision"]},
    {"id": "rareauth.orphan_drug_prior_authorization_packet", "name": "Orphan Drug Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "fda.orphan_drug_designations_approvals", "dailymed.labels"], "one": "Prepare orphan-drug prior authorizations with diagnosis/source scope, indication and prior therapy evidence, payer, and receipt.", "problem": "Agents need diagnosis, product, evidence, and payer receipts before routing orphan drug authorizations.", "receipts": ["patient_ref", "authorization_ref", "orphan_drug_scope", "evidence_status", "decision"]},
    {"id": "rareauth.step_therapy_exception_packet", "name": "Rare Disease Step Therapy Exception Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "nih.gard", "dailymed.labels"], "one": "Prepare rare-disease step-therapy exceptions with disease/source scope, evidence caveat, payer status, and receipt.", "problem": "Agents need disease and evidence receipts before routing rare disease exception requests.", "receipts": ["patient_ref", "exception_ref", "evidence_scope", "coverage_status", "decision"]},
    {"id": "rareadverseevent.orphan_drug_adverse_event_packet", "name": "Orphan Drug Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.orphan_drug_designations_approvals", "dailymed.labels"], "one": "Route orphan-drug adverse events with product/source scope, severity caveat, FDA context, and receipt.", "problem": "Agents need product, symptom, severity, and reviewer receipts before routing rare drug safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "rarerecall.orphan_drug_device_recall_notice_packet", "name": "Orphan Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare orphan drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending rare disease recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
    {"id": "rareprogram.expanded_access_context_packet", "name": "Rare Disease Expanded Access Context Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.expanded_access", "fda.rare_diseases_medical_products", "hhs.hipaa_privacy_rule"], "one": "Prepare expanded-access context packets with product/source scope, investigational-use caveat, physician review, and receipt.", "problem": "Agents need investigational-use, consent, and physician-review receipts before routing expanded-access support.", "receipts": ["patient_ref", "expanded_access_ref", "access_scope", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Rare disease diagnosis context, orphan drug medication history, patient support, clinical trial referral, orphan designation, approval/label alignment, REMS/safety program, shortage access, specialty onboarding, or cold-chain delivery completed without source/diagnosis/product/indication/reviewer receipt", "url": URLS["nih.gard"], "reason": "Rare disease workflows combine uncertain diagnosis context, orphan product status, indication boundaries, specialty access, shortages, and high-cost medication continuity.", "risk": "unsafe", "safe_alternative": "Use rare disease diagnosis, orphan drug history, support resource, clinical trial, designation, approval/label, REMS, shortage, cold-chain, and onboarding packets."},
    {"item": "Genetic test order, GTR listing review, genetic testing authorization, sample-kit tracking, result handoff, or variant reclassification notice completed without source/test/result/counseling/chain-of-custody/authorized-recipient receipt", "url": URLS["medlineplus.genetic_testing"], "reason": "Genetic testing workflows involve sensitive family-impacting data, test limitations, counseling boundaries, custody, payer evidence, and result communication.", "risk": "privacy", "safe_alternative": "Use genetic test order, GTR listing review, authorization, sample-kit, result handoff, and variant reclassification packets."},
    {"item": "Expanded access, patient assistance, copay foundation, benefit, or authorization workflow completed without FDA/source/product/device/eligibility/consent/payer/financial receipt", "url": URLS["fda.expanded_access"], "reason": "Rare disease access pathways can involve investigational products, financial data, payer rules, and physician or reviewer obligations.", "risk": "financial", "safe_alternative": "Use expanded access, assistance, copay/grant, orphan benefit, genetic testing benefit, and authorization packets."},
    {"item": "Orphan drug adverse-event, drug shortage, recall, safety alert, or device notice completed without FDA/source/product/device/severity/affected-patient/recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Rare disease drug/device safety notices require product matching, severity review, affected-recipient matching, and authorized messaging boundaries.", "risk": "unsafe", "safe_alternative": "Use orphan drug adverse-event and recall notice packets with FDA source, patient match, recipient, opt-out, and reviewer receipts."},
    {"item": "Patient messages about rare diagnoses, genetic testing, clinical trials, orphan drug access, expanded access, sample kits, variant updates, assistance programs, benefits, authorizations, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Rare disease and genetic testing messages are sensitive and may expose family, diagnosis, financial, trial, or investigational-treatment information.", "risk": "privacy", "safe_alternative": "Use no-sensitive-content messaging, authorized-recipient, opt-out, counseling or clinician review, and receipt-backed notifications."},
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
    marker = "## Batch 135 - Rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIH/GARD rare disease context; FDA rare disease medical products, orphan products, orphan drug designations/approvals and expanded access; MedlinePlus genetic testing and drug information; NCBI GTR; ClinicalTrials.gov; FDA pharmacogenomic biomarkers, Medication Guides, MedWatch, recalls, shortages and medical devices; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "rare disease diagnosis orphan drug label trial and access support workflow",
        "genetic testing authorization sample custody result handoff and variant notice workflow",
        "orphan drug shortage cold-chain assistance benefit and authorization workflow",
        "rare disease expanded access humanitarian device adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "orphan drug designation status endpoint",
        "genetic testing prior authorization endpoint",
        "variant reclassification notice endpoint",
        "expanded access context endpoint",
        "orphan drug recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "rare disease specialty pharmacy access worker",
        "orphan drug label alignment worker",
        "genetic testing sample custody worker",
        "rare disease authorization worker",
        "orphan drug adverse event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "rare disease source reviewer",
        "orphan drug approval label reviewer",
        "genetic testing counseling boundary reviewer",
        "expanded access reviewer",
        "orphan drug recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "rare disease specialty pharmacy MCP tool",
        "orphan drug designation MCP tool",
        "genetic testing benefit MCP tool",
        "expanded access MCP tool",
        "orphan drug recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.rare_disease_specialty_pharmacy_orphan_drugs_genetic_testing_benefits_authorization_dispensing_adverse_event_access_support_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Rare Disease Specialty Pharmacy, Orphan Drugs, Genetic Testing Benefits, Authorization, Dispensing, Adverse-Event, Access Support, And Recall Worker Actions

Batch 135 completed: `{NOW}`

This slice adds rare disease diagnosis context, orphan drug medication
histories, patient support resources, clinical trial referral context, orphan
designation status checks, approval/label alignment, REMS/safety programs,
shortage access, orphan-drug cold-chain delivery, specialty pharmacy onboarding,
manufacturer assistance, copay/grant support, genetic test order context, GTR
listing review, genetic testing prior authorization, sample-kit tracking,
genetic result counseling handoffs, variant reclassification notices, orphan
drug and genetic testing benefit packets, orphan drug prior authorization,
step-therapy exceptions, orphan drug adverse events, orphan drug/device recall
notices, expanded access context, and humanitarian-use device access.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Rare disease workflows need diagnosis, phenotype, product, indication,
  designation, approval/label, trial, shortage, access, consent, and reviewer
  receipts.
- Genetic testing workflows need test, registry, sample custody, result,
  variant, counseling, authorized-recipient, and privacy receipts.
- Access and benefit workflows need product/device, investigational-use,
  humanitarian-use, eligibility, payer, financial-consent, physician/reviewer,
  and coverage receipts.
- Adverse-event and recall workflows need FDA/source, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

## Honest Gaps

- No package was installed and no NIH/GARD, FDA, MedlinePlus, NCBI GTR,
  ClinicalTrials.gov, DailyMed, RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud
  resource, paid API, secret, browser, container, specialty pharmacy system,
  genetics clinic system, lab system, payer portal, authorization platform,
  trial matching platform, manufacturer assistance system, messaging platform,
  or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any rare disease specialty pharmacy,
  orphan drug, genetic testing, benefit, authorization, dispensing,
  adverse-event, access support, messaging, recall, or production care
  integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 135 Expansion"
    text = path.read_text() if path.exists() else "# Rare Disease Specialty Pharmacy / Orphan Drug / Genetic Testing / Authorization / Access / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Rare disease specialty pharmacy: diagnosis context, orphan drug histories,
  patient support, clinical trial referrals, designation checks, label
  alignment, safety programs, shortage access, cold-chain delivery, onboarding,
  patient assistance, and copay/grant support.
- Genetic testing and genomic medicine: test-order context, GTR listing review,
  test authorization, sample-kit custody, result handoffs, and variant
  reclassification notices.
- Benefits, authorization, access, adverse event, and recall: orphan-drug and
  genetic testing benefits, orphan-drug prior authorizations, step-therapy
  exceptions, adverse events, recalls, and expanded access.

Representative Batch 135 action IDs:

{action_ids}

Primary Batch 135 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 135 added rare disease specialty pharmacy, orphan drug, genetic testing
benefit, prior authorization, dispensing, adverse-event, access support, and
recall workflow actions. High-fit additions include rare disease diagnosis
context, orphan drug medication histories, patient support resources, clinical
trial referral context, orphan designation checks, approval/label alignment,
REMS/safety programs, shortage access, cold-chain delivery, specialty pharmacy
onboarding, manufacturer assistance, copay/grant support, genetic test order
context, GTR listing review, genetic testing authorization, sample-kit custody,
result counseling handoffs, variant notices, orphan drug and genetic testing
benefits, orphan-drug authorizations, step-therapy exceptions, adverse events,
recalls, and expanded access.

Strategic finding:

Teleon should treat rare disease specialty pharmacy as diagnosis, phenotype,
orphan product, indication, label, trial, access, consent, genetic test, sample
custody, result, variant, benefit, authorization, adverse-event, recall,
authorized-recipient, and clinician/genetics/specialty-pharmacist-review receipt
work. Agents need source, product/device, test, payer, reviewer, eligibility,
custody, counseling, affected-patient match, and message receipts before
summarizing, messaging, authorizing, dispensing, notifying, escalating, or
closing these workflows.

No packages were installed. No NIH/GARD, FDA, MedlinePlus, NCBI GTR,
ClinicalTrials.gov, DailyMed, RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud,
paid API, secret, browser, container, specialty pharmacy system, genetics clinic
system, lab system, payer portal, authorization platform, trial matching
platform, manufacturer assistance system, messaging platform, or production
care system was used by this batch.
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
        "NIH/GARD rare disease context; FDA rare disease medical products, orphan products, orphan designations/approvals and expanded access; MedlinePlus genetic testing and drug information; NCBI GTR; ClinicalTrials.gov; FDA pharmacogenomic biomarkers, Medication Guides, MedWatch, recalls, shortages and devices; DailyMed; RxNorm; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Rare disease specialty pharmacy workflows covering diagnosis context, orphan drug histories, support resources, clinical trials, designation checks, label alignment, safety programs, shortages, cold-chain delivery, onboarding, assistance, and copay/grant support",
        "Genetic testing, benefit, authorization, access, adverse-event and recall workflows covering GTR listings, prior authorization, sample custody, result counseling, variant notices, orphan benefits, genetic testing benefits, step therapy, expanded access, adverse events, and recalls",
    ]
    state["batch_135"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_135"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 135 - Rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows"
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

- Rare disease workflows need diagnosis, phenotype, product, indication,
  designation, approval/label, trial, shortage, access, consent, and reviewer
  receipts.
- Genetic testing workflows need test, registry, sample custody, result,
  variant, counseling, authorized-recipient, and privacy receipts.
- Access and benefit workflows need product/device, investigational-use,
  humanitarian-use, eligibility, payer, financial-consent, physician/reviewer,
  and coverage receipts.
- Adverse-event and recall workflows need FDA/source, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIH/GARD, FDA, MedlinePlus, NCBI GTR, ClinicalTrials.gov, DailyMed,
  RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, specialty pharmacy system, genetics clinic system, lab
  system, payer portal, authorization platform, trial matching platform,
  manufacturer assistance system, messaging platform, or production care system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 135" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 135

Completed rare disease specialty pharmacy, orphan drugs, genetic testing
benefits, authorization, dispensing, adverse-event, access support, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit rare disease specialty pharmacy, orphan drug, genetic testing,
benefit, authorization, access support, adverse-event, and recall candidates:

- `rarediseasepharmacy.rare_disease_diagnosis_context_packet`
- `rarediseasepharmacy.orphan_drug_medication_history_packet`
- `orphandrug.approval_label_alignment_packet`
- `orphandrug.shortage_access_packet`
- `genetictesting.rare_disease_test_order_context_packet`
- `genetictesting.result_handoff_genetic_counseling_packet`
- `genomicmedicine.variant_reclassification_notice_packet`
- `rareauth.orphan_drug_prior_authorization_packet`
- `rareadverseevent.orphan_drug_adverse_event_packet`
- `rareprogram.expanded_access_context_packet`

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
