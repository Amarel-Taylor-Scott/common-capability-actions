#!/usr/bin/env python3
"""Append Batch 136 pediatric specialty pharmacy, weight-based dosing, benefit, authorization, dispensing, adverse-event, caregiver messaging, and recall actions."""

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
BATCH = 136
SLICE = "pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
NEXT_SLICE = "geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
REPORT = "pediatric-specialty-pharmacy-weight-based-dosing-specialty-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-worker-actions.md"
PATTERNS = "pediatric-specialty-pharmacy-weight-based-dosing-specialty-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-patterns.json"
USE_CASE = "pediatric-specialty-pharmacy-weight-based-dosing-specialty-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall.md"

SOURCES = [
    ("medlineplus.medicines_children", "MedlinePlus Medicines And Children", "https://medlineplus.gov/medicinesandchildren.html", "National Library of Medicine", "Official MedlinePlus context for medicines and children."),
    ("fda.pediatric_maternal_health_product_development", "FDA Pediatric And Maternal Health Product Development", "https://www.fda.gov/drugs/development-resources/pediatric-and-maternal-health-product-development", "FDA", "Official FDA pediatric and maternal health product development context."),
    ("cdc.immunization_schedules_child_adolescent", "CDC Child And Adolescent Immunization Schedule", "https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html", "CDC", "Official CDC child and adolescent immunization schedule context."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
    ("cdc.vaccine_storage_handling_toolkit", "CDC Vaccine Storage And Handling Toolkit", "https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf", "CDC", "Official CDC storage and handling toolkit for vaccine cold-chain practices."),
    ("cdc.vaccines_for_children", "CDC Vaccines For Children Program", "https://www.cdc.gov/vaccines-for-children/", "CDC", "Official CDC context for VFC eligibility and program operations."),
    ("nhlbi.asthma", "NHLBI Asthma", "https://www.nhlbi.nih.gov/health/asthma", "National Heart, Lung, and Blood Institute", "Official NHLBI asthma context."),
    ("medlineplus.asthma", "MedlinePlus Asthma", "https://medlineplus.gov/asthma.html", "National Library of Medicine", "Official MedlinePlus asthma context."),
    ("nhlbi.cystic_fibrosis", "NHLBI Cystic Fibrosis", "https://www.nhlbi.nih.gov/health/cystic-fibrosis", "National Heart, Lung, and Blood Institute", "Official NHLBI cystic fibrosis context."),
    ("medlineplus.cystic_fibrosis", "MedlinePlus Cystic Fibrosis", "https://medlineplus.gov/cysticfibrosis.html", "National Library of Medicine", "Official MedlinePlus cystic fibrosis context."),
    ("cdc.type_1_diabetes", "CDC Type 1 Diabetes", "https://www.cdc.gov/diabetes/about/about-type-1-diabetes.html", "CDC", "Official CDC type 1 diabetes context."),
    ("cdc.diabetes", "CDC Diabetes", "https://www.cdc.gov/diabetes/", "CDC", "Official CDC diabetes context."),
    ("medlineplus.growth_disorders", "MedlinePlus Growth Disorders", "https://medlineplus.gov/growthdisorders.html", "National Library of Medicine", "Official MedlinePlus growth disorders context."),
    ("nci.childhood_cancers", "NCI Childhood Cancers", "https://www.cancer.gov/types/childhood-cancers", "National Cancer Institute", "Official NCI childhood cancers context."),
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
        "deterministic_first_path": "collect_pediatric_specialty_pharmacy_weight_based_dosing_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_pediatric_specialty_pharmacy_weight_based_dosing_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_decision_to_pediatric_pharmacist_care_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_age_weight_medication_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "caregiver_consent_clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + pediatric_patient_medication_weight_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_pediatric_specialty_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_pediatric_specialty_pharmacy_weight_dosing_benefit_authorization_dispensing_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_pediatric_specialty_pharmacy_weight_based_dosing_benefit_authorization_dispensing_adverse_event_caregiver_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_pediatric_patient_medication_caregiver_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_pediatric_dosing_benefit_authorization_dispensing_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "pediatric_patient_medication_weight_benefit_authorization_message_recall_ref",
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
    {"id": "pediatricpharmacy.pediatric_specialty_medication_history_packet", "name": "Pediatric Specialty Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.medicines_children", "fda.pediatric_maternal_health_product_development", "hhs.hipaa_privacy_rule"], "one": "Prepare pediatric specialty medication histories with age/weight/source scope, caregiver consent, pediatric pharmacist review, and receipt.", "problem": "Agents need age, weight, medication, caregiver, and reviewer receipts before routing pediatric specialty pharmacy support.", "receipts": ["patient_ref", "medication_ref", "age_weight_scope", "caregiver_consent_status", "decision"]},
    {"id": "weightbaseddosing.current_weight_capture_validation_packet", "name": "Current Weight Capture Validation Packet", "cat": "data_validation", "score": 50, "sources": ["medlineplus.medicines_children", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Validate current pediatric weight with source scope, unit/date caveat, dose-review owner, and receipt.", "problem": "Agents need current weight, unit, date, and reviewer receipts before routing pediatric dose checks.", "receipts": ["patient_ref", "weight_ref", "unit_date_scope", "review_status", "decision"]},
    {"id": "weightbaseddosing.body_surface_area_dose_review_packet", "name": "Body Surface Area Dose Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.childhood_cancers", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review pediatric BSA dosing packets with height/weight/source scope, oncology or specialty caveat, reviewer, and receipt.", "problem": "Agents need BSA inputs and reviewer receipts before routing high-risk pediatric specialty dosing.", "receipts": ["patient_ref", "bsa_ref", "dose_scope", "review_status", "decision"]},
    {"id": "weightbaseddosing.renal_hepatic_adjustment_packet", "name": "Pediatric Renal Hepatic Adjustment Packet", "cat": "human_approval_review", "score": 48, "sources": ["dailymed.labels", "medlineplus.drug_information", "fda.medwatch"], "one": "Review pediatric renal/hepatic dose adjustments with lab/source scope, age/weight caveat, pharmacist review, and receipt.", "problem": "Agents need lab, age, weight, and reviewer receipts before routing pediatric dose adjustment tasks.", "receipts": ["patient_ref", "lab_ref", "adjustment_scope", "review_status", "decision"]},
    {"id": "pediatricdispensing.liquid_concentration_check_packet", "name": "Pediatric Liquid Concentration Check Packet", "cat": "data_validation", "score": 50, "sources": ["medlineplus.medicines_children", "dailymed.labels", "fda.medwatch"], "one": "Check pediatric liquid concentration with product/source scope, mL-versus-mg caveat, caregiver education, and receipt.", "problem": "Agents need concentration and education receipts before closing liquid medication dispensing tasks.", "receipts": ["patient_ref", "liquid_product_ref", "concentration_scope", "education_status", "decision"]},
    {"id": "pediatricdispensing.compounded_suspension_beyond_use_packet", "name": "Pediatric Compounded Suspension Beyond-Use Packet", "cat": "security_compliance", "score": 49, "sources": ["dailymed.labels", "medlineplus.medicines_children", "hhs.hipaa_security_rule"], "one": "Track compounded pediatric suspension beyond-use dates with product/source scope, storage caveat, owner, and receipt.", "problem": "Agents need compounded product, storage, and beyond-use receipts before routing pediatric dispensing follow-up.", "receipts": ["patient_ref", "compound_ref", "beyond_use_scope", "owner_status", "decision"]},
    {"id": "pediatricdispensing.measuring_device_education_packet", "name": "Pediatric Measuring Device Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.medicines_children", "fda.pediatric_maternal_health_product_development", "twilio.messaging_compliance"], "one": "Prepare measuring-device education with dose/source scope, oral syringe caveat, caregiver recipient, and receipt.", "problem": "Agents need device and caregiver education receipts before messaging pediatric dosing instructions.", "receipts": ["patient_ref", "measuring_device_ref", "education_scope", "message_status", "decision"]},
    {"id": "caregivermessaging.caregiver_consent_contact_packet", "name": "Caregiver Consent Contact Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "twilio.messaging_compliance", "medlineplus.medicines_children"], "one": "Validate caregiver consent and contact scope with authorized recipient, no-sensitive-content rule, opt-out, and receipt.", "problem": "Agents need caregiver authority and messaging receipts before contacting adults about pediatric medications.", "receipts": ["patient_ref", "caregiver_ref", "consent_scope", "message_status", "decision"]},
    {"id": "caregivermessaging.school_medication_authorization_handoff_packet", "name": "School Medication Authorization Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["hhs.hipaa_privacy_rule", "medlineplus.medicines_children", "twilio.messaging_compliance"], "one": "Prepare school medication handoffs with caregiver consent, medication/source scope, authorized school recipient, and receipt.", "problem": "Agents need consent, school-recipient, and medication receipts before routing school medication forms.", "receipts": ["patient_ref", "school_ref", "handoff_scope", "recipient_status", "decision"]},
    {"id": "pediatricspecialty.vaccine_vis_caregiver_packet", "name": "Pediatric Vaccine VIS Caregiver Packet", "cat": "legal_ops", "score": 49, "sources": ["cdc.immunization_schedules_child_adolescent", "cdc.vaccine_information_statements", "cdc.vaccines_for_children"], "one": "Track pediatric vaccine VIS and caregiver consent with vaccine/source scope, VFC caveat, timestamp, and receipt.", "problem": "Agents need VIS, caregiver consent, and schedule receipts before closing pediatric vaccine tasks.", "receipts": ["patient_ref", "vaccine_ref", "vis_scope", "caregiver_consent_status", "decision"]},
    {"id": "pediatricasthma.inhaler_spacer_education_packet", "name": "Pediatric Inhaler Spacer Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nhlbi.asthma", "medlineplus.asthma", "twilio.messaging_compliance"], "one": "Prepare pediatric inhaler/spacer education with asthma/source scope, technique caveat, caregiver recipient, and receipt.", "problem": "Agents need technique and caregiver receipts before closing asthma inhaler education tasks.", "receipts": ["patient_ref", "asthma_med_ref", "education_scope", "message_status", "decision"]},
    {"id": "pediatricasthma.exacerbation_rescue_plan_packet", "name": "Pediatric Asthma Rescue Plan Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.asthma", "medlineplus.asthma", "twilio.messaging_compliance"], "one": "Route pediatric asthma rescue-plan packets with symptom/source scope, urgent boundary, clinician/caregiver recipient, and receipt.", "problem": "Agents need symptom, urgency, and recipient receipts before routing asthma rescue-plan messages.", "receipts": ["patient_ref", "asthma_symptom_ref", "rescue_scope", "escalation_status", "decision"]},
    {"id": "pediatriccysticfibrosis.cftr_modulator_eligibility_packet", "name": "Pediatric CFTR Modulator Eligibility Packet", "cat": "human_approval_review", "score": 50, "sources": ["nhlbi.cystic_fibrosis", "medlineplus.cystic_fibrosis", "dailymed.labels"], "one": "Review pediatric CFTR modulator eligibility with genotype/source scope, age and weight caveat, specialist review, and receipt.", "problem": "Agents need genotype, age, weight, label, and specialist receipts before routing CFTR modulator support.", "receipts": ["patient_ref", "cftr_ref", "eligibility_scope", "review_status", "decision"]},
    {"id": "pediatriccysticfibrosis.pancreatic_enzyme_dose_review_packet", "name": "Pediatric Pancreatic Enzyme Dose Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nhlbi.cystic_fibrosis", "medlineplus.cystic_fibrosis", "dailymed.labels"], "one": "Review pancreatic enzyme dose packets with meal/weight/source scope, maximum-dose caveat, pharmacist review, and receipt.", "problem": "Agents need meal, weight, and reviewer receipts before routing cystic fibrosis enzyme dose support.", "receipts": ["patient_ref", "enzyme_ref", "dose_scope", "review_status", "decision"]},
    {"id": "pediatricdiabetes.insulin_pump_supply_authorization_packet", "name": "Pediatric Insulin Pump Supply Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["cdc.type_1_diabetes", "fda.medical_devices", "healthcaregov.prior_authorization"], "one": "Prepare pediatric insulin pump supply authorizations with diabetes/source scope, device supply caveat, payer evidence, and receipt.", "problem": "Agents need diabetes, device, supply, and payer receipts before routing pump supply authorizations.", "receipts": ["patient_ref", "authorization_ref", "pump_supply_scope", "evidence_status", "decision"]},
    {"id": "pediatricdiabetes.cgm_supply_benefit_packet", "name": "Pediatric CGM Supply Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["cdc.type_1_diabetes", "fda.medical_devices", "cms.ehb"], "one": "Prepare pediatric CGM benefit packets with diabetes/source scope, device supply caveat, payer status, and receipt.", "problem": "Agents need device and payer receipts before explaining pediatric CGM supply coverage.", "receipts": ["patient_ref", "benefit_ref", "cgm_supply_scope", "coverage_status", "decision"]},
    {"id": "pediatricgrowth.growth_hormone_authorization_packet", "name": "Pediatric Growth Hormone Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.growth_disorders", "healthcaregov.prior_authorization", "dailymed.labels"], "one": "Prepare growth hormone authorizations with diagnosis/source scope, growth evidence, payer caveat, and receipt.", "problem": "Agents need diagnosis, growth evidence, drug, and payer receipts before routing pediatric growth hormone authorizations.", "receipts": ["patient_ref", "authorization_ref", "growth_hormone_scope", "evidence_status", "decision"]},
    {"id": "pediatricgrowth.growth_hormone_injection_training_packet", "name": "Pediatric Growth Hormone Injection Training Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.growth_disorders", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route growth hormone injection training with product/source scope, storage and injection caveat, caregiver education, and receipt.", "problem": "Agents need injection, storage, caregiver, and education receipts before closing pediatric training tasks.", "receipts": ["patient_ref", "growth_hormone_ref", "training_scope", "education_status", "decision"]},
    {"id": "pediatriconcology.oral_oncology_dose_surface_area_packet", "name": "Pediatric Oral Oncology BSA Dose Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.childhood_cancers", "dailymed.labels", "fda.medwatch"], "one": "Review pediatric oral oncology BSA dosing with diagnosis/source scope, height/weight caveat, oncology pharmacist review, and receipt.", "problem": "Agents need oncology, BSA, and reviewer receipts before routing oral oncology dose tasks.", "receipts": ["patient_ref", "oncology_drug_ref", "bsa_scope", "review_status", "decision"]},
    {"id": "pediatriconcology.neutropenia_fever_escalation_packet", "name": "Pediatric Oncology Fever Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.childhood_cancers", "fda.medwatch", "twilio.messaging_compliance"], "one": "Escalate fever reports in pediatric oncology with symptom/source scope, urgent boundary, oncology-team recipient, and receipt.", "problem": "Agents need symptom, chemotherapy/immunosuppression, urgency, and recipient receipts before routing pediatric oncology fever concerns.", "receipts": ["patient_ref", "fever_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "pediatricbenefits.specialty_drug_benefit_packet", "name": "Pediatric Specialty Drug Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["cms.ehb", "healthcaregov.prior_authorization", "medlineplus.drug_information"], "one": "Prepare pediatric specialty drug benefit packets with diagnosis/source scope, age and weight caveat, payer status, and receipt.", "problem": "Agents need diagnosis, medication, age/weight, and payer receipts before explaining pediatric specialty drug benefits.", "receipts": ["patient_ref", "benefit_ref", "specialty_drug_scope", "coverage_status", "decision"]},
    {"id": "pediatricauth.weight_based_prior_authorization_packet", "name": "Weight-Based Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medlineplus.medicines_children"], "one": "Prepare weight-based pediatric authorizations with age/weight/source scope, dose evidence, payer caveat, and receipt.", "problem": "Agents need weight, dose, evidence, and payer receipts before routing pediatric prior authorizations.", "receipts": ["patient_ref", "authorization_ref", "weight_dose_scope", "evidence_status", "decision"]},
    {"id": "pediatricadverseevent.pediatric_drug_event_packet", "name": "Pediatric Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.medicines_children", "dailymed.labels"], "one": "Route pediatric drug adverse events with product/source scope, age/weight and severity caveat, FDA context, and receipt.", "problem": "Agents need product, age, weight, symptom, severity, and reviewer receipts before routing pediatric safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "pediatricrecall.pediatric_drug_device_recall_notice_packet", "name": "Pediatric Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare pediatric drug/device recall notices with product/device source scope, affected child match, caregiver message, opt-out, and receipt.", "problem": "Agents need recall, product/device, child match, caregiver-recipient, and opt-out receipts before sending pediatric recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
    {"id": "pediatricdispensing.vaccine_cold_chain_release_packet", "name": "Pediatric Vaccine Cold Chain Release Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.vaccine_storage_handling_toolkit", "cdc.vaccines_for_children", "hhs.hipaa_security_rule"], "one": "Release pediatric vaccine inventory with product/source scope, temperature excursion caveat, quarantine owner, and receipt.", "problem": "Agents need cold-chain, quarantine, and owner receipts before routing pediatric vaccine inventory for administration.", "receipts": ["inventory_ref", "vaccine_ref", "cold_chain_scope", "owner_status", "decision"]},
]

