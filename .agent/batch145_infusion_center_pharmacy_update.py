#!/usr/bin/env python3
"""Append Batch 145 infusion center pharmacy, biologic, chemotherapy support medication, infusion pump, benefit, authorization, adverse-event, patient messaging, and recall actions."""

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
BATCH = 145
SLICE = "infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("nci.chemotherapy", "NCI Chemotherapy", "https://www.cancer.gov/about-cancer/treatment/types/chemotherapy", "National Cancer Institute", "Official NCI chemotherapy treatment context."),
    ("nci.immunotherapy", "NCI Immunotherapy", "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy", "National Cancer Institute", "Official NCI immunotherapy treatment context."),
    ("nci.cancer_drugs", "NCI Cancer Drugs", "https://www.cancer.gov/about-cancer/treatment/drugs", "National Cancer Institute", "Official NCI cancer-drug information context."),
    ("nci.cancer_treatment_side_effects", "NCI Cancer Treatment Side Effects", "https://www.cancer.gov/about-cancer/treatment/side-effects", "National Cancer Institute", "Official NCI cancer treatment side-effect context."),
    ("fda.biosimilars", "FDA Biosimilars", "https://www.fda.gov/drugs/biosimilars", "FDA", "Official FDA biosimilars context."),
    ("fda.drugs_at_fda", "Drugs@FDA", "https://www.accessdata.fda.gov/scripts/cder/daf/", "FDA", "Official FDA approved-drug lookup context."),
    ("fda.rems", "FDA Risk Evaluation And Mitigation Strategies", "https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm", "FDA", "Official FDA REMS lookup and program context."),
    ("medicare.chemotherapy", "Medicare Chemotherapy Coverage", "https://www.medicare.gov/coverage/chemotherapy", "Medicare.gov", "Official Medicare chemotherapy coverage context."),
    ("medicare.infusion_pumps", "Medicare Infusion Pumps And Supplies", "https://www.medicare.gov/coverage/infusion-pumps-supplies", "Medicare.gov", "Official Medicare infusion-pump and supply coverage context."),
    ("medicare.home_infusion", "Medicare Home Infusion Therapy Services And Supplies", "https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies", "Medicare.gov", "Official Medicare home infusion therapy coverage context."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
    ("cms.home_infusion_therapy", "CMS Home Infusion Therapy Services", "https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy", "Centers for Medicare & Medicaid Services", "Official CMS home infusion therapy context."),
    ("ahrq.medication_reconciliation", "AHRQ Medication Reconciliation", "https://psnet.ahrq.gov/primer/medication-reconciliation", "Agency for Healthcare Research and Quality", "Official AHRQ Patient Safety Network medication-reconciliation context."),
    ("usp.chapter_797", "USP General Chapter 797", "https://www.usp.org/compounding/general-chapter-797", "United States Pharmacopeia", "Official USP context for sterile compounding chapter 797."),
    ("usp.chapter_800", "USP General Chapter 800", "https://www.usp.org/compounding/general-chapter-800", "United States Pharmacopeia", "Official USP context for hazardous drug handling chapter 800."),
    ("cdc.niosh_hazardous_drugs_2024", "NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings", "https://www.cdc.gov/niosh/docs/2025-103/default.html", "CDC / NIOSH", "Official current NIOSH hazardous drugs list context."),
    ("cdc.injection_safety_clinical_safety", "CDC Clinical Safety: Injection Safety", "https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html", "CDC", "Official CDC clinical injection-safety context."),
    ("fda.compounding", "FDA Human Drug Compounding", "https://www.fda.gov/drugs/human-drug-compounding", "FDA", "Official FDA human drug compounding context."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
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
        "deterministic_first_path": "collect_infusion_center_pharmacy_biologic_chemotherapy_support_pump_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_infusion_center_pharmacy_biologic_chemotherapy_support_pump_benefit_authorization_adverse_event_message_or_recall_decision_to_infusion_pharmacist_oncology_clinician_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_regimen_medication_pump_supply_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_hazardous_drug_infusion_reaction_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + infusion_patient_regimen_medication_pump_supply_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_infusion_center_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_infusion_center_pharmacy_biologic_chemotherapy_support_pump_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_infusion_center_pharmacy_biologic_chemotherapy_support_pump_benefit_authorization_adverse_event_patient_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_infusion_patient_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_infusion_biologic_chemotherapy_support_pump_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "infusion_patient_regimen_medication_pump_supply_benefit_authorization_message_recall_ref",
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
    {"id": "infusioncenter.regimen_intake_reconciliation_packet", "name": "Infusion Regimen Intake Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nci.cancer_drugs", "ahrq.medication_reconciliation", "hhs.hipaa_privacy_rule"], "one": "Prepare infusion regimen intake reconciliation with diagnosis/regimen/source scope, current medication list, allergy status, and pharmacist review receipt.", "problem": "Agents need regimen, medication-list, allergy, and reviewer receipts before routing infusion-center medication work.", "receipts": ["patient_ref", "regimen_ref", "medication_list_scope", "allergy_status", "review_status", "decision"]},
    {"id": "infusioncenter.premedication_order_check_packet", "name": "Infusion Premedication Order Check Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "medlineplus.drug_information"], "one": "Validate infusion premedication orders with regimen/source scope, reaction history, timing, dose, and review receipt.", "problem": "Agents need regimen, reaction, timing, dose, and reviewer receipts before routing premedication orders.", "receipts": ["patient_ref", "regimen_ref", "premedication_scope", "timing_scope", "review_status", "decision"]},
    {"id": "infusioncenter.treatment_day_lab_gate_packet", "name": "Treatment Day Lab Gate Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.chemotherapy", "nci.cancer_treatment_side_effects", "medlineplus.drug_information"], "one": "Route treatment-day lab gates with regimen/source scope, lab timing, hold/escalate caveat, and clinician/pharmacist review receipt.", "problem": "Agents need regimen, lab, treatment-day, and review receipts before closing infusion go/no-go workflows.", "receipts": ["patient_ref", "regimen_ref", "lab_scope", "hold_escalate_boundary", "review_status", "decision"]},
    {"id": "chemotherapyinfusion.dose_surface_area_weight_check_packet", "name": "Chemotherapy Dose BSA Weight Check Packet", "cat": "data_validation", "score": 50, "sources": ["nci.chemotherapy", "dailymed.labels", "nlm.rxnorm"], "one": "Validate chemotherapy dose calculations with regimen/source scope, BSA or weight basis, dose cap caveat, and pharmacist review receipt.", "problem": "Agents need dose-basis, regimen, product, and reviewer receipts before routing chemotherapy dose checks.", "receipts": ["patient_ref", "regimen_ref", "dose_basis_scope", "dose_cap_scope", "review_status", "decision"]},
    {"id": "chemotherapyinfusion.cycle_delay_reschedule_packet", "name": "Chemotherapy Cycle Delay Reschedule Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nci.chemotherapy", "nci.cancer_treatment_side_effects", "twilio.messaging_compliance"], "one": "Coordinate chemotherapy cycle delays with regimen/source scope, reason, lab or toxicity caveat, authorized message, and receipt.", "problem": "Agents need regimen, delay reason, toxicity/lab, recipient, and opt-out receipts before messaging cycle changes.", "receipts": ["patient_ref", "cycle_ref", "delay_reason_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "chemosupport.antiemetic_protocol_packet", "name": "Chemotherapy Antiemetic Protocol Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare antiemetic protocol packets with regimen/source scope, emetogenic risk caveat, medication timing, and receipt.", "problem": "Agents need regimen, emetogenic-risk, antiemetic, timing, and reviewer receipts before routing supportive-care medications.", "receipts": ["patient_ref", "regimen_ref", "antiemetic_scope", "timing_scope", "review_status", "decision"]},
    {"id": "chemosupport.growth_factor_timing_packet", "name": "Growth Factor Timing Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "fda.drugs_at_fda"], "one": "Coordinate growth-factor timing with regimen/source scope, neutropenia-risk caveat, administration window, and receipt.", "problem": "Agents need regimen, product, risk, timing, and reviewer receipts before routing growth-factor support.", "receipts": ["patient_ref", "regimen_ref", "growth_factor_scope", "timing_window", "review_status", "decision"]},
    {"id": "chemosupport.extravasation_kit_readiness_packet", "name": "Extravasation Kit Readiness Packet", "cat": "security_compliance", "score": 50, "sources": ["nci.cancer_treatment_side_effects", "fda.medical_devices", "dailymed.labels"], "one": "Validate extravasation-kit readiness with product/source scope, antidote and supply expiration, location, and receipt.", "problem": "Agents need antidote, supply, expiration, and location receipts before closing infusion safety-readiness tasks.", "receipts": ["location_ref", "kit_ref", "antidote_supply_scope", "expiration_status", "review_status", "decision"]},
    {"id": "biologicinfusion.first_dose_observation_packet", "name": "Biologic First-Dose Observation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.immunotherapy", "fda.drugs_at_fda", "medlineplus.drug_reactions"], "one": "Prepare biologic first-dose observation packets with product/source scope, reaction history, observation duration, and review receipt.", "problem": "Agents need product, reaction, observation, and reviewer receipts before closing first-dose biologic workflows.", "receipts": ["patient_ref", "biologic_ref", "reaction_history_scope", "observation_scope", "review_status", "decision"]},
    {"id": "biologicinfusion.immune_related_adverse_event_packet", "name": "Immune-Related Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.immunotherapy", "fda.medwatch", "dailymed.labels"], "one": "Route immune-related adverse-event packets with biologic/source scope, symptom severity, hold/escalation boundary, and review receipt.", "problem": "Agents need biologic, symptom, severity, and reviewer receipts before routing immunotherapy safety follow-up.", "receipts": ["patient_ref", "biologic_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "biosimilar.interchangeability_authorization_packet", "name": "Biosimilar Interchangeability Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["fda.biosimilars", "fda.drugs_at_fda", "healthcaregov.prior_authorization"], "one": "Prepare biosimilar interchangeability packets with reference product/source scope, payer or formulary caveat, evidence, and receipt.", "problem": "Agents need reference-product, biosimilar, payer, formulary, and evidence receipts before routing interchangeability decisions.", "receipts": ["patient_ref", "reference_product_ref", "biosimilar_scope", "payer_scope", "evidence_status", "decision"]},
    {"id": "oncologyinfusion.rems_enrollment_verification_packet", "name": "Oncology Infusion REMS Enrollment Packet", "cat": "legal_ops", "score": 50, "sources": ["fda.rems", "nci.cancer_drugs", "hhs.hipaa_privacy_rule"], "one": "Verify oncology infusion REMS requirements with drug/source scope, enrollment status, patient/prescriber boundary, and receipt.", "problem": "Agents need REMS, enrollment, drug, patient, and prescriber receipts before routing restricted oncology infusions.", "receipts": ["patient_ref", "drug_ref", "rems_scope", "enrollment_status", "review_status", "decision"]},
    {"id": "infusionreaction.acute_reaction_response_packet", "name": "Acute Infusion Reaction Response Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.cancer_treatment_side_effects", "fda.medwatch", "dailymed.labels"], "one": "Route acute infusion-reaction response packets with product/source scope, severity, medication response, escalation owner, and receipt.", "problem": "Agents need reaction, product, severity, medication response, and escalation receipts before routing infusion emergencies.", "receipts": ["patient_ref", "infusion_ref", "reaction_scope", "severity_scope", "escalation_owner", "decision"]},
    {"id": "infusionreaction.delayed_reaction_followup_packet", "name": "Delayed Infusion Reaction Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["nci.cancer_treatment_side_effects", "medlineplus.drug_reactions", "twilio.messaging_compliance"], "one": "Prepare delayed infusion-reaction follow-up messages with symptom/source scope, return-precaution caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need delayed-reaction, symptom, recipient, and opt-out receipts before sending infusion follow-up messages.", "receipts": ["patient_ref", "infusion_ref", "symptom_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "infusionaccess.central_line_patency_packet", "name": "Central Line Patency Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medical_devices", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Review central-line patency with device/source scope, access status, flush or declot medication caveat, and receipt.", "problem": "Agents need device, access, medication, and reviewer receipts before routing line patency work.", "receipts": ["patient_ref", "line_ref", "access_status_scope", "medication_scope", "review_status", "decision"]},
    {"id": "infusionaccess.line_infection_escalation_packet", "name": "Infusion Line Infection Escalation Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.injection_safety_clinical_safety", "fda.medical_devices", "dailymed.labels"], "one": "Escalate infusion-line infection concerns with access/source scope, symptom severity, antibiotic handoff, and review receipt.", "problem": "Agents need access, symptom, antibiotic, and reviewer receipts before routing infusion line infection follow-up.", "receipts": ["patient_ref", "line_ref", "infection_scope", "antibiotic_handoff_status", "review_status", "decision"]},
    {"id": "infusionpump.pump_programming_verification_packet", "name": "Infusion Pump Programming Verification Packet", "cat": "security_compliance", "score": 50, "sources": ["medicare.infusion_pumps", "fda.medical_devices", "dailymed.labels"], "one": "Validate infusion pump programming with drug/source scope, dose/rate, pump profile, alert caveat, and receipt.", "problem": "Agents need drug, rate, device, profile, and reviewer receipts before closing pump programming workflows.", "receipts": ["patient_ref", "pump_ref", "drug_rate_scope", "pump_profile", "review_status", "decision"]},
    {"id": "sterileinfusion.usp797_compounded_prep_packet", "name": "Infusion USP 797 Compounded Prep Packet", "cat": "security_compliance", "score": 50, "sources": ["usp.chapter_797", "fda.compounding", "hhs.hipaa_security_rule"], "one": "Prepare infusion sterile-compounding records with USP/source scope, preparation, lot, beyond-use date, and pharmacist verification receipt.", "problem": "Agents need USP, preparation, lot, BUD, environment, and verification receipts before closing compounded infusion prep.", "receipts": ["prep_ref", "product_ref", "lot_scope", "bud_scope", "verification_status", "decision"]},
    {"id": "sterileinfusion.usp800_hazardous_drug_packet", "name": "Infusion USP 800 Hazardous Drug Packet", "cat": "security_compliance", "score": 50, "sources": ["usp.chapter_800", "cdc.niosh_hazardous_drugs_2024", "fda.compounding"], "one": "Route hazardous infusion drug packets with drug/source scope, containment and PPE caveats, exposure boundary, and receipt.", "problem": "Agents need hazardous-drug, containment, PPE, exposure, and reviewer receipts before routing infusion hazardous-drug work.", "receipts": ["drug_ref", "prep_ref", "containment_scope", "ppe_scope", "review_status", "decision"]},
    {"id": "infusionbenefits.chemotherapy_infusion_coverage_packet", "name": "Chemotherapy Infusion Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.chemotherapy", "medicare.part_d", "healthcaregov.prior_authorization"], "one": "Prepare chemotherapy infusion coverage packets with regimen/source scope, site-of-service and drug benefit caveats, payer status, and receipt.", "problem": "Agents need regimen, site, payer, and coverage receipts before explaining chemotherapy infusion costs.", "receipts": ["patient_ref", "coverage_ref", "regimen_drug_scope", "site_of_service_scope", "payer_status", "decision"]},
    {"id": "infusionbenefits.infusion_pump_supply_coverage_packet", "name": "Infusion Pump Supply Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.infusion_pumps", "cms.home_infusion_therapy", "medicare.home_infusion"], "one": "Prepare infusion pump and supply coverage packets with device/source scope, supply list, home or center setting caveat, payer status, and receipt.", "problem": "Agents need pump, supply, setting, and payer receipts before routing infusion supply coverage workflows.", "receipts": ["patient_ref", "coverage_ref", "pump_supply_scope", "setting_scope", "payer_status", "decision"]},
    {"id": "infusionauth.biologic_prior_authorization_packet", "name": "Biologic Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["fda.biosimilars", "healthcaregov.prior_authorization", "fda.drugs_at_fda"], "one": "Prepare biologic prior authorization packets with drug/source scope, diagnosis/evidence, prior therapy, payer caveat, and receipt.", "problem": "Agents need drug, diagnosis, evidence, prior therapy, and payer receipts before routing biologic authorizations.", "receipts": ["patient_ref", "authorization_ref", "biologic_scope", "evidence_status", "payer_scope", "decision"]},
    {"id": "infusionadverseevent.infusion_drug_device_event_packet", "name": "Infusion Drug Device Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.medical_devices", "dailymed.labels"], "one": "Route infusion drug/device adverse events with product or pump source scope, severity, treatment context, FDA context, and review receipt.", "problem": "Agents need product/device, severity, treatment, and reviewer receipts before routing infusion safety follow-up.", "receipts": ["patient_ref", "infusion_ref", "product_device_ref", "event_scope", "severity_scope", "review_status", "decision"]},
    {"id": "infusionmessaging.treatment_day_instruction_packet", "name": "Treatment Day Instruction Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["nci.chemotherapy", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare treatment-day instruction messages with regimen/source scope, premedication or arrival caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need regimen, instruction, recipient, privacy, and opt-out receipts before sending infusion instructions.", "receipts": ["patient_ref", "regimen_ref", "instruction_scope", "authorized_recipient", "opt_out_status", "decision"]},
    {"id": "infusionrecall.infusion_drug_pump_supply_recall_notice_packet", "name": "Infusion Drug Pump Supply Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare infusion drug/pump/supply recall notices with product or device source scope, treatment exposure match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, drug/pump/supply, treatment exposure, recipient, and opt-out receipts before sending infusion recall notices.", "receipts": ["patient_ref", "product_device_supply_ref", "recall_scope", "treatment_exposure_match_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Infusion regimen intake, premedication, treatment-day lab gate, chemotherapy dose check, cycle delay, antiemetic, growth factor, or REMS workflow completed without regimen/source/lab/dose/timing/reviewer receipt", "url": URLS["nci.chemotherapy"], "reason": "Infusion regimen and chemotherapy support workflows require regimen, lab, dose, timing, toxicity, REMS, and pharmacist/clinician review boundaries.", "risk": "unsafe", "safe_alternative": "Use regimen intake, premedication, lab gate, dose check, cycle delay, antiemetic, growth factor, and REMS packets."},
    {"item": "Biologic, biosimilar, first-dose observation, immune-related adverse event, infusion reaction, or delayed reaction message completed without product/source/reaction/severity/recipient/reviewer receipt", "url": URLS["nci.immunotherapy"], "reason": "Biologic and reaction workflows require product identity, reaction history, observation, severity, authorized messaging, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use biologic observation, immune-related adverse-event, biosimilar authorization, acute reaction, and delayed reaction packets."},
    {"item": "Central-line, infection, pump programming, sterile compounding, hazardous-drug handling, or extravasation readiness workflow completed without line/device/product/lot/PPE/expiration/reviewer receipt", "url": URLS["fda.medical_devices"], "reason": "Infusion access, pump, sterile compounding, and hazardous-drug workflows require device, line, product, lot, PPE, expiration, and review boundaries.", "risk": "unsafe", "safe_alternative": "Use line patency, line infection, pump programming, USP 797 prep, USP 800 hazardous-drug, and extravasation-kit packets."},
    {"item": "Chemotherapy coverage, infusion pump supply coverage, biologic prior authorization, or treatment-day message completed without regimen/device/source/payer/evidence/authorized-recipient/opt-out receipt", "url": URLS["medicare.chemotherapy"], "reason": "Infusion benefit, authorization, and messaging workflows can create access, privacy, or financial risk without payer, evidence, recipient, and message scopes.", "risk": "financial", "safe_alternative": "Use chemotherapy coverage, pump supply coverage, biologic authorization, and treatment-day instruction packets."},
    {"item": "Infusion adverse-event, drug recall, pump recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/treatment-exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Infusion safety notices require FDA source, product/device/supply matching, severity review, treatment exposure matching, authorized messaging, and opt-out boundaries.", "risk": "unsafe", "safe_alternative": "Use infusion drug/device event and infusion drug/pump/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts."},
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
    marker = "## Batch 145 - Infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NCI chemotherapy, immunotherapy, cancer drugs and treatment side effects; FDA biosimilars, Drugs@FDA, REMS, device, MedWatch and recall contexts; Medicare chemotherapy, infusion pump, home infusion and Part D coverage; CMS home infusion; USP 797/800; current NIOSH hazardous-drug list; DailyMed; RxNorm; MedlinePlus drug information; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "infusion center regimen intake lab gate premedication chemotherapy dose and support medication workflow",
        "biologic biosimilar first-dose immune adverse-event infusion reaction workflow",
        "infusion access pump sterile compounding hazardous-drug and extravasation readiness workflow",
        "infusion benefit authorization messaging adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "infusion regimen intake endpoint",
        "chemotherapy support medication endpoint",
        "biologic reaction follow-up endpoint",
        "infusion pump supply endpoint",
        "infusion recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "infusion treatment-day lab gate worker",
        "biologic prior authorization worker",
        "infusion reaction follow-up worker",
        "infusion pump sterile-prep worker",
        "infusion adverse-event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "infusion regimen reviewer",
        "chemotherapy support medication reviewer",
        "biologic reaction reviewer",
        "infusion benefit authorization reviewer",
        "infusion recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "infusion center pharmacy MCP tool",
        "chemotherapy support medication MCP tool",
        "biologic infusion MCP tool",
        "infusion pump supply MCP tool",
        "infusion recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.infusion_center_pharmacy_biologics_chemotherapy_support_medications_infusion_pumps_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Infusion Center Pharmacy, Biologics, Chemotherapy Support Medications, Infusion Pumps, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 145 completed: `{NOW}`

This slice adds infusion regimen intake reconciliation, premedication checks,
treatment-day lab gates, chemotherapy dose validation, cycle delay messaging,
antiemetic protocols, growth-factor timing, extravasation-kit readiness,
biologic first-dose observation, immune-related adverse events, biosimilar
interchangeability authorization, oncology REMS verification, acute and delayed
infusion reactions, central-line patency, line infection escalation, infusion
pump programming, USP 797 sterile prep, USP 800
hazardous-drug handling, chemotherapy coverage, pump supply coverage, biologic
prior authorization, infusion drug/device events, treatment-day instructions,
and infusion drug/pump/supply recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Infusion regimen workflows need diagnosis, regimen, dose, lab, timing,
  premedication, toxicity, supportive-care, REMS, and pharmacist/clinician
  review receipts.
- Biologic workflows need product, reference product, biosimilar,
  observation, reaction, immune-related adverse-event, severity, payer, and
  reviewer receipts.
- Infusion access and pump workflows need line, device, pump profile, dose/rate,
  sterile preparation, hazardous-drug, PPE, extravasation-kit, lot, expiration,
  and reviewer receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  regimen, device, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

## Honest Gaps

- No package was installed and no NCI, FDA, Medicare, CMS, USP, NIOSH,
  DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, infusion EHR, oncology system, infusion
  pump, compounding platform, pharmacy system, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any infusion center pharmacy, biologic,
  chemotherapy support medication, infusion pump, benefit, authorization,
  adverse-event, patient messaging, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 145 Expansion"
    text = path.read_text() if path.exists() else "# Infusion Center Pharmacy / Biologics / Chemotherapy Support / Pumps / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Regimen and chemotherapy support: regimen intake, premedication, lab gates,
  dose checks, cycle delays, antiemetics, growth factors, extravasation-kit
  readiness, and oncology REMS verification.
- Biologics and reactions: first-dose observation, immune-related adverse
  events, biosimilar interchangeability, acute infusion reactions, and delayed
  reaction follow-up.
- Access, pump, and sterile preparation: central-line patency, line infection,
  pump programming, USP 797 sterile prep, and USP 800 hazardous
  drug handling.
- Infusion operations: chemotherapy coverage, pump/supply coverage, biologic
  authorization, treatment-day instructions, adverse events, and
  drug/pump/supply recalls.

Representative Batch 145 action IDs:

{action_ids}

Primary Batch 145 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred forty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 145 added infusion center pharmacy, biologic, chemotherapy support
medication, infusion pump, benefit, authorization, adverse-event, patient
messaging, and recall workflow actions. High-fit additions include regimen
intake, premedication, lab gates, chemotherapy dose checks, cycle delays,
antiemetics, growth factors, extravasation readiness, biologic observation,
immune adverse events, biosimilar authorization, REMS verification, infusion
reaction routing, central-line patency, line infection, pump programming, pump
returns, sterile prep, hazardous-drug handling, coverage, authorization, safety
events, treatment-day messaging, and recalls.

Strategic finding:

Teleon should treat infusion center pharmacy as regimen, treatment-day lab,
chemotherapy support, biologic, biosimilar, REMS, reaction, line access, pump,
sterile prep, hazardous-drug, payer, authorization, adverse-event, recall,
treatment-exposure, authorized-recipient, opt-out, and pharmacist/clinician
review receipt work. Agents need these receipts before summarizing, messaging,
authorizing, preparing, administering, monitoring, notifying, or closing
infusion medication workflows.

No packages were installed. No NCI, FDA, Medicare, CMS, USP, NIOSH, DailyMed,
RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud, paid API, secret,
browser, container, infusion EHR, oncology system, infusion pump, compounding
platform, pharmacy system, payer portal, authorization platform, messaging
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
        "NCI chemotherapy, immunotherapy, cancer drugs and treatment side effects; FDA biosimilars, Drugs@FDA, REMS, device, MedWatch and recall contexts; Medicare chemotherapy, infusion pump, home infusion and Part D coverage; CMS home infusion; USP 797/800; current NIOSH hazardous-drug list; DailyMed; RxNorm; MedlinePlus drug information; HealthCare.gov prior authorization; HHS HIPAA; and Twilio sources",
        "Infusion center regimen and chemotherapy-support workflows covering regimen intake, premedication, treatment-day lab gates, chemotherapy dose checks, cycle delays, antiemetics, growth factors, extravasation kit readiness and REMS verification",
        "Biologic, infusion reaction, access, pump, sterile-prep, benefit, authorization, messaging, adverse-event and recall workflows covering first-dose observation, immune adverse events, biosimilars, line patency, line infection, pump programming, USP 797/800, coverage, authorizations, events and recalls",
    ]
    state["batch_145"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_145"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 145 - Infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows"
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

- Infusion regimen workflows need diagnosis, regimen, dose, lab, timing,
  premedication, toxicity, supportive-care, REMS, and pharmacist/clinician
  review receipts.
- Biologic workflows need product, reference product, biosimilar, observation,
  reaction, immune-related adverse-event, severity, payer, and reviewer
  receipts.
- Infusion access and pump workflows need line, device, pump profile, dose/rate,
  sterile preparation, hazardous-drug, PPE, extravasation-kit, lot, expiration,
  and reviewer receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  regimen, device, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NCI, FDA, Medicare, CMS, USP, NIOSH, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, infusion EHR, oncology system, infusion pump, compounding platform,
  pharmacy system, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 145" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 145

Completed infusion center pharmacy, biologics, chemotherapy support
medications, infusion pumps, benefits, authorization, adverse-event, patient
messaging, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit infusion center pharmacy, biologic, chemotherapy support,
infusion pump, benefit, authorization, adverse-event, patient messaging, and
recall candidates:

- `infusioncenter.regimen_intake_reconciliation_packet`
- `infusioncenter.treatment_day_lab_gate_packet`
- `chemotherapyinfusion.dose_surface_area_weight_check_packet`
- `chemosupport.extravasation_kit_readiness_packet`
- `biologicinfusion.first_dose_observation_packet`
- `biologicinfusion.immune_related_adverse_event_packet`
- `infusionreaction.acute_reaction_response_packet`
- `infusionpump.pump_programming_verification_packet`
- `infusionadverseevent.infusion_drug_device_event_packet`
- `infusionrecall.infusion_drug_pump_supply_recall_notice_packet`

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
