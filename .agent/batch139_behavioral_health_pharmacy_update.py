#!/usr/bin/env python3
"""Append Batch 139 behavioral health pharmacy, psychiatric medication, substance-use treatment medication, benefit, authorization, dispensing, adverse-event, crisis messaging, and recall actions."""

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
BATCH = 139
SLICE = "behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows"
NEXT_SLICE = "emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows"
REPORT = "behavioral-health-pharmacy-psychiatric-substance-use-medications-benefits-authorization-dispensing-adverse-event-crisis-messaging-recall-worker-actions.md"
PATTERNS = "behavioral-health-pharmacy-psychiatric-substance-use-medications-benefits-authorization-dispensing-adverse-event-crisis-messaging-recall-patterns.json"
USE_CASE = "behavioral-health-pharmacy-psychiatric-substance-use-medications-benefits-authorization-dispensing-adverse-event-crisis-messaging-recall.md"

SOURCES = [
    ("nimh.mental_health_medications", "NIMH Mental Health Medications", "https://www.nimh.nih.gov/health/topics/mental-health-medications", "National Institute of Mental Health", "Official NIMH mental-health medication context."),
    ("nimh.depression", "NIMH Depression", "https://www.nimh.nih.gov/health/topics/depression", "National Institute of Mental Health", "Official NIMH depression context."),
    ("nimh.suicide_prevention", "NIMH Suicide Prevention", "https://www.nimh.nih.gov/health/topics/suicide-prevention", "National Institute of Mental Health", "Official NIMH suicide-prevention context."),
    ("medlineplus.mental_health", "MedlinePlus Mental Health", "https://medlineplus.gov/mentalhealth.html", "National Library of Medicine", "Official MedlinePlus mental-health context."),
    ("medlineplus.substance_use_disorder", "MedlinePlus Substance Use Disorder", "https://medlineplus.gov/substanceusedisorder.html", "National Library of Medicine", "Official MedlinePlus substance-use disorder context."),
    ("medlineplus.clozapine", "MedlinePlus Clozapine", "https://medlineplus.gov/druginfo/meds/a691001.html", "National Library of Medicine", "Official MedlinePlus clozapine drug information."),
    ("medlineplus.lithium", "MedlinePlus Lithium", "https://medlineplus.gov/druginfo/meds/a681039.html", "National Library of Medicine", "Official MedlinePlus lithium drug information."),
    ("medlineplus.buprenorphine", "MedlinePlus Buprenorphine", "https://medlineplus.gov/druginfo/meds/a605002.html", "National Library of Medicine", "Official MedlinePlus buprenorphine drug information."),
    ("medlineplus.methadone", "MedlinePlus Methadone", "https://medlineplus.gov/druginfo/meds/a682134.html", "National Library of Medicine", "Official MedlinePlus methadone drug information."),
    ("medlineplus.naltrexone", "MedlinePlus Naltrexone", "https://medlineplus.gov/druginfo/meds/a685041.html", "National Library of Medicine", "Official MedlinePlus naltrexone drug information."),
    ("samhsa.medications_substance_use_disorders", "SAMHSA Treatment Options For Substance Use Disorders", "https://www.samhsa.gov/substance-use/treatment/options", "Substance Abuse and Mental Health Services Administration", "Official SAMHSA treatment-options context, including medications for substance-use disorders."),
    ("samhsa.988", "SAMHSA 988 Suicide And Crisis Lifeline", "https://www.samhsa.gov/mental-health/988", "Substance Abuse and Mental Health Services Administration", "Official SAMHSA 988 crisis-lifeline context."),
    ("samhsa.crisis_care_guidelines", "SAMHSA National Guidelines For Behavioral Health Crisis Care", "https://www.samhsa.gov/mental-health/national-guidelines-crisis-care", "Substance Abuse and Mental Health Services Administration", "Official SAMHSA crisis-care guideline context."),
    ("fda.opioid_medications", "FDA Opioid Medications", "https://www.fda.gov/drugs/information-drug-class/opioid-medications", "FDA", "Official FDA opioid medication information."),
    ("fda.naloxone", "FDA Naloxone", "https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts", "FDA", "Official FDA naloxone drug facts context."),
    ("dea.controlled_substances", "DEA Controlled Substances", "https://www.dea.gov/drug-information/csa", "Drug Enforcement Administration", "Official DEA Controlled Substances Act context."),
    ("hhs.hipaa_behavioral_health", "HHS HIPAA Behavioral Health", "https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html", "HHS Office for Civil Rights", "Official HHS HIPAA behavioral-health information context."),
    ("hhs.mental_health_substance_use_insurance_help", "HHS Mental Health And Substance Use Insurance Help", "https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html", "HHS", "Official HHS insurance-help context for mental health and substance-use coverage."),
    ("medicare.mental_health_outpatient", "Medicare Outpatient Mental Health Coverage", "https://www.medicare.gov/coverage/mental-health-care-outpatient", "Medicare.gov", "Official Medicare outpatient mental-health coverage context."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare Part D drug coverage context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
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
        "deterministic_first_path": "collect_behavioral_health_pharmacy_psychiatric_substance_use_medication_benefit_authorization_dispensing_adverse_event_crisis_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_behavioral_health_pharmacy_psychiatric_substance_use_medication_benefit_authorization_dispensing_adverse_event_crisis_message_or_recall_decision_to_clinician_pharmacist_crisis_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_diagnosis_symptom_medication_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_controlled_substance_financial_crisis_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + behavioral_health_patient_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_behavioral_health_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_behavioral_health_pharmacy_psychiatric_substance_use_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_behavioral_health_pharmacy_psychiatric_substance_use_medication_benefit_authorization_dispensing_adverse_event_crisis_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_behavioral_health_patient_medication_crisis_substance_use_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_behavioral_health_psychiatric_substance_use_benefit_authorization_adverse_event_crisis_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "behavioral_health_patient_medication_benefit_authorization_message_recall_ref",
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
    {"id": "behavioralhealthpharmacy.psychiatric_medication_history_packet", "name": "Psychiatric Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nimh.mental_health_medications", "medlineplus.mental_health", "hhs.hipaa_behavioral_health"], "one": "Prepare psychiatric medication histories with diagnosis/source scope, current and prior medication caveats, behavioral-health privacy boundary, and pharmacist review receipt.", "problem": "Agents need diagnosis, medication-history, privacy, and reviewer receipts before summarizing psychiatric pharmacy context.", "receipts": ["patient_ref", "diagnosis_scope", "medication_history_ref", "privacy_boundary", "review_status", "decision"]},
    {"id": "behavioralhealthpharmacy.diagnosis_medication_goal_review_packet", "name": "Diagnosis Medication Goal Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nimh.mental_health_medications", "nimh.depression", "hhs.hipaa_behavioral_health"], "one": "Route diagnosis-medication goal reviews with patient goal/source scope, treatment-response caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need goal, diagnosis, and reviewer receipts before routing behavioral-health medication adjustments or follow-up tasks.", "receipts": ["patient_ref", "goal_ref", "diagnosis_scope", "treatment_response_scope", "review_status", "decision"]},
    {"id": "psychiatricpharmacy.antidepressant_start_monitoring_packet", "name": "Antidepressant Start Monitoring Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nimh.mental_health_medications", "nimh.depression", "medlineplus.drug_information"], "one": "Track antidepressant starts with medication/source scope, expected-onset caveat, side-effect watch, follow-up owner, and receipt.", "problem": "Agents need medication, timing, side-effect, and follow-up receipts before closing antidepressant onboarding workflows.", "receipts": ["patient_ref", "antidepressant_ref", "start_monitoring_scope", "followup_owner", "decision"]},
    {"id": "antidepressant.suicidality_watch_period_packet", "name": "Antidepressant Suicidality Watch Period Packet", "cat": "human_approval_review", "score": 50, "sources": ["nimh.suicide_prevention", "nimh.mental_health_medications", "samhsa.988"], "one": "Prepare antidepressant suicidality watch-period packets with symptom/source scope, urgent boundary, crisis resources, clinician review, and receipt.", "problem": "Agents need urgency, crisis-boundary, and clinician receipts before routing suicidality-related medication monitoring.", "receipts": ["patient_ref", "symptom_scope", "watch_period_ref", "crisis_boundary", "review_status", "decision"]},
    {"id": "antidepressant.serotonin_syndrome_interaction_packet", "name": "Serotonin Syndrome Interaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["nimh.mental_health_medications", "medlineplus.drug_information", "dailymed.labels"], "one": "Review serotonin-syndrome interaction packets with product/source scope, symptom caveat, interacting medication list, clinician/pharmacist review, and receipt.", "problem": "Agents need product, interaction, symptom, and reviewer receipts before routing serotonin-toxicity concerns.", "receipts": ["patient_ref", "product_ref", "interaction_scope", "symptom_scope", "review_status", "decision"]},
    {"id": "antipsychotic.metabolic_monitoring_packet", "name": "Antipsychotic Metabolic Monitoring Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nimh.mental_health_medications", "dailymed.labels", "medlineplus.drug_information"], "one": "Coordinate antipsychotic metabolic-monitoring packets with product/source scope, lab/vital sign due dates, care-team owner, and receipt.", "problem": "Agents need product, monitoring, lab/vital, and owner receipts before routing antipsychotic safety follow-up.", "receipts": ["patient_ref", "antipsychotic_ref", "monitoring_scope", "owner_status", "decision"]},
    {"id": "antipsychotic.dementia_use_boundary_packet", "name": "Antipsychotic Dementia Use Boundary Packet", "cat": "legal_ops", "score": 49, "sources": ["nimh.mental_health_medications", "dailymed.labels", "fda.medication_guides"], "one": "Route antipsychotic dementia-use boundary packets with indication/source scope, warning caveat, prescriber review, and receipt.", "problem": "Agents need indication, labeling, warning, and prescriber receipts before routing antipsychotic-use boundary work.", "receipts": ["patient_ref", "antipsychotic_ref", "indication_scope", "warning_scope", "review_status", "decision"]},
    {"id": "clozapine.anc_monitoring_packet", "name": "Clozapine ANC Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.clozapine", "dailymed.labels", "fda.medwatch"], "one": "Track clozapine ANC monitoring with product/source scope, lab evidence, dispensing boundary, clinician/pharmacist review, and receipt.", "problem": "Agents need lab, product, safety, and reviewer receipts before routing clozapine dispensing or monitoring tasks.", "receipts": ["patient_ref", "clozapine_ref", "anc_lab_scope", "dispensing_boundary", "review_status", "decision"]},
    {"id": "clozapine.constipation_myocarditis_seizure_safety_packet", "name": "Clozapine Constipation Myocarditis Seizure Safety Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.clozapine", "dailymed.labels", "fda.medwatch"], "one": "Route clozapine constipation, myocarditis, or seizure-safety packets with symptom/source scope, urgent boundary, clinician review, and receipt.", "problem": "Agents need symptom, urgency, product, and reviewer receipts before routing clozapine safety follow-up.", "receipts": ["patient_ref", "clozapine_ref", "symptom_scope", "urgent_boundary", "review_status", "decision"]},
    {"id": "moodstabilizer.lithium_level_monitoring_packet", "name": "Lithium Level Monitoring Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medlineplus.lithium", "dailymed.labels", "nlm.rxnorm"], "one": "Coordinate lithium level-monitoring packets with product/source scope, lab timing, renal/thyroid caveat, prescriber/pharmacist owner, and receipt.", "problem": "Agents need lab timing, product, organ-function, and owner receipts before routing lithium monitoring tasks.", "receipts": ["patient_ref", "lithium_ref", "lab_timing_scope", "monitoring_owner", "decision"]},
    {"id": "moodstabilizer.lithium_toxicity_escalation_packet", "name": "Lithium Toxicity Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.lithium", "dailymed.labels", "fda.medwatch"], "one": "Escalate lithium-toxicity concerns with symptom/source scope, level evidence if available, urgent boundary, clinician review, and receipt.", "problem": "Agents need symptom, lab, urgency, and clinician receipts before routing lithium toxicity concerns.", "receipts": ["patient_ref", "lithium_ref", "toxicity_symptom_scope", "urgent_boundary", "review_status", "decision"]},
    {"id": "moodstabilizer.valproate_liver_pregnancy_risk_packet", "name": "Valproate Liver Pregnancy Risk Packet", "cat": "human_approval_review", "score": 49, "sources": ["nimh.mental_health_medications", "dailymed.labels", "fda.medication_guides"], "one": "Review valproate liver and pregnancy-risk packets with product/source scope, lab or pregnancy caveat, prescriber review, and receipt.", "problem": "Agents need product, liver, pregnancy, and prescriber receipts before routing valproate risk workflows.", "receipts": ["patient_ref", "valproate_ref", "risk_scope", "review_status", "decision"]},
    {"id": "adhdpharmacy.stimulant_bp_misuse_monitoring_packet", "name": "Stimulant Blood Pressure Misuse Monitoring Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nimh.mental_health_medications", "dea.controlled_substances", "dailymed.labels"], "one": "Coordinate stimulant monitoring with product/source scope, blood-pressure or misuse-risk caveat, controlled-substance boundary, and receipt.", "problem": "Agents need controlled-substance, vital-sign, misuse-risk, and reviewer receipts before routing stimulant follow-up.", "receipts": ["patient_ref", "stimulant_ref", "monitoring_scope", "controlled_substance_boundary", "review_status", "decision"]},
    {"id": "psychiatricpharmacy.benzodiazepine_short_term_taper_packet", "name": "Benzodiazepine Short-Term Taper Packet", "cat": "human_approval_review", "score": 49, "sources": ["dea.controlled_substances", "dailymed.labels", "nimh.mental_health_medications"], "one": "Route benzodiazepine short-term or taper packets with product/source scope, withdrawal/fall-risk caveat, controlled-substance boundary, and prescriber review receipt.", "problem": "Agents need taper, withdrawal, controlled-substance, and prescriber receipts before routing benzodiazepine workflows.", "receipts": ["patient_ref", "benzodiazepine_ref", "taper_scope", "controlled_substance_boundary", "review_status", "decision"]},
    {"id": "substanceusepharmacy.oud_medication_history_packet", "name": "OUD Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["samhsa.medications_substance_use_disorders", "medlineplus.substance_use_disorder", "hhs.hipaa_behavioral_health"], "one": "Prepare opioid-use-disorder medication histories with treatment/source scope, current medication status, privacy boundary, and pharmacist review receipt.", "problem": "Agents need treatment, medication-history, privacy, and reviewer receipts before summarizing OUD pharmacy context.", "receipts": ["patient_ref", "oud_treatment_ref", "medication_history_scope", "privacy_boundary", "review_status", "decision"]},
    {"id": "oudpharmacy.buprenorphine_followup_packet", "name": "Buprenorphine Follow-Up Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medlineplus.buprenorphine", "samhsa.medications_substance_use_disorders", "dea.controlled_substances"], "one": "Coordinate buprenorphine follow-up with product/source scope, adherence and withdrawal caveats, controlled-substance boundary, prescriber/pharmacist owner, and receipt.", "problem": "Agents need medication, controlled-substance, adherence, withdrawal, and owner receipts before routing buprenorphine follow-up.", "receipts": ["patient_ref", "buprenorphine_ref", "followup_scope", "controlled_substance_boundary", "owner_status", "decision"]},
    {"id": "oudpharmacy.methadone_coordination_packet", "name": "Methadone Coordination Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.methadone", "samhsa.medications_substance_use_disorders", "dea.controlled_substances"], "one": "Coordinate methadone medication packets with treatment/source scope, program handoff caveat, interaction/sedation boundary, and receipt.", "problem": "Agents need program, treatment, product, and safety receipts before routing methadone coordination work.", "receipts": ["patient_ref", "methadone_ref", "program_handoff_scope", "safety_boundary", "decision"]},
    {"id": "sudmedication.naloxone_access_education_packet", "name": "Naloxone Access Education Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.naloxone", "samhsa.medications_substance_use_disorders", "fda.opioid_medications"], "one": "Prepare naloxone access education with product/source scope, emergency-use caveat, authorized recipient, message boundary, and receipt.", "problem": "Agents need product, education, recipient, and emergency-use receipts before closing naloxone access tasks.", "receipts": ["patient_ref", "naloxone_ref", "education_scope", "authorized_recipient", "message_status", "decision"]},
    {"id": "sudmedication.alcohol_use_disorder_medication_packet", "name": "Alcohol Use Disorder Medication Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.naltrexone", "samhsa.medications_substance_use_disorders", "medlineplus.substance_use_disorder"], "one": "Prepare alcohol-use-disorder medication packets with product/source scope, contraindication caveat, adherence plan, clinician/pharmacist review, and receipt.", "problem": "Agents need product, contraindication, adherence, and reviewer receipts before routing AUD medication tasks.", "receipts": ["patient_ref", "aud_medication_ref", "contraindication_scope", "review_status", "decision"]},
    {"id": "crisismessaging.suicide_risk_escalation_packet", "name": "Suicide Risk Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nimh.suicide_prevention", "samhsa.988", "samhsa.crisis_care_guidelines"], "one": "Escalate suicide-risk messages with risk/source scope, emergency boundary, crisis-resource handoff, authorized recipient, and human-review receipt.", "problem": "Agents need crisis, urgency, recipient, and human-review receipts before routing suicide-risk escalations.", "receipts": ["patient_ref", "risk_scope", "emergency_boundary", "crisis_handoff_status", "review_status", "decision"]},
    {"id": "crisismessaging.crisis_line_message_boundary_packet", "name": "Crisis Line Message Boundary Packet", "cat": "notification_alerting", "score": 50, "sources": ["samhsa.988", "samhsa.crisis_care_guidelines", "twilio.messaging_compliance"], "one": "Prepare crisis-line message-boundary packets with source scope, non-emergency caveat, authorized recipient, opt-out, escalation boundary, and receipt.", "problem": "Agents need crisis-line, message, opt-out, and escalation receipts before sending behavioral-health crisis-resource messages.", "receipts": ["patient_ref", "message_scope", "authorized_recipient", "opt_out_status", "escalation_boundary", "decision"]},
    {"id": "behavioralhealthbenefits.mental_health_substance_use_coverage_packet", "name": "Mental Health Substance Use Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["hhs.mental_health_substance_use_insurance_help", "medicare.mental_health_outpatient", "cms.ehb"], "one": "Prepare mental-health and substance-use coverage packets with benefit/source scope, parity caveat, service/medication scope, and receipt.", "problem": "Agents need coverage, parity, service, medication, and payer receipts before explaining behavioral-health benefits.", "receipts": ["patient_ref", "coverage_ref", "service_medication_scope", "parity_caveat", "decision"]},
    {"id": "behavioralhealthauth.psychiatric_medication_prior_authorization_packet", "name": "Psychiatric Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "dailymed.labels"], "one": "Prepare psychiatric-medication prior authorizations with medication/source scope, diagnosis and prior-therapy evidence, privacy boundary, and receipt.", "problem": "Agents need payer, evidence, medication, diagnosis, and privacy receipts before routing psychiatric medication authorizations.", "receipts": ["patient_ref", "authorization_ref", "medication_scope", "evidence_status", "privacy_boundary", "decision"]},
    {"id": "behavioralhealthadverseevent.psychiatric_drug_event_packet", "name": "Psychiatric Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "nimh.mental_health_medications", "dailymed.labels"], "one": "Route psychiatric-drug adverse-event packets with product/source scope, symptom severity, behavioral-health privacy boundary, FDA context, and review receipt.", "problem": "Agents need product, symptom, severity, privacy, and reviewer receipts before routing psychiatric drug safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "severity_scope", "privacy_boundary", "review_status", "decision"]},
    {"id": "behavioralhealthrecall.psychiatric_drug_device_recall_notice_packet", "name": "Psychiatric Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare psychiatric drug/device recall notices with product or device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, recipient, and opt-out receipts before sending behavioral-health recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Psychiatric medication history, diagnosis-goal review, antidepressant monitoring, suicidality watch, serotonin-syndrome interaction, antipsychotic monitoring, clozapine safety, lithium monitoring, valproate risk, stimulant monitoring, or benzodiazepine taper completed without diagnosis/source/symptom/lab/controlled-substance/reviewer receipt", "url": URLS["nimh.mental_health_medications"], "reason": "Psychiatric medication workflows can affect safety, crisis escalation, lab monitoring, controlled substances, and medication changes.", "risk": "unsafe", "safe_alternative": "Use psychiatric medication history, goal review, antidepressant, antipsychotic, clozapine, lithium, valproate, stimulant, and benzodiazepine packets with clinician/pharmacist review receipts."},
    {"item": "OUD, AUD, naloxone, methadone, buprenorphine, naltrexone, or controlled-substance workflow completed without treatment/source/consent/prescriber/program/controlled-substance/caregiver-recipient receipt", "url": URLS["samhsa.medications_substance_use_disorders"], "reason": "Substance-use medication workflows require treatment-program, controlled-substance, privacy, caregiver, and prescriber/pharmacist boundaries.", "risk": "privacy", "safe_alternative": "Use OUD medication history, buprenorphine follow-up, methadone coordination, naloxone access education, and AUD medication packets."},
    {"item": "Suicide-risk, crisis-line, 988, or behavioral-health message sent without emergency boundary, crisis-resource handoff, authorized recipient, opt-out, escalation route, and human-review receipt", "url": URLS["samhsa.988"], "reason": "Crisis messaging can be urgent and high-stakes; unsafe automation may delay emergency care or expose sensitive behavioral-health information.", "risk": "unsafe", "safe_alternative": "Use suicide-risk escalation and crisis-line message-boundary packets with explicit emergency and human-review receipts."},
    {"item": "Behavioral-health benefit, parity, prior-authorization, or psychiatric-medication coverage workflow completed without plan/source/parity/coverage/medical-necessity/evidence/financial-consent/privacy receipt", "url": URLS["hhs.mental_health_substance_use_insurance_help"], "reason": "Behavioral-health coverage and authorization workflows vary by plan, service, medication, diagnosis, evidence, and parity context.", "risk": "financial", "safe_alternative": "Use mental health substance-use coverage and psychiatric medication prior-authorization packets with payer, evidence, and privacy receipts."},
    {"item": "Psychiatric adverse-event, drug recall, device recall, safety notice, or patient message completed without FDA/source/product/device/severity/affected-patient/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Behavioral-health safety notices require product matching, severity review, affected-patient matching, privacy boundaries, and authorized messaging.", "risk": "unsafe", "safe_alternative": "Use psychiatric drug adverse-event and psychiatric drug/device recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts."},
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
    marker = "## Batch 139 - Behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIMH mental-health medications, depression and suicide prevention; MedlinePlus mental health, substance-use disorder, clozapine, lithium, buprenorphine, methadone, naltrexone and drug information; SAMHSA substance-use treatment options, 988 and crisis-care guidelines; FDA opioid medications, naloxone, Medication Guides, MedWatch, recalls and medical devices; DEA controlled-substances context; HHS behavioral-health HIPAA and insurance help; Medicare mental-health and Part D coverage; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "behavioral health psychiatric medication history monitoring and goal review workflow",
        "antidepressant antipsychotic clozapine lithium mood stabilizer and stimulant safety workflow",
        "substance use buprenorphine methadone naloxone and alcohol-use-disorder medication workflow",
        "behavioral health crisis messaging benefits authorization adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "behavioral health medication history endpoint",
        "clozapine lithium safety monitoring endpoint",
        "substance-use medication follow-up endpoint",
        "suicide risk crisis message endpoint",
        "psychiatric medication authorization endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "psychiatric medication monitoring worker",
        "clozapine ANC lithium level queue worker",
        "OUD medication follow-up worker",
        "behavioral health crisis messaging policy worker",
        "psychiatric adverse-event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "behavioral health medication reviewer",
        "psychiatric safety monitoring reviewer",
        "substance-use medication access reviewer",
        "crisis-message boundary reviewer",
        "behavioral health benefit authorization reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "behavioral health pharmacy MCP tool",
        "psychiatric medication safety MCP tool",
        "substance-use medication MCP tool",
        "crisis messaging MCP tool",
        "behavioral health authorization MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.behavioral_health_pharmacy_psychiatric_substance_use_medications_benefits_authorization_dispensing_adverse_event_crisis_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Behavioral Health Pharmacy, Psychiatric Medications, Substance-Use Treatment Medications, Benefits, Authorization, Dispensing, Adverse-Event, Crisis Messaging, And Recall Worker Actions

Batch 139 completed: `{NOW}`

This slice adds psychiatric medication histories, diagnosis-medication goal
reviews, antidepressant start monitoring, suicidality watch-period routing,
serotonin-syndrome interaction reviews, antipsychotic metabolic monitoring,
antipsychotic dementia-use boundary checks, clozapine ANC monitoring,
clozapine constipation/myocarditis/seizure safety routing, lithium level
monitoring, lithium toxicity escalation, valproate liver/pregnancy-risk
reviews, stimulant blood-pressure and misuse monitoring, benzodiazepine
short-term/taper review, OUD medication histories, buprenorphine follow-up,
methadone coordination, naloxone access education, alcohol-use-disorder
medication review, suicide-risk escalation, crisis-line message boundaries,
mental-health/substance-use coverage review, psychiatric medication prior
authorization, psychiatric drug adverse-event routing, and psychiatric
drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Behavioral-health pharmacy workflows need diagnosis, medication history,
  treatment goal, privacy, controlled-substance, lab, symptom, and
  clinician/pharmacist-review receipts.
- Psychiatric medication safety workflows need antidepressant watch periods,
  suicidality boundaries, serotonin interaction, metabolic monitoring,
  clozapine ANC and serious-symptom routing, lithium levels/toxicity, valproate
  risk, stimulant monitoring, and benzodiazepine taper receipts.
- Substance-use medication workflows need OUD/AUD treatment, buprenorphine,
  methadone, naloxone, naltrexone, controlled-substance, program handoff,
  caregiver-recipient, and pharmacist/prescriber-review receipts.
- Crisis, benefit, authorization, adverse-event, and recall workflows need
  emergency boundaries, 988/crisis-resource handoff, authorized recipients,
  opt-out, parity/coverage, evidence, FDA product/device context,
  affected-patient matching, and human-review receipts.

## Honest Gaps

- No package was installed and no NIMH, MedlinePlus, SAMHSA, FDA, DEA, HHS,
  Medicare, DailyMed, RxNorm, HealthCare.gov, CMS, Twilio, cloud resource,
  paid API, secret, browser, container, behavioral-health EHR, pharmacy system,
  crisis-line platform, payer portal, authorization platform, messaging
  platform, controlled-substance system, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any behavioral health pharmacy,
  psychiatric medication, substance-use treatment medication, benefit,
  authorization, dispensing, adverse-event, crisis messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 139 Expansion"
    text = path.read_text() if path.exists() else "# Behavioral Health Pharmacy / Psychiatric Medications / Substance-Use Treatment Medications / Benefits / Authorization / Crisis Messaging / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Psychiatric pharmacy review: medication histories, treatment goals,
  antidepressant monitoring, suicidality watch, serotonin-syndrome
  interactions, antipsychotic monitoring, clozapine safety, lithium monitoring,
  valproate risk, stimulant monitoring, and benzodiazepine taper routing.
- Substance-use treatment medications: OUD medication history, buprenorphine
  follow-up, methadone coordination, naloxone access education, and
  alcohol-use-disorder medication support.
- Behavioral-health operations: crisis messaging, mental-health/substance-use
  coverage, psychiatric medication prior authorization, adverse events, and
  drug/device recall notices.

Representative Batch 139 action IDs:

{action_ids}

Primary Batch 139 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 139 added behavioral health pharmacy, psychiatric medication,
substance-use treatment medication, benefit, prior authorization, dispensing,
adverse-event, crisis messaging, and recall workflow actions. High-fit
additions include psychiatric medication histories, diagnosis-medication goal
reviews, antidepressant monitoring, suicidality watch-period routing,
serotonin-syndrome interaction checks, antipsychotic metabolic monitoring,
antipsychotic dementia-use boundaries, clozapine ANC and serious-safety
monitoring, lithium level and toxicity workflows, valproate risk review,
stimulant BP/misuse monitoring, benzodiazepine taper routing, OUD medication
histories, buprenorphine follow-up, methadone coordination, naloxone education,
AUD medication review, suicide-risk escalation, crisis-line messaging
boundaries, coverage, prior authorization, adverse events, and recalls.

Strategic finding:

Teleon should treat behavioral-health pharmacy as diagnosis, medication
history, crisis boundary, controlled-substance, lab monitoring, privacy,
parity/coverage, payer evidence, adverse-event, recall, affected-patient match,
authorized-recipient, opt-out, and clinician/pharmacist-review receipt work.
Agents need source, medication, symptom severity, lab, payer, reviewer,
urgency, crisis handoff, controlled-substance, recipient, and message receipts
before summarizing, messaging, authorizing, dispensing, escalating, notifying,
or closing these workflows.

No packages were installed. No NIMH, MedlinePlus, SAMHSA, FDA, DEA, HHS,
Medicare, DailyMed, RxNorm, HealthCare.gov, CMS, Twilio, cloud, paid API,
secret, browser, container, behavioral-health EHR, pharmacy system,
crisis-line platform, payer portal, authorization platform, messaging platform,
controlled-substance system, or production care system was used by this batch.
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
        "NIMH mental-health medications, depression and suicide prevention; MedlinePlus mental health, substance-use disorder, clozapine, lithium, buprenorphine, methadone, naltrexone and drug information; SAMHSA treatment options, 988 and crisis care; FDA opioid medications, naloxone, Medication Guides, MedWatch, recalls and devices; DEA controlled substances; HHS behavioral-health HIPAA and insurance help; Medicare mental-health and Part D; DailyMed; RxNorm; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Psychiatric medication workflows covering medication histories, treatment goals, antidepressants, suicidality watch periods, serotonin interactions, antipsychotics, clozapine, lithium, valproate, stimulants, and benzodiazepine taper boundaries",
        "Substance-use medication, crisis messaging, benefit, authorization, adverse-event, and recall workflows covering OUD/AUD medications, buprenorphine, methadone, naloxone, naltrexone, crisis-resource handoff, parity/coverage, payer evidence, product/device recalls, and authorized recipient messaging",
    ]
    state["batch_139"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_139"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 139 - Behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows"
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

- Behavioral-health pharmacy workflows need diagnosis, medication history,
  treatment goal, privacy, controlled-substance, lab, symptom, and
  clinician/pharmacist-review receipts.
- Psychiatric medication safety workflows need antidepressant watch periods,
  suicidality boundaries, serotonin interaction, metabolic monitoring,
  clozapine ANC and serious-symptom routing, lithium levels/toxicity, valproate
  risk, stimulant monitoring, and benzodiazepine taper receipts.
- Substance-use medication workflows need OUD/AUD treatment, buprenorphine,
  methadone, naloxone, naltrexone, controlled-substance, program handoff,
  caregiver-recipient, and pharmacist/prescriber-review receipts.
- Crisis, benefit, authorization, adverse-event, and recall workflows need
  emergency boundaries, 988/crisis-resource handoff, authorized recipients,
  opt-out, parity/coverage, evidence, FDA product/device context,
  affected-patient matching, and human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIMH, MedlinePlus, SAMHSA, FDA, DEA, HHS, Medicare, DailyMed, RxNorm,
  HealthCare.gov, CMS, Twilio, cloud resource, paid API, secret, browser,
  container, behavioral-health EHR, pharmacy system, crisis-line platform,
  payer portal, authorization platform, messaging platform,
  controlled-substance system, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 139" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 139

Completed behavioral health pharmacy, psychiatric medications, substance-use
treatment medications, benefits, authorization, dispensing, adverse-event,
crisis messaging, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit behavioral health pharmacy, psychiatric medication, substance-use
treatment medication, benefit, authorization, adverse-event, crisis messaging,
and recall candidates:

- `behavioralhealthpharmacy.psychiatric_medication_history_packet`
- `antidepressant.suicidality_watch_period_packet`
- `antipsychotic.metabolic_monitoring_packet`
- `clozapine.anc_monitoring_packet`
- `moodstabilizer.lithium_level_monitoring_packet`
- `moodstabilizer.lithium_toxicity_escalation_packet`
- `oudpharmacy.buprenorphine_followup_packet`
- `sudmedication.naloxone_access_education_packet`
- `crisismessaging.suicide_risk_escalation_packet`
- `behavioralhealthrecall.psychiatric_drug_device_recall_notice_packet`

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
