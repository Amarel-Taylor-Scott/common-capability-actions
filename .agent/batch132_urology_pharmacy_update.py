#!/usr/bin/env python3
"""Append Batch 132 urology pharmacy, BPH/OAB, catheter/device, benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 132
SLICE = "urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows"
REPORT = "urology-pharmacy-bph-oab-catheter-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md"
PATTERNS = "urology-pharmacy-bph-oab-catheter-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json"
USE_CASE = "urology-pharmacy-bph-oab-catheter-device-benefits-authorization-dispensing-adverse-event-recall.md"

SOURCES = [
    ("niddk.bph", "NIDDK Benign Prostatic Hyperplasia", "https://www.niddk.nih.gov/health-information/urologic-diseases/prostate-problems/enlarged-prostate-benign-prostatic-hyperplasia", "NIDDK", "Official NIDDK context for enlarged prostate/BPH."),
    ("niddk.bladder_control_problems", "NIDDK Bladder Control Problems", "https://www.niddk.nih.gov/health-information/urologic-diseases/bladder-control-problems", "NIDDK", "Official NIDDK context for bladder-control problems."),
    ("niddk.urinary_retention", "NIDDK Urinary Retention", "https://www.niddk.nih.gov/health-information/urologic-diseases/urinary-retention", "NIDDK", "Official NIDDK context for urinary retention."),
    ("medlineplus.urinary_incontinence", "MedlinePlus Urinary Incontinence", "https://medlineplus.gov/urinaryincontinence.html", "National Library of Medicine", "Official MedlinePlus urinary incontinence context."),
    ("medlineplus.urinary_catheters", "MedlinePlus Urinary Catheters", "https://medlineplus.gov/ency/article/003981.htm", "National Library of Medicine", "Official MedlinePlus urinary catheter context."),
    ("medlineplus.tamsulosin", "MedlinePlus Tamsulosin", "https://medlineplus.gov/druginfo/meds/a698012.html", "National Library of Medicine", "Official MedlinePlus tamsulosin drug information."),
    ("medlineplus.finasteride", "MedlinePlus Finasteride", "https://medlineplus.gov/druginfo/meds/a698016.html", "National Library of Medicine", "Official MedlinePlus finasteride drug information."),
    ("medlineplus.oxybutynin", "MedlinePlus Oxybutynin", "https://medlineplus.gov/druginfo/meds/a682141.html", "National Library of Medicine", "Official MedlinePlus oxybutynin drug information."),
    ("medlineplus.mirabegron", "MedlinePlus Mirabegron", "https://medlineplus.gov/druginfo/meds/a612038.html", "National Library of Medicine", "Official MedlinePlus mirabegron drug information."),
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
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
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
        "deterministic_first_path": "collect_urology_pharmacy_bph_oab_catheter_device_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_urology_pharmacy_bph_oab_catheter_device_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_pharmacist_urology_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_urology_condition_medication_catheter_device_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_urology_condition_medication_catheter_device_benefit_authorization_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_urology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_urology_pharmacy_bph_oab_catheter_device_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_urology_pharmacy_bph_oab_catheter_device_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_urology_medication_catheter_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_urology_medication_catheter_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_urology_condition_medication_catheter_device_benefit_authorization_recall_ref",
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
    {"id": "urologypharmacy.bph_medication_history_packet", "name": "BPH Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.bph", "medlineplus.tamsulosin", "hhs.hipaa_privacy_rule"], "one": "Prepare BPH medication histories with prostate/source scope, alpha-blocker or 5-alpha-reductase caveat, reviewer, and receipt.", "problem": "Agents need diagnosis, medication, and reviewer receipts before routing BPH pharmacy support.", "receipts": ["patient_ref", "bph_ref", "medication_scope", "review_status", "decision"]},
    {"id": "urologypharmacy.overactive_bladder_medication_history_packet", "name": "Overactive Bladder Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.bladder_control_problems", "medlineplus.urinary_incontinence", "hhs.hipaa_privacy_rule"], "one": "Prepare OAB medication histories with bladder-control source scope, urgency/incontinence caveat, pharmacist review, and receipt.", "problem": "Agents need symptom, medication, and reviewer receipts before routing OAB pharmacy support.", "receipts": ["patient_ref", "oab_ref", "medication_scope", "review_status", "decision"]},
    {"id": "bphpharmacy.tamsulosin_adherence_packet", "name": "Tamsulosin Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.tamsulosin", "niddk.bph", "twilio.messaging_compliance"], "one": "Route tamsulosin adherence packets with dose/source scope, dizziness caveat, authorized message, and receipt.", "problem": "Agents need medication and outreach receipts before BPH adherence messaging.", "receipts": ["patient_ref", "tamsulosin_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "bphpharmacy.finasteride_monitoring_packet", "name": "Finasteride Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.finasteride", "dailymed.labels", "fda.medwatch"], "one": "Review finasteride monitoring packets with drug/source scope, pregnancy-handling and adverse-effect caveats, and receipt.", "problem": "Agents need product and safety receipts before routing finasteride follow-up.", "receipts": ["patient_ref", "finasteride_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "bphpharmacy.alpha_blocker_fall_risk_packet", "name": "Alpha Blocker Fall Risk Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.tamsulosin", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route alpha-blocker fall-risk packets with medication/source scope, dizziness boundary, care-team handoff, and receipt.", "problem": "Agents need fall-risk and medication receipts before escalating alpha-blocker safety concerns.", "receipts": ["patient_ref", "alpha_blocker_ref", "fall_risk_scope", "handoff_status", "decision"]},
    {"id": "bphpharmacy.urinary_retention_escalation_packet", "name": "Urinary Retention Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["niddk.urinary_retention", "niddk.bph", "twilio.messaging_compliance"], "one": "Escalate urinary-retention reports with symptom/source scope, urgent boundary, authorized recipient, and receipt.", "problem": "Agents need retention, urgency, and recipient receipts before routing BPH safety escalations.", "receipts": ["patient_ref", "urinary_retention_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "oabpharmacy.oxybutynin_anticholinergic_safety_packet", "name": "Oxybutynin Anticholinergic Safety Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.oxybutynin", "dailymed.labels", "fda.medwatch"], "one": "Review oxybutynin safety with drug/source scope, anticholinergic caveat, pharmacist review, and receipt.", "problem": "Agents need anticholinergic and reviewer receipts before routing OAB medication follow-up.", "receipts": ["patient_ref", "oxybutynin_ref", "safety_scope", "review_status", "decision"]},
    {"id": "oabpharmacy.mirabegron_blood_pressure_packet", "name": "Mirabegron Blood Pressure Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.mirabegron", "dailymed.labels", "fda.medwatch"], "one": "Review mirabegron blood-pressure packets with drug/source scope, vital-sign caveat, pharmacist review, and receipt.", "problem": "Agents need medication and blood-pressure review receipts before OAB therapy follow-up.", "receipts": ["patient_ref", "mirabegron_ref", "blood_pressure_scope", "review_status", "decision"]},
    {"id": "oabpharmacy.urge_incontinence_followup_packet", "name": "Urge Incontinence Follow-Up Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.urinary_incontinence", "niddk.bladder_control_problems", "hhs.hipaa_privacy_rule"], "one": "Coordinate urge-incontinence follow-up with symptom/source scope, medication caveat, care-team recipient, and receipt.", "problem": "Agents need symptom and recipient receipts before routing OAB follow-up tasks.", "receipts": ["patient_ref", "incontinence_ref", "followup_scope", "handoff_status", "decision"]},
    {"id": "oabpharmacy.uti_symptom_ruleout_handoff_packet", "name": "UTI Symptom Rule-Out Handoff Packet", "cat": "human_approval_review", "score": 48, "sources": ["niddk.bladder_control_problems", "medlineplus.urinary_incontinence", "twilio.messaging_compliance"], "one": "Route UTI-symptom rule-out handoffs with symptom/source scope, urgent boundary, clinician recipient, and receipt.", "problem": "Agents need symptom and urgency receipts before treating bladder symptoms as routine OAB follow-up.", "receipts": ["patient_ref", "uti_symptom_ref", "symptom_scope", "handoff_status", "decision"]},
    {"id": "catheter.intermittent_catheter_supply_reorder_packet", "name": "Intermittent Catheter Supply Reorder Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.urinary_catheters", "medicare.dme", "hhs.hipaa_privacy_rule"], "one": "Prepare intermittent-catheter reorders with catheter/source scope, quantity caveat, supplier status, and receipt.", "problem": "Agents need catheter, quantity, payer, and supplier receipts before routing supply reorders.", "receipts": ["patient_ref", "catheter_ref", "supply_scope", "supplier_status", "decision"]},
    {"id": "catheter.foley_catheter_care_packet", "name": "Foley Catheter Care Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.urinary_catheters", "fda.home_use_devices", "hhs.hipaa_privacy_rule"], "one": "Route Foley catheter care packets with device/source scope, care-instruction caveat, review status, and receipt.", "problem": "Agents need device and care-review receipts before sending catheter-care guidance.", "receipts": ["patient_ref", "foley_catheter_ref", "care_scope", "review_status", "decision"]},
    {"id": "catheter.catheter_associated_uti_escalation_packet", "name": "Catheter Associated UTI Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.urinary_catheters", "niddk.urinary_retention", "twilio.messaging_compliance"], "one": "Escalate catheter-associated UTI concerns with symptom/source scope, urgent boundary, clinician recipient, and receipt.", "problem": "Agents need catheter, symptom, urgency, and recipient receipts before routing infection concerns.", "receipts": ["patient_ref", "catheter_uti_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "catheter.catheter_drainage_bag_supply_packet", "name": "Catheter Drainage Bag Supply Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.urinary_catheters", "medicare.dme", "fda.home_use_devices"], "one": "Prepare drainage-bag supply packets with device/source scope, compatibility caveat, payer/supplier status, and receipt.", "problem": "Agents need device compatibility and supplier receipts before routing drainage-bag supply work.", "receipts": ["patient_ref", "drainage_bag_ref", "supply_scope", "supplier_status", "decision"]},
    {"id": "urologydevice.prostatic_urethral_lift_device_handoff_packet", "name": "Prostatic Urethral Lift Device Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["niddk.bph", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare prostatic-urethral-lift device handoffs with procedure/source scope, device caveat, care-team recipient, and receipt.", "problem": "Agents need procedure and device receipts before routing BPH device follow-up.", "receipts": ["patient_ref", "procedure_device_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "urologydevice.bladder_scan_device_result_packet", "name": "Bladder Scan Device Result Packet", "cat": "data_validation", "score": 48, "sources": ["niddk.urinary_retention", "fda.medical_devices", "hhs.hipaa_security_rule"], "one": "Validate bladder-scan device results with device/source scope, reading date, retention caveat, reviewer, and receipt.", "problem": "Agents need device and reading-context receipts before routing bladder-scan summaries.", "receipts": ["patient_ref", "bladder_scan_ref", "reading_scope", "review_status", "decision"]},
    {"id": "urologydispensing.bph_medication_dispense_education_packet", "name": "BPH Medication Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.tamsulosin", "medlineplus.finasteride", "fda.medication_guides"], "one": "Track BPH medication dispensing with drug/source scope, safety education, pharmacist review, and receipt.", "problem": "Agents need product and counseling receipts before closing BPH dispensing tasks.", "receipts": ["patient_ref", "bph_medication_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "urologydispensing.oab_medication_dispense_education_packet", "name": "OAB Medication Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.oxybutynin", "medlineplus.mirabegron", "fda.medication_guides"], "one": "Track OAB medication dispensing with drug/source scope, anticholinergic or blood-pressure caveat, education, and receipt.", "problem": "Agents need product and counseling receipts before closing OAB dispensing tasks.", "receipts": ["patient_ref", "oab_medication_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "urologydispensing.catheter_storage_expiry_packet", "name": "Catheter Storage Expiry Packet", "cat": "security_compliance", "score": 48, "sources": ["medlineplus.urinary_catheters", "fda.home_use_devices", "fda.medical_device_recalls"], "one": "Check catheter storage and expiry with device/source scope, lot caveat, quarantine owner, and receipt.", "problem": "Agents need storage, lot, and recall receipts before routing catheter inventory follow-up.", "receipts": ["inventory_ref", "catheter_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "urologybenefits.urinary_catheter_benefit_packet", "name": "Urinary Catheter Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.dme", "medlineplus.urinary_catheters", "cms.ehb"], "one": "Prepare urinary-catheter benefit packets with DME/source scope, supply quantity caveat, payer status, and receipt.", "problem": "Agents need DME, quantity, and payer receipts before explaining catheter benefits.", "receipts": ["patient_ref", "benefit_ref", "catheter_supply_scope", "coverage_status", "decision"]},
    {"id": "urologybenefits.bph_procedure_device_benefit_packet", "name": "BPH Procedure Device Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["niddk.bph", "fda.medical_devices", "cms.ehb"], "one": "Prepare BPH procedure/device benefit packets with diagnosis/source scope, device caveat, payer status, and receipt.", "problem": "Agents need diagnosis, procedure/device, and payer receipts before routing BPH benefit tasks.", "receipts": ["patient_ref", "benefit_ref", "procedure_device_scope", "coverage_status", "decision"]},
    {"id": "urologyauth.mirabegron_prior_authorization_packet", "name": "Mirabegron Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medlineplus.mirabegron", "dailymed.labels"], "one": "Prepare mirabegron prior authorizations with OAB/source scope, prior therapy and blood-pressure caveats, payer, and receipt.", "problem": "Agents need medication, evidence, and payer receipts before routing mirabegron authorizations.", "receipts": ["patient_ref", "authorization_ref", "mirabegron_scope", "evidence_status", "decision"]},
    {"id": "urologyauth.bph_combo_therapy_authorization_packet", "name": "BPH Combination Therapy Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medlineplus.tamsulosin", "medlineplus.finasteride"], "one": "Prepare BPH combination-therapy authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need therapy and payer evidence receipts before routing BPH authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "bph_combo_scope", "evidence_status", "decision"]},
    {"id": "urologyadverseevent.urology_drug_device_event_packet", "name": "Urology Drug Device Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medical_devices", "dailymed.labels"], "one": "Route urology drug/device adverse events with product/source scope, severity caveat, FDA context, and receipt.", "problem": "Agents need product, device, symptom, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "product_device_ref", "event_scope", "review_status", "decision"]},
    {"id": "urologyrecall.urology_drug_device_recall_notice_packet", "name": "Urology Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare urology drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending urology recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "BPH/OAB medication history, tamsulosin adherence, finasteride monitoring, alpha-blocker fall risk, urinary retention, oxybutynin safety, mirabegron blood-pressure, incontinence follow-up, or UTI rule-out completed without patient/source/diagnosis/medication/symptom/reviewer receipt", "url": URLS["niddk.bph"], "reason": "Urology medication workflows can affect urinary retention, falls, blood pressure, anticholinergic safety, infection triage, adherence, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use BPH/OAB medication history, tamsulosin adherence, finasteride monitoring, fall-risk, retention escalation, oxybutynin safety, mirabegron blood-pressure, urge-incontinence, and UTI rule-out handoff packets."},
    {"item": "Catheter reorder, Foley care, catheter-associated UTI escalation, or drainage-bag supply workflow completed without catheter/device/source/supply/education/urgency/supplier receipt", "url": URLS["medlineplus.urinary_catheters"], "reason": "Catheter workflows combine device handling, infection symptoms, supply continuity, home-use instructions, and payer/supplier boundaries.", "risk": "unsafe", "safe_alternative": "Use intermittent-catheter supply, Foley care, catheter-associated UTI escalation, and drainage-bag supply packets."},
    {"item": "Prostatic device handoff, bladder-scan result, urinary catheter benefit, BPH device benefit, or urology authorization completed without device/source/indication/payer/financial consent/reviewer receipt", "url": URLS["medicare.dme"], "reason": "Urology device, DME, and authorization workflows can create financial, clinical, and privacy risk when payer/device scopes are unverified.", "risk": "financial", "safe_alternative": "Use prostatic device handoff, bladder scan result, catheter benefit, BPH procedure/device benefit, and authorization packets."},
    {"item": "Urology drug/device adverse-event or recall workflow completed without FDA/source/product/device/severity/affected-patient/recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Drug and device safety notices require product/device matching, severity review, affected-recipient matching, and authorized messaging boundaries.", "risk": "unsafe", "safe_alternative": "Use urology drug/device adverse-event and recall notice packets with FDA source and reviewer receipts."},
    {"item": "Patient messages about urinary retention, catheter obstruction, UTI symptoms, BPH/OAB medication changes, device supplies, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Urology symptoms and supply workflows can be urgent and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician/pharmacist-review receipts."},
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
    marker = "## Batch 132 - Urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDDK BPH, bladder-control problems and urinary retention; MedlinePlus urinary incontinence, urinary catheters, tamsulosin, finasteride, oxybutynin, mirabegron and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; Medicare DME; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "urology BPH medication adherence monitoring and retention escalation workflow",
        "overactive bladder medication safety incontinence and UTI rule-out workflow",
        "urinary catheter supply care infection escalation and DME workflow",
        "urology device result benefit authorization adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "tamsulosin adherence endpoint",
        "mirabegron prior authorization endpoint",
        "catheter supply reorder endpoint",
        "urinary retention escalation endpoint",
        "urology drug device recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "urology medication review worker",
        "catheter DME supply worker",
        "bladder scan result validation worker",
        "urology authorization worker",
        "urology adverse event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "BPH medication reviewer",
        "overactive bladder medication reviewer",
        "catheter supply reviewer",
        "urology device benefit reviewer",
        "urology recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "urology pharmacy MCP tool",
        "BPH OAB medication MCP tool",
        "catheter DME MCP tool",
        "urology device authorization MCP tool",
        "urology recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.urology_pharmacy_bph_oab_catheter_device_benefits_authorization_dispensing_adverse_event_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Urology Pharmacy, BPH/OAB Medications, Catheter And Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 132 completed: `{NOW}`

This slice adds BPH and overactive-bladder medication histories, tamsulosin
adherence, finasteride monitoring, alpha-blocker fall-risk review, urinary
retention escalation, oxybutynin and mirabegron safety review, urge
incontinence and UTI-ruleout follow-up, intermittent and Foley catheter supply
and care workflows, catheter-associated UTI escalation, drainage-bag supplies,
prostatic device and bladder-scan handoffs, BPH/OAB dispensing education,
catheter storage/expiry, catheter and BPH device benefits, mirabegron and BPH
combination authorizations, urology drug/device adverse events, and urology
drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- BPH workflows need diagnosis, medication, prostate/source, retention,
  dizziness/fall-risk, adherence, and pharmacist/urology-review receipts.
- Overactive-bladder workflows need symptom, incontinence, anticholinergic,
  blood-pressure, UTI-ruleout, authorized-recipient, and care-team receipts.
- Catheter and device workflows need device identity, catheter type, quantity,
  compatibility, storage, lot/expiry, infection-symptom, supplier, and reviewer
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  DME/device, product, prior therapy, severity, affected-patient match,
  authorized-recipient, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, urology EHR, pharmacy system, catheter supplier, device
  platform, payer portal, authorization platform, inventory system, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any urology pharmacy, BPH/OAB medication,
  catheter/device, benefit, authorization, dispensing, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 132 Expansion"
    text = path.read_text() if path.exists() else "# Urology Pharmacy / BPH / OAB / Catheter / Device / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Urology pharmacy: BPH/OAB medication histories, tamsulosin adherence,
  finasteride monitoring, alpha-blocker fall-risk review, urinary-retention
  escalation, oxybutynin safety, mirabegron blood-pressure review, and
  urge-incontinence/UTI-ruleout handoffs.
- Catheter and device operations: intermittent catheter supply, Foley care,
  catheter-associated UTI escalation, drainage-bag supply, prostatic-device
  handoffs, bladder-scan result validation, catheter storage, and catheter
  recall notices.
- Benefits, authorization, dispensing, and safety: BPH/OAB dispensing education,
  catheter DME benefits, BPH procedure/device benefits, mirabegron and BPH
  combination authorizations, drug/device adverse events, and recall notices.

Representative Batch 132 action IDs:

{action_ids}

Primary Batch 132 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 132 added urology pharmacy, BPH/OAB medication, catheter/device benefit,
prior authorization, dispensing, adverse-event, and recall workflow actions.
High-fit additions include BPH and OAB medication histories, tamsulosin
adherence, finasteride monitoring, alpha-blocker fall risk, urinary-retention
escalation, oxybutynin anticholinergic safety, mirabegron blood-pressure
review, urge-incontinence follow-up, UTI-ruleout handoff, catheter supply and
care packets, catheter-associated UTI escalation, drainage-bag supplies,
prostatic device handoff, bladder-scan result validation, BPH/OAB dispensing
education, catheter storage/expiry, catheter and BPH device benefits,
mirabegron and BPH combination authorizations, urology drug/device adverse
events, and urology drug/device recall notices.

Strategic finding:

Teleon should treat urology pharmacy and catheter/device support as patient,
condition, medication, symptom, catheter, device, supply, DME, benefit,
authorization, adverse-event, recall, authorized-recipient, and
clinician/pharmacist-review receipt work. Agents need source, product/device,
diagnosis, payer, reviewer, urgency, quantity, compatibility, lot/expiry, and
message receipts before summarizing, messaging, authorizing, dispensing,
notifying, escalating, or closing these workflows.

No packages were installed. No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, urology EHR, pharmacy system, catheter supplier, device platform,
payer portal, authorization platform, inventory system, messaging platform, or
production care system was used by this batch.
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
        "NIDDK BPH, bladder-control problems and urinary retention; MedlinePlus urinary incontinence, urinary catheters, tamsulosin, finasteride, oxybutynin, mirabegron and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls and medical devices; Medicare DME; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Urology pharmacy workflows covering BPH/OAB medication histories, tamsulosin adherence, finasteride monitoring, alpha-blocker fall risk, urinary-retention escalation, oxybutynin safety, mirabegron blood-pressure review, urge incontinence, and UTI rule-out",
        "Catheter, urology device, benefit, authorization, dispensing, adverse-event, and recall workflows covering supplies, care, infection escalation, DME, bladder scan, storage, payer evidence, product/device events, and recall notices",
    ]
    state["batch_132"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_132"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 132 - Urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows"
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

- BPH workflows need diagnosis, medication, prostate/source, retention,
  dizziness/fall-risk, adherence, and pharmacist/urology-review receipts.
- Overactive-bladder workflows need symptom, incontinence, anticholinergic,
  blood-pressure, UTI-ruleout, authorized-recipient, and care-team receipts.
- Catheter and device workflows need device identity, catheter type, quantity,
  compatibility, storage, lot/expiry, infection-symptom, supplier, and reviewer
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  DME/device, product, prior therapy, severity, affected-patient match,
  authorized-recipient, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container, urology
  EHR, pharmacy system, catheter supplier, device platform, payer portal,
  authorization platform, inventory system, messaging platform, or production
  care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 132" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 132

Completed urology pharmacy, BPH and overactive bladder medications, catheter
and device benefits, authorization, dispensing, adverse-event, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit urology pharmacy, BPH/OAB medication, catheter/device benefit,
authorization, dispensing, adverse-event, and recall candidates:

- `urologypharmacy.bph_medication_history_packet`
- `urologypharmacy.overactive_bladder_medication_history_packet`
- `bphpharmacy.urinary_retention_escalation_packet`
- `oabpharmacy.oxybutynin_anticholinergic_safety_packet`
- `oabpharmacy.mirabegron_blood_pressure_packet`
- `catheter.intermittent_catheter_supply_reorder_packet`
- `catheter.catheter_associated_uti_escalation_packet`
- `urologydevice.bladder_scan_device_result_packet`
- `urologyauth.mirabegron_prior_authorization_packet`
- `urologyrecall.urology_drug_device_recall_notice_packet`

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