QUARANTINE = [
    {"item": "Pediatric medication history, current weight capture, BSA dose review, renal/hepatic adjustment, liquid concentration check, compounded suspension, measuring-device education, or weight-based authorization completed without age/weight/unit/date/product/dose/reviewer receipt", "url": URLS["medlineplus.medicines_children"], "reason": "Pediatric dosing and dispensing workflows are sensitive to current weight, unit conversion, concentration, formulation, labs, caregiver education, and pharmacist review.", "risk": "unsafe", "safe_alternative": "Use pediatric medication history, weight validation, BSA review, renal/hepatic adjustment, liquid concentration, compounded suspension, measuring-device, and weight-based authorization packets."},
    {"item": "Caregiver consent, school medication handoff, vaccine VIS, inhaler/spacer education, asthma rescue plan, or caregiver message sent without authorized recipient, consent, urgency, opt-out, no-sensitive-content boundary, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Pediatric workflows require caregiver authority, school recipient boundaries, urgency handling, and privacy-safe messaging before outreach.", "risk": "privacy", "safe_alternative": "Use caregiver consent, school handoff, VIS, inhaler education, asthma rescue, and caregiver-message receipts."},
    {"item": "CFTR modulator, pancreatic enzyme, insulin pump, CGM, growth hormone, oral oncology, specialty benefit, or prior authorization workflow completed without diagnosis/source/age/weight/device/payer/evidence/reviewer receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Pediatric specialty pharmacy and benefit workflows can create clinical or financial risk when diagnosis, age, weight, device, and payer evidence are unverified.", "risk": "financial", "safe_alternative": "Use CFTR, enzyme, insulin pump, CGM, growth hormone, oral oncology, specialty benefit, and authorization packets."},
    {"item": "Pediatric oncology fever, asthma exacerbation, CF symptom, diabetes device failure, adverse-event, shortage, recall, or safety notice completed without symptom/source/severity/urgent-recipient/product/device/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Pediatric specialty safety workflows may be urgent and require product, device, symptom, severity, and care-team review before routine handling.", "risk": "unsafe", "safe_alternative": "Use asthma rescue, oncology fever escalation, pediatric adverse-event, and recall notice packets with reviewer and urgency receipts."},
    {"item": "Pediatric drug/device recall, vaccine cold-chain release, medication shortage, or inventory action completed without FDA/CDC/source/product/device/lot/temperature/affected-child/caregiver/opt-out receipt", "url": URLS["fda.recalls_market_withdrawals_safety_alerts"], "reason": "Pediatric recall, vaccine, shortage, and inventory workflows need product/lot matching, cold-chain evidence, affected-child matching, and authorized caregiver messaging.", "risk": "unsafe", "safe_alternative": "Use pediatric recall notice and vaccine cold-chain release packets with product, lot, temperature, affected-child, caregiver, opt-out, and reviewer receipts."},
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
    marker = "## Batch 136 - Pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for MedlinePlus medicines and children, asthma, cystic fibrosis, growth disorders and drug information; FDA pediatric/maternal development, Medication Guides, MedWatch, recalls, shortages and medical devices; CDC child/adolescent immunization schedules, VIS, vaccine storage/handling, VFC, diabetes and type 1 diabetes; NHLBI asthma and cystic fibrosis; NCI childhood cancers; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "pediatric weight based dosing concentration BSA and caregiver education workflow",
        "pediatric asthma cystic fibrosis diabetes growth oncology specialty workflow",
        "pediatric caregiver consent school medication VIS and messaging workflow",
        "pediatric specialty benefit authorization adverse-event vaccine cold-chain and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "pediatric current weight validation endpoint",
        "pediatric liquid concentration check endpoint",
        "caregiver consent contact endpoint",
        "pediatric specialty drug authorization endpoint",
        "pediatric recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "pediatric dosing review worker",
        "caregiver messaging policy worker",
        "pediatric specialty authorization worker",
        "pediatric adverse event escalation worker",
        "pediatric vaccine cold chain recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "pediatric dosing boundary reviewer",
        "liquid concentration reviewer",
        "caregiver consent reviewer",
        "pediatric specialty authorization reviewer",
        "pediatric recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "pediatric specialty pharmacy MCP tool",
        "weight based dosing MCP tool",
        "caregiver messaging MCP tool",
        "pediatric authorization MCP tool",
        "pediatric recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.pediatric_specialty_pharmacy_weight_based_dosing_specialty_benefits_authorization_dispensing_adverse_event_caregiver_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Pediatric Specialty Pharmacy, Weight-Based Dosing, Benefits, Authorization, Dispensing, Adverse-Event, Caregiver Messaging, And Recall Worker Actions

Batch 136 completed: `{NOW}`

This slice adds pediatric specialty medication histories, current weight
validation, BSA dose review, pediatric renal/hepatic adjustment, liquid
concentration checks, compounded suspension beyond-use checks, measuring-device
education, caregiver consent, school medication handoffs, vaccine VIS caregiver
packets, inhaler/spacer education, asthma rescue-plan routing, CFTR modulator
eligibility, pancreatic enzyme dose review, insulin pump and CGM benefits,
growth hormone authorization and training, pediatric oral oncology BSA dosing,
oncology fever escalation, specialty drug benefits, weight-based prior
authorization, pediatric adverse events, pediatric recall notices, and vaccine
cold-chain release.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Pediatric dosing workflows need current age, weight, unit, date, BSA,
  concentration, formulation, labs, caregiver education, and pharmacist-review
  receipts.
- Caregiver messaging workflows need caregiver authority, school recipient,
  no-sensitive-content boundary, urgency, opt-out, and timestamp receipts.
- Pediatric specialty workflows need diagnosis, age/weight, genotype/device,
  product, training, benefit, authorization, payer, and specialist-review
  receipts.
- Adverse-event, vaccine cold-chain, and recall workflows need FDA/CDC source,
  product/device, lot, temperature, severity, affected-child match, caregiver
  recipient, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no MedlinePlus, FDA, CDC, NHLBI, NCI, DailyMed,
  RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, pediatric EHR, specialty pharmacy system, school system,
  vaccine registry, lab system, payer portal, authorization platform, inventory
  system, messaging platform, or production care system was executed or called
  by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any pediatric specialty pharmacy,
  weight-based dosing, benefit, authorization, dispensing, adverse-event,
  caregiver messaging, vaccine, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 136 Expansion"
    text = path.read_text() if path.exists() else "# Pediatric Specialty Pharmacy / Weight-Based Dosing / Benefits / Authorization / Caregiver Messaging / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Pediatric dosing and dispensing: medication histories, current weight capture,
  BSA dose review, renal/hepatic adjustment, liquid concentration checks,
  compounded suspension beyond-use, measuring-device education, and vaccine
  cold-chain release.
- Caregiver and school messaging: caregiver consent, school medication
  handoffs, vaccine VIS packets, inhaler/spacer education, and asthma rescue
  routing.
- Pediatric specialty care: CFTR modulators, pancreatic enzymes, insulin pump
  supplies, CGM benefits, growth hormone authorization/training, oral oncology
  BSA dosing, oncology fever escalation, specialty benefits, authorizations,
  adverse events, and recalls.

Representative Batch 136 action IDs:

{action_ids}

Primary Batch 136 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 136 added pediatric specialty pharmacy, weight-based dosing, specialty
benefit, prior authorization, dispensing, adverse-event, caregiver messaging,
and recall workflow actions. High-fit additions include pediatric medication
histories, current weight validation, BSA dose review, renal/hepatic adjustment,
liquid concentration checks, compounded suspension beyond-use, measuring-device
education, caregiver consent, school medication handoffs, VIS caregiver
packets, inhaler/spacer education, asthma rescue plans, CFTR eligibility,
pancreatic enzyme dose review, pump/CGM benefits, growth hormone authorization
and training, pediatric oncology BSA dosing, oncology fever escalation,
specialty drug benefits, weight-based authorizations, adverse events, recall
notices, and vaccine cold-chain release.

Strategic finding:

Teleon should treat pediatric specialty pharmacy as age, weight, unit, date,
BSA, diagnosis, product concentration, formulation, device, caregiver authority,
school recipient, benefit, authorization, adverse-event, recall, and
pediatric-pharmacist/care-team-review receipt work. Agents need source,
product/device, current weight, payer, reviewer, urgency, caregiver, affected
child, lot/temperature, and message receipts before summarizing, messaging,
authorizing, dispensing, notifying, escalating, or closing these workflows.

No packages were installed. No MedlinePlus, FDA, CDC, NHLBI, NCI, DailyMed,
RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, pediatric EHR, specialty pharmacy system, school system, vaccine
registry, lab system, payer portal, authorization platform, inventory system,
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
        "MedlinePlus medicines and children, asthma, cystic fibrosis, growth disorders and drug information; FDA pediatric/maternal development, Medication Guides, MedWatch, recalls, shortages and devices; CDC child/adolescent immunization schedules, VIS, vaccine storage/handling, VFC, diabetes and type 1 diabetes; NHLBI asthma and cystic fibrosis; NCI childhood cancers; DailyMed; RxNorm; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Pediatric dosing, dispensing, and messaging workflows covering current weight, BSA, renal/hepatic adjustments, liquid concentrations, compounded suspensions, measuring devices, caregiver consent, school handoffs, VIS, asthma education, and rescue plans",
        "Pediatric specialty workflows covering cystic fibrosis, diabetes devices, growth hormone, pediatric oncology, specialty benefits, authorizations, adverse events, recalls, and vaccine cold-chain release",
    ]
    state["batch_136"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_136"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 136 - Pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows"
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

- Pediatric dosing workflows need current age, weight, unit, date, BSA,
  concentration, formulation, labs, caregiver education, and pharmacist-review
  receipts.
- Caregiver messaging workflows need caregiver authority, school recipient,
  no-sensitive-content boundary, urgency, opt-out, and timestamp receipts.
- Pediatric specialty workflows need diagnosis, age/weight, genotype/device,
  product, training, benefit, authorization, payer, and specialist-review
  receipts.
- Adverse-event, vaccine cold-chain, and recall workflows need FDA/CDC source,
  product/device, lot, temperature, severity, affected-child match, caregiver
  recipient, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No MedlinePlus, FDA, CDC, NHLBI, NCI, DailyMed, RxNorm, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container, pediatric
  EHR, specialty pharmacy system, school system, vaccine registry, lab system,
  payer portal, authorization platform, inventory system, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 136" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 136

Completed pediatric specialty pharmacy, weight-based dosing, specialty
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

New high-fit pediatric specialty pharmacy, weight-based dosing, benefit,
authorization, dispensing, adverse-event, caregiver messaging, and recall
candidates:

- `pediatricpharmacy.pediatric_specialty_medication_history_packet`
- `weightbaseddosing.current_weight_capture_validation_packet`
- `pediatricdispensing.liquid_concentration_check_packet`
- `caregivermessaging.caregiver_consent_contact_packet`
- `pediatricasthma.exacerbation_rescue_plan_packet`
- `pediatriccysticfibrosis.cftr_modulator_eligibility_packet`
- `pediatricdiabetes.insulin_pump_supply_authorization_packet`
- `pediatriconcology.neutropenia_fever_escalation_packet`
- `pediatricadverseevent.pediatric_drug_event_packet`
- `pediatricrecall.pediatric_drug_device_recall_notice_packet`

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
