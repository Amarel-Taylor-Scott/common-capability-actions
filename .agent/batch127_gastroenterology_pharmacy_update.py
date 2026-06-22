#!/usr/bin/env python3
"""Append Batch 127 gastroenterology pharmacy, GERD/IBD, enteral nutrition benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 127
SLICE = "gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("niddk.gerd_adults", "NIDDK Acid Reflux, GER And GERD In Adults", "https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-adults", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for adult acid reflux, GER, and GERD."),
    ("niddk.crohns_disease", "NIDDK Crohn's Disease", "https://www.niddk.nih.gov/health-information/digestive-diseases/crohns-disease", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for Crohn's disease."),
    ("niddk.ulcerative_colitis", "NIDDK Ulcerative Colitis", "https://www.niddk.nih.gov/health-information/digestive-diseases/ulcerative-colitis", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for ulcerative colitis."),
    ("niddk.short_bowel_syndrome", "NIDDK Short Bowel Syndrome", "https://www.niddk.nih.gov/health-information/digestive-diseases/short-bowel-syndrome", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK context for short bowel syndrome and nutrition support relevance."),
    ("medlineplus.gerd", "MedlinePlus GERD", "https://medlineplus.gov/gerd.html", "National Library of Medicine", "Official MedlinePlus GERD context."),
    ("medlineplus.crohns_disease", "MedlinePlus Crohn's Disease", "https://medlineplus.gov/crohnsdisease.html", "National Library of Medicine", "Official MedlinePlus Crohn's disease context."),
    ("medlineplus.ulcerative_colitis", "MedlinePlus Ulcerative Colitis", "https://medlineplus.gov/ulcerativecolitis.html", "National Library of Medicine", "Official MedlinePlus ulcerative colitis context."),
    ("medlineplus.omeprazole", "MedlinePlus Omeprazole", "https://medlineplus.gov/druginfo/meds/a693050.html", "National Library of Medicine", "Official MedlinePlus omeprazole drug information."),
    ("medlineplus.mesalamine", "MedlinePlus Mesalamine", "https://medlineplus.gov/druginfo/meds/a688021.html", "National Library of Medicine", "Official MedlinePlus mesalamine drug information."),
    ("medlineplus.infliximab", "MedlinePlus Infliximab Injection", "https://medlineplus.gov/druginfo/meds/a604023.html", "National Library of Medicine", "Official MedlinePlus infliximab drug information."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.home_use_devices", "FDA Home Use Devices", "https://www.fda.gov/medical-devices/home-use-devices", "FDA", "Official FDA context for home-use medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("fda.food_labeling_nutrition", "FDA Food Labeling And Nutrition", "https://www.fda.gov/food/food-labeling-nutrition", "FDA", "Official FDA food labeling and nutrition context."),
    ("cms.enteral_nutrition_lcd", "CMS Medicare Coverage Database Enteral Nutrition LCD", "https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=38955", "Centers for Medicare & Medicaid Services", "Official CMS Medicare Coverage Database local coverage determination context for enteral nutrition."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_gastroenterology_gerd_ibd_enteral_nutrition_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_gastroenterology_gerd_ibd_enteral_nutrition_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_gi_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_gastroenterology_condition_medication_nutrition_device_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_gastroenterology_condition_medication_nutrition_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_gastroenterology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_gastroenterology_gerd_ibd_enteral_nutrition_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_gastroenterology_gerd_ibd_enteral_nutrition_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_gastroenterology_medication_nutrition_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_gastroenterology_medication_nutrition_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_gastroenterology_condition_medication_nutrition_device_benefit_authorization_recall_ref",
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
    {"id": "gastroenterologypharmacy.gerd_medication_history_packet", "name": "GERD Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.gerd_adults", "medlineplus.gerd", "hhs.hipaa_privacy_rule"], "one": "Prepare GERD medication-history packets with active acid-suppression scope, alarm-symptom caveat, pharmacist review, and receipt.", "problem": "Agents need GERD condition and medication receipts before routing acid-suppression pharmacy workflows.", "receipts": ["patient_ref", "gerd_ref", "medication_scope", "review_status", "decision"]},
    {"id": "gastroenterologypharmacy.ibd_medication_reconciliation_packet", "name": "IBD Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.crohns_disease", "niddk.ulcerative_colitis", "dailymed.labels"], "one": "Reconcile IBD medications with Crohn's/UC source scope, flare caveat, immunosuppression boundary, and receipt.", "problem": "Agents need IBD diagnosis, medication, and reviewer receipts before routing IBD medication support.", "receipts": ["patient_ref", "ibd_ref", "medication_scope", "review_status", "decision"]},
    {"id": "gerdpharmacy.ppi_stepdown_review_packet", "name": "PPI Step-Down Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.gerd_adults", "medlineplus.omeprazole", "dailymed.labels"], "one": "Review PPI step-down candidates with GERD/source scope, alarm-symptom caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need GERD indication, PPI exposure, and clinician-review receipts before routing step-down support.", "receipts": ["patient_ref", "ppi_ref", "stepdown_scope", "review_status", "decision"]},
    {"id": "gerdpharmacy.alarm_symptom_escalation_packet", "name": "GERD Alarm Symptom Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.gerd_adults", "medlineplus.gerd", "twilio.messaging_compliance"], "one": "Escalate GERD alarm symptoms with symptom/source scope, urgent caveat, authorized message, and care-team receipt.", "problem": "Agents need alarm-symptom and urgency receipts before routing GERD follow-up.", "receipts": ["patient_ref", "alarm_symptom_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "ibdpharmacy.mesalamine_adherence_packet", "name": "Mesalamine Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.mesalamine", "niddk.ulcerative_colitis", "twilio.messaging_compliance"], "one": "Route mesalamine adherence packets with IBD/source scope, refill caveat, authorized message, and pharmacist review receipt.", "problem": "Agents need IBD medication, adherence, and message receipts before mesalamine outreach.", "receipts": ["patient_ref", "mesalamine_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "ibdpharmacy.biologic_infusion_handoff_packet", "name": "IBD Biologic Infusion Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medlineplus.infliximab", "niddk.crohns_disease", "hhs.hipaa_privacy_rule"], "one": "Prepare IBD biologic infusion handoffs with drug/source scope, schedule caveat, infusion-site recipient, and receipt.", "problem": "Agents need biologic, diagnosis, schedule, and recipient receipts before routing infusion handoffs.", "receipts": ["patient_ref", "biologic_ref", "infusion_scope", "handoff_status", "decision"]},
    {"id": "ibdpharmacy.immunosuppression_safety_screen_packet", "name": "IBD Immunosuppression Safety Screen Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.crohns_disease", "niddk.ulcerative_colitis", "fda.medwatch"], "one": "Screen IBD immunosuppression safety with infection/vaccine/source scope, medication caveat, clinician review, and receipt.", "problem": "Agents need immunosuppression and safety receipts before routing IBD biologic or immunomodulator support.", "receipts": ["patient_ref", "immunosuppression_ref", "safety_scope", "review_status", "decision"]},
    {"id": "ibdpharmacy.flare_medication_handoff_packet", "name": "IBD Flare Medication Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.crohns_disease", "niddk.ulcerative_colitis", "hhs.hipaa_privacy_rule"], "one": "Prepare IBD flare medication handoffs with symptom/source scope, steroid/urgent caveat, GI care-team recipient, and receipt.", "problem": "Agents need flare-symptom, medication, urgency, and recipient receipts before routing IBD flare support.", "receipts": ["patient_ref", "ibd_flare_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "ibdpharmacy.steroid_taper_monitoring_packet", "name": "IBD Steroid Taper Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["niddk.ulcerative_colitis", "dailymed.labels", "twilio.messaging_compliance"], "one": "Track IBD steroid taper monitoring with dose/source scope, symptom caveat, authorized message, and review receipt.", "problem": "Agents need dose, taper, symptom, and message receipts before steroid follow-up.", "receipts": ["patient_ref", "steroid_ref", "taper_scope", "message_status", "decision"]},
    {"id": "enteralnutrition.enteral_formula_order_packet", "name": "Enteral Formula Order Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cms.enteral_nutrition_lcd", "fda.food_labeling_nutrition", "hhs.hipaa_privacy_rule"], "one": "Prepare enteral formula orders with diagnosis/source scope, route/quantity caveat, supplier recipient, and receipt.", "problem": "Agents need nutrition order, diagnosis, route, and supplier receipts before routing enteral formula workflows.", "receipts": ["patient_ref", "enteral_formula_ref", "order_scope", "supplier_status", "decision"]},
    {"id": "enteralnutrition.tube_feeding_supply_reorder_packet", "name": "Tube Feeding Supply Reorder Packet", "cat": "finance_accounting", "score": 49, "sources": ["cms.enteral_nutrition_lcd", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare tube-feeding supply reorders with device/supply source scope, quantity caveat, supplier status, and receipt.", "problem": "Agents need device, supply, payer, and supplier receipts before routing enteral supply reorders.", "receipts": ["patient_ref", "tube_supply_ref", "quantity_scope", "supplier_status", "decision"]},
    {"id": "enteralnutrition.feeding_tube_device_handoff_packet", "name": "Feeding Tube Device Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.medical_devices", "fda.home_use_devices", "cms.enteral_nutrition_lcd"], "one": "Coordinate feeding-tube device handoffs with tube/device source scope, caregiver education, supply caveat, and receipt.", "problem": "Agents need feeding-tube device and caregiver receipts before routing home enteral equipment support.", "receipts": ["patient_ref", "feeding_tube_ref", "device_scope", "education_status", "decision"]},
    {"id": "enteralnutrition.short_bowel_nutrition_handoff_packet", "name": "Short Bowel Nutrition Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niddk.short_bowel_syndrome", "cms.enteral_nutrition_lcd", "hhs.hipaa_privacy_rule"], "one": "Prepare short-bowel nutrition handoffs with diagnosis/source scope, hydration caveat, clinician recipient, and receipt.", "problem": "Agents need short-bowel and nutrition receipts before routing specialty nutrition handoffs.", "receipts": ["patient_ref", "short_bowel_ref", "nutrition_scope", "handoff_status", "decision"]},
    {"id": "gastrodispensing.ppi_dispense_education_packet", "name": "PPI Dispense Education Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.omeprazole", "dailymed.labels", "fda.medication_guides"], "one": "Track PPI dispensing with product/source scope, administration education, Medication Guide boundary, and receipt.", "problem": "Agents need product and education receipts before routing PPI dispense workflows.", "receipts": ["patient_ref", "ppi_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "gastrodispensing.mesalamine_dispense_monitoring_packet", "name": "Mesalamine Dispense Monitoring Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.mesalamine", "dailymed.labels", "fda.medwatch"], "one": "Track mesalamine dispensing with product/source scope, lab/adverse-event caveat, pharmacist review, and receipt.", "problem": "Agents need mesalamine product and monitoring receipts before routing IBD dispensing follow-up.", "receipts": ["patient_ref", "mesalamine_ref", "dispense_scope", "review_status", "decision"]},
    {"id": "gastrodispensing.enteral_formula_storage_expiry_packet", "name": "Enteral Formula Storage Expiry Packet", "cat": "security_compliance", "score": 48, "sources": ["fda.food_labeling_nutrition", "fda.recalls_market_withdrawals_safety_alerts", "hhs.hipaa_security_rule"], "one": "Check enteral formula storage and expiry with product/source scope, recall caveat, quarantine owner, and receipt.", "problem": "Agents need formula storage, expiry, and recall receipts before routing enteral inventory follow-up.", "receipts": ["clinic_ref", "enteral_formula_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "gastrobenefits.enteral_nutrition_benefit_packet", "name": "Enteral Nutrition Benefit Packet", "cat": "finance_accounting", "score": 50, "sources": ["cms.enteral_nutrition_lcd", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare enteral nutrition benefit packets with diagnosis/source scope, formula/supply caveat, supplier status, and receipt.", "problem": "Agents need enteral nutrition coverage, diagnosis, formula, supply, and supplier receipts before explaining benefits.", "receipts": ["patient_ref", "benefit_ref", "nutrition_scope", "coverage_status", "decision"]},
    {"id": "gastrobenefits.ibd_biologic_benefit_packet", "name": "IBD Biologic Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.infliximab", "healthcaregov.prior_authorization", "cms.ehb"], "one": "Prepare IBD biologic benefit packets with drug/source scope, site-of-care caveat, payer status, and receipt.", "problem": "Agents need biologic, diagnosis, site-of-care, and payer receipts before routing IBD benefit support.", "receipts": ["patient_ref", "benefit_ref", "biologic_scope", "coverage_status", "decision"]},
    {"id": "gastroauth.ppi_prior_authorization_packet", "name": "PPI Prior Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medlineplus.omeprazole", "dailymed.labels"], "one": "Prepare PPI prior authorizations with GERD/source scope, duration evidence, payer caveat, and receipt.", "problem": "Agents need medication, indication, duration, and payer receipts before routing PPI authorization requests.", "receipts": ["patient_ref", "authorization_ref", "ppi_scope", "evidence_status", "decision"]},
    {"id": "gastroauth.ibd_biologic_prior_authorization_packet", "name": "IBD Biologic Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "medlineplus.infliximab", "niddk.crohns_disease"], "one": "Prepare IBD biologic prior-authorizations with disease/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need diagnosis, biologic, prior therapy, and payer receipts before routing IBD authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "biologic_scope", "evidence_status", "decision"]},
    {"id": "gastroauth.enteral_formula_authorization_packet", "name": "Enteral Formula Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["cms.enteral_nutrition_lcd", "healthcaregov.prior_authorization", "cms.ehb"], "one": "Prepare enteral formula authorizations with diagnosis/source scope, formula quantity evidence, payer caveat, and receipt.", "problem": "Agents need formula, route, diagnosis, quantity, and payer receipts before routing enteral authorization requests.", "receipts": ["patient_ref", "authorization_ref", "formula_scope", "evidence_status", "decision"]},
    {"id": "gastroadverseevent.ppi_adverse_event_packet", "name": "PPI Adverse Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medwatch", "medlineplus.omeprazole", "dailymed.labels"], "one": "Route PPI adverse events with drug/source scope, severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need PPI product, symptom, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "ppi_ref", "event_scope", "review_status", "decision"]},
    {"id": "gastroadverseevent.ibd_biologic_infection_event_packet", "name": "IBD Biologic Infection Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.infliximab", "niddk.crohns_disease"], "one": "Route IBD biologic infection events with drug/source scope, immunosuppression caveat, FDA context, and receipt.", "problem": "Agents need biologic, infection, immunosuppression, and reviewer receipts before routing IBD safety follow-up.", "receipts": ["patient_ref", "biologic_ref", "infection_scope", "review_status", "decision"]},
    {"id": "gastroadverseevent.enteral_device_event_packet", "name": "Enteral Device Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medwatch", "fda.medical_devices", "cms.enteral_nutrition_lcd"], "one": "Route enteral device events with tube/device source scope, severity caveat, FDA reporting context, and review receipt.", "problem": "Agents need enteral device and safety-event receipts before routing feeding-tube follow-up.", "receipts": ["patient_ref", "enteral_device_ref", "event_scope", "review_status", "decision"]},
    {"id": "gastrorecall.gi_drug_enteral_device_recall_notice_packet", "name": "GI Drug Enteral Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare GI drug/enteral-device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending GI recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "GERD or IBD medication history, reconciliation, PPI step-down, H2 transition, GERD alarm-symptom escalation, mesalamine adherence, biologic infusion handoff, immunosuppression screen, IBD flare handoff, or steroid taper monitoring completed without patient/source scope, diagnosis caveat, medication boundary, GI clinician/pharmacist review, and receipt", "url": URLS["niddk.gerd_adults"], "reason": "Gastroenterology medication workflows can affect alarm symptoms, IBD flares, biologic therapy, immunosuppression safety, steroid tapers, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use GERD medication history, IBD medication reconciliation, PPI step-down, H2 transition, alarm-symptom escalation, mesalamine, biologic infusion, immunosuppression, flare, and steroid taper packets."},
    {"item": "Enteral formula order, tube-feeding supply reorder, feeding-tube device handoff, or short-bowel nutrition handoff completed without diagnosis/source scope, route/quantity/device caveat, supplier status, caregiver education, and receipt", "url": URLS["cms.enteral_nutrition_lcd"], "reason": "Enteral nutrition workflows combine diagnosis, route, quantity, formula, feeding tube device, supplier, caregiver education, and payer boundaries.", "risk": "financial", "safe_alternative": "Use enteral formula order, tube-feeding supply reorder, feeding-tube device, and short-bowel nutrition handoff packets."},
    {"item": "PPI dispensing, mesalamine dispensing, enteral formula storage, enteral benefit, IBD biologic benefit, PPI authorization, IBD biologic authorization, or enteral formula authorization completed without product/source scope, payer context, evidence, supplier status, education boundary, financial consent, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "GI dispensing, benefit, and authorization workflows vary by drug, diagnosis, formula, supplier, site of care, quantity, payer, and evidence rules.", "risk": "financial", "safe_alternative": "Use PPI dispense, mesalamine dispense, formula storage, enteral benefit, biologic benefit, PPI auth, biologic auth, and enteral formula auth packets."},
    {"item": "PPI adverse event, IBD biologic infection event, enteral device event, GI drug recall, formula recall, feeding tube recall, or patient notice completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "GI adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use PPI adverse-event, biologic infection-event, enteral device-event, and GI drug/enteral-device recall notice packets."},
    {"item": "Patient messages about GI alarm symptoms, IBD flare symptoms, immunosuppression infection symptoms, feeding-tube events, nutrition delivery, drug changes, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "GI symptoms and home enteral nutrition workflows can be urgent and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts."},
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
    marker = "## Batch 127 - Gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDDK GERD, Crohn's disease, ulcerative colitis and short bowel syndrome; MedlinePlus GERD, Crohn's, ulcerative colitis, omeprazole, mesalamine, infliximab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, recall instructions and food labeling/nutrition; CMS enteral nutrition coverage context; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["gastroenterology GERD IBD medication reconciliation adherence flare and safety workflow", "enteral nutrition formula feeding tube supply and short bowel nutrition workflow", "GI dispensing enteral nutrition benefit and prior authorization workflow", "GI adverse-event enteral device event and recall notification workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["GERD alarm symptom escalation endpoint", "IBD biologic infusion handoff endpoint", "enteral formula order endpoint", "enteral nutrition benefit endpoint", "GI drug enteral device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["gastroenterology pharmacy review worker", "IBD biologic authorization worker", "enteral nutrition supplier worker", "GI adverse event worker", "GI recall notification worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["GERD medication reviewer", "IBD medication reviewer", "enteral nutrition benefit reviewer", "GI prior authorization reviewer", "GI recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["gastroenterology pharmacy MCP tool", "GERD IBD medication MCP tool", "enteral nutrition benefit MCP tool", "GI authorization MCP tool", "GI recall notice MCP tool"])
    write_json(ROOT / "catalog" / "gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.gastroenterology_pharmacy_gerd_ibd_enteral_nutrition_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Gastroenterology Pharmacy, GERD/IBD Medications, Enteral Nutrition Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 127 completed: `{NOW}`

This slice adds GERD medication history, IBD medication reconciliation, PPI
step-down review, H2-blocker transition, GERD alarm-symptom escalation,
mesalamine adherence, IBD biologic infusion handoffs, immunosuppression safety
screens, IBD flare medication handoffs, steroid taper monitoring, enteral
formula orders, tube-feeding supply reorders, feeding-tube device handoffs,
short-bowel nutrition handoffs, PPI dispensing, mesalamine dispensing, enteral
formula storage/expiry, enteral nutrition benefits, IBD biologic benefits, PPI
prior authorization, IBD biologic prior authorization, enteral formula
authorization, PPI adverse events, IBD biologic infection events, enteral
device events, and GI drug/enteral-device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- GERD and IBD medication workflows need patient, diagnosis, symptom, flare,
  medication, immunosuppression, care-team review, and message receipts.
- Enteral nutrition workflows need diagnosis, route, formula, quantity, feeding
  tube, supplier, caregiver education, payer, and reviewer receipts.
- GI dispensing, benefits, and authorization workflows need product, diagnosis,
  prior therapy, duration, formula/supply, site-of-care, financial-consent, and
  payer receipts.
- GI adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  or pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  CMS, HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, gastroenterology EHR, pharmacy system, infusion platform, enteral
  nutrition supplier system, payer portal, authorization platform, device
  inventory system, messaging platform, or production GI-care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any gastroenterology pharmacy, GERD/IBD
  medication, enteral nutrition, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 127 Expansion"
    text = path.read_text() if path.exists() else "# Gastroenterology Pharmacy / GERD / IBD / Enteral Nutrition / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Gastroenterology pharmacy: GERD medication history, IBD medication
  reconciliation, PPI step-down, H2 transition, alarm-symptom escalation,
  mesalamine adherence, biologic infusion handoffs, immunosuppression screens,
  flare handoffs, and steroid taper monitoring.
- Enteral nutrition operations: formula orders, tube-feeding supply reorders,
  feeding-tube device handoffs, and short-bowel nutrition handoffs.
- Dispensing, benefits, authorization, adverse event, and recall: PPI and
  mesalamine dispensing, formula storage/expiry, enteral nutrition benefits,
  IBD biologic benefits, PPI/biologic/formula authorization, drug/device events,
  and recall notices.

Representative Batch 127 action IDs:

{action_ids}

Primary Batch 127 report:

```text
/home/username/code_projects/common-capability-actions/reports/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 127 added gastroenterology pharmacy, GERD/IBD medication, enteral
nutrition benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include GERD medication history, IBD
medication reconciliation, PPI step-down, H2 transition, GERD alarm-symptom
escalation, mesalamine adherence, IBD biologic infusion handoffs,
immunosuppression safety screens, IBD flare medication handoffs, steroid taper
monitoring, enteral formula orders, tube-feeding supply reorders, feeding-tube
device handoffs, short-bowel nutrition handoffs, PPI dispensing, mesalamine
dispensing, enteral formula storage, enteral nutrition benefits, IBD biologic
benefits, PPI/IBD biologic/enteral formula authorizations, PPI adverse events,
IBD biologic infection events, enteral device events, and GI drug/enteral-device
recall notices.

Strategic finding:

Teleon should treat gastroenterology pharmacy and enteral nutrition support as
patient, diagnosis, medication, symptom/flare, immunosuppression, nutrition
route, formula, supply, device, supplier, benefit, authorization, adverse-event,
recall, authorized-recipient, and clinician/pharmacist-review receipt work.
Agents need source, product/device, diagnosis, payer, reviewer, urgency, and
message receipts before summarizing, messaging, authorizing, dispensing,
notifying, or closing these workflows.

No packages were installed. No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, CMS,
HealthCare.gov, HHS, Twilio, cloud, paid API, secret, browser, container,
gastroenterology EHR, pharmacy system, infusion platform, enteral nutrition
supplier system, payer portal, authorization platform, device inventory system,
messaging platform, or production GI-care system was used by this batch.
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
        "NIDDK GERD, Crohn's disease, ulcerative colitis and short bowel syndrome; MedlinePlus GERD, Crohn's, ulcerative colitis, omeprazole, mesalamine, infliximab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, recall instructions and food labeling/nutrition; CMS enteral nutrition coverage context; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Gastroenterology pharmacy workflows covering GERD medication history, IBD medication reconciliation, PPI step-down, H2 transition, alarm symptoms, mesalamine adherence, biologic infusion handoffs, immunosuppression safety, flare handoffs, and steroid taper monitoring",
        "Enteral nutrition, dispensing, benefit, authorization, adverse-event, and recall workflows covering formula orders, tube supply reorders, feeding-tube device handoffs, short-bowel nutrition, PPI/mesalamine dispensing, formula storage, nutrition benefits, biologic benefits, authorizations, adverse events, and recall notices",
    ]
    state["batch_127"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_127"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 127 - Gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- GERD and IBD medication workflows need patient, diagnosis, symptom, flare,
  medication, immunosuppression, care-team review, and message receipts.
- Enteral nutrition workflows need diagnosis, route, formula, quantity, feeding
  tube, supplier, caregiver education, payer, and reviewer receipts.
- GI dispensing, benefits, and authorization workflows need product, diagnosis,
  prior therapy, duration, formula/supply, site-of-care, financial-consent, and
  payer receipts.
- GI adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and
  clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, CMS, HealthCare.gov, HHS,
  Twilio, cloud resource, paid API, secret, browser, container,
  gastroenterology EHR, pharmacy system, infusion platform, enteral nutrition
  supplier system, payer portal, authorization platform, device inventory
  system, messaging platform, or production GI-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 127" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 127

Completed gastroenterology pharmacy, GERD and IBD medications, enteral nutrition
benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit gastroenterology pharmacy, GERD/IBD medication, enteral nutrition,
benefit, authorization, dispensing, adverse-event, and recall candidates:

- `gastroenterologypharmacy.gerd_medication_history_packet`
- `gastroenterologypharmacy.ibd_medication_reconciliation_packet`
- `gerdpharmacy.alarm_symptom_escalation_packet`
- `ibdpharmacy.biologic_infusion_handoff_packet`
- `ibdpharmacy.immunosuppression_safety_screen_packet`
- `enteralnutrition.enteral_formula_order_packet`
- `enteralnutrition.tube_feeding_supply_reorder_packet`
- `gastrobenefits.enteral_nutrition_benefit_packet`
- `gastroauth.ibd_biologic_prior_authorization_packet`
- `gastrorecall.gi_drug_enteral_device_recall_notice_packet`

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
