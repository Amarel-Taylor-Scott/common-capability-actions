#!/usr/bin/env python3
"""Append Batch 129 rheumatology pharmacy, autoimmune medications, infusion/injection benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 129
SLICE = "rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("niams.rheumatoid_arthritis", "NIAMS Rheumatoid Arthritis", "https://www.niams.nih.gov/health-topics/rheumatoid-arthritis", "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "Official NIAMS context for rheumatoid arthritis."),
    ("niams.lupus", "NIAMS Lupus", "https://www.niams.nih.gov/health-topics/lupus", "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "Official NIAMS context for lupus."),
    ("niams.psoriatic_arthritis", "NIAMS Psoriatic Arthritis", "https://www.niams.nih.gov/health-topics/psoriatic-arthritis", "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "Official NIAMS context for psoriatic arthritis."),
    ("niams.ankylosing_spondylitis", "NIAMS Ankylosing Spondylitis", "https://www.niams.nih.gov/health-topics/ankylosing-spondylitis", "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "Official NIAMS context for ankylosing spondylitis."),
    ("medlineplus.rheumatoid_arthritis", "MedlinePlus Rheumatoid Arthritis", "https://medlineplus.gov/rheumatoidarthritis.html", "National Library of Medicine", "Official MedlinePlus rheumatoid arthritis context."),
    ("medlineplus.lupus", "MedlinePlus Lupus", "https://medlineplus.gov/lupus.html", "National Library of Medicine", "Official MedlinePlus lupus context."),
    ("medlineplus.psoriatic_arthritis", "MedlinePlus Psoriatic Arthritis", "https://medlineplus.gov/psoriaticarthritis.html", "National Library of Medicine", "Official MedlinePlus psoriatic arthritis context."),
    ("medlineplus.ankylosing_spondylitis", "MedlinePlus Ankylosing Spondylitis", "https://medlineplus.gov/ankylosingspondylitis.html", "National Library of Medicine", "Official MedlinePlus ankylosing spondylitis context."),
    ("medlineplus.methotrexate", "MedlinePlus Methotrexate", "https://medlineplus.gov/druginfo/meds/a682019.html", "National Library of Medicine", "Official MedlinePlus methotrexate drug information."),
    ("medlineplus.hydroxychloroquine", "MedlinePlus Hydroxychloroquine", "https://medlineplus.gov/druginfo/meds/a601240.html", "National Library of Medicine", "Official MedlinePlus hydroxychloroquine drug information."),
    ("medlineplus.adalimumab", "MedlinePlus Adalimumab Injection", "https://medlineplus.gov/druginfo/meds/a603010.html", "National Library of Medicine", "Official MedlinePlus adalimumab injection drug information."),
    ("medlineplus.etanercept", "MedlinePlus Etanercept Injection", "https://medlineplus.gov/druginfo/meds/a602013.html", "National Library of Medicine", "Official MedlinePlus etanercept injection drug information."),
    ("medlineplus.infliximab", "MedlinePlus Infliximab Injection", "https://medlineplus.gov/druginfo/meds/a604023.html", "National Library of Medicine", "Official MedlinePlus infliximab drug information."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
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
        "deterministic_first_path": str(spec.get("det", "collect_rheumatology_autoimmune_medication_infusion_injection_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_rheumatology_autoimmune_medication_infusion_injection_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_rheumatology_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_rheumatology_condition_medication_infusion_injection_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_rheumatology_condition_medication_infusion_injection_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_rheumatology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_rheumatology_autoimmune_medication_infusion_injection_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_rheumatology_autoimmune_medication_infusion_injection_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_rheumatology_medication_infusion_injection_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_rheumatology_medication_infusion_injection_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_rheumatology_condition_medication_infusion_injection_benefit_authorization_recall_ref",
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
    {"id": "rheumatologypharmacy.rheumatoid_arthritis_medication_history_packet", "name": "Rheumatoid Arthritis Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niams.rheumatoid_arthritis", "medlineplus.rheumatoid_arthritis", "hhs.hipaa_privacy_rule"], "one": "Prepare RA medication-history packets with DMARD/biologic scope, flare caveat, rheumatology/pharmacist review, and receipt.", "problem": "Agents need RA condition and medication receipts before routing rheumatology pharmacy workflows.", "receipts": ["patient_ref", "rheumatoid_arthritis_ref", "medication_scope", "review_status", "decision"]},
    {"id": "rheumatologypharmacy.autoimmune_medication_reconciliation_packet", "name": "Autoimmune Medication Reconciliation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niams.lupus", "niams.rheumatoid_arthritis", "dailymed.labels"], "one": "Reconcile autoimmune medications with diagnosis/source scope, immunosuppression caveat, monitoring context, and receipt.", "problem": "Agents need autoimmune diagnosis, medication, and reviewer receipts before routing reconciliation tasks.", "receipts": ["patient_ref", "autoimmune_condition_ref", "medication_scope", "review_status", "decision"]},
    {"id": "rheumatologypharmacy.dmard_laboratory_monitoring_packet", "name": "DMARD Laboratory Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.methotrexate", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Track DMARD lab monitoring with drug/source scope, liver/blood-count caveat, due-date context, and pharmacist review receipt.", "problem": "Agents need DMARD, lab, due-date, and reviewer receipts before routing monitoring follow-up.", "receipts": ["patient_ref", "dmard_ref", "lab_scope", "review_status", "decision"]},
    {"id": "autoimmunepharmacy.methotrexate_weekly_dose_safety_packet", "name": "Methotrexate Weekly Dose Safety Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.methotrexate", "fda.medwatch", "twilio.messaging_compliance"], "one": "Route methotrexate weekly-dose safety packets with dose/source scope, daily-dose hazard caveat, authorized message, and receipt.", "problem": "Agents need methotrexate dose-frequency and safety receipts before medication reminders or escalation.", "receipts": ["patient_ref", "methotrexate_ref", "dose_scope", "message_status", "decision"]},
    {"id": "autoimmunepharmacy.hydroxychloroquine_eye_monitoring_packet", "name": "Hydroxychloroquine Eye Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.hydroxychloroquine", "niams.lupus", "hhs.hipaa_privacy_rule"], "one": "Track hydroxychloroquine eye-monitoring packets with drug/source scope, retinal-risk caveat, specialist handoff, and receipt.", "problem": "Agents need drug, indication, eye-monitoring, and handoff receipts before routing hydroxychloroquine follow-up.", "receipts": ["patient_ref", "hydroxychloroquine_ref", "eye_monitoring_scope", "handoff_status", "decision"]},
    {"id": "autoimmunepharmacy.lupus_flare_medication_handoff_packet", "name": "Lupus Flare Medication Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["niams.lupus", "medlineplus.lupus", "twilio.messaging_compliance"], "one": "Prepare lupus flare medication handoffs with symptom/source scope, organ-involvement caveat, urgent boundary, and receipt.", "problem": "Agents need lupus flare, medication, urgency, and care-team receipts before routing flare support.", "receipts": ["patient_ref", "lupus_flare_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "autoimmunepharmacy.biologic_infection_risk_screen_packet", "name": "Biologic Infection Risk Screen Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.adalimumab", "medlineplus.infliximab", "fda.medwatch"], "one": "Screen biologic infection risk with drug/source scope, immunosuppression caveat, vaccination/TB context, and review receipt.", "problem": "Agents need biologic, infection-risk, vaccine/TB, and reviewer receipts before routing biologic support.", "receipts": ["patient_ref", "biologic_ref", "infection_risk_scope", "review_status", "decision"]},
    {"id": "autoimmunepharmacy.vaccine_immunosuppression_handoff_packet", "name": "Vaccine Immunosuppression Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.methotrexate", "medlineplus.adalimumab", "hhs.hipaa_privacy_rule"], "one": "Prepare vaccine/immunosuppression handoffs with medication/source scope, live-vaccine caveat, clinician recipient, and receipt.", "problem": "Agents need immunosuppression and vaccine-boundary receipts before routing vaccine handoffs.", "receipts": ["patient_ref", "immunosuppression_ref", "vaccine_scope", "handoff_status", "decision"]},
    {"id": "rheumatoidpharmacy.ra_treat_to_target_followup_packet", "name": "RA Treat-To-Target Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niams.rheumatoid_arthritis", "medlineplus.rheumatoid_arthritis", "hhs.hipaa_privacy_rule"], "one": "Coordinate RA treat-to-target follow-up with disease-activity/source scope, medication caveat, care-team recipient, and receipt.", "problem": "Agents need RA activity and care-team receipts before routing follow-up tasks.", "receipts": ["patient_ref", "ra_activity_ref", "followup_scope", "handoff_status", "decision"]},
    {"id": "psoriaticpharmacy.psoriatic_arthritis_biologic_adherence_packet", "name": "Psoriatic Arthritis Biologic Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["niams.psoriatic_arthritis", "medlineplus.adalimumab", "twilio.messaging_compliance"], "one": "Route psoriatic arthritis biologic adherence with product/source scope, injection schedule caveat, authorized message, and receipt.", "problem": "Agents need disease, biologic, schedule, and message receipts before biologic adherence outreach.", "receipts": ["patient_ref", "psoriatic_arthritis_ref", "biologic_scope", "message_status", "decision"]},
    {"id": "spondyloarthritispharmacy.ankylosing_spondylitis_biologic_handoff_packet", "name": "Ankylosing Spondylitis Biologic Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niams.ankylosing_spondylitis", "medlineplus.etanercept", "hhs.hipaa_privacy_rule"], "one": "Prepare ankylosing spondylitis biologic handoffs with disease/source scope, injection caveat, care-team recipient, and receipt.", "problem": "Agents need spondyloarthritis, biologic, and recipient receipts before routing biologic support.", "receipts": ["patient_ref", "ankylosing_spondylitis_ref", "biologic_scope", "handoff_status", "decision"]},
    {"id": "rheumatologyinfusion.infliximab_infusion_handoff_packet", "name": "Infliximab Infusion Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medlineplus.infliximab", "medicare.infusion_pumps", "hhs.hipaa_privacy_rule"], "one": "Prepare infliximab infusion handoffs with drug/source scope, infusion schedule caveat, site-of-care recipient, and receipt.", "problem": "Agents need infliximab, schedule, site-of-care, and recipient receipts before routing infusion handoffs.", "receipts": ["patient_ref", "infliximab_ref", "infusion_scope", "handoff_status", "decision"]},
    {"id": "rheumatologyinfusion.infusion_reaction_escalation_packet", "name": "Rheumatology Infusion Reaction Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.infliximab", "fda.medwatch", "twilio.messaging_compliance"], "one": "Escalate rheumatology infusion reactions with symptom/source scope, severity caveat, authorized recipient, and receipt.", "problem": "Agents need infusion-reaction, severity, drug, and recipient receipts before routing urgent follow-up.", "receipts": ["patient_ref", "infusion_reaction_ref", "severity_scope", "escalation_status", "decision"]},
    {"id": "rheumatologyinjection.adalimumab_injection_training_packet", "name": "Adalimumab Injection Training Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.adalimumab", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Coordinate adalimumab injection training with product/source scope, injection-site caveat, caregiver boundary, and receipt.", "problem": "Agents need product, training, injection-site, and caregiver receipts before routing injection starts.", "receipts": ["patient_ref", "adalimumab_ref", "training_scope", "caregiver_status", "decision"]},
    {"id": "rheumatologyinjection.etanercept_injection_storage_packet", "name": "Etanercept Injection Storage Packet", "cat": "security_compliance", "score": 48, "sources": ["medlineplus.etanercept", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Check etanercept injection storage with product/source scope, cold-chain caveat, quarantine owner, and receipt.", "problem": "Agents need biologic storage and quarantine receipts before routing injection dispensing follow-up.", "receipts": ["clinic_ref", "etanercept_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "rheumatologydispensing.dmard_dispense_education_packet", "name": "DMARD Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.methotrexate", "medlineplus.hydroxychloroquine", "fda.medication_guides"], "one": "Track DMARD dispensing with product/source scope, monitoring education, Medication Guide boundary, and receipt.", "problem": "Agents need product and education receipts before routing DMARD dispense workflows.", "receipts": ["patient_ref", "dmard_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "rheumatologydispensing.biologic_cold_chain_packet", "name": "Rheumatology Biologic Cold Chain Packet", "cat": "security_compliance", "score": 49, "sources": ["medlineplus.adalimumab", "medlineplus.etanercept", "hhs.hipaa_security_rule"], "one": "Check rheumatology biologic cold-chain packets with product/source scope, temperature caveat, delivery status, and receipt.", "problem": "Agents need cold-chain, product, and delivery receipts before closing biologic dispensing tasks.", "receipts": ["patient_ref", "biologic_ref", "cold_chain_scope", "delivery_status", "decision"]},
    {"id": "rheumatologybenefits.infliximab_infusion_benefit_packet", "name": "Infliximab Infusion Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.infliximab", "medicare.infusion_pumps", "cms.ehb"], "one": "Prepare infliximab infusion benefit packets with drug/source scope, site-of-care caveat, payer status, and receipt.", "problem": "Agents need drug, infusion, site-of-care, and payer receipts before explaining infusion benefits.", "receipts": ["patient_ref", "benefit_ref", "infusion_scope", "coverage_status", "decision"]},
    {"id": "rheumatologybenefits.biologic_injection_benefit_packet", "name": "Biologic Injection Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.adalimumab", "medlineplus.etanercept", "cms.ehb"], "one": "Prepare biologic injection benefit packets with product/source scope, pharmacy-versus-medical benefit caveat, payer status, and receipt.", "problem": "Agents need biologic product, benefit channel, and payer receipts before routing injection benefit support.", "receipts": ["patient_ref", "benefit_ref", "biologic_scope", "coverage_status", "decision"]},
    {"id": "rheumatologyauth.methotrexate_prior_authorization_packet", "name": "Methotrexate Prior Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medlineplus.methotrexate", "dailymed.labels"], "one": "Prepare methotrexate prior-authorizations with diagnosis/source scope, monitoring evidence, payer caveat, and receipt.", "problem": "Agents need medication, diagnosis, evidence, and payer receipts before routing methotrexate authorizations.", "receipts": ["patient_ref", "authorization_ref", "methotrexate_scope", "evidence_status", "decision"]},
    {"id": "rheumatologyauth.biologic_prior_authorization_packet", "name": "Rheumatology Biologic Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "medlineplus.adalimumab", "niams.rheumatoid_arthritis"], "one": "Prepare rheumatology biologic prior authorizations with disease/source scope, prior DMARD evidence, payer caveat, and receipt.", "problem": "Agents need disease, biologic, prior therapy, and payer receipts before routing biologic authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "biologic_scope", "evidence_status", "decision"]},
    {"id": "rheumatologyauth.infusion_site_of_care_authorization_packet", "name": "Infusion Site-Of-Care Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.infusion_pumps", "medlineplus.infliximab"], "one": "Prepare infusion site-of-care authorizations with drug/source scope, site evidence, payer caveat, and receipt.", "problem": "Agents need infusion drug, site-of-care, evidence, and payer receipts before routing site authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "site_of_care_scope", "evidence_status", "decision"]},
    {"id": "rheumatologyadverseevent.dmard_biologic_adverse_event_packet", "name": "DMARD Biologic Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.methotrexate", "medlineplus.adalimumab"], "one": "Route DMARD/biologic adverse events with product/source scope, immunosuppression severity caveat, FDA context, and receipt.", "problem": "Agents need DMARD/biologic product, symptom, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "dmard_biologic_ref", "event_scope", "review_status", "decision"]},
    {"id": "rheumatologyadverseevent.hydroxychloroquine_vision_event_packet", "name": "Hydroxychloroquine Vision Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.hydroxychloroquine", "fda.medwatch", "hhs.hipaa_privacy_rule"], "one": "Route hydroxychloroquine vision events with symptom/source scope, retinal-risk caveat, ophthalmology recipient, and receipt.", "problem": "Agents need vision-symptom, drug, and specialist-review receipts before routing hydroxychloroquine safety follow-up.", "receipts": ["patient_ref", "hydroxychloroquine_ref", "vision_event_scope", "review_status", "decision"]},
    {"id": "rheumatologyrecall.autoimmune_drug_device_recall_notice_packet", "name": "Autoimmune Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare autoimmune drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending rheumatology recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "RA medication history, autoimmune medication reconciliation, DMARD lab monitoring, methotrexate weekly-dose safety, hydroxychloroquine eye monitoring, lupus flare handoff, biologic infection screen, vaccine immunosuppression handoff, treat-to-target follow-up, or biologic adherence completed without patient/source scope, diagnosis caveat, medication boundary, rheumatology/pharmacist review, and receipt", "url": URLS["niams.rheumatoid_arthritis"], "reason": "Rheumatology medication workflows can affect immunosuppression, pregnancy risk, infection risk, lab monitoring, flare escalation, vision safety, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use RA medication history, autoimmune reconciliation, DMARD monitoring, methotrexate safety, hydroxychloroquine eye monitoring, lupus flare, biologic infection, vaccine handoff, treat-to-target, and biologic adherence packets."},
    {"item": "Infliximab infusion handoff, infusion reaction escalation, adalimumab training, etanercept storage, biologic cold chain, or infusion benefit workflow completed without drug/product/source scope, site-of-care or injection caveat, storage boundary, supplier status, reviewer, and receipt", "url": URLS["medlineplus.infliximab"], "reason": "Rheumatology infusion and injection workflows combine biologics, cold chain, injection education, infusion reactions, site of care, supplier coverage, and safety boundaries.", "risk": "unsafe", "safe_alternative": "Use infliximab infusion handoff, infusion reaction escalation, injection training, injection storage, biologic cold-chain, and infusion benefit packets."},
    {"item": "DMARD dispensing, biologic injection benefit, methotrexate authorization, biologic authorization, or infusion site-of-care authorization completed without drug/source scope, diagnosis context, prior therapy evidence, payer context, financial consent, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Rheumatology dispensing, benefit, and authorization workflows vary by drug, diagnosis, prior therapy, benefit channel, infusion site, payer, and monitoring evidence.", "risk": "financial", "safe_alternative": "Use DMARD dispense education, biologic benefit, methotrexate authorization, biologic authorization, and infusion site-of-care authorization packets."},
    {"item": "DMARD adverse event, biologic adverse event, hydroxychloroquine vision event, injection reaction, infusion reaction, autoimmune drug recall, or device recall completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "Rheumatology adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use DMARD/biologic adverse-event, hydroxychloroquine vision-event, infusion-reaction, and autoimmune drug/device recall notice packets."},
    {"item": "Patient messages about flare symptoms, infection symptoms, methotrexate dosing, biologic injection, infusion reactions, vision symptoms, pregnancy risk, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Autoimmune symptoms, immunosuppression, pregnancy risk, and biologic workflows can be urgent and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts."},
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
    marker = "## Batch 129 - Rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIAMS rheumatoid arthritis, lupus, psoriatic arthritis, and ankylosing spondylitis; MedlinePlus rheumatoid arthritis, lupus, psoriatic arthritis, ankylosing spondylitis, methotrexate, hydroxychloroquine, adalimumab, etanercept, infliximab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices and medical-device recalls; Medicare infusion pump coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["rheumatology autoimmune medication reconciliation DMARD monitoring flare and biologic safety workflow", "rheumatology infusion injection cold-chain training and reaction escalation workflow", "rheumatology benefit biologic prior authorization and site-of-care workflow", "rheumatology adverse-event vision-event and recall notification workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["methotrexate weekly dose safety endpoint", "hydroxychloroquine eye monitoring endpoint", "biologic infection risk screen endpoint", "rheumatology biologic prior authorization endpoint", "autoimmune drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["rheumatology pharmacy review worker", "DMARD lab monitoring worker", "biologic cold chain worker", "rheumatology authorization worker", "rheumatology adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["rheumatoid arthritis medication reviewer", "lupus medication reviewer", "biologic infection risk reviewer", "rheumatology prior authorization reviewer", "autoimmune recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["rheumatology pharmacy MCP tool", "autoimmune medication MCP tool", "rheumatology infusion injection MCP tool", "rheumatology authorization MCP tool", "autoimmune recall notice MCP tool"])
    write_json(ROOT / "catalog" / "rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.rheumatology_pharmacy_autoimmune_infusion_injection_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Rheumatology Pharmacy, Autoimmune Medications, Infusion And Injection Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 129 completed: `{NOW}`

This slice adds RA medication history, autoimmune medication reconciliation,
DMARD lab monitoring, methotrexate weekly-dose safety, hydroxychloroquine eye
monitoring, lupus flare handoffs, biologic infection-risk screens, vaccine and
immunosuppression handoffs, RA treat-to-target follow-up, psoriatic arthritis
biologic adherence, ankylosing spondylitis biologic handoffs, infliximab
infusion handoffs, infusion reaction escalation, adalimumab injection training,
etanercept storage, DMARD dispensing education, biologic cold-chain checks,
infliximab infusion benefits, biologic injection benefits, methotrexate,
biologic and site-of-care authorizations, DMARD/biologic adverse events,
hydroxychloroquine vision events, and autoimmune drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Rheumatology medication workflows need patient, diagnosis, medication,
  immunosuppression, lab, flare, pregnancy, infection-risk, eye-monitoring, and
  rheumatology/pharmacist-review receipts.
- Infusion and injection workflows need biologic product, site-of-care,
  injection training, cold-chain, storage, infusion reaction, supplier, and
  reviewer receipts.
- Rheumatology benefit and authorization workflows need payer/source, diagnosis,
  prior DMARD evidence, benefit channel, site-of-care, product, and
  financial-consent receipts.
- Rheumatology adverse-event and recall workflows need FDA source, product or
  device, affected-patient match, severity, authorized-recipient, opt-out, and
  clinician/pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIAMS, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, rheumatology EHR, pharmacy system, infusion platform,
  injection training system, payer portal, authorization platform, inventory
  system, messaging platform, or production rheumatology-care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any rheumatology pharmacy, autoimmune
  medication, infusion, injection, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 129 Expansion"
    text = path.read_text() if path.exists() else "# Rheumatology Pharmacy / Autoimmune / Infusion / Injection / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Rheumatology pharmacy: RA medication history, autoimmune medication
  reconciliation, DMARD monitoring, methotrexate safety, hydroxychloroquine eye
  monitoring, lupus flare handoffs, biologic infection-risk screens, vaccine
  handoffs, treat-to-target follow-up, and biologic adherence.
- Infusion and injection operations: infliximab handoffs, infusion reaction
  escalation, adalimumab injection training, etanercept storage, biologic
  cold-chain, and DMARD dispensing education.
- Benefits, authorization, adverse event, and recall: infusion benefits,
  biologic injection benefits, methotrexate authorization, biologic
  authorization, site-of-care authorization, DMARD/biologic events,
  hydroxychloroquine vision events, and recall notices.

Representative Batch 129 action IDs:

{action_ids}

Primary Batch 129 report:

```text
/home/username/code_projects/common-capability-actions/reports/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 129 added rheumatology pharmacy, autoimmune medication, infusion and
injection benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include RA medication history, autoimmune
medication reconciliation, DMARD lab monitoring, methotrexate weekly-dose
safety, hydroxychloroquine eye monitoring, lupus flare handoffs, biologic
infection-risk screens, vaccine/immunosuppression handoffs, RA treat-to-target
follow-up, psoriatic arthritis biologic adherence, ankylosing spondylitis
biologic handoffs, infliximab infusion handoffs, infusion reaction escalation,
adalimumab training, etanercept storage, DMARD dispensing, biologic cold-chain,
infliximab and injection benefits, methotrexate/biologic/site-of-care
authorizations, DMARD/biologic adverse events, hydroxychloroquine vision events,
and autoimmune drug/device recall notices.

Strategic finding:

Teleon should treat rheumatology pharmacy and biologic support as patient,
diagnosis, medication, immunosuppression, lab, flare, infusion, injection,
cold-chain, benefit, authorization, adverse-event, recall, authorized-recipient,
and clinician/pharmacist-review receipt work. Agents need source, product,
diagnosis, payer, reviewer, urgency, storage, site-of-care, and message receipts
before summarizing, messaging, authorizing, dispensing, notifying, or closing
these workflows.

No packages were installed. No NIAMS, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, rheumatology EHR, pharmacy system, infusion platform, injection
training system, payer portal, authorization platform, inventory system,
messaging platform, or production rheumatology-care system was used by this
batch.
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
        "NIAMS rheumatoid arthritis, lupus, psoriatic arthritis and ankylosing spondylitis; MedlinePlus rheumatoid arthritis, lupus, psoriatic arthritis, ankylosing spondylitis, methotrexate, hydroxychloroquine, adalimumab, etanercept, infliximab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices and device recalls; Medicare infusion pump coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Rheumatology pharmacy workflows covering medication history, autoimmune reconciliation, DMARD monitoring, methotrexate weekly dosing, hydroxychloroquine eye monitoring, lupus flares, biologic infection risk, vaccine handoffs, RA follow-up, psoriatic arthritis adherence, and ankylosing spondylitis biologic handoffs",
        "Rheumatology infusion, injection, dispensing, benefit, authorization, adverse-event, and recall workflows covering infliximab handoffs, infusion reactions, injection training, etanercept storage, DMARD education, biologic cold chain, benefits, prior authorization, site-of-care authorization, adverse events, and recall notices",
    ]
    state["batch_129"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_129"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 129 - Rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Rheumatology medication workflows need patient, diagnosis, medication,
  immunosuppression, lab, flare, pregnancy, infection-risk, eye-monitoring, and
  rheumatology/pharmacist-review receipts.
- Infusion and injection workflows need biologic product, site-of-care,
  injection training, cold-chain, storage, infusion reaction, supplier, and
  reviewer receipts.
- Rheumatology benefit and authorization workflows need payer/source, diagnosis,
  prior DMARD evidence, benefit channel, site-of-care, product, and
  financial-consent receipts.
- Rheumatology adverse-event and recall workflows need FDA source, product or
  device, affected-patient match, severity, authorized-recipient, opt-out, and
  clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIAMS, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container,
  rheumatology EHR, pharmacy system, infusion platform, injection training
  system, payer portal, authorization platform, inventory system, messaging
  platform, or production rheumatology-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 129" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 129

Completed rheumatology pharmacy, autoimmune medications, infusion and injection
benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit rheumatology pharmacy, autoimmune medication, infusion/injection
benefit, authorization, dispensing, adverse-event, and recall candidates:

- `rheumatologypharmacy.rheumatoid_arthritis_medication_history_packet`
- `rheumatologypharmacy.dmard_laboratory_monitoring_packet`
- `autoimmunepharmacy.methotrexate_weekly_dose_safety_packet`
- `autoimmunepharmacy.hydroxychloroquine_eye_monitoring_packet`
- `autoimmunepharmacy.lupus_flare_medication_handoff_packet`
- `autoimmunepharmacy.biologic_infection_risk_screen_packet`
- `rheumatologyinfusion.infliximab_infusion_handoff_packet`
- `rheumatologyinfusion.infusion_reaction_escalation_packet`
- `rheumatologyauth.biologic_prior_authorization_packet`
- `rheumatologyrecall.autoimmune_drug_device_recall_notice_packet`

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
