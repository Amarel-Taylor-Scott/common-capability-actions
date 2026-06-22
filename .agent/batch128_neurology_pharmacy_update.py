#!/usr/bin/env python3
"""Append Batch 128 neurology pharmacy, seizure/migraine, infusion/device benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 128
SLICE = "neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("ninds.epilepsy_and_seizures", "NINDS Epilepsy And Seizures", "https://www.ninds.nih.gov/health-information/disorders/epilepsy-and-seizures", "National Institute of Neurological Disorders and Stroke", "Official NINDS context for epilepsy and seizures."),
    ("ninds.migraine", "NINDS Migraine", "https://www.ninds.nih.gov/health-information/disorders/migraine", "National Institute of Neurological Disorders and Stroke", "Official NINDS context for migraine."),
    ("cdc.epilepsy", "CDC Epilepsy", "https://www.cdc.gov/epilepsy/index.html", "CDC", "Official CDC epilepsy context."),
    ("medlineplus.epilepsy", "MedlinePlus Epilepsy", "https://medlineplus.gov/epilepsy.html", "National Library of Medicine", "Official MedlinePlus epilepsy context."),
    ("medlineplus.migraine", "MedlinePlus Migraine", "https://medlineplus.gov/migraine.html", "National Library of Medicine", "Official MedlinePlus migraine context."),
    ("medlineplus.levetiracetam", "MedlinePlus Levetiracetam", "https://medlineplus.gov/druginfo/meds/a699059.html", "National Library of Medicine", "Official MedlinePlus levetiracetam drug information."),
    ("medlineplus.valproic_acid", "MedlinePlus Valproic Acid", "https://medlineplus.gov/druginfo/meds/a682412.html", "National Library of Medicine", "Official MedlinePlus valproic acid drug information."),
    ("medlineplus.topiramate", "MedlinePlus Topiramate", "https://medlineplus.gov/druginfo/meds/a697012.html", "National Library of Medicine", "Official MedlinePlus topiramate drug information."),
    ("medlineplus.sumatriptan", "MedlinePlus Sumatriptan", "https://medlineplus.gov/druginfo/meds/a601116.html", "National Library of Medicine", "Official MedlinePlus sumatriptan drug information."),
    ("medlineplus.erenumab", "MedlinePlus Erenumab-aooe Injection", "https://medlineplus.gov/druginfo/meds/a618029.html", "National Library of Medicine", "Official MedlinePlus erenumab injection drug information."),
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
    ("medicare.infusion_pumps", "Medicare Infusion Pumps And Supplies", "https://www.medicare.gov/coverage/infusion-pumps-supplies", "Medicare.gov", "Official Medicare context for infusion pump coverage."),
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
        "deterministic_first_path": str(spec.get("det", "collect_neurology_seizure_migraine_medication_infusion_device_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_neurology_seizure_migraine_medication_infusion_device_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_neurology_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_neurology_condition_medication_infusion_device_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_neurology_condition_medication_infusion_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_neurology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_neurology_seizure_migraine_medication_infusion_device_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_neurology_seizure_migraine_medication_infusion_device_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_neurology_medication_infusion_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_neurology_medication_infusion_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_neurology_condition_medication_infusion_device_benefit_authorization_recall_ref",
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
    {"id": "neurologypharmacy.seizure_medication_history_packet", "name": "Seizure Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ninds.epilepsy_and_seizures", "medlineplus.epilepsy", "hhs.hipaa_privacy_rule"], "one": "Prepare seizure medication-history packets with active anti-seizure medication scope, seizure-type caveat, neurology/pharmacist review, and receipt.", "problem": "Agents need seizure condition and medication receipts before routing seizure pharmacy workflows.", "receipts": ["patient_ref", "seizure_ref", "medication_scope", "review_status", "decision"]},
    {"id": "neurologypharmacy.migraine_medication_history_packet", "name": "Migraine Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ninds.migraine", "medlineplus.migraine", "hhs.hipaa_privacy_rule"], "one": "Prepare migraine medication-history packets with acute/preventive medication scope, red-flag caveat, reviewer, and receipt.", "problem": "Agents need migraine diagnosis, acute/preventive medication, and reviewer receipts before routing migraine pharmacy workflows.", "receipts": ["patient_ref", "migraine_ref", "medication_scope", "review_status", "decision"]},
    {"id": "seizurepharmacy.antiepileptic_medication_reconciliation_packet", "name": "Anti-Seizure Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ninds.epilepsy_and_seizures", "medlineplus.drug_information", "dailymed.labels"], "one": "Reconcile anti-seizure medications with source scope, serum-level caveat, adherence context, and pharmacist review receipt.", "problem": "Agents need anti-seizure medication, adherence, and monitoring receipts before routing reconciliation tasks.", "receipts": ["patient_ref", "antiepileptic_ref", "medication_scope", "review_status", "decision"]},
    {"id": "seizurepharmacy.levetiracetam_adherence_packet", "name": "Levetiracetam Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.levetiracetam", "ninds.epilepsy_and_seizures", "twilio.messaging_compliance"], "one": "Route levetiracetam adherence packets with dose/source scope, missed-dose caveat, authorized message, and review receipt.", "problem": "Agents need dose, missed-dose, and message receipts before anti-seizure adherence outreach.", "receipts": ["patient_ref", "levetiracetam_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "seizurepharmacy.valproate_monitoring_packet", "name": "Valproate Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.valproic_acid", "dailymed.labels", "fda.medwatch"], "one": "Track valproate monitoring with drug/source scope, pregnancy and liver-risk caveat, lab context, pharmacist review, and receipt.", "problem": "Agents need valproate drug, lab, safety, and reviewer receipts before routing monitoring follow-up.", "receipts": ["patient_ref", "valproate_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "seizurepharmacy.topiramate_cognitive_side_effect_packet", "name": "Topiramate Cognitive Side Effect Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.topiramate", "dailymed.labels", "fda.medwatch"], "one": "Route topiramate cognitive or neurologic side-effect packets with symptom/source scope, severity caveat, and review receipt.", "problem": "Agents need symptom and drug receipts before routing topiramate safety follow-up.", "receipts": ["patient_ref", "topiramate_ref", "symptom_scope", "review_status", "decision"]},
    {"id": "seizurepharmacy.breakthrough_seizure_escalation_packet", "name": "Breakthrough Seizure Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["ninds.epilepsy_and_seizures", "cdc.epilepsy", "twilio.messaging_compliance"], "one": "Escalate breakthrough seizures with event/source scope, missed-dose caveat, urgent boundary, authorized recipient, and receipt.", "problem": "Agents need seizure-event, medication, urgency, and recipient receipts before routing breakthrough seizure follow-up.", "receipts": ["patient_ref", "seizure_event_ref", "event_scope", "escalation_status", "decision"]},
    {"id": "seizurepharmacy.rescue_medication_handoff_packet", "name": "Seizure Rescue Medication Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ninds.epilepsy_and_seizures", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare seizure rescue-medication handoffs with action-plan/source scope, caregiver education, urgent boundary, and receipt.", "problem": "Agents need rescue-medication, action-plan, caregiver, and urgency receipts before routing handoffs.", "receipts": ["patient_ref", "rescue_medication_ref", "handoff_scope", "caregiver_status", "decision"]},
    {"id": "seizurepharmacy.pregnancy_teratogenic_risk_review_packet", "name": "Pregnancy Teratogenic Risk Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.valproic_acid", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route pregnancy-related anti-seizure medication risk reviews with medication/source scope, pregnancy caveat, clinician review, and receipt.", "problem": "Agents need pregnancy, teratogenic-risk, medication, and reviewer receipts before routing anti-seizure safety questions.", "receipts": ["patient_ref", "pregnancy_risk_ref", "medication_scope", "review_status", "decision"]},
    {"id": "migrainepharmacy.triptan_use_review_packet", "name": "Triptan Use Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.sumatriptan", "ninds.migraine", "dailymed.labels"], "one": "Review triptan use with migraine/source scope, cardiovascular and frequency caveat, pharmacist review, and receipt.", "problem": "Agents need triptan use, contraindication, frequency, and reviewer receipts before routing acute-migraine support.", "receipts": ["patient_ref", "triptan_ref", "use_scope", "review_status", "decision"]},
    {"id": "migrainepharmacy.cgrp_injectable_adherence_packet", "name": "CGRP Injectable Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.erenumab", "ninds.migraine", "twilio.messaging_compliance"], "one": "Route CGRP injectable adherence packets with product/source scope, injection schedule caveat, authorized message, and receipt.", "problem": "Agents need product, schedule, and message receipts before migraine biologic adherence outreach.", "receipts": ["patient_ref", "cgrp_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "migrainepharmacy.medication_overuse_headache_packet", "name": "Medication Overuse Headache Packet", "cat": "human_approval_review", "score": 50, "sources": ["ninds.migraine", "medlineplus.migraine", "medlineplus.sumatriptan"], "one": "Review potential medication-overuse headache with acute-medication/source scope, frequency caveat, clinician review, and receipt.", "problem": "Agents need acute-medication frequency and reviewer receipts before routing medication-overuse concerns.", "receipts": ["patient_ref", "overuse_ref", "medication_frequency_scope", "review_status", "decision"]},
    {"id": "migrainepharmacy.preventive_therapy_handoff_packet", "name": "Migraine Preventive Therapy Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ninds.migraine", "medlineplus.erenumab", "hhs.hipaa_privacy_rule"], "one": "Prepare migraine preventive-therapy handoffs with headache-frequency/source scope, preventive medication caveat, and receipt.", "problem": "Agents need headache-frequency, preventive-medication, and care-team receipts before routing preventive therapy support.", "receipts": ["patient_ref", "preventive_therapy_ref", "headache_scope", "handoff_status", "decision"]},
    {"id": "neurologydevice.vagus_nerve_stimulator_handoff_packet", "name": "Vagus Nerve Stimulator Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ninds.epilepsy_and_seizures", "fda.medical_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare VNS handoffs with device/source scope, seizure therapy caveat, authorized neurology recipient, and receipt.", "problem": "Agents need device, seizure-therapy, and recipient receipts before routing neurostimulator handoffs.", "receipts": ["patient_ref", "vns_device_ref", "device_scope", "handoff_status", "decision"]},
    {"id": "neurologydevice.neuromodulation_device_benefit_packet", "name": "Neuromodulation Device Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["fda.medical_devices", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare neuromodulation device benefit packets with device/source scope, indication evidence, payer caveat, and receipt.", "problem": "Agents need device, indication, and payer receipts before routing neurology device benefit support.", "receipts": ["patient_ref", "device_benefit_ref", "indication_scope", "coverage_status", "decision"]},
    {"id": "neurologydevice.infusion_pump_neurology_medication_packet", "name": "Neurology Infusion Pump Medication Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.infusion_pumps", "fda.medical_devices", "dailymed.labels"], "one": "Coordinate neurology infusion-pump medication packets with pump/drug source scope, dose caveat, supplier status, and receipt.", "problem": "Agents need infusion pump, medication, supplier, and coverage receipts before routing pump medication workflows.", "receipts": ["patient_ref", "infusion_pump_ref", "medication_scope", "supplier_status", "decision"]},
    {"id": "neurologydispensing.antiepileptic_dispense_education_packet", "name": "Anti-Seizure Medication Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.levetiracetam", "medlineplus.valproic_acid", "fda.medication_guides"], "one": "Track anti-seizure medication dispensing with product/source scope, missed-dose and warning education, and receipt.", "problem": "Agents need dispensing and education receipts before routing anti-seizure medication follow-up.", "receipts": ["patient_ref", "antiepileptic_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "neurologydispensing.migraine_injectable_cold_chain_packet", "name": "Migraine Injectable Cold Chain Packet", "cat": "security_compliance", "score": 48, "sources": ["medlineplus.erenumab", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Check migraine injectable storage and cold-chain packets with product/source scope, temperature caveat, quarantine owner, and receipt.", "problem": "Agents need biologic storage, cold-chain, and quarantine receipts before routing migraine injectable dispensing.", "receipts": ["clinic_ref", "migraine_injectable_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "neurologydispensing.seizure_rescue_medication_storage_packet", "name": "Seizure Rescue Medication Storage Packet", "cat": "security_compliance", "score": 48, "sources": ["ninds.epilepsy_and_seizures", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Check seizure rescue-medication storage with product/source scope, expiry caveat, caregiver location, and receipt.", "problem": "Agents need storage, expiry, and caregiver-location receipts before routing rescue-medication readiness tasks.", "receipts": ["patient_ref", "rescue_medication_ref", "storage_scope", "caregiver_status", "decision"]},
    {"id": "neurologybenefits.infusion_pump_benefit_packet", "name": "Neurology Infusion Pump Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.infusion_pumps", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare neurology infusion-pump benefit packets with pump/drug source scope, supplier caveat, payer status, and receipt.", "problem": "Agents need pump, medication, supplier, and payer receipts before explaining infusion-pump benefits.", "receipts": ["patient_ref", "benefit_ref", "pump_medication_scope", "coverage_status", "decision"]},
    {"id": "neurologybenefits.migraine_biologic_benefit_packet", "name": "Migraine Biologic Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.erenumab", "healthcaregov.prior_authorization", "cms.ehb"], "one": "Prepare migraine biologic benefit packets with drug/source scope, headache-frequency evidence, payer caveat, and receipt.", "problem": "Agents need drug, indication, frequency, and payer receipts before routing migraine biologic benefit tasks.", "receipts": ["patient_ref", "benefit_ref", "biologic_scope", "coverage_status", "decision"]},
    {"id": "neurologyauth.antiepileptic_prior_authorization_packet", "name": "Anti-Seizure Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "ninds.epilepsy_and_seizures", "dailymed.labels"], "one": "Prepare anti-seizure medication prior authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need diagnosis, medication, prior therapy, and payer receipts before routing anti-seizure authorization requests.", "receipts": ["patient_ref", "authorization_ref", "medication_scope", "evidence_status", "decision"]},
    {"id": "neurologyauth.cgrp_prior_authorization_packet", "name": "CGRP Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "medlineplus.erenumab", "ninds.migraine"], "one": "Prepare CGRP migraine prior authorizations with drug/source scope, headache-frequency evidence, prior therapy caveat, and receipt.", "problem": "Agents need migraine frequency, drug, prior therapy, and payer receipts before routing CGRP authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "cgrp_scope", "evidence_status", "decision"]},
    {"id": "neurologyadverseevent.antiseizure_migraine_drug_event_packet", "name": "Anti-Seizure Migraine Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.valproic_acid", "medlineplus.sumatriptan"], "one": "Route anti-seizure or migraine drug events with product/source scope, neurologic severity caveat, FDA context, and receipt.", "problem": "Agents need neurology drug, symptom, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "neurology_drug_ref", "event_scope", "review_status", "decision"]},
    {"id": "neurologyrecall.neurology_drug_device_recall_notice_packet", "name": "Neurology Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare neurology drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending neurology recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Seizure or migraine medication history, anti-seizure reconciliation, levetiracetam adherence, valproate monitoring, topiramate side-effect review, breakthrough seizure escalation, rescue medication handoff, pregnancy teratogenic-risk review, triptan review, CGRP adherence, medication-overuse headache review, or preventive therapy handoff completed without patient/source scope, diagnosis caveat, medication boundary, neurology/pharmacist review, and receipt", "url": URLS["ninds.epilepsy_and_seizures"], "reason": "Neurology medication workflows can affect seizure control, pregnancy safety, migraine red flags, acute medication overuse, adherence, urgent escalation, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use seizure medication history, migraine medication history, anti-seizure reconciliation, adherence, monitoring, breakthrough seizure, rescue medication, pregnancy risk, triptan, CGRP, medication-overuse, and preventive therapy packets."},
    {"item": "Vagus nerve stimulator, neuromodulation device, infusion pump, migraine injectable storage, seizure rescue medication storage, or device benefit workflow completed without device/product/source scope, indication caveat, supplier status, education boundary, and receipt", "url": URLS["fda.medical_devices"], "reason": "Neurology device and infusion workflows combine implanted or home-use devices, medications, supplier coverage, dose, storage, education, and safety boundaries.", "risk": "privacy", "safe_alternative": "Use VNS handoff, neuromodulation benefit, infusion-pump medication, injectable cold-chain, rescue storage, and infusion-pump benefit packets."},
    {"item": "Anti-seizure medication dispensing, migraine biologic benefit, infusion pump benefit, anti-seizure authorization, or CGRP authorization completed without drug/source scope, diagnosis context, payer evidence, prior therapy, financial consent, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Neurology dispensing, benefit, and authorization workflows vary by drug, diagnosis, device, supplier, site of care, prior therapy, and payer evidence.", "risk": "financial", "safe_alternative": "Use anti-seizure dispense education, migraine biologic benefit, infusion pump benefit, anti-seizure prior authorization, and CGRP prior authorization packets."},
    {"item": "Anti-seizure drug event, migraine drug event, neurostimulator event, infusion pump event, neurology drug recall, or neurology device recall completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "Neurology adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use anti-seizure/migraine drug event and neurology drug/device recall notice packets."},
    {"item": "Patient messages about breakthrough seizures, seizure rescue plans, migraine red flags, neurologic adverse events, pregnancy medication risk, device failures, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Neurology symptoms and device workflows can be urgent and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts."},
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
    marker = "## Batch 128 - Neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NINDS epilepsy/seizures and migraine; CDC epilepsy; MedlinePlus epilepsy, migraine, levetiracetam, valproic acid, topiramate, sumatriptan, erenumab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls and recall instructions; Medicare infusion pump coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["neurology seizure medication reconciliation monitoring adherence and breakthrough escalation workflow", "migraine medication triptan CGRP preventive therapy and medication overuse workflow", "neurology device VNS neuromodulation infusion pump and storage workflow", "neurology dispensing benefit authorization adverse-event and recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["breakthrough seizure escalation endpoint", "migraine CGRP prior authorization endpoint", "neurology infusion pump benefit endpoint", "anti-seizure medication monitoring endpoint", "neurology drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["neurology pharmacy review worker", "seizure medication monitoring worker", "migraine biologic authorization worker", "neurology device benefit worker", "neurology adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["seizure medication reviewer", "migraine medication reviewer", "neurology device benefit reviewer", "neurology prior authorization reviewer", "neurology recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["neurology pharmacy MCP tool", "seizure migraine medication MCP tool", "neurology device benefit MCP tool", "neurology authorization MCP tool", "neurology recall notice MCP tool"])
    write_json(ROOT / "catalog" / "neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.neurology_pharmacy_seizure_migraine_infusion_device_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Neurology Pharmacy, Seizure/Migraine Medications, Infusion And Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 128 completed: `{NOW}`

This slice adds seizure medication history, migraine medication history,
anti-seizure medication reconciliation, levetiracetam adherence, valproate
monitoring, topiramate side-effect review, breakthrough seizure escalation,
seizure rescue-medication handoffs, pregnancy teratogenic-risk review, triptan
use review, CGRP injectable adherence, medication-overuse headache review,
migraine preventive therapy handoffs, VNS and neuromodulation device handoffs,
neurology infusion pump medication packets, anti-seizure dispensing education,
migraine injectable cold-chain checks, rescue-medication storage, infusion pump
and migraine biologic benefits, anti-seizure and CGRP prior authorizations,
neurology drug adverse-event packets, and neurology drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Seizure medication workflows need patient, seizure type, medication,
  adherence, monitoring, pregnancy-risk, rescue-plan, event, urgency, and
  neurology/pharmacist-review receipts.
- Migraine workflows need acute/preventive medication, headache frequency,
  triptan use, CGRP schedule, medication-overuse, red-flag, care-team, and
  message receipts.
- Neurology device and infusion workflows need device, pump, product, supplier,
  indication, storage, caregiver education, coverage, and reviewer receipts.
- Neurology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity, affected
  patient match, authorized-recipient, opt-out, and clinician-review receipts.

## Honest Gaps

- No package was installed and no NINDS, CDC, MedlinePlus, DailyMed, RxNorm,
  FDA, Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, neurology EHR, pharmacy system, infusion platform,
  device platform, payer portal, authorization platform, device inventory
  system, messaging platform, or production neurology-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any neurology pharmacy, seizure/migraine
  medication, infusion, device, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 128 Expansion"
    text = path.read_text() if path.exists() else "# Neurology Pharmacy / Seizure / Migraine / Infusion / Device / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Neurology pharmacy: seizure and migraine medication history, anti-seizure
  reconciliation, levetiracetam adherence, valproate monitoring, topiramate
  side-effect review, breakthrough seizure escalation, rescue medication
  handoffs, and pregnancy-risk review.
- Migraine pharmacy: triptan use review, CGRP injectable adherence,
  medication-overuse headache review, and preventive therapy handoffs.
- Device, infusion, dispensing, benefits, authorization, adverse event, and
  recall: VNS handoffs, neuromodulation benefits, infusion pump medication,
  anti-seizure dispensing, injectable cold chain, rescue storage, infusion-pump
  benefits, biologic benefits, prior authorizations, drug events, and recall
  notices.

Representative Batch 128 action IDs:

{action_ids}

Primary Batch 128 report:

```text
/home/username/code_projects/common-capability-actions/reports/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 128 added neurology pharmacy, seizure/migraine medication, infusion and
device benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include seizure medication history,
migraine medication history, anti-seizure medication reconciliation,
levetiracetam adherence, valproate monitoring, topiramate side-effect review,
breakthrough seizure escalation, seizure rescue-medication handoffs, pregnancy
teratogenic-risk review, triptan use review, CGRP injectable adherence,
medication-overuse headache review, migraine preventive therapy handoffs, VNS
handoffs, neuromodulation device benefits, neurology infusion pump medication
packets, anti-seizure dispensing, migraine injectable cold-chain checks, rescue
medication storage, infusion-pump and migraine-biologic benefits, anti-seizure
and CGRP prior authorizations, neurology drug events, and neurology drug/device
recall notices.

Strategic finding:

Teleon should treat neurology pharmacy and device support as patient, diagnosis,
medication, seizure/migraine event, pregnancy risk, infusion pump, neurologic
device, benefit, authorization, adverse-event, recall, authorized-recipient, and
clinician/pharmacist-review receipt work. Agents need source, product/device,
diagnosis, payer, reviewer, urgency, storage, supplier, and message receipts
before summarizing, messaging, authorizing, dispensing, notifying, or closing
these workflows.

No packages were installed. No NINDS, CDC, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, neurology EHR, pharmacy system, infusion platform, device platform,
payer portal, authorization platform, device inventory system, messaging
platform, or production neurology-care system was used by this batch.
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
        "NINDS epilepsy/seizures and migraine; CDC epilepsy; MedlinePlus epilepsy, migraine, levetiracetam, valproic acid, topiramate, sumatriptan, erenumab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls and recall instructions; Medicare infusion pump coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Neurology pharmacy workflows covering seizure and migraine medication history, anti-seizure reconciliation, levetiracetam adherence, valproate monitoring, topiramate side effects, breakthrough seizure escalation, rescue medication handoffs, pregnancy risk, triptan review, CGRP adherence, medication-overuse headache, and preventive therapy",
        "Neurology device, infusion, dispensing, benefit, authorization, adverse-event, and recall workflows covering VNS handoffs, neuromodulation benefits, infusion pump medication, anti-seizure dispensing, injectable cold chain, rescue storage, infusion pump benefits, biologic benefits, prior authorizations, drug events, and recall notices",
    ]
    state["batch_128"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_128"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 128 - Neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Seizure medication workflows need patient, seizure type, medication,
  adherence, monitoring, pregnancy-risk, rescue-plan, event, urgency, and
  neurology/pharmacist-review receipts.
- Migraine workflows need acute/preventive medication, headache frequency,
  triptan use, CGRP schedule, medication-overuse, red-flag, care-team, and
  message receipts.
- Neurology device and infusion workflows need device, pump, product, supplier,
  indication, storage, caregiver education, coverage, and reviewer receipts.
- Neurology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and clinician-review
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NINDS, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  neurology EHR, pharmacy system, infusion platform, device platform, payer
  portal, authorization platform, device inventory system, messaging platform,
  or production neurology-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 128" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 128

Completed neurology pharmacy, seizure and migraine medications, infusion and
device benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit neurology pharmacy, seizure/migraine medication, infusion/device
benefit, authorization, dispensing, adverse-event, and recall candidates:

- `neurologypharmacy.seizure_medication_history_packet`
- `neurologypharmacy.migraine_medication_history_packet`
- `seizurepharmacy.valproate_monitoring_packet`
- `seizurepharmacy.breakthrough_seizure_escalation_packet`
- `seizurepharmacy.pregnancy_teratogenic_risk_review_packet`
- `migrainepharmacy.medication_overuse_headache_packet`
- `neurologydevice.vagus_nerve_stimulator_handoff_packet`
- `neurologybenefits.infusion_pump_benefit_packet`
- `neurologyauth.cgrp_prior_authorization_packet`
- `neurologyrecall.neurology_drug_device_recall_notice_packet`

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
