#!/usr/bin/env python3
"""Append Batch 122 renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 122
SLICE = "renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("niddk.kidney_failure", "NIDDK Kidney Failure", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for kidney failure treatment options."),
    ("niddk.hemodialysis", "NIDDK Hemodialysis", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for hemodialysis."),
    ("niddk.peritoneal_dialysis", "NIDDK Peritoneal Dialysis", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for peritoneal dialysis."),
    ("niddk.kidney_transplant", "NIDDK Kidney Transplant", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for kidney transplant."),
    ("niddk.anemia_ckd", "NIDDK Anemia In Chronic Kidney Disease", "https://www.niddk.nih.gov/health-information/kidney-disease/anemia", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for anemia in chronic kidney disease."),
    ("niddk.mineral_bone_disorder", "NIDDK Mineral And Bone Disorder In CKD", "https://www.niddk.nih.gov/health-information/kidney-disease/mineral-bone-disorder", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for CKD mineral and bone disorder."),
    ("medlineplus.dialysis", "MedlinePlus Dialysis", "https://medlineplus.gov/dialysis.html", "National Library of Medicine", "Official MedlinePlus dialysis context."),
    ("medlineplus.kidney_failure", "MedlinePlus Kidney Failure", "https://medlineplus.gov/kidneyfailure.html", "National Library of Medicine", "Official MedlinePlus kidney failure context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("medicare.dialysis_services", "Medicare Dialysis Services And Supplies", "https://www.medicare.gov/coverage/dialysis-services-supplies", "Medicare.gov", "Official Medicare context for dialysis services and supplies coverage."),
    ("medicare.esrd", "Medicare End-Stage Renal Disease", "https://www.medicare.gov/basics/end-stage-renal-disease", "Medicare.gov", "Official Medicare context for ESRD."),
    ("medicare.kidney_transplants", "Medicare Kidney Transplants", "https://www.medicare.gov/coverage/kidney-transplants", "Medicare.gov", "Official Medicare context for kidney transplant coverage."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid EPSDT context."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_renal_pharmacy_dialysis_esrd_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_renal_pharmacy_dialysis_esrd_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_nephrologist_dialysis_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_kidney_condition_medication_dialysis_transplant_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_kidney_condition_medication_dialysis_transplant_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_renal_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_renal_pharmacy_dialysis_esrd_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_renal_pharmacy_dialysis_esrd_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_kidney_condition_medication_dialysis_transplant_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_renal_pharmacy_dialysis_esrd_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_kidney_condition_medication_dialysis_transplant_benefit_authorization_recall_ref",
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
    {"id": "renalpharmacy.kidney_failure_medication_history_packet", "name": "Kidney Failure Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.kidney_failure", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare kidney-failure medication-history packets with active medication scope, renal-risk caveat, nephrology/pharmacist review, and receipt.", "problem": "Agents need medication and kidney-failure receipts before routing dialysis, transplant, or renal-pharmacy workflows.", "receipts": ["patient_ref", "kidney_failure_ref", "medication_scope", "review_status", "decision"]},
    {"id": "renalpharmacy.dialysis_medication_reconciliation_packet", "name": "Dialysis Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.hemodialysis", "medlineplus.dialysis", "nlm.rxnorm"], "one": "Reconcile dialysis medications with treatment modality, active list, dose/timing caveat, dialysis-team/pharmacist review, and receipt.", "problem": "Agents need reconciled medication and modality receipts before summarizing dialysis medication tasks.", "receipts": ["patient_ref", "dialysis_modality_ref", "medication_list_scope", "review_status", "decision"]},
    {"id": "renalpharmacy.renal_dose_adjustment_review_packet", "name": "Renal Dose Adjustment Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.kidney_failure", "dailymed.labels", "medlineplus.drug_information"], "one": "Route renal-dose adjustment reviews with kidney-function/source scope, drug caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need dose-safety and reviewer receipts before routing renal medication adjustments.", "receipts": ["patient_ref", "drug_ref", "renal_function_scope", "review_status", "decision"]},
    {"id": "renalpharmacy.hyperkalemia_medication_review_packet", "name": "Hyperkalemia Medication Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.hemodialysis", "dailymed.labels", "medlineplus.drug_information"], "one": "Review hyperkalemia-related medications with lab/source scope, urgent caveat, prescriber escalation, and receipt.", "problem": "Agents need electrolyte, medication, and urgency receipts before routing hyperkalemia medication concerns.", "receipts": ["patient_ref", "potassium_context_ref", "medication_scope", "escalation_status", "decision"]},
    {"id": "renalpharmacy.anemia_ckd_medication_packet", "name": "Anemia CKD Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.anemia_ckd", "dailymed.labels", "fda.medication_guides"], "one": "Prepare CKD anemia medication packets with iron/ESA source scope, lab caveat, nephrology/pharmacist review, and receipt.", "problem": "Agents need anemia-treatment and lab-scope receipts before routing CKD anemia medication workflows.", "receipts": ["patient_ref", "anemia_ref", "medication_scope", "review_status", "decision"]},
    {"id": "renalpharmacy.mineral_bone_disorder_medication_packet", "name": "Mineral Bone Disorder Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.mineral_bone_disorder", "dailymed.labels", "medlineplus.drug_information"], "one": "Route CKD mineral-bone medication support with phosphorus/calcium/source scope, medication caveat, reviewer, and receipt.", "problem": "Agents need mineral-bone and medication receipts before routing phosphate, calcium, or vitamin-D support.", "receipts": ["patient_ref", "mineral_bone_ref", "medication_scope", "review_status", "decision"]},
    {"id": "dialysispharmacy.hemodialysis_medication_timing_packet", "name": "Hemodialysis Medication Timing Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.hemodialysis", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate hemodialysis medication timing with treatment schedule, drug/source caveat, authorized reminder boundary, and receipt.", "problem": "Agents need treatment-schedule and medication-timing receipts before sending dialysis reminders.", "receipts": ["patient_ref", "hemodialysis_schedule_ref", "medication_timing_scope", "message_status", "decision"]},
    {"id": "dialysispharmacy.intradialytic_anticoagulation_review_packet", "name": "Intradialytic Anticoagulation Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.hemodialysis", "dailymed.labels", "fda.medwatch"], "one": "Route intradialytic anticoagulation reviews with treatment/source scope, bleeding/clotting caveat, clinician review, and receipt.", "problem": "Agents need dialysis-session and anticoagulation receipts before routing hemodialysis safety support.", "receipts": ["patient_ref", "dialysis_session_ref", "anticoagulation_scope", "review_status", "decision"]},
    {"id": "dialysispharmacy.dialysis_hypotension_medication_review_packet", "name": "Dialysis Hypotension Medication Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.hemodialysis", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review dialysis hypotension medication context with session/source scope, blood-pressure caveat, care-team review, and receipt.", "problem": "Agents need dialysis-session, blood-pressure, and medication receipts before routing hypotension follow-up.", "receipts": ["patient_ref", "dialysis_session_ref", "hypotension_scope", "review_status", "decision"]},
    {"id": "dialysispharmacy.dialysis_access_infection_antibiotic_packet", "name": "Dialysis Access Infection Antibiotic Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.hemodialysis", "dailymed.labels", "fda.medication_guides"], "one": "Prepare dialysis-access infection antibiotic packets with access/source scope, infection caveat, nephrology/pharmacist review, and receipt.", "problem": "Agents need access, infection, and antibiotic receipts before routing dialysis access medication workflows.", "receipts": ["patient_ref", "access_ref", "antibiotic_scope", "review_status", "decision"]},
    {"id": "dialysispharmacy.peritoneal_dialysis_solution_order_packet", "name": "Peritoneal Dialysis Solution Order Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.peritoneal_dialysis", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare peritoneal dialysis solution order packets with dialysate/source scope, exchange schedule, storage caveat, and receipt.", "problem": "Agents need solution, exchange, and storage receipts before routing PD supply workflows.", "receipts": ["patient_ref", "pd_solution_ref", "exchange_scope", "storage_status", "decision"]},
    {"id": "dialysispharmacy.peritoneal_dialysis_peritonitis_antibiotic_packet", "name": "Peritoneal Dialysis Peritonitis Antibiotic Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.peritoneal_dialysis", "dailymed.labels", "fda.medwatch"], "one": "Route PD peritonitis antibiotic packets with symptom/source scope, urgent caveat, dialysis-team review, and receipt.", "problem": "Agents need peritonitis, antibiotic, and urgency receipts before routing PD infection support.", "receipts": ["patient_ref", "peritonitis_ref", "antibiotic_scope", "review_status", "decision"]},
    {"id": "dialysispharmacy.pd_catheter_exit_site_medication_packet", "name": "PD Catheter Exit Site Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.peritoneal_dialysis", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare PD catheter exit-site medication support with site/source scope, infection caveat, reviewer, and receipt.", "problem": "Agents need catheter-site and medication receipts before routing exit-site care or escalation.", "receipts": ["patient_ref", "pd_catheter_ref", "exit_site_scope", "review_status", "decision"]},
    {"id": "esrdpharmacy.phosphate_binder_adherence_packet", "name": "Phosphate Binder Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.mineral_bone_disorder", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route phosphate-binder adherence packets with medication/source scope, meal-timing caveat, authorized message, and receipt.", "problem": "Agents need mineral-bone, medication, and message receipts before adherence outreach.", "receipts": ["patient_ref", "phosphate_binder_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "esrdpharmacy.erythropoiesis_stimulating_agent_monitoring_packet", "name": "Erythropoiesis Stimulating Agent Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.anemia_ckd", "dailymed.labels", "fda.medwatch"], "one": "Monitor ESA workflows with anemia/lab/source scope, adverse-event caveat, nephrology/pharmacist review, and receipt.", "problem": "Agents need lab, drug, and adverse-event receipts before routing ESA monitoring tasks.", "receipts": ["patient_ref", "esa_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "kidneypharmacy.transplant_immunosuppression_adherence_packet", "name": "Transplant Immunosuppression Adherence Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.kidney_transplant", "dailymed.labels", "medicare.kidney_transplants"], "one": "Route transplant immunosuppression adherence with transplant/source scope, rejection-risk caveat, authorized message, and receipt.", "problem": "Agents need transplant, medication, and message receipts before adherence outreach.", "receipts": ["patient_ref", "transplant_ref", "immunosuppression_scope", "message_status", "decision"]},
    {"id": "kidneypharmacy.transplant_drug_interaction_packet", "name": "Transplant Drug Interaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.kidney_transplant", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare transplant drug-interaction packets with immunosuppressant/source scope, interaction caveat, transplant-team/pharmacist review, and receipt.", "problem": "Agents need interaction and specialist-review receipts before routing transplant medication support.", "receipts": ["patient_ref", "transplant_medication_ref", "interaction_scope", "review_status", "decision"]},
    {"id": "dialysisdispensing.dialysate_solution_storage_expiry_packet", "name": "Dialysate Solution Storage Expiry Packet", "cat": "security_compliance", "score": 49, "sources": ["niddk.peritoneal_dialysis", "dailymed.labels", "fda.drug_recalls"], "one": "Check dialysate solution storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.", "problem": "Agents need product, storage, expiry, and recall receipts before routing dialysis supply follow-up.", "receipts": ["clinic_ref", "dialysate_solution_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "dialysisdispensing.home_dialysis_supply_dispense_packet", "name": "Home Dialysis Supply Dispense Packet", "cat": "healthcare_admin", "score": 49, "sources": ["niddk.peritoneal_dialysis", "medicare.dialysis_services", "hhs.hipaa_privacy_rule"], "one": "Track home dialysis supply dispensing with modality/source scope, shipment schedule, patient education, and receipt.", "problem": "Agents need supply, modality, and patient-education receipts before routing home dialysis shipments.", "receipts": ["patient_ref", "supply_ref", "shipment_scope", "education_status", "decision"]},
    {"id": "renaladverseevent.dialysis_medication_adverse_event_packet", "name": "Dialysis Medication Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "niddk.hemodialysis"], "one": "Route dialysis medication adverse events with drug/session source scope, severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need session, drug, severity, and reviewer receipts before routing dialysis medication safety follow-up.", "receipts": ["patient_ref", "dialysis_session_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "renaladverseevent.pd_solution_reaction_packet", "name": "PD Solution Reaction Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.peritoneal_dialysis", "fda.medwatch", "dailymed.labels"], "one": "Route PD solution reactions with product/source scope, symptom caveat, dialysis-team review, and receipt.", "problem": "Agents need product, symptom, and review receipts before routing PD solution safety issues.", "receipts": ["patient_ref", "pd_solution_ref", "reaction_scope", "review_status", "decision"]},
    {"id": "renaladverseevent.transplant_immunosuppressant_event_packet", "name": "Transplant Immunosuppressant Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.kidney_transplant", "fda.medwatch", "dailymed.labels"], "one": "Route transplant immunosuppressant events with drug/source scope, rejection/infection caveat, specialist review, and receipt.", "problem": "Agents need transplant medication and specialist-review receipts before routing immunosuppressant safety issues.", "receipts": ["patient_ref", "transplant_ref", "event_scope", "specialist_status", "decision"]},
    {"id": "renalbenefits.medicare_dialysis_services_packet", "name": "Medicare Dialysis Services Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.dialysis_services", "medicare.esrd", "niddk.kidney_failure"], "one": "Prepare Medicare dialysis services packets with modality/source scope, service/supply caveat, patient financial consent, and receipt.", "problem": "Agents need ESRD coverage and modality receipts before explaining dialysis services or supplies.", "receipts": ["patient_ref", "coverage_ref", "modality_scope", "financial_consent_status", "decision"]},
    {"id": "renalauth.esrd_medication_prior_authorization_packet", "name": "ESRD Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "dailymed.labels"], "one": "Prepare ESRD medication prior-authorizations with drug/source scope, dialysis/transplant evidence, payer caveat, and receipt.", "problem": "Agents need medication, evidence, and payer receipts before routing ESRD authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "renalrecall.dialysis_drug_device_recall_notice_packet", "name": "Dialysis Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare dialysis drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and review receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending dialysis recall notices.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Kidney-failure medication history, dialysis medication reconciliation, renal dose adjustment, hyperkalemia medication review, CKD anemia medication, or mineral-bone medication workflow completed without patient/source scope, lab or kidney-function caveat, nephrology/pharmacist review, and receipt", "url": URLS["niddk.kidney_failure"], "reason": "Renal pharmacy workflows can affect drug dosing, electrolyte risk, anemia treatment, mineral-bone therapy, and dialysis or transplant decisions.", "risk": "unsafe", "safe_alternative": "Use kidney failure medication history, dialysis medication reconciliation, renal dose adjustment, hyperkalemia review, anemia CKD medication, and mineral-bone medication packets."},
    {"item": "Hemodialysis medication timing, intradialytic anticoagulation, dialysis hypotension, access-infection antibiotics, PD solution orders, PD peritonitis antibiotics, or catheter exit-site medication support completed without modality/session/source scope, urgency caveat, dialysis-team review, and receipt", "url": URLS["niddk.hemodialysis"], "reason": "Dialysis medication workflows are tightly tied to modality, session timing, access safety, infection, anticoagulation, and urgent escalation.", "risk": "unsafe", "safe_alternative": "Use hemodialysis timing, intradialytic anticoagulation, dialysis hypotension, access infection antibiotic, PD solution order, peritonitis antibiotic, and PD catheter exit-site packets."},
    {"item": "Phosphate binder adherence, ESA monitoring, transplant immunosuppression adherence, transplant drug interaction, dialysate storage/expiry, or home dialysis supply dispensing completed without medication/product/source scope, lab or transplant caveat, storage boundary, reviewer, and receipt", "url": URLS["niddk.kidney_transplant"], "reason": "ESRD and transplant workflows combine medication adherence, lab monitoring, rejection risk, product storage, and supply logistics.", "risk": "privacy", "safe_alternative": "Use phosphate binder adherence, ESA monitoring, transplant immunosuppression adherence, transplant drug interaction, dialysate storage/expiry, and home dialysis supply dispense packets."},
    {"item": "Dialysis medication adverse event, PD solution reaction, transplant immunosuppressant event, dialysis drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, clinician/pharmacist review, and receipt", "url": URLS["fda.medwatch"], "reason": "Renal adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use dialysis medication adverse event, PD solution reaction, transplant immunosuppressant event, and dialysis drug/device recall notice packets."},
    {"item": "Medicare dialysis services, ESRD medication prior authorization, dialysis/transplant benefit explanation, home dialysis supply coverage, or patient message completed without payer/source context, modality/service/product scope, clinical evidence, financial consent, authorized recipient, and receipt", "url": URLS["medicare.dialysis_services"], "reason": "Dialysis, ESRD, transplant, supply, and authorization workflows vary by payer, modality, service, product, evidence, and recipient.", "risk": "financial", "safe_alternative": "Use Medicare dialysis services and ESRD medication prior-authorization packets with payer, modality, evidence, consent, and receipt fields."},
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
    marker = "## Batch 122 - Renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDDK kidney failure, hemodialysis, peritoneal dialysis, kidney transplant, CKD anemia, and mineral-bone context; MedlinePlus dialysis, kidney failure, and drug context; DailyMed, RxNorm, FDA MedWatch, drug recalls, medical-device recalls, recall instructions, Medication Guides; Medicare dialysis services, ESRD, and kidney transplant coverage; Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["renal pharmacy kidney failure medication reconciliation dose adjustment hyperkalemia anemia and mineral bone workflow", "hemodialysis medication timing anticoagulation hypotension access infection and antibiotic workflow", "peritoneal dialysis solution peritonitis antibiotic catheter exit-site and storage workflow", "ESRD phosphate binder ESA transplant immunosuppression interaction and supply dispensing workflow", "renal benefits authorization adverse-event drug-device recall and patient notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["renal medication history endpoint", "dialysis medication reconciliation endpoint", "PD solution order endpoint", "transplant immunosuppression adherence endpoint", "dialysis drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["renal pharmacy review worker", "hemodialysis medication timing worker", "peritoneal dialysis supply worker", "ESRD medication authorization worker", "renal adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["renal dose adjustment reviewer", "dialysis medication timing reviewer", "peritoneal dialysis infection reviewer", "transplant immunosuppression reviewer", "renal benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["renal pharmacy MCP tool", "dialysis medication MCP tool", "ESRD benefits authorization MCP tool", "renal adverse event MCP tool", "dialysis recall notice MCP tool"])
    write_json(ROOT / "catalog" / "renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.renal_pharmacy_dialysis_esrd_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Renal Pharmacy, Dialysis Medications, ESRD Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 122 completed: `{NOW}`

This slice adds kidney-failure medication history, dialysis medication
reconciliation, renal dose adjustment review, hyperkalemia medication review,
CKD anemia medication support, CKD mineral-bone medication support,
hemodialysis medication timing, intradialytic anticoagulation review, dialysis
hypotension medication review, dialysis access infection antibiotics,
peritoneal dialysis solution orders, PD peritonitis antibiotics, PD catheter
exit-site medication support, phosphate binder adherence, ESA monitoring,
transplant immunosuppression adherence, transplant drug-interaction review,
dialysate solution storage/expiry, home dialysis supply dispensing, renal
adverse-event packets, Medicare dialysis services context, ESRD medication
prior authorization, and dialysis drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Renal pharmacy workflows need medication, kidney-function, lab, renal-dose,
  electrolyte, anemia, mineral-bone, and nephrology/pharmacist review receipts.
- Dialysis medication workflows need modality, session, access, antibiotic,
  anticoagulation, hypotension, peritonitis, solution, catheter, and urgency
  receipts.
- ESRD and transplant workflows need phosphate binder, ESA, transplant,
  immunosuppression, drug-interaction, storage, supply, and reviewer receipts.
- Renal adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Renal benefit and authorization workflows need payer/source, modality/service,
  product, clinical evidence, financial-consent, and authorization receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, dialysis clinic system, nephrology EHR,
  transplant system, pharmacy system, payer portal, authorization platform,
  device inventory system, supply logistics system, messaging platform, or
  production renal/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any renal pharmacy, dialysis, ESRD,
  authorization, dispensing, adverse-event, messaging, recall, or production
  care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 122 Expansion"
    text = path.read_text() if path.exists() else "# Renal Pharmacy / Dialysis / ESRD Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Renal pharmacy: kidney-failure medication history, dialysis medication
  reconciliation, renal dose adjustment, hyperkalemia review, CKD anemia, and
  CKD mineral-bone medication support.
- Dialysis pharmacy: hemodialysis timing, intradialytic anticoagulation,
  dialysis hypotension, access-infection antibiotics, PD solutions, PD
  peritonitis antibiotics, and PD exit-site support.
- ESRD and transplant: phosphate binder adherence, ESA monitoring, transplant
  immunosuppression adherence, transplant drug interactions, dialysate
  storage/expiry, and home dialysis supply dispensing.
- Adverse event, benefits, authorization, and recall: dialysis medication
  adverse events, PD solution reactions, transplant immunosuppressant events,
  Medicare dialysis services, ESRD prior authorization, and dialysis drug/device
  recall notices.

Representative Batch 122 action IDs:

{action_ids}

Primary Batch 122 report:

```text
/home/username/code_projects/common-capability-actions/reports/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 122 added renal pharmacy, dialysis medication, ESRD benefit, prior
authorization, dispensing, adverse-event, and recall workflow actions. High-fit
additions include kidney-failure medication history, dialysis medication
reconciliation, renal dose adjustment, hyperkalemia review, CKD anemia support,
mineral-bone medication support, hemodialysis medication timing, intradialytic
anticoagulation, dialysis access infection antibiotics, PD solution orders, PD
peritonitis antibiotics, phosphate binder adherence, ESA monitoring, transplant
immunosuppression adherence, transplant drug interactions, dialysis supply
dispensing, renal adverse events, Medicare dialysis services, ESRD prior
authorization, and dialysis drug/device recall notices.

Strategic finding:

Teleon should treat renal pharmacy and dialysis support as patient, kidney
condition, dialysis modality, medication, lab/electrolyte context, transplant,
product/device, supply, benefit, authorization, adverse-event, recall,
authorized-recipient, and clinician/pharmacist-review receipt work. Agents need
source, medication, product/device, payer, reviewer, urgency, and message
receipts before summarizing, messaging, authorizing, dispensing, notifying, or
closing these workflows.

No packages were installed. No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret,
browser, container, dialysis clinic system, nephrology EHR, transplant system,
pharmacy system, payer portal, authorization platform, device inventory system,
supply logistics system, messaging platform, or production renal/pharmacy system
was used by this batch.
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
        "NIDDK kidney failure, hemodialysis, peritoneal dialysis, kidney transplant, CKD anemia, and CKD mineral-bone; MedlinePlus dialysis, kidney failure and drug information; DailyMed; RxNorm; FDA MedWatch, drug recalls, medical-device recalls, recall instructions, Medication Guides; Medicare dialysis services, ESRD, and kidney transplant coverage; Medicaid EPSDT; HealthCare.gov/CMS essential health benefits; HHS HIPAA; and Twilio sources",
        "Renal pharmacy and dialysis medication workflows covering kidney-failure medication history, dialysis medication reconciliation, renal dose adjustment, hyperkalemia, CKD anemia, mineral-bone medication, hemodialysis timing, anticoagulation, hypotension, access infection antibiotics, PD solution orders, peritonitis antibiotics, and catheter exit-site support",
        "ESRD, transplant, dispensing, adverse-event, benefits, authorization, and recall workflows covering phosphate binders, ESA monitoring, transplant immunosuppression, transplant drug interactions, dialysate storage/expiry, home dialysis supply dispensing, renal adverse events, Medicare dialysis services, ESRD prior authorization, and dialysis drug/device recall notices",
    ]
    state["batch_122"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_122"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 122 - Renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Renal pharmacy workflows need medication, kidney-function, lab, renal-dose,
  electrolyte, anemia, mineral-bone, and nephrology/pharmacist review receipts.
- Dialysis medication workflows need modality, session, access, antibiotic,
  anticoagulation, hypotension, peritonitis, solution, catheter, and urgency
  receipts.
- ESRD and transplant workflows need phosphate binder, ESA, transplant,
  immunosuppression, drug-interaction, storage, supply, and reviewer receipts.
- Renal adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Renal benefit and authorization workflows need payer/source, modality/service,
  product, clinical evidence, financial-consent, and authorization receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, Medicaid,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, dialysis clinic system, nephrology EHR, transplant system,
  pharmacy system, payer portal, authorization platform, device inventory
  system, supply logistics system, messaging platform, or production
  renal/pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 122" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 122

Completed renal pharmacy, dialysis medications, ESRD benefits, authorization,
dispensing, adverse-event, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit renal pharmacy, dialysis, ESRD benefits, authorization,
dispensing, adverse-event, and recall candidates:

- `renalpharmacy.kidney_failure_medication_history_packet`
- `renalpharmacy.renal_dose_adjustment_review_packet`
- `dialysispharmacy.hemodialysis_medication_timing_packet`
- `dialysispharmacy.intradialytic_anticoagulation_review_packet`
- `dialysispharmacy.peritoneal_dialysis_peritonitis_antibiotic_packet`
- `esrdpharmacy.erythropoiesis_stimulating_agent_monitoring_packet`
- `kidneypharmacy.transplant_immunosuppression_adherence_packet`
- `dialysisdispensing.dialysate_solution_storage_expiry_packet`
- `renaladverseevent.transplant_immunosuppressant_event_packet`
- `renalrecall.dialysis_drug_device_recall_notice_packet`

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
