#!/usr/bin/env python3
"""Append Batch 144 dialysis center pharmacy, renal medication, vascular access supply, benefit, authorization, adverse-event, patient messaging, and recall actions."""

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
BATCH = 144
SLICE = "dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "dialysis-center-pharmacy-renal-medications-vascular-access-supplies-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "dialysis-center-pharmacy-renal-medications-vascular-access-supplies-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "dialysis-center-pharmacy-renal-medications-vascular-access-supplies-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.dialysis_services", "Medicare Dialysis Services And Supplies", "https://www.medicare.gov/coverage/dialysis-services-supplies", "Medicare.gov", "Official Medicare dialysis services and supplies coverage context."),
    ("medicare.esrd", "Medicare End-Stage Renal Disease", "https://www.medicare.gov/basics/end-stage-renal-disease", "Medicare.gov", "Official Medicare ESRD context."),
    ("cms.esrd_conditions_for_coverage", "CMS ESRD Conditions For Coverage", "https://www.cms.gov/medicare/provider-enrollment-and-certification/certificationandcomplianc/esrd", "Centers for Medicare & Medicaid Services", "Official CMS ESRD facility conditions-for-coverage context."),
    ("cdc.dialysis_safety", "CDC Dialysis Safety", "https://www.cdc.gov/dialysis-safety/", "CDC", "Official CDC dialysis safety context."),
    ("niddk.hemodialysis", "NIDDK Hemodialysis", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK hemodialysis context."),
    ("niddk.peritoneal_dialysis", "NIDDK Peritoneal Dialysis", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK peritoneal dialysis context."),
    ("niddk.anemia_ckd", "NIDDK Anemia In Chronic Kidney Disease", "https://www.niddk.nih.gov/health-information/kidney-disease/anemia", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK anemia in CKD context."),
    ("niddk.mineral_bone_disorder", "NIDDK Mineral And Bone Disorder In Chronic Kidney Disease", "https://www.niddk.nih.gov/health-information/kidney-disease/mineral-bone-disorder", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK mineral and bone disorder context."),
    ("niddk.kidney_failure", "NIDDK Kidney Failure", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK kidney failure context."),
    ("medlineplus.dialysis", "MedlinePlus Dialysis", "https://medlineplus.gov/dialysis.html", "National Library of Medicine", "Official MedlinePlus dialysis context."),
    ("medlineplus.kidney_failure", "MedlinePlus Kidney Failure", "https://medlineplus.gov/kidneyfailure.html", "National Library of Medicine", "Official MedlinePlus kidney failure context."),
    ("medlineplus.lab_tests", "MedlinePlus Lab Tests", "https://medlineplus.gov/lab-tests/", "National Library of Medicine", "Official MedlinePlus lab-test context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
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
        "deterministic_first_path": "collect_dialysis_center_pharmacy_renal_medication_access_supply_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_dialysis_center_pharmacy_renal_medication_access_supply_benefit_authorization_adverse_event_message_or_recall_decision_to_dialysis_clinician_pharmacist_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_treatment_medication_access_supply_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_dialysis_access_infection_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + dialysis_patient_treatment_medication_access_supply_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_dialysis_center_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_dialysis_center_pharmacy_renal_medication_access_supply_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_dialysis_center_pharmacy_renal_medication_access_supply_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_dialysis_patient_medication_access_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_dialysis_renal_medication_access_supply_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "dialysis_patient_treatment_medication_access_supply_benefit_authorization_message_recall_ref",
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
    {"id": "dialysiscenter.treatment_medication_reconciliation_packet", "name": "Dialysis Treatment Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.dialysis_services", "niddk.hemodialysis", "medlineplus.dialysis"], "one": "Prepare dialysis treatment medication reconciliation with treatment/source scope, home and dialysis-administered medications, timing caveat, and pharmacist review receipt.", "problem": "Agents need treatment, home-medication, dialysis-administered medication, source, and reviewer receipts before routing dialysis medication work.", "receipts": ["patient_ref", "treatment_ref", "medication_scope", "timing_scope", "review_status", "decision"]},
    {"id": "dialysiscenter.hemodialysis_schedule_medication_timing_packet", "name": "Hemodialysis Schedule Medication Timing Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.hemodialysis", "medlineplus.dialysis", "dailymed.labels"], "one": "Coordinate medication timing around hemodialysis with medication/source scope, treatment-day caveat, dialyzability note, and receipt.", "problem": "Agents need treatment-day, medication, dialyzability, and owner receipts before routing hemodialysis timing instructions.", "receipts": ["patient_ref", "treatment_schedule_ref", "medication_scope", "timing_scope", "owner_status", "decision"]},
    {"id": "dialysiscenter.missed_treatment_medication_risk_packet", "name": "Missed Treatment Medication Risk Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.hemodialysis", "medlineplus.kidney_failure", "twilio.messaging_compliance"], "one": "Route missed dialysis treatment medication-risk packets with source scope, fluid/electrolyte medication caveat, outreach owner, and receipt.", "problem": "Agents need missed-treatment, medication-risk, message, and reviewer receipts before routing dialysis outreach.", "receipts": ["patient_ref", "missed_treatment_ref", "medication_risk_scope", "message_status", "review_status", "decision"]},
    {"id": "hemodialysis.intradialytic_heparin_review_packet", "name": "Intradialytic Heparin Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.hemodialysis", "dailymed.labels", "fda.medwatch"], "one": "Review intradialytic heparin with treatment/source scope, access bleeding and clotting caveats, protocol owner, and receipt.", "problem": "Agents need treatment, heparin, access, bleeding/clotting, and reviewer receipts before routing intradialytic anticoagulation.", "receipts": ["patient_ref", "treatment_ref", "heparin_scope", "bleeding_clotting_scope", "review_status", "decision"]},
    {"id": "hemodialysis.hypotension_medication_adjustment_packet", "name": "Intradialytic Hypotension Medication Adjustment Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.hemodialysis", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route intradialytic hypotension medication reviews with treatment/source scope, blood-pressure medication caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need hypotension, treatment, antihypertensive, and reviewer receipts before routing dialysis medication adjustments.", "receipts": ["patient_ref", "treatment_ref", "bp_medication_scope", "hypotension_scope", "review_status", "decision"]},
    {"id": "dialysate.potassium_calcium_order_packet", "name": "Dialysate Potassium Calcium Order Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.hemodialysis", "medlineplus.lab_tests", "hhs.hipaa_security_rule"], "one": "Validate dialysate potassium/calcium orders with lab/source scope, prescription change caveat, nephrology review, and receipt.", "problem": "Agents need lab, dialysate, prescription, and reviewer receipts before routing dialysis bath changes.", "receipts": ["patient_ref", "dialysate_order_ref", "lab_scope", "prescription_change_scope", "review_status", "decision"]},
    {"id": "hemodialysis.dialyzer_reuse_or_single_use_packet", "name": "Dialyzer Reuse Or Single-Use Packet", "cat": "security_compliance", "score": 48, "sources": ["cms.esrd_conditions_for_coverage", "fda.medical_devices", "cdc.dialysis_safety"], "one": "Track dialyzer reuse or single-use decisions with device/source scope, facility policy, patient match, and receipt.", "problem": "Agents need device, facility policy, patient match, and safety receipts before routing dialyzer handling exceptions.", "receipts": ["patient_ref", "dialyzer_ref", "device_scope", "facility_policy_scope", "match_status", "decision"]},
    {"id": "vascularaccess.av_fistula_graft_infection_packet", "name": "AV Fistula Graft Infection Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.dialysis_safety", "niddk.hemodialysis", "dailymed.labels"], "one": "Route AV fistula/graft infection packets with access/source scope, symptom severity, antibiotic handoff, and clinician review receipt.", "problem": "Agents need access, symptom, antibiotic, and reviewer receipts before routing dialysis access infection work.", "receipts": ["patient_ref", "access_ref", "infection_scope", "antibiotic_handoff_status", "review_status", "decision"]},
    {"id": "vascularaccess.catheter_lock_solution_packet", "name": "Dialysis Catheter Lock Solution Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.dialysis_safety", "dailymed.labels", "fda.medical_devices"], "one": "Validate dialysis catheter lock solution packets with product/source scope, concentration, dwell time, access type, and receipt.", "problem": "Agents need product, concentration, access, dwell-time, and reviewer receipts before routing catheter lock solution workflows.", "receipts": ["patient_ref", "catheter_ref", "lock_solution_scope", "dwell_time_scope", "review_status", "decision"]},
    {"id": "dialysisaccess.central_line_catheter_care_packet", "name": "Dialysis Central Line Catheter Care Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.dialysis_safety", "fda.medical_devices", "hhs.hipaa_security_rule"], "one": "Track dialysis central-line catheter care with access/source scope, dressing/supply lot, infection caveat, and receipt.", "problem": "Agents need access, supply, lot, infection, and reviewer receipts before closing catheter care workflows.", "receipts": ["patient_ref", "catheter_ref", "supply_lot_scope", "infection_boundary", "review_status", "decision"]},
    {"id": "peritonealdialysis.solution_order_packet", "name": "Peritoneal Dialysis Solution Order Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.peritoneal_dialysis", "fda.medical_devices", "dailymed.labels"], "one": "Coordinate peritoneal dialysis solution orders with solution/source scope, concentration, dwell schedule, supply owner, and receipt.", "problem": "Agents need solution, concentration, schedule, supply, and owner receipts before routing PD solution orders.", "receipts": ["patient_ref", "pd_order_ref", "solution_scope", "dwell_schedule_scope", "owner_status", "decision"]},
    {"id": "peritonealdialysis.peritonitis_antibiotic_packet", "name": "Peritoneal Dialysis Peritonitis Antibiotic Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.peritoneal_dialysis", "dailymed.labels", "fda.medwatch"], "one": "Route PD peritonitis antibiotic packets with symptom/source scope, culture or effluent caveat, medication route, and review receipt.", "problem": "Agents need symptom, effluent/culture, antibiotic, route, and reviewer receipts before routing PD peritonitis support.", "receipts": ["patient_ref", "pd_event_ref", "peritonitis_scope", "antibiotic_scope", "review_status", "decision"]},
    {"id": "peritonealdialysis.exit_site_medication_packet", "name": "Peritoneal Dialysis Exit-Site Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.peritoneal_dialysis", "cdc.dialysis_safety", "dailymed.labels"], "one": "Prepare PD exit-site medication packets with access/source scope, infection signs, topical/systemic medication caveat, and receipt.", "problem": "Agents need access, symptom, medication, and reviewer receipts before routing PD exit-site medication work.", "receipts": ["patient_ref", "exit_site_ref", "infection_scope", "medication_scope", "review_status", "decision"]},
    {"id": "renalmedication.esa_hemoglobin_monitoring_packet", "name": "ESA Hemoglobin Monitoring Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["niddk.anemia_ckd", "dailymed.labels", "fda.medwatch"], "one": "Coordinate ESA hemoglobin monitoring with medication/source scope, lab timing, hold/escalation caveat, and pharmacist/nephrology receipt.", "problem": "Agents need ESA, hemoglobin, timing, and reviewer receipts before routing anemia medication follow-up.", "receipts": ["patient_ref", "esa_ref", "hemoglobin_scope", "lab_timing_scope", "review_status", "decision"]},
    {"id": "renalmedication.iron_supplement_protocol_packet", "name": "Dialysis Iron Supplement Protocol Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.anemia_ckd", "dailymed.labels", "medlineplus.lab_tests"], "one": "Coordinate dialysis iron protocol packets with product/source scope, iron-lab evidence, infusion or oral route, and receipt.", "problem": "Agents need iron product, lab, route, and review receipts before routing dialysis anemia support.", "receipts": ["patient_ref", "iron_ref", "lab_scope", "route_scope", "review_status", "decision"]},
    {"id": "phosphatebinder.sevelamer_meal_timing_packet", "name": "Sevelamer Meal Timing Packet", "cat": "notification_alerting", "score": 48, "sources": ["niddk.mineral_bone_disorder", "dailymed.labels", "twilio.messaging_compliance"], "one": "Prepare phosphate-binder meal-timing messages with medication/source scope, meal schedule caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need medication, meal timing, recipient, and opt-out receipts before sending binder adherence messages.", "receipts": ["patient_ref", "binder_ref", "meal_timing_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "renalmedication.cinacalcet_calcium_monitoring_packet", "name": "Cinacalcet Calcium Monitoring Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.mineral_bone_disorder", "dailymed.labels", "medlineplus.lab_tests"], "one": "Coordinate cinacalcet calcium monitoring with product/source scope, calcium lab timing, symptom caveat, and receipt.", "problem": "Agents need product, calcium lab, timing, symptoms, and reviewer receipts before routing mineral-bone medication follow-up.", "receipts": ["patient_ref", "cinacalcet_ref", "calcium_lab_scope", "symptom_scope", "review_status", "decision"]},
    {"id": "renalmedication.hyperkalemia_action_packet", "name": "Dialysis Hyperkalemia Action Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.kidney_failure", "medlineplus.lab_tests", "dailymed.labels"], "one": "Route dialysis hyperkalemia action packets with potassium/source scope, medication and dialysate caveats, urgency boundary, and receipt.", "problem": "Agents need potassium, medication, dialysate, urgency, and reviewer receipts before routing hyperkalemia actions.", "receipts": ["patient_ref", "potassium_lab_scope", "medication_scope", "urgency_boundary", "review_status", "decision"]},
    {"id": "renalmedication.renal_dose_adjustment_packet", "name": "Dialysis Renal Dose Adjustment Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.kidney_failure", "dailymed.labels", "nlm.rxnorm"], "one": "Review renal dose adjustments with medication/source scope, residual kidney function caveat, dialysis modality, and pharmacist receipt.", "problem": "Agents need product, modality, kidney-function, and reviewer receipts before routing renal dose changes.", "receipts": ["patient_ref", "medication_ref", "dialysis_modality_scope", "renal_function_scope", "review_status", "decision"]},
    {"id": "dialysisbenefits.esrd_dialysis_service_coverage_packet", "name": "ESRD Dialysis Service Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.esrd", "medicare.dialysis_services", "medicare.part_d"], "one": "Prepare ESRD dialysis coverage packets with service/source scope, medication benefit caveat, payer status, and receipt.", "problem": "Agents need service, medication, payer, and coverage receipts before explaining dialysis medication and supply costs.", "receipts": ["patient_ref", "coverage_ref", "service_medication_scope", "payer_status", "decision"]},
    {"id": "dialysisauth.home_dialysis_supply_authorization_packet", "name": "Home Dialysis Supply Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.dialysis_services", "niddk.peritoneal_dialysis", "healthcaregov.prior_authorization"], "one": "Prepare home dialysis supply authorization packets with supply/source scope, modality, medical-necessity evidence, payer caveat, and receipt.", "problem": "Agents need modality, supply, evidence, and payer receipts before routing home dialysis supply authorizations.", "receipts": ["patient_ref", "authorization_ref", "supply_scope", "modality_scope", "evidence_status", "decision"]},
    {"id": "dialysismessaging.missed_treatment_outreach_packet", "name": "Missed Dialysis Treatment Outreach Packet", "cat": "notification_alerting", "score": 48, "sources": ["medlineplus.dialysis", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare missed dialysis treatment outreach with treatment/source scope, urgency caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need treatment, urgency, recipient, privacy, and opt-out receipts before sending missed-treatment messages.", "receipts": ["patient_ref", "treatment_ref", "message_scope", "authorized_recipient", "opt_out_status", "decision"]},
    {"id": "dialysismessaging.access_infection_warning_packet", "name": "Dialysis Access Infection Warning Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.dialysis_safety", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare dialysis access infection warning messages with access/source scope, symptom caveat, return/escalation boundary, recipient, and receipt.", "problem": "Agents need access, symptom, escalation, recipient, and opt-out receipts before sending infection warning messages.", "receipts": ["patient_ref", "access_ref", "symptom_scope", "message_status", "escalation_boundary", "decision"]},
    {"id": "dialysisadverseevent.dialysis_medication_event_packet", "name": "Dialysis Medication Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "medlineplus.dialysis"], "one": "Route dialysis medication adverse events with product/source scope, treatment context, severity, FDA context, and review receipt.", "problem": "Agents need product, treatment, severity, and reviewer receipts before routing dialysis medication safety follow-up.", "receipts": ["patient_ref", "treatment_ref", "product_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "dialysisrecall.dialysis_drug_device_supply_recall_notice_packet", "name": "Dialysis Drug Device Supply Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare dialysis drug/device/supply recall notices with product or device source scope, treatment exposure match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device/supply, treatment exposure, recipient, and opt-out receipts before sending dialysis recall notices.", "receipts": ["patient_ref", "product_device_supply_ref", "recall_scope", "treatment_exposure_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Dialysis medication reconciliation, hemodialysis medication timing, missed treatment risk, intradialytic heparin, hypotension review, dialysate order, or dialyzer handling completed without treatment/source/lab/access/protocol/reviewer receipt", "url": URLS["niddk.hemodialysis"], "reason": "Hemodialysis medication workflows depend on treatment timing, dialyzability, access status, labs, anticoagulation, dialysate orders, and reviewer boundaries.", "risk": "unsafe", "safe_alternative": "Use dialysis treatment reconciliation, medication timing, missed-treatment risk, heparin review, hypotension adjustment, dialysate order, and dialyzer handling packets."},
    {"item": "Vascular access infection, catheter lock solution, central-line care, PD solution, PD peritonitis antibiotic, or exit-site medication workflow completed without access/source/product/lot/infection/reviewer receipt", "url": URLS["cdc.dialysis_safety"], "reason": "Dialysis access and PD workflows require access, product, lot, infection, antibiotic, catheter, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use AV fistula/graft infection, catheter lock solution, central-line care, PD solution, peritonitis antibiotic, and exit-site medication packets."},
    {"item": "ESA, iron, phosphate binder, cinacalcet, hyperkalemia, or renal dose adjustment completed without medication/source/lab/modality/urgency/reviewer receipt", "url": URLS["niddk.anemia_ckd"], "reason": "Renal medication workflows require medication identity, dialysis modality, lab timing, urgency, and clinician/pharmacist review.", "risk": "unsafe", "safe_alternative": "Use ESA monitoring, iron protocol, sevelamer meal timing, cinacalcet calcium, hyperkalemia action, and renal dose adjustment packets."},
    {"item": "ESRD coverage, home dialysis supply authorization, missed treatment outreach, or access infection message completed without service/source/payer/evidence/authorized-recipient/opt-out receipt", "url": URLS["medicare.dialysis_services"], "reason": "Dialysis benefit, authorization, and messaging workflows can create access, privacy, or financial risk without service, payer, evidence, recipient, and opt-out scopes.", "risk": "financial", "safe_alternative": "Use ESRD coverage, home dialysis supply authorization, missed treatment outreach, and access infection warning packets."},
    {"item": "Dialysis medication adverse event, drug recall, device recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/treatment-exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Dialysis safety notices require FDA source, product/device/supply matching, severity review, treatment exposure matching, authorized messaging, and opt-out boundaries.", "risk": "unsafe", "safe_alternative": "Use dialysis medication event and dialysis drug/device/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts."},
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
    marker = "## Batch 144 - Dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare dialysis services/supplies, ESRD and Part D; CMS ESRD conditions-for-coverage; CDC dialysis safety; NIDDK hemodialysis, peritoneal dialysis, anemia in CKD, mineral/bone disorder and kidney failure; MedlinePlus dialysis, kidney failure, lab tests and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls and medical devices; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "dialysis treatment medication reconciliation timing heparin hypotension and dialysate workflow",
        "dialysis vascular access catheter lock PD solution peritonitis and exit-site workflow",
        "renal medication ESA iron phosphate binder cinacalcet hyperkalemia and dose adjustment workflow",
        "dialysis benefit authorization messaging adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "dialysis medication reconciliation endpoint",
        "dialysis access infection endpoint",
        "renal medication lab monitoring endpoint",
        "dialysis benefits authorization endpoint",
        "dialysis recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "dialysis medication timing worker",
        "vascular access infection supply worker",
        "renal medication lab monitoring worker",
        "dialysis missed treatment messaging worker",
        "dialysis adverse-event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "dialysis medication reconciliation reviewer",
        "dialysis access safety reviewer",
        "renal medication lab reviewer",
        "dialysis benefit authorization reviewer",
        "dialysis recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "dialysis center pharmacy MCP tool",
        "renal medication MCP tool",
        "vascular access supply MCP tool",
        "dialysis messaging MCP tool",
        "dialysis recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.dialysis_center_pharmacy_renal_medications_vascular_access_supplies_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Dialysis Center Pharmacy, Renal Medications, Vascular Access Supplies, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 144 completed: `{NOW}`

This slice adds dialysis treatment medication reconciliation, hemodialysis
medication timing, missed-treatment medication risk, intradialytic heparin
review, hypotension medication review, dialysate potassium/calcium order
validation, dialyzer handling, AV fistula/graft infection routing, catheter
lock solution validation, central-line catheter care, peritoneal dialysis
solution orders, peritonitis antibiotics, PD exit-site medication, ESA
hemoglobin monitoring, iron protocols, phosphate-binder meal timing,
cinacalcet calcium monitoring, hyperkalemia action packets, renal dose
adjustments, ESRD coverage, home dialysis supply authorization, missed-treatment
outreach, access infection warnings, dialysis medication events, and dialysis
drug/device/supply recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Dialysis medication workflows need treatment, modality, schedule,
  dialyzability, lab, dialysate, heparin, hypotension, and clinician/pharmacist
  review receipts.
- Access and PD workflows need access type, catheter, fistula/graft, infection,
  lock solution, solution concentration, dwell schedule, product, lot, and
  antibiotic receipts.
- Renal medication workflows need ESA, iron, phosphate binder, cinacalcet,
  potassium, renal dosing, dialysis modality, lab timing, urgency, and review
  receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  ESRD service, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, CDC, NIDDK, MedlinePlus,
  DailyMed, RxNorm, FDA, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, dialysis EHR, dialysis machine, water system,
  vascular access system, pharmacy system, payer portal, authorization platform,
  messaging platform, or production care system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any dialysis center pharmacy, renal
  medication, vascular access supply, benefit, authorization, adverse-event,
  patient messaging, recall, or production care integration is configured or
  healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 144 Expansion"
    text = path.read_text() if path.exists() else "# Dialysis Center Pharmacy / Renal Medications / Vascular Access Supplies / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Dialysis treatment medication work: reconciliation, hemodialysis medication
  timing, missed-treatment risk, heparin, hypotension, dialysate orders, and
  dialyzer handling.
- Vascular access and PD: AV fistula/graft infection, catheter lock solution,
  central-line care, PD solution orders, PD peritonitis antibiotics, and
  exit-site medication.
- Renal medications: ESA hemoglobin monitoring, iron protocols,
  phosphate-binder meal timing, cinacalcet calcium monitoring, hyperkalemia
  action, and renal dose adjustment.
- Dialysis operations: ESRD coverage, home dialysis supply authorization,
  missed-treatment outreach, access infection warnings, adverse events, and
  drug/device/supply recalls.

Representative Batch 144 action IDs:

{action_ids}

Primary Batch 144 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 144 added dialysis center pharmacy, renal medication, vascular access
supply, benefit, authorization, adverse-event, patient messaging, and recall
workflow actions. High-fit additions include dialysis medication
reconciliation, hemodialysis timing, missed-treatment risk, intradialytic
heparin, hypotension review, dialysate potassium/calcium orders, dialyzer
handling, access infection, catheter lock solution, central-line care, PD
solution orders, peritonitis antibiotics, exit-site medication, ESA monitoring,
iron protocols, phosphate binders, cinacalcet, hyperkalemia, renal dose
adjustment, ESRD coverage, home dialysis supply authorization, missed-treatment
outreach, access infection warnings, medication events, and recalls.

Strategic finding:

Teleon should treat dialysis pharmacy as treatment, modality, schedule, access,
catheter, dialysate, lab, ESA/iron/mineral-bone therapy, hyperkalemia, renal
dose, ESRD coverage, home supply authorization, adverse-event, recall,
treatment-exposure, authorized-recipient, opt-out, and clinician/pharmacist
review receipt work. Agents need these receipts before summarizing, messaging,
authorizing, adjusting, supplying, escalating, notifying, or closing dialysis
medication workflows.

No packages were installed. No Medicare, CMS, CDC, NIDDK, MedlinePlus,
DailyMed, RxNorm, FDA, HealthCare.gov, HHS, Twilio, cloud, paid API, secret,
browser, container, dialysis EHR, dialysis machine, water system, vascular
access system, pharmacy system, payer portal, authorization platform, messaging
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
        "Medicare dialysis services/supplies, ESRD and Part D; CMS ESRD conditions-for-coverage; CDC dialysis safety; NIDDK hemodialysis, peritoneal dialysis, anemia in CKD, mineral/bone disorder and kidney failure; MedlinePlus dialysis, kidney failure, lab tests and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls and medical devices; HealthCare.gov prior authorization; HHS HIPAA; and Twilio sources",
        "Dialysis treatment workflows covering medication reconciliation, medication timing, missed treatment risk, intradialytic heparin, hypotension medication reviews, dialysate potassium/calcium orders, dialyzer handling, vascular access infection, catheter locks and central-line care",
        "Renal medication, benefit, authorization, messaging, adverse-event and recall workflows covering PD solution orders, peritonitis antibiotics, exit-site medication, ESA, iron, phosphate binders, cinacalcet, hyperkalemia, renal dosing, ESRD coverage, home dialysis supplies, outreach, safety events and recalls",
    ]
    state["batch_144"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_144"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 144 - Dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Dialysis medication workflows need treatment, modality, schedule,
  dialyzability, lab, dialysate, heparin, hypotension, and clinician/pharmacist
  review receipts.
- Access and PD workflows need access type, catheter, fistula/graft, infection,
  lock solution, solution concentration, dwell schedule, product, lot, and
  antibiotic receipts.
- Renal medication workflows need ESA, iron, phosphate binder, cinacalcet,
  potassium, renal dosing, dialysis modality, lab timing, urgency, and review
  receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  ESRD service, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, CDC, NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, dialysis EHR, dialysis machine, water system, vascular access
  system, pharmacy system, payer portal, authorization platform, messaging
  platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 144" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 144

Completed dialysis center pharmacy, renal medications, vascular access
supplies, benefits, authorization, adverse-event, patient messaging, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit dialysis center pharmacy, renal medication, vascular access
supply, benefit, authorization, adverse-event, patient messaging, and recall
candidates:

- `dialysiscenter.treatment_medication_reconciliation_packet`
- `dialysiscenter.hemodialysis_schedule_medication_timing_packet`
- `hemodialysis.intradialytic_heparin_review_packet`
- `dialysate.potassium_calcium_order_packet`
- `vascularaccess.av_fistula_graft_infection_packet`
- `peritonealdialysis.peritonitis_antibiotic_packet`
- `renalmedication.esa_hemoglobin_monitoring_packet`
- `renalmedication.hyperkalemia_action_packet`
- `dialysisadverseevent.dialysis_medication_event_packet`
- `dialysisrecall.dialysis_drug_device_supply_recall_notice_packet`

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
