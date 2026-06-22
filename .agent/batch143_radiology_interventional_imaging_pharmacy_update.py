#!/usr/bin/env python3
"""Append Batch 143 radiology and interventional imaging pharmacy, contrast medication, sedation handoff, device supply, benefit, authorization, adverse-event, patient messaging, and recall actions."""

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
BATCH = 143
SLICE = "radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "radiology-interventional-imaging-pharmacy-contrast-medications-sedation-handoffs-device-supplies-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "radiology-interventional-imaging-pharmacy-contrast-medications-sedation-handoffs-device-supplies-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "radiology-interventional-imaging-pharmacy-contrast-medications-sedation-handoffs-device-supplies-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("acr.manual_contrast_media", "ACR Manual On Contrast Media", "https://www.acr.org/Clinical-Resources/Contrast-Manual", "American College of Radiology", "Official ACR contrast-media manual context."),
    ("radiologyinfo.contrast_materials", "RadiologyInfo Contrast Materials", "https://www.radiologyinfo.org/en/info/safety-contrast", "ACR / RSNA RadiologyInfo", "Patient-facing ACR/RSNA contrast material safety context."),
    ("radiologyinfo.radiation_dose", "RadiologyInfo Radiation Dose", "https://www.radiologyinfo.org/en/info/safety-xray", "ACR / RSNA RadiologyInfo", "Patient-facing ACR/RSNA medical radiation safety context."),
    ("fda.medical_imaging", "FDA Medical Imaging", "https://www.fda.gov/radiation-emitting-products/medical-imaging", "FDA", "Official FDA medical imaging context."),
    ("fda.mri_safety", "FDA MRI Safety", "https://www.fda.gov/radiation-emitting-products/mri-magnetic-resonance-imaging/mri-safety", "FDA", "Official FDA MRI safety context."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("medicare.diagnostic_non_laboratory_tests", "Medicare Diagnostic Non-Laboratory Tests", "https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests", "Medicare.gov", "Official Medicare diagnostic non-laboratory test coverage context."),
    ("medicare.clinical_laboratory_tests", "Medicare Clinical Laboratory Tests", "https://www.medicare.gov/coverage/clinical-laboratory-tests", "Medicare.gov", "Official Medicare clinical laboratory test coverage context."),
    ("medicare.outpatient_hospital_services", "Medicare Outpatient Hospital Services", "https://www.medicare.gov/coverage/outpatient-hospital-services", "Medicare.gov", "Official Medicare outpatient hospital services coverage context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("medlineplus.kidney_failure", "MedlinePlus Kidney Failure", "https://medlineplus.gov/kidneyfailure.html", "National Library of Medicine", "Official MedlinePlus kidney failure context."),
    ("niddk.kidney_failure", "NIDDK Kidney Failure", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure", "National Institute of Diabetes and Digestive and Kidney Diseases", "Official NIDDK kidney failure context."),
    ("medlineplus.anesthesia", "MedlinePlus Anesthesia", "https://medlineplus.gov/anesthesia.html", "National Library of Medicine", "Official MedlinePlus anesthesia context."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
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
        "deterministic_first_path": "collect_radiology_interventional_imaging_pharmacy_contrast_sedation_device_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_radiology_interventional_imaging_pharmacy_contrast_sedation_device_benefit_authorization_adverse_event_message_or_recall_decision_to_radiologist_pharmacist_clinician_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_exam_contrast_sedation_device_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_renal_mri_sedation_device_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + radiology_patient_exam_contrast_sedation_device_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_radiology_imaging_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_radiology_imaging_pharmacy_contrast_sedation_device_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_radiology_imaging_pharmacy_contrast_sedation_device_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_radiology_patient_exam_contrast_sedation_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_radiology_contrast_sedation_device_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "radiology_patient_exam_contrast_sedation_device_benefit_authorization_message_recall_ref",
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
    {"id": "radiologypharmacy.contrast_allergy_history_packet", "name": "Contrast Allergy History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["acr.manual_contrast_media", "radiologyinfo.contrast_materials", "medlineplus.drug_reactions"], "one": "Prepare contrast allergy histories with reaction/source scope, prior exposure caveat, radiology review, and receipt.", "problem": "Agents need reaction, exposure, contrast, and reviewer receipts before routing imaging contrast decisions.", "receipts": ["patient_ref", "exam_ref", "reaction_scope", "contrast_history_scope", "review_status", "decision"]},
    {"id": "radiologypharmacy.renal_function_contrast_screen_packet", "name": "Renal Function Contrast Screen Packet", "cat": "human_approval_review", "score": 50, "sources": ["acr.manual_contrast_media", "niddk.kidney_failure", "medicare.clinical_laboratory_tests"], "one": "Screen renal function for contrast with exam/source scope, lab timing caveat, kidney-risk boundary, clinician review, and receipt.", "problem": "Agents need lab, timing, renal-risk, and reviewer receipts before routing contrast administration decisions.", "receipts": ["patient_ref", "exam_ref", "renal_lab_scope", "kidney_risk_boundary", "review_status", "decision"]},
    {"id": "radiologypharmacy.metformin_contrast_hold_resume_packet", "name": "Metformin Contrast Hold Resume Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["acr.manual_contrast_media", "medlineplus.kidney_failure", "dailymed.labels"], "one": "Coordinate metformin hold/resume after contrast with medication/source scope, renal caveat, follow-up lab owner, and receipt.", "problem": "Agents need medication, contrast, renal, timing, and follow-up receipts before routing metformin instructions.", "receipts": ["patient_ref", "exam_ref", "medication_scope", "hold_resume_scope", "followup_owner", "decision"]},
    {"id": "contrastmedication.iodinated_contrast_dose_packet", "name": "Iodinated Contrast Dose Packet", "cat": "data_validation", "score": 50, "sources": ["acr.manual_contrast_media", "radiologyinfo.contrast_materials", "dailymed.labels"], "one": "Validate iodinated contrast dose packets with product/source scope, route, weight or protocol caveat, and pharmacist/radiologist review receipt.", "problem": "Agents need product, route, protocol, dose, and reviewer receipts before closing contrast-dose tasks.", "receipts": ["patient_ref", "exam_ref", "product_ref", "dose_protocol_scope", "review_status", "decision"]},
    {"id": "contrastmedication.gadolinium_contrast_risk_packet", "name": "Gadolinium Contrast Risk Packet", "cat": "human_approval_review", "score": 50, "sources": ["acr.manual_contrast_media", "radiologyinfo.contrast_materials", "fda.mri_safety"], "one": "Review gadolinium contrast risk with exam/source scope, renal and MRI safety caveats, product class, and receipt.", "problem": "Agents need gadolinium, renal, MRI, product-class, and reviewer receipts before routing MRI contrast tasks.", "receipts": ["patient_ref", "mri_exam_ref", "gadolinium_scope", "renal_mri_scope", "review_status", "decision"]},
    {"id": "contrastmedication.premedication_protocol_packet", "name": "Contrast Premedication Protocol Packet", "cat": "human_approval_review", "score": 49, "sources": ["acr.manual_contrast_media", "radiologyinfo.contrast_materials", "dailymed.labels"], "one": "Prepare contrast premedication protocol packets with reaction/source scope, medication timing, urgency caveat, and reviewer receipt.", "problem": "Agents need reaction, medication, timing, urgency, and reviewer receipts before routing premedication instructions.", "receipts": ["patient_ref", "exam_ref", "premedication_scope", "timing_scope", "review_status", "decision"]},
    {"id": "contrastreaction.acute_reaction_response_packet", "name": "Acute Contrast Reaction Response Packet", "cat": "human_approval_review", "score": 50, "sources": ["acr.manual_contrast_media", "fda.medwatch", "radiologyinfo.contrast_materials"], "one": "Route acute contrast-reaction response packets with reaction/source scope, severity, medication response, escalation owner, and receipt.", "problem": "Agents need reaction, severity, treatment, escalation, and reviewer receipts before routing contrast emergency follow-up.", "receipts": ["patient_ref", "exam_ref", "reaction_scope", "severity_scope", "escalation_owner", "decision"]},
    {"id": "contrastreaction.delayed_reaction_followup_packet", "name": "Delayed Contrast Reaction Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["radiologyinfo.contrast_materials", "medlineplus.drug_reactions", "twilio.messaging_compliance"], "one": "Prepare delayed contrast-reaction follow-up messages with symptom/source scope, return-precaution caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need delayed-reaction, symptom, recipient, and opt-out receipts before sending contrast follow-up messages.", "receipts": ["patient_ref", "exam_ref", "symptom_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "mri.implant_device_safety_screen_packet", "name": "MRI Implant Device Safety Screen Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.mri_safety", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Validate MRI implant/device safety screens with device/source scope, MR condition caveat, patient attestation, technologist/radiologist review, and receipt.", "problem": "Agents need device, MR-condition, patient attestation, and reviewer receipts before routing MRI safety decisions.", "receipts": ["patient_ref", "mri_exam_ref", "device_scope", "mr_condition_scope", "review_status", "decision"]},
    {"id": "mri.gadolinium_patient_instruction_packet", "name": "Gadolinium Patient Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["radiologyinfo.contrast_materials", "fda.mri_safety", "twilio.messaging_compliance"], "one": "Prepare gadolinium patient instructions with exam/source scope, renal-risk caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need exam, contrast, risk, recipient, and opt-out receipts before sending MRI contrast instructions.", "receipts": ["patient_ref", "mri_exam_ref", "instruction_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "ct.low_osmolality_contrast_substitution_packet", "name": "Low-Osmolality Contrast Substitution Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["acr.manual_contrast_media", "radiologyinfo.contrast_materials", "dailymed.labels"], "one": "Route CT contrast substitution packets with product/source scope, indication, supply or risk caveat, and radiologist/pharmacist review receipt.", "problem": "Agents need product, indication, substitution, and reviewer receipts before routing CT contrast alternatives.", "receipts": ["patient_ref", "ct_exam_ref", "contrast_product_scope", "substitution_scope", "review_status", "decision"]},
    {"id": "ct.oral_contrast_prep_instruction_packet", "name": "Oral Contrast Prep Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["radiologyinfo.contrast_materials", "medlineplus.drug_information", "twilio.messaging_compliance"], "one": "Prepare oral contrast prep instructions with exam/source scope, timing and contraindication caveats, authorized recipient, opt-out, and receipt.", "problem": "Agents need exam, oral-contrast, timing, contraindication, recipient, and opt-out receipts before sending CT prep instructions.", "receipts": ["patient_ref", "ct_exam_ref", "oral_contrast_scope", "instruction_scope", "message_status", "decision"]},
    {"id": "interventionalradiology.sedation_medication_handoff_packet", "name": "IR Sedation Medication Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.anesthesia", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare interventional-radiology sedation handoffs with medication/source scope, airway and monitoring caveats, receiving-team owner, and receipt.", "problem": "Agents need sedation, airway, monitor, recipient, and reviewer receipts before moving IR medication context.", "receipts": ["patient_ref", "procedure_ref", "sedation_scope", "monitoring_scope", "handoff_owner", "decision"]},
    {"id": "interventionalradiology.anticoagulant_hold_resume_packet", "name": "IR Anticoagulant Hold Resume Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "acr.manual_contrast_media", "hhs.hipaa_privacy_rule"], "one": "Route IR anticoagulant hold/resume packets with procedure/source scope, bleed/thrombosis caveat, timing, prescriber review, and receipt.", "problem": "Agents need anticoagulant, procedure, timing, risk, and reviewer receipts before routing IR medication holds.", "receipts": ["patient_ref", "procedure_ref", "anticoagulant_scope", "hold_resume_scope", "review_status", "decision"]},
    {"id": "interventionalradiology.postprocedure_pain_nausea_packet", "name": "IR Post-Procedure Pain Nausea Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.anesthesia", "medlineplus.drug_information", "twilio.messaging_compliance"], "one": "Coordinate IR post-procedure pain/nausea medication follow-up with symptom/source scope, return precautions, message owner, and receipt.", "problem": "Agents need symptom, medication, return-precaution, and message receipts before closing IR recovery follow-up.", "receipts": ["patient_ref", "procedure_ref", "symptom_medication_scope", "message_status", "followup_owner", "decision"]},
    {"id": "radiologysedation.reversal_agent_readiness_packet", "name": "Radiology Sedation Reversal Agent Readiness Packet", "cat": "security_compliance", "score": 49, "sources": ["medlineplus.anesthesia", "dailymed.labels", "fda.medical_devices"], "one": "Validate radiology sedation reversal-agent readiness with medication/source scope, availability, expiration, location, and receipt.", "problem": "Agents need reversal-agent, expiration, location, and readiness receipts before closing sedation readiness tasks.", "receipts": ["location_ref", "reversal_agent_ref", "availability_scope", "expiration_status", "review_status", "decision"]},
    {"id": "imagingdevice.power_injector_supply_packet", "name": "Power Injector Supply Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.medical_devices", "fda.medical_device_recalls", "hhs.hipaa_security_rule"], "one": "Validate power-injector supplies with device/source scope, tubing/syringe lot, expiration, recall caveat, and receipt.", "problem": "Agents need device, lot, expiration, recall, and readiness receipts before closing contrast-injector supply workflows.", "receipts": ["device_ref", "supply_ref", "lot_scope", "expiration_status", "recall_status", "decision"]},
    {"id": "imagingdevice.catheter_wire_lot_traceability_packet", "name": "Catheter Wire Lot Traceability Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.medical_devices", "fda.medical_device_recalls", "hhs.hipaa_security_rule"], "one": "Track interventional imaging catheter/wire lots with device/source scope, case exposure, recall caveat, and receipt.", "problem": "Agents need catheter/wire, lot, case exposure, and recall receipts before closing IR device traceability tasks.", "receipts": ["patient_ref", "procedure_ref", "device_ref", "lot_scope", "case_exposure_status", "decision"]},
    {"id": "nuclearmedicine.radiopharmaceutical_identity_packet", "name": "Radiopharmaceutical Identity Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.medical_imaging", "dailymed.labels", "nlm.rxnorm"], "one": "Validate radiopharmaceutical identity with product/source scope, patient/exam match, dose-time caveat, and receipt.", "problem": "Agents need product, patient/exam match, dose-time, and reviewer receipts before routing nuclear-medicine medication tasks.", "receipts": ["patient_ref", "exam_ref", "radiopharmaceutical_ref", "dose_time_scope", "review_status", "decision"]},
    {"id": "nuclearmedicine.extravasation_event_packet", "name": "Nuclear Medicine Extravasation Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medwatch", "fda.medical_imaging", "radiologyinfo.radiation_dose"], "one": "Route nuclear-medicine extravasation events with product/source scope, dose and site caveats, severity review, and receipt.", "problem": "Agents need product, dose, site, severity, and reviewer receipts before routing nuclear-medicine safety events.", "receipts": ["patient_ref", "exam_ref", "product_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "radiologybenefits.imaging_contrast_coverage_packet", "name": "Imaging Contrast Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.diagnostic_non_laboratory_tests", "medicare.outpatient_hospital_services", "healthcaregov.prior_authorization"], "one": "Prepare imaging contrast coverage packets with exam/source scope, site-of-service and payer caveats, contrast drug status, and receipt.", "problem": "Agents need exam, contrast, setting, payer, and coverage receipts before explaining imaging medication costs.", "receipts": ["patient_ref", "coverage_ref", "exam_contrast_scope", "payer_status", "decision"]},
    {"id": "radiologyauth.advanced_imaging_prior_auth_packet", "name": "Advanced Imaging Prior Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medicare.diagnostic_non_laboratory_tests", "acr.manual_contrast_media"], "one": "Prepare advanced imaging prior-authorization packets with exam/source scope, contrast and clinical evidence, payer caveat, and receipt.", "problem": "Agents need exam, contrast, clinical-evidence, and payer receipts before routing imaging authorizations.", "receipts": ["patient_ref", "authorization_ref", "exam_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "radiologyadverseevent.contrast_device_event_packet", "name": "Contrast Device Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medical_devices", "acr.manual_contrast_media"], "one": "Route contrast/device adverse-event packets with product or device source scope, severity, exam context, FDA context, and review receipt.", "problem": "Agents need product/device, exam, severity, and reviewer receipts before routing radiology safety follow-up.", "receipts": ["patient_ref", "exam_ref", "product_device_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "radiologymessaging.post_contrast_instruction_packet", "name": "Post-Contrast Instruction Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["radiologyinfo.contrast_materials", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare post-contrast instruction messages with exam/source scope, hydration or reaction caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need exam, instruction, recipient, privacy, and opt-out receipts before sending post-contrast messages.", "receipts": ["patient_ref", "exam_ref", "instruction_scope", "authorized_recipient", "opt_out_status", "decision"]},
    {"id": "radiologyrecall.contrast_device_supply_recall_notice_packet", "name": "Contrast Device Supply Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare radiology contrast/device/supply recall notices with product or device source scope, exam exposure match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device/supply, exam exposure, recipient, and opt-out receipts before sending radiology recall notices.", "receipts": ["patient_ref", "product_device_supply_ref", "recall_scope", "exam_exposure_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Contrast allergy, renal-function screen, metformin hold/resume, iodinated dose, gadolinium risk, or premedication protocol completed without contrast/source/reaction/lab/renal/timing/reviewer receipt", "url": URLS["acr.manual_contrast_media"], "reason": "Contrast workflows require reaction history, renal context, medication timing, product, protocol, and radiologist/pharmacist review boundaries.", "risk": "unsafe", "safe_alternative": "Use contrast allergy, renal screen, metformin hold/resume, iodinated dose, gadolinium risk, and premedication packets."},
    {"item": "Acute or delayed contrast reaction, MRI implant screen, gadolinium instruction, CT substitution, or post-contrast message completed without reaction/device/exam/recipient/opt-out/reviewer receipt", "url": URLS["radiologyinfo.contrast_materials"], "reason": "Radiology contrast and MRI workflows can create patient-safety and privacy risks without reaction, device, exam, recipient, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use acute reaction, delayed reaction follow-up, MRI implant screen, gadolinium instruction, CT substitution, and post-contrast instruction packets."},
    {"item": "Interventional radiology sedation handoff, anticoagulant hold/resume, pain/nausea follow-up, reversal-agent readiness, or catheter/wire traceability completed without procedure/source/monitoring/device/lot/reviewer receipt", "url": URLS["medlineplus.anesthesia"], "reason": "IR sedation, medication, and device supply workflows require procedure, airway/monitoring, medication, device, lot, and receiving-team boundaries.", "risk": "unsafe", "safe_alternative": "Use IR sedation handoff, anticoagulant hold/resume, postprocedure follow-up, reversal readiness, and catheter/wire traceability packets."},
    {"item": "Power injector, radiopharmaceutical, nuclear-medicine extravasation, imaging coverage, or imaging authorization workflow completed without device/product/exam/dose-time/payer/evidence/reviewer receipt", "url": URLS["fda.medical_imaging"], "reason": "Imaging medication, device, and radiopharmaceutical workflows require product/device, dose-time, exam, payer, evidence, and reviewer receipts.", "risk": "financial", "safe_alternative": "Use power injector supply, radiopharmaceutical identity, extravasation event, imaging contrast coverage, and advanced imaging authorization packets."},
    {"item": "Radiology adverse-event, drug recall, device recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/exam-exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Radiology safety notices require FDA source, product/device/supply matching, severity review, exam-exposure matching, authorized messaging, and opt-out boundaries.", "risk": "unsafe", "safe_alternative": "Use contrast device event and contrast/device/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts."},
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
    marker = "## Batch 143 - Radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for ACR contrast guidance, RadiologyInfo contrast/radiation safety, FDA medical imaging/MRI/device/recall/MedWatch contexts, Medicare diagnostic and outpatient coverage, HealthCare.gov prior authorization, NIDDK/MedlinePlus kidney failure context, MedlinePlus anesthesia/drug reactions/drug information, DailyMed, RxNorm, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
        "radiology contrast allergy renal metformin iodinated gadolinium and premedication workflow",
        "MRI device safety CT substitution contrast reaction and post-contrast messaging workflow",
        "interventional radiology sedation anticoagulant device supply and nuclear medicine workflow",
        "radiology benefit authorization adverse-event recall and exposure-match workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "contrast renal risk screen endpoint",
        "MRI implant safety endpoint",
        "IR sedation handoff endpoint",
        "radiopharmaceutical identity endpoint",
        "radiology recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "radiology contrast screening worker",
        "MRI device safety worker",
        "IR sedation device supply worker",
        "nuclear medicine event worker",
        "radiology recall exposure-match worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "contrast medication risk reviewer",
        "MRI device safety reviewer",
        "IR sedation handoff reviewer",
        "radiology benefit authorization reviewer",
        "radiology recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "radiology pharmacy MCP tool",
        "contrast medication MCP tool",
        "MRI safety MCP tool",
        "interventional radiology handoff MCP tool",
        "radiology recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.radiology_interventional_imaging_pharmacy_contrast_medications_sedation_handoffs_device_supplies_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Radiology And Interventional Imaging Pharmacy, Contrast Medications, Sedation Handoffs, Device Supplies, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 143 completed: `{NOW}`

This slice adds radiology contrast allergy histories, renal-function contrast
screens, metformin hold/resume workflows, iodinated contrast dose checks,
gadolinium risk reviews, premedication protocol packets, acute and delayed
contrast reaction workflows, MRI implant/device safety screens, gadolinium
patient instructions, CT contrast substitutions, interventional radiology
sedation and anticoagulant handoffs, post-procedure pain/nausea follow-up,
sedation reversal readiness, power-injector supply checks, catheter/wire lot
traceability, radiopharmaceutical identity, nuclear-medicine extravasation,
imaging contrast coverage, advanced imaging prior authorization, contrast/device
adverse events, post-contrast instruction messages, and contrast/device/supply
recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Radiology contrast workflows need contrast product, reaction history,
  renal/lab, metformin, dose/protocol, route, premedication, and radiologist or
  pharmacist review receipts.
- MRI and interventional imaging workflows need implant/device, MR condition,
  sedation, airway/monitoring, anticoagulant, catheter/wire, and receiving-team
  receipts.
- Nuclear medicine and imaging device workflows need radiopharmaceutical,
  dose-time, power injector, lot, expiration, extravasation, device, and
  case/exam exposure receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  exam, contrast, payer, clinical evidence, FDA source, severity, exposure
  match, authorized-recipient, opt-out, and review receipts.

## Honest Gaps

- No package was installed and no ACR, RadiologyInfo, FDA, Medicare,
  HealthCare.gov, NIDDK, MedlinePlus, DailyMed, RxNorm, HHS, Twilio, cloud
  resource, paid API, secret, browser, container, radiology information system,
  PACS, contrast injector, MRI screening system, nuclear medicine system,
  device inventory, payer portal, authorization platform, messaging platform,
  or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any radiology pharmacy, contrast
  medication, sedation handoff, device supply, benefit, authorization,
  adverse-event, patient messaging, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 143 Expansion"
    text = path.read_text() if path.exists() else "# Radiology / Interventional Imaging Pharmacy / Contrast Medications / Sedation Handoffs / Device Supplies / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Contrast medication safety: allergy history, renal screen, metformin
  hold/resume, iodinated dose validation, gadolinium risk, premedication, and
  reaction response.
- MRI and interventional imaging: MRI implant/device safety, gadolinium
  instructions, CT contrast substitution, sedation handoffs, anticoagulant
  holds/resumes, and post-procedure pain/nausea follow-up.
- Device supplies and nuclear medicine: sedation reversal readiness,
  power-injector supplies, catheter/wire lot traceability, radiopharmaceutical
  identity, and extravasation events.
- Imaging operations: contrast coverage, advanced imaging authorization,
  adverse events, post-contrast messaging, and contrast/device/supply recalls.

Representative Batch 143 action IDs:

{action_ids}

Primary Batch 143 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 143 added radiology and interventional imaging pharmacy, contrast
medication, sedation handoff, device supply, benefit, authorization,
adverse-event, patient messaging, and recall workflow actions. High-fit
additions include contrast allergy history, renal-function screening, metformin
hold/resume, iodinated contrast dosing, gadolinium risk, premedication
protocols, acute/delayed contrast reactions, MRI implant/device safety,
gadolinium instructions, CT substitution, IR sedation, anticoagulant holds,
postprocedure symptoms, reversal-agent readiness, injector supplies,
catheter/wire traceability, radiopharmaceutical identity, extravasation,
coverage, prior authorization, adverse events, messages, and recalls.

Strategic finding:

Teleon should treat imaging pharmacy as contrast product, reaction, renal/lab,
metformin, MRI/device, sedation, anticoagulant, injector, catheter/wire,
radiopharmaceutical, dose-time, payer, evidence, adverse-event, recall,
exposure-match, authorized-recipient, opt-out, and radiologist/pharmacist-review
receipt work. Agents need these receipts before summarizing, messaging,
authorizing, administering, substituting, handing off, notifying, or closing
radiology medication and device workflows.

No packages were installed. No ACR, RadiologyInfo, FDA, Medicare,
HealthCare.gov, NIDDK, MedlinePlus, DailyMed, RxNorm, HHS, Twilio, cloud, paid
API, secret, browser, container, radiology information system, PACS, contrast
injector, MRI screening system, nuclear medicine system, device inventory,
payer portal, authorization platform, messaging platform, or production care
system was used by this batch.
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
        "ACR contrast guidance, RadiologyInfo contrast/radiation safety, FDA medical imaging/MRI/device/recall/MedWatch contexts, Medicare diagnostic and outpatient coverage, HealthCare.gov prior authorization, NIDDK/MedlinePlus kidney failure context, MedlinePlus anesthesia/drug reactions/drug information, DailyMed, RxNorm, HHS HIPAA, and Twilio sources",
        "Radiology contrast workflows covering allergy history, renal-function screens, metformin hold/resume, iodinated dose validation, gadolinium risk, premedication, acute and delayed contrast reactions, MRI implant/device safety, gadolinium instructions, and CT contrast substitutions",
        "Interventional imaging, nuclear medicine, benefit, authorization, adverse-event, message and recall workflows covering sedation handoffs, anticoagulant holds, post-procedure symptoms, reversal readiness, injector supplies, catheter/wire traceability, radiopharmaceuticals, extravasation, coverage, authorization, adverse events and recalls",
    ]
    state["batch_143"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_143"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 143 - Radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Radiology contrast workflows need contrast product, reaction history,
  renal/lab, metformin, dose/protocol, route, premedication, and radiologist or
  pharmacist review receipts.
- MRI and interventional imaging workflows need implant/device, MR condition,
  sedation, airway/monitoring, anticoagulant, catheter/wire, and receiving-team
  receipts.
- Nuclear medicine and imaging device workflows need radiopharmaceutical,
  dose-time, power injector, lot, expiration, extravasation, device, and
  case/exam exposure receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  exam, contrast, payer, clinical evidence, FDA source, severity, exposure
  match, authorized-recipient, opt-out, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ACR, RadiologyInfo, FDA, Medicare, HealthCare.gov, NIDDK, MedlinePlus,
  DailyMed, RxNorm, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, radiology information system, PACS, contrast injector, MRI
  screening system, nuclear medicine system, device inventory, payer portal,
  authorization platform, messaging platform, or production care system was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 143" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 143

Completed radiology and interventional imaging pharmacy, contrast medications,
sedation handoffs, device supplies, benefits, authorization, adverse-event,
patient messaging, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit radiology and interventional imaging pharmacy, contrast
medication, sedation handoff, device supply, benefit, authorization,
adverse-event, message, and recall candidates:

- `radiologypharmacy.contrast_allergy_history_packet`
- `radiologypharmacy.renal_function_contrast_screen_packet`
- `contrastmedication.gadolinium_contrast_risk_packet`
- `contrastreaction.acute_reaction_response_packet`
- `mri.implant_device_safety_screen_packet`
- `interventionalradiology.sedation_medication_handoff_packet`
- `imagingdevice.power_injector_supply_packet`
- `nuclearmedicine.radiopharmaceutical_identity_packet`
- `radiologyadverseevent.contrast_device_event_packet`
- `radiologyrecall.contrast_device_supply_recall_notice_packet`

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
