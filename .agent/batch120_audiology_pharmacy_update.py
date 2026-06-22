#!/usr/bin/env python3
"""Append Batch 120 audiology pharmacy, otic medication, ENT support, hearing benefits, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 120
SLICE = "audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("nidcd.hearing_aids", "NIDCD Hearing Aids", "https://www.nidcd.nih.gov/health/hearing-aids", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for hearing aids."),
    ("nidcd.tinnitus", "NIDCD Tinnitus", "https://www.nidcd.nih.gov/health/tinnitus", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for tinnitus."),
    ("nidcd.ear_infections_children", "NIDCD Ear Infections In Children", "https://www.nidcd.nih.gov/health/ear-infections-children", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for ear infections in children."),
    ("nidcd.sudden_deafness", "NIDCD Sudden Deafness", "https://www.nidcd.nih.gov/health/sudden-deafness", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for sudden sensorineural hearing loss."),
    ("nidcd.cochlear_implants", "NIDCD Cochlear Implants", "https://www.nidcd.nih.gov/health/cochlear-implants", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for cochlear implants."),
    ("nidcd.balance_disorders", "NIDCD Balance Disorders", "https://www.nidcd.nih.gov/health/balance-disorders", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for balance disorders."),
    ("fda.hearing_aids", "FDA Hearing Aids", "https://www.fda.gov/medical-devices/consumer-products/hearing-aids", "FDA", "Official FDA context for hearing aids as medical devices."),
    ("fda.otc_hearing_aids", "FDA OTC Hearing Aids", "https://www.fda.gov/medical-devices/consumer-products/otc-hearing-aids-what-you-should-know", "FDA", "Official FDA context for over-the-counter hearing aids."),
    ("fda.cochlear_implants", "FDA Cochlear Implants", "https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants", "FDA", "Official FDA context for cochlear implants as implanted medical devices."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for medical device recall response."),
    ("medlineplus.hearing_disorders", "MedlinePlus Hearing Disorders And Deafness", "https://medlineplus.gov/hearingdisordersanddeafness.html", "National Library of Medicine", "Official MedlinePlus context for hearing disorders and deafness."),
    ("medlineplus.hearing_aids", "MedlinePlus Hearing Aids", "https://medlineplus.gov/hearingaids.html", "National Library of Medicine", "Official MedlinePlus context for hearing aids."),
    ("medlineplus.dizziness_vertigo", "MedlinePlus Dizziness And Vertigo", "https://medlineplus.gov/dizzinessandvertigo.html", "National Library of Medicine", "Official MedlinePlus context for dizziness and vertigo."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("cdc.outpatient_antibiotic_stewardship", "CDC Core Elements Of Outpatient Antibiotic Stewardship", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html", "CDC", "Official CDC context for outpatient antibiotic stewardship."),
    ("medicare.hearing_aids", "Medicare Hearing Aids", "https://www.medicare.gov/coverage/hearing-aids", "Medicare.gov", "Official Medicare context for hearing aid coverage."),
    ("medicare.hearing_balance_exams", "Medicare Hearing And Balance Exams", "https://www.medicare.gov/coverage/hearing-balance-exams", "Medicare.gov", "Official Medicare context for hearing and balance exam coverage."),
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
        "deterministic_first_path": str(spec.get("det", "collect_audiology_pharmacy_otic_ent_hearing_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_audiology_pharmacy_otic_ent_hearing_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_audiologist_ent_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_hearing_ear_condition_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_hearing_ear_condition_medication_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_audiology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_audiology_pharmacy_otic_ent_hearing_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_audiology_pharmacy_otic_ent_hearing_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_hearing_ear_condition_medication_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_audiology_pharmacy_otic_ent_hearing_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_hearing_ear_condition_medication_device_benefit_authorization_recall_ref",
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
    {"id": "audiologypharmacy.ototoxic_medication_history_packet", "name": "Ototoxic Medication History Packet", "cat": "human_approval_review", "score": 50, "sources": ["nidcd.sudden_deafness", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare ototoxic medication-history packets with hearing-change scope, medication/source caveat, prescriber/audiology/pharmacist review, and receipt.", "problem": "Agents need medication and hearing-change receipts before routing ototoxicity monitoring or prescriber handoffs.", "receipts": ["patient_ref", "medication_list_ref", "hearing_change_scope", "review_status", "decision"]},
    {"id": "audiologypharmacy.ear_medication_reconciliation_packet", "name": "Ear Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 49, "sources": ["dailymed.labels", "nlm.rxnorm", "hhs.hipaa_privacy_rule"], "one": "Reconcile ear-related medications with active list, indication/source scope, duplication caveat, reviewer, and receipt.", "problem": "Agents need reconciled medication receipts before summarizing ENT or audiology medication workflows.", "receipts": ["patient_ref", "medication_list_ref", "reconciliation_scope", "review_status", "decision"]},
    {"id": "audiologypharmacy.tinnitus_medication_review_packet", "name": "Tinnitus Medication Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nidcd.tinnitus", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review tinnitus medication context with symptom/source scope, medication caveat, referral status, and receipt.", "problem": "Agents need symptom, medication, and referral receipts before routing tinnitus support.", "receipts": ["patient_ref", "tinnitus_ref", "medication_scope", "review_status", "decision"]},
    {"id": "audiologypharmacy.vertigo_medication_review_packet", "name": "Vertigo Medication Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nidcd.balance_disorders", "medlineplus.dizziness_vertigo", "dailymed.labels"], "one": "Review vertigo medication support with symptom/source scope, fall-risk caveat, medication review, and receipt.", "problem": "Agents need vestibular symptom and medication receipts before routing ENT or balance follow-up.", "receipts": ["patient_ref", "vertigo_ref", "medication_scope", "fall_risk_status", "decision"]},
    {"id": "audiologypharmacy.hearing_change_medication_escalation_packet", "name": "Hearing Change Medication Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nidcd.sudden_deafness", "dailymed.labels", "twilio.messaging_compliance"], "one": "Escalate hearing-change medication concerns with urgent caveat, medication/source scope, authorized message, and receipt.", "problem": "Agents need urgent hearing-change and medication receipts before patient or clinician messaging.", "receipts": ["patient_ref", "hearing_change_ref", "medication_scope", "escalation_status", "decision"]},
    {"id": "oticpharmacy.otic_antibiotic_drop_counseling_packet", "name": "Otic Antibiotic Drop Counseling Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nidcd.ear_infections_children", "dailymed.labels", "cdc.outpatient_antibiotic_stewardship"], "one": "Prepare otic antibiotic-drop counseling with infection/source scope, administration caveat, stewardship context, and receipt.", "problem": "Agents need infection, drug, and stewardship receipts before sending otic antibiotic-drop counseling.", "receipts": ["patient_ref", "otic_antibiotic_ref", "infection_scope", "review_status", "decision"]},
    {"id": "oticpharmacy.otic_steroid_drop_monitoring_packet", "name": "Otic Steroid Drop Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "fda.medwatch", "hhs.hipaa_privacy_rule"], "one": "Monitor otic steroid-drop workflows with product/source scope, adverse-event caveat, follow-up owner, and receipt.", "problem": "Agents need steroid, adverse-event, and follow-up receipts before routing otic monitoring tasks.", "receipts": ["patient_ref", "otic_steroid_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "oticpharmacy.cerumenolytic_use_packet", "name": "Cerumenolytic Use Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.hearing_disorders", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare cerumenolytic use packets with symptom/product source scope, contraindication caveat, escalation criteria, and receipt.", "problem": "Agents need product and symptom receipts before routing earwax medication support.", "receipts": ["patient_ref", "cerumenolytic_ref", "use_scope", "review_status", "decision"]},
    {"id": "oticpharmacy.ear_pain_analgesic_packet", "name": "Ear Pain Analgesic Packet", "cat": "healthcare_admin", "score": 48, "sources": ["nidcd.ear_infections_children", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare ear-pain analgesic packets with symptom/source scope, age caveat, medication review, and receipt.", "problem": "Agents need age, symptom, and medication receipts before patient-facing ear-pain support.", "receipts": ["patient_ref", "analgesic_ref", "ear_pain_scope", "review_status", "decision"]},
    {"id": "oticpharmacy.pediatric_otitis_media_medication_packet", "name": "Pediatric Otitis Media Medication Packet", "cat": "human_approval_review", "score": 50, "sources": ["nidcd.ear_infections_children", "dailymed.labels", "medicaid.epsdt"], "one": "Route pediatric otitis media medication packets with caregiver consent, infection/source scope, antibiotic caveat, and receipt.", "problem": "Agents need pediatric, caregiver, infection, and benefit receipts before routing ear-infection medication support.", "receipts": ["patient_ref", "caregiver_ref", "infection_scope", "consent_status", "decision"]},
    {"id": "oticpharmacy.otitis_externa_medication_packet", "name": "Otitis Externa Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.hearing_disorders", "dailymed.labels", "fda.medication_guides"], "one": "Prepare otitis externa medication packets with ear-canal/source scope, drop-use caveat, follow-up criteria, and receipt.", "problem": "Agents need condition and drop-use receipts before routing outer-ear medication workflows.", "receipts": ["patient_ref", "otitis_externa_ref", "drop_scope", "review_status", "decision"]},
    {"id": "entpharmacy.sinusitis_medication_handoff_packet", "name": "Sinusitis Medication Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cdc.outpatient_antibiotic_stewardship", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare sinusitis medication handoffs with symptom/source scope, antibiotic stewardship caveat, care-team recipient, and receipt.", "problem": "Agents need stewardship and recipient receipts before routing ENT medication handoffs.", "receipts": ["patient_ref", "sinusitis_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "entpharmacy.allergic_rhinitis_hearing_symptom_packet", "name": "Allergic Rhinitis Hearing Symptom Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.drug_information", "dailymed.labels", "medlineplus.hearing_disorders"], "one": "Prepare allergic-rhinitis hearing-symptom medication packets with symptom/source scope, medication caveat, and reviewer receipt.", "problem": "Agents need symptom and medication receipts before routing ENT/hearing complaint support.", "receipts": ["patient_ref", "rhinitis_ref", "medication_scope", "review_status", "decision"]},
    {"id": "entpharmacy.eustachian_tube_medication_packet", "name": "Eustachian Tube Medication Packet", "cat": "human_approval_review", "score": 48, "sources": ["nidcd.ear_infections_children", "medlineplus.hearing_disorders", "dailymed.labels"], "one": "Route eustachian-tube medication support with symptom/source scope, ear-pressure caveat, clinician review, and receipt.", "problem": "Agents need symptom, ear-condition, and clinician-review receipts before routing eustachian-tube support.", "receipts": ["patient_ref", "eustachian_ref", "medication_scope", "review_status", "decision"]},
    {"id": "entpharmacy.post_tympanostomy_drop_schedule_packet", "name": "Post Tympanostomy Drop Schedule Packet", "cat": "human_approval_review", "score": 49, "sources": ["nidcd.ear_infections_children", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate post-tympanostomy drop schedules with procedure/source scope, caregiver message boundary, and receipt.", "problem": "Agents need procedure, medication, caregiver, and message receipts before sending ear-tube drop reminders.", "receipts": ["patient_ref", "procedure_ref", "drop_schedule_scope", "message_status", "decision"]},
    {"id": "entpharmacy.cochlear_implant_medication_safety_packet", "name": "Cochlear Implant Medication Safety Packet", "cat": "human_approval_review", "score": 49, "sources": ["nidcd.cochlear_implants", "fda.cochlear_implants", "dailymed.labels"], "one": "Route cochlear-implant medication-safety reviews with device/source scope, infection caveat, specialist review, and receipt.", "problem": "Agents need implanted-device and medication receipts before routing cochlear implant support.", "receipts": ["patient_ref", "implant_ref", "medication_scope", "specialist_status", "decision"]},
    {"id": "hearingdispensing.hearing_aid_cleaning_supply_dispense_packet", "name": "Hearing Aid Cleaning Supply Dispense Packet", "cat": "healthcare_admin", "score": 48, "sources": ["fda.hearing_aids", "medlineplus.hearing_aids", "hhs.hipaa_privacy_rule"], "one": "Track hearing-aid cleaning supply dispensing with device/source scope, compatibility caveat, patient education, and receipt.", "problem": "Agents need compatibility and dispensing receipts before routing hearing-aid accessory support.", "receipts": ["patient_ref", "device_ref", "supply_scope", "dispense_status", "decision"]},
    {"id": "hearingdispensing.battery_safe_storage_packet", "name": "Battery Safe Storage Packet", "cat": "security_compliance", "score": 48, "sources": ["fda.hearing_aids", "medlineplus.hearing_aids", "hhs.hipaa_security_rule"], "one": "Prepare hearing-device battery safe-storage packets with device/source scope, household risk caveat, education status, and receipt.", "problem": "Agents need device, safety, and education receipts before sending battery-storage instructions.", "receipts": ["patient_ref", "battery_ref", "storage_scope", "education_status", "decision"]},
    {"id": "hearingdispensing.otic_product_storage_expiry_packet", "name": "Otic Product Storage Expiry Packet", "cat": "security_compliance", "score": 49, "sources": ["dailymed.labels", "fda.drug_recalls", "hhs.hipaa_security_rule"], "one": "Check otic product storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.", "problem": "Agents need storage, expiry, and recall receipts before routing otic inventory follow-up.", "receipts": ["clinic_ref", "otic_product_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "hearingadverseevent.otic_drop_adverse_event_packet", "name": "Otic Drop Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route otic-drop adverse events with drug/source scope, severity caveat, FDA reporting context, clinician/pharmacist review, and receipt.", "problem": "Agents need adverse-event and review receipts before routing otic medication safety follow-up.", "receipts": ["patient_ref", "otic_drop_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "hearingadverseevent.hearing_aid_skin_reaction_packet", "name": "Hearing Aid Skin Reaction Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.hearing_aids", "fda.medwatch", "medlineplus.hearing_aids"], "one": "Route hearing-aid skin reaction packets with device/source scope, severity caveat, fit/material review, and receipt.", "problem": "Agents need device and reaction receipts before routing hearing-aid safety or adjustment workflows.", "receipts": ["patient_ref", "device_ref", "reaction_scope", "review_status", "decision"]},
    {"id": "hearingadverseevent.cochlear_implant_device_medication_event_packet", "name": "Cochlear Implant Device Medication Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.cochlear_implants", "fda.medwatch", "dailymed.labels"], "one": "Route cochlear implant device-medication events with implanted-device/drug scope, severity caveat, specialist review, and receipt.", "problem": "Agents need implanted-device, medication, and safety-event receipts before routing cochlear implant follow-up.", "receipts": ["patient_ref", "implant_ref", "event_scope", "specialist_status", "decision"]},
    {"id": "hearingbenefits.otic_medication_coverage_packet", "name": "Otic Medication Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.hearing_balance_exams", "medicaid.epsdt", "healthcaregov.essential_health_benefits"], "one": "Prepare otic medication coverage packets with payer/source scope, service/drug caveat, consent, and receipt.", "problem": "Agents need payer and scope receipts before explaining ENT/hearing medication coverage.", "receipts": ["patient_ref", "payer_ref", "coverage_scope", "consent_status", "decision"]},
    {"id": "hearingauth.otic_medication_prior_authorization_packet", "name": "Otic Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "dailymed.labels"], "one": "Prepare otic medication prior-authorizations with drug/source scope, clinical evidence, payer caveat, and receipt.", "problem": "Agents need drug, evidence, and payer receipts before routing otic medication authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "hearingrecall.hearing_device_otic_drug_recall_notice_packet", "name": "Hearing Device Otic Drug Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.device_recall_what_to_do", "fda.recalls_market_withdrawals_safety_alerts", "fda.drug_recalls"], "one": "Prepare hearing-device or otic-drug recall notices with product/source scope, affected patient match, authorized message, and review receipt.", "problem": "Agents need recall, product, patient-match, and recipient receipts before sending hearing or otic recall notices.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Audiology medication history, medication reconciliation, tinnitus medication review, vertigo medication review, or hearing-change medication escalation completed without patient/source scope, medication caveat, urgent referral boundary where relevant, clinician/pharmacist review, and receipt", "url": URLS["dailymed.labels"], "reason": "Audiology pharmacy workflows can involve ototoxicity, dizziness, tinnitus, sudden hearing change, medication review, and urgent escalation.", "risk": "unsafe", "safe_alternative": "Use ototoxic medication history, ear medication reconciliation, tinnitus medication review, vertigo medication review, and hearing-change medication escalation packets."},
    {"item": "Otic antibiotic drops, steroid drops, cerumenolytics, ear-pain analgesics, pediatric otitis media medication, or otitis externa medication support completed without condition/source scope, age/caregiver caveat, administration instructions, stewardship context when relevant, reviewer, and receipt", "url": URLS["nidcd.ear_infections_children"], "reason": "Otic medication workflows can affect pediatric infections, pain, ear-canal conditions, stewardship, administration, and follow-up decisions.", "risk": "unsafe", "safe_alternative": "Use otic antibiotic drop counseling, otic steroid monitoring, cerumenolytic use, ear-pain analgesic, pediatric otitis media medication, and otitis externa medication packets."},
    {"item": "ENT sinusitis medication handoff, allergic rhinitis hearing symptom support, eustachian tube medication support, post-tympanostomy drops, or cochlear implant medication safety workflow completed without symptom/procedure/device/source scope, authorized recipient, specialist review where relevant, and receipt", "url": URLS["nidcd.cochlear_implants"], "reason": "ENT medication workflows can blur symptom triage, antibiotics, procedure aftercare, implanted devices, and specialist review boundaries.", "risk": "privacy", "safe_alternative": "Use sinusitis medication handoff, allergic-rhinitis hearing symptom, eustachian tube medication, post-tympanostomy drop schedule, and cochlear implant medication safety packets."},
    {"item": "Hearing-aid cleaning supply, battery storage, otic product storage/expiry, otic drop adverse event, skin reaction, or cochlear device-medication event completed without device/product/source scope, storage or safety caveat, severity review, authorized recipient, and receipt", "url": URLS["fda.medwatch"], "reason": "Dispensing and adverse-event workflows need product, device, storage, severity, and reviewer receipts before routing follow-up.", "risk": "unsafe", "safe_alternative": "Use hearing-aid cleaning supply dispense, battery safe storage, otic product storage expiry, otic drop adverse event, skin reaction, and cochlear device-medication event packets."},
    {"item": "Otic medication benefit, otic medication prior authorization, hearing-device recall, otic-drug recall, or patient notice completed without payer/source context, product/service scope, affected patient/product match, financial consent, authorized recipient, opt-out, and receipt", "url": URLS["medicare.hearing_balance_exams"], "reason": "Hearing and otic medication benefits, authorizations, and recalls vary by payer, product, device, service, evidence, patient match, and authorized recipient.", "risk": "financial", "safe_alternative": "Use otic medication coverage, otic medication prior authorization, and hearing-device or otic-drug recall notice packets."},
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
    marker = "## Batch 120 - Audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDCD hearing, tinnitus, ear infection, sudden deafness, cochlear implant, and balance contexts; FDA hearing aid, OTC hearing aid, cochlear implant, device recall, MedWatch, drug recall, safety alert, and Medication Guide contexts; MedlinePlus hearing/drug/vertigo contexts; DailyMed, RxNorm, CDC antibiotic stewardship, Medicare hearing aid and hearing/balance exam, Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["audiology pharmacy ototoxic medication tinnitus vertigo and hearing-change workflow", "otic medication antibiotic steroid cerumenolytic analgesic pediatric otitis and otitis externa workflow", "ENT medication sinusitis rhinitis eustachian tube tympanostomy and cochlear implant medication workflow", "hearing dispensing battery storage otic product storage adverse-event and skin reaction workflow", "hearing otic medication benefit authorization drug-device recall and patient notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["ototoxic medication history review endpoint", "otic antibiotic drop counseling endpoint", "post tympanostomy drop reminder endpoint", "otic drop adverse event routing endpoint", "hearing device otic drug recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["audiology pharmacy medication review worker", "otic medication stewardship worker", "ENT medication handoff worker", "hearing dispensing storage expiry worker", "hearing otic recall notice worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["ototoxic medication reviewer", "otic drop counseling reviewer", "ENT medication handoff reviewer", "cochlear implant medication safety reviewer", "hearing benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["audiology pharmacy review MCP tool", "otic medication counseling MCP tool", "ENT medication handoff MCP tool", "hearing adverse event MCP tool", "hearing recall notice MCP tool"])
    write_json(ROOT / "catalog" / "audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.audiology_pharmacy_otic_ent_hearing_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Audiology Pharmacy, Otic Medications, ENT Medication Support, Hearing Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 120 completed: `{NOW}`

This slice adds ototoxic medication-history review, ear-medication
reconciliation, tinnitus medication review, vertigo medication review,
hearing-change medication escalation, otic antibiotic-drop counseling, otic
steroid-drop monitoring, cerumenolytic use support, ear-pain analgesic support,
pediatric otitis media medication packets, otitis externa medication packets,
sinusitis medication handoffs, allergic-rhinitis hearing-symptom medication
support, eustachian-tube medication support, post-tympanostomy drop schedules,
cochlear implant medication-safety review, hearing-aid cleaning supply
dispensing, battery safe-storage support, otic product storage and expiry,
otic-drop adverse events, hearing-aid skin reactions, cochlear implant
device-medication events, otic medication coverage, otic medication prior
authorization, and hearing-device or otic-drug recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Audiology pharmacy workflows need medication, hearing-change, tinnitus,
  vertigo, ototoxicity, urgency, and clinician/pharmacist review receipts.
- Otic medication workflows need condition, age/caregiver, administration,
  antibiotic stewardship, follow-up, and reviewer receipts.
- ENT medication workflows need symptom, procedure, device, implanted-device,
  authorized-recipient, specialist-review, and message receipts.
- Hearing dispensing and adverse-event workflows need product, device, storage,
  expiry, severity, FDA reporting context, and reviewer receipts.
- Hearing benefit, authorization, and recall workflows need payer/source,
  product/service, clinical evidence, affected-patient match, financial consent,
  authorized recipient, opt-out, and notice receipts.

## Honest Gaps

- No package was installed and no NIDCD, FDA, DailyMed, RxNorm, MedlinePlus,
  CDC, Medicare, Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, audiology EHR, ENT system, hearing-aid
  dispensing system, cochlear implant system, pharmacy system, payer portal,
  authorization platform, inventory system, messaging platform, or production
  audiology/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any audiology pharmacy, otic medication,
  ENT medication, hearing benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 120 Expansion"
    text = path.read_text() if path.exists() else "# Audiology Pharmacy / Otic / ENT / Hearing Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Audiology pharmacy: ototoxic medication history, medication reconciliation,
  tinnitus and vertigo medication review, and hearing-change escalation.
- Otic pharmacy: antibiotic drops, steroid drops, cerumenolytics, analgesics,
  pediatric otitis media, and otitis externa medication support.
- ENT medication support: sinusitis handoffs, allergic-rhinitis hearing symptom
  support, eustachian-tube medication support, tympanostomy drops, and cochlear
  implant medication safety.
- Dispensing and adverse events: hearing-aid supplies, battery storage, otic
  storage/expiry, otic adverse events, skin reactions, and cochlear
  device-medication events.
- Benefits and recall: otic medication coverage, prior authorization, and
  hearing-device or otic-drug recall notices.

Representative Batch 120 action IDs:

{action_ids}

Primary Batch 120 report:

```text
/home/username/code_projects/common-capability-actions/reports/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 120 added audiology pharmacy, otic medication, ENT medication support,
hearing benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include ototoxic medication history, ear
medication reconciliation, tinnitus and vertigo medication review, hearing
change escalation, otic antibiotic-drop counseling, steroid-drop monitoring,
cerumenolytic use, pediatric otitis media medication, otitis externa medication,
ENT medication handoffs, post-tympanostomy drops, cochlear implant medication
safety, hearing-aid supply dispensing, battery safe storage, otic storage/expiry
checks, adverse-event packets, hearing benefit packets, prior authorization, and
hearing-device or otic-drug recall notices.

Strategic finding:

Teleon should treat audiology pharmacy work as patient, hearing condition,
ear condition, medication, device, product, procedure, benefit, authorization,
adverse-event, recall, authorized-recipient, and clinician/pharmacist-review
receipt work. Agents need source, medication, product/device, payer, reviewer,
urgency, and message receipts before summarizing, messaging, authorizing,
dispensing, notifying, or closing these workflows.

No packages were installed. No NIDCD, FDA, DailyMed, RxNorm, MedlinePlus, CDC,
Medicare, Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret,
browser, container, audiology EHR, ENT system, hearing-aid dispensing system,
cochlear implant system, pharmacy system, payer portal, authorization platform,
inventory system, messaging platform, or production audiology/pharmacy system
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
        "NIDCD hearing/tinnitus/ear infection/sudden deafness/cochlear implant/balance, FDA hearing aid/OTC/device recall/MedWatch/drug recall, MedlinePlus hearing/drug/vertigo, DailyMed, RxNorm, CDC outpatient antibiotic stewardship, Medicare hearing, Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio sources",
        "Audiology pharmacy and otic medication workflows covering ototoxic medication history, medication reconciliation, tinnitus medication, vertigo medication, hearing-change escalation, antibiotic drops, steroid drops, cerumenolytics, analgesics, pediatric otitis media, and otitis externa",
        "ENT, dispensing, adverse-event, benefits, authorization, and recall workflows covering sinusitis handoffs, allergic rhinitis hearing symptoms, eustachian tube support, post-tympanostomy drops, cochlear implant medication safety, hearing aid supplies, battery storage, product expiry, adverse events, payer packets, prior authorization, and recall notices",
    ]
    state["batch_120"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_120"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 120 - Audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Audiology pharmacy workflows need medication, hearing-change, tinnitus,
  vertigo, ototoxicity, urgency, and clinician/pharmacist review receipts.
- Otic medication workflows need condition, age/caregiver, administration,
  antibiotic stewardship, follow-up, and reviewer receipts.
- ENT medication workflows need symptom, procedure, device, implanted-device,
  authorized-recipient, specialist-review, and message receipts.
- Hearing dispensing and adverse-event workflows need product, device, storage,
  expiry, severity, FDA reporting context, and reviewer receipts.
- Hearing benefit, authorization, and recall workflows need payer/source,
  product/service, clinical evidence, affected-patient match, financial consent,
  authorized recipient, opt-out, and notice receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDCD, FDA, DailyMed, RxNorm, MedlinePlus, CDC, Medicare, Medicaid,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, audiology EHR, ENT system, hearing-aid dispensing system, cochlear
  implant system, pharmacy system, payer portal, authorization platform,
  inventory system, messaging platform, or production audiology/pharmacy system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 120" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 120

Completed audiology pharmacy, otic medications, ENT medication support, hearing
benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit audiology pharmacy, otic, ENT, hearing dispensing, benefits,
authorization, adverse-event, and recall candidates:

- `audiologypharmacy.ototoxic_medication_history_packet`
- `audiologypharmacy.hearing_change_medication_escalation_packet`
- `oticpharmacy.otic_antibiotic_drop_counseling_packet`
- `oticpharmacy.pediatric_otitis_media_medication_packet`
- `entpharmacy.post_tympanostomy_drop_schedule_packet`
- `entpharmacy.cochlear_implant_medication_safety_packet`
- `hearingdispensing.otic_product_storage_expiry_packet`
- `hearingadverseevent.otic_drop_adverse_event_packet`
- `hearingauth.otic_medication_prior_authorization_packet`
- `hearingrecall.hearing_device_otic_drug_recall_notice_packet`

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
