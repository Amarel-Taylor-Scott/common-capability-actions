#!/usr/bin/env python3
"""Append Batch 130 dermatology pharmacy, psoriasis/acne, biologic/light-therapy benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 130
SLICE = "dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("niams.psoriasis", "NIAMS Psoriasis", "https://www.niams.nih.gov/health-topics/psoriasis", "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "Official NIAMS context for psoriasis."),
    ("niams.acne", "NIAMS Acne", "https://www.niams.nih.gov/health-topics/acne", "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "Official NIAMS context for acne."),
    ("medlineplus.psoriasis", "MedlinePlus Psoriasis", "https://medlineplus.gov/psoriasis.html", "National Library of Medicine", "Official MedlinePlus psoriasis context."),
    ("medlineplus.acne", "MedlinePlus Acne", "https://medlineplus.gov/acne.html", "National Library of Medicine", "Official MedlinePlus acne context."),
    ("medlineplus.isotretinoin", "MedlinePlus Isotretinoin", "https://medlineplus.gov/druginfo/meds/a681043.html", "National Library of Medicine", "Official MedlinePlus isotretinoin drug information."),
    ("medlineplus.tretinoin_topical", "MedlinePlus Tretinoin Topical", "https://medlineplus.gov/druginfo/meds/a682437.html", "National Library of Medicine", "Official MedlinePlus topical tretinoin drug information."),
    ("medlineplus.clindamycin_benzoyl_peroxide", "MedlinePlus Clindamycin And Benzoyl Peroxide Topical", "https://medlineplus.gov/druginfo/meds/a603021.html", "National Library of Medicine", "Official MedlinePlus clindamycin and benzoyl peroxide topical drug information."),
    ("medlineplus.calcipotriene", "MedlinePlus Calcipotriene Topical", "https://medlineplus.gov/druginfo/meds/a608018.html", "National Library of Medicine", "Official MedlinePlus calcipotriene topical drug information."),
    ("medlineplus.adalimumab", "MedlinePlus Adalimumab Injection", "https://medlineplus.gov/druginfo/meds/a603010.html", "National Library of Medicine", "Official MedlinePlus adalimumab injection drug information."),
    ("medlineplus.secukinumab", "MedlinePlus Secukinumab Injection", "https://medlineplus.gov/druginfo/meds/a615011.html", "National Library of Medicine", "Official MedlinePlus secukinumab injection drug information."),
    ("medlineplus.ustekinumab", "MedlinePlus Ustekinumab Injection", "https://medlineplus.gov/druginfo/meds/a611013.html", "National Library of Medicine", "Official MedlinePlus ustekinumab injection drug information."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.rems", "FDA Risk Evaluation And Mitigation Strategies", "https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm", "FDA", "Official FDA REMS lookup and program context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.home_use_devices", "FDA Home Use Devices", "https://www.fda.gov/medical-devices/home-use-devices", "FDA", "Official FDA context for home-use medical devices."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_dermatology_psoriasis_acne_biologic_light_therapy_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_dermatology_psoriasis_acne_biologic_light_therapy_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_dermatology_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_dermatology_condition_medication_biologic_light_therapy_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_dermatology_condition_medication_biologic_light_therapy_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_dermatology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_dermatology_psoriasis_acne_biologic_light_therapy_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_dermatology_psoriasis_acne_biologic_light_therapy_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_dermatology_medication_biologic_light_therapy_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_dermatology_medication_biologic_light_therapy_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_dermatology_condition_medication_biologic_light_therapy_benefit_authorization_recall_ref",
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
    {"id": "dermatologypharmacy.psoriasis_medication_history_packet", "name": "Psoriasis Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niams.psoriasis", "medlineplus.psoriasis", "hhs.hipaa_privacy_rule"], "one": "Prepare psoriasis medication-history packets with topical/systemic/biologic scope, severity caveat, dermatology/pharmacist review, and receipt.", "problem": "Agents need psoriasis condition and medication receipts before routing dermatology pharmacy workflows.", "receipts": ["patient_ref", "psoriasis_ref", "medication_scope", "review_status", "decision"]},
    {"id": "dermatologypharmacy.acne_medication_history_packet", "name": "Acne Medication History Packet", "cat": "healthcare_admin", "score": 49, "sources": ["niams.acne", "medlineplus.acne", "hhs.hipaa_privacy_rule"], "one": "Prepare acne medication-history packets with topical/oral/isotretinoin scope, pregnancy-risk caveat, reviewer, and receipt.", "problem": "Agents need acne severity, medication, and safety receipts before routing acne treatment support.", "receipts": ["patient_ref", "acne_ref", "medication_scope", "review_status", "decision"]},
    {"id": "psoriasispharmacy.topical_steroid_counseling_packet", "name": "Topical Steroid Counseling Packet", "cat": "healthcare_admin", "score": 48, "sources": ["niams.psoriasis", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare topical steroid counseling with site/source scope, potency caveat, duration boundary, and receipt.", "problem": "Agents need site, potency, duration, and education receipts before routing topical steroid support.", "receipts": ["patient_ref", "topical_steroid_ref", "site_scope", "education_status", "decision"]},
    {"id": "psoriasispharmacy.calcipotriene_dispense_monitoring_packet", "name": "Calcipotriene Dispense Monitoring Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.calcipotriene", "niams.psoriasis", "dailymed.labels"], "one": "Track calcipotriene dispensing with product/source scope, site and dose caveat, pharmacist review, and receipt.", "problem": "Agents need calcipotriene product and education receipts before routing psoriasis topical follow-up.", "receipts": ["patient_ref", "calcipotriene_ref", "dispense_scope", "review_status", "decision"]},
    {"id": "psoriasispharmacy.psoriasis_biologic_adherence_packet", "name": "Psoriasis Biologic Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.adalimumab", "medlineplus.secukinumab", "twilio.messaging_compliance"], "one": "Route psoriasis biologic adherence packets with product/source scope, injection schedule caveat, authorized message, and receipt.", "problem": "Agents need biologic product, schedule, and message receipts before psoriasis adherence outreach.", "receipts": ["patient_ref", "psoriasis_biologic_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "psoriasispharmacy.psoriasis_flare_handoff_packet", "name": "Psoriasis Flare Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niams.psoriasis", "medlineplus.psoriasis", "hhs.hipaa_privacy_rule"], "one": "Prepare psoriasis flare handoffs with symptom/source scope, infection or joint-symptom caveat, care-team recipient, and receipt.", "problem": "Agents need flare, symptom, medication, and care-team receipts before routing psoriasis follow-up.", "receipts": ["patient_ref", "psoriasis_flare_ref", "symptom_scope", "handoff_status", "decision"]},
    {"id": "acnepharmacy.topical_retinoid_start_packet", "name": "Topical Retinoid Start Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.tretinoin_topical", "niams.acne", "dailymed.labels"], "one": "Coordinate topical retinoid starts with product/source scope, irritation and sun-sensitivity caveat, education status, and receipt.", "problem": "Agents need topical retinoid product and education receipts before routing acne starts.", "receipts": ["patient_ref", "topical_retinoid_ref", "education_scope", "review_status", "decision"]},
    {"id": "acnepharmacy.clindamycin_benzoyl_peroxide_packet", "name": "Clindamycin Benzoyl Peroxide Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.clindamycin_benzoyl_peroxide", "niams.acne", "dailymed.labels"], "one": "Prepare clindamycin/benzoyl peroxide packets with product/source scope, irritation and bleaching caveat, adherence context, and receipt.", "problem": "Agents need topical antibiotic/benzoyl peroxide education receipts before acne medication follow-up.", "receipts": ["patient_ref", "combo_topical_ref", "education_scope", "adherence_status", "decision"]},
    {"id": "acnepharmacy.isotretinoin_rems_readiness_packet", "name": "Isotretinoin REMS Readiness Packet", "cat": "legal_ops", "score": 50, "sources": ["medlineplus.isotretinoin", "fda.rems", "hhs.hipaa_privacy_rule"], "one": "Prepare isotretinoin REMS readiness packets with patient/source scope, pregnancy-prevention caveat, REMS status, and receipt.", "problem": "Agents need isotretinoin REMS, consent, and reviewer receipts before routing restricted acne medication workflows.", "receipts": ["patient_ref", "isotretinoin_ref", "rems_scope", "review_status", "decision"]},
    {"id": "acnepharmacy.isotretinoin_lab_monitoring_packet", "name": "Isotretinoin Lab Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.isotretinoin", "dailymed.labels", "fda.medwatch"], "one": "Track isotretinoin lab monitoring with drug/source scope, pregnancy and lipid/liver caveat, due-date context, and receipt.", "problem": "Agents need isotretinoin lab and safety receipts before routing monitoring follow-up.", "receipts": ["patient_ref", "isotretinoin_ref", "lab_scope", "review_status", "decision"]},
    {"id": "acnepharmacy.acne_antibiotic_stewardship_packet", "name": "Acne Antibiotic Stewardship Packet", "cat": "human_approval_review", "score": 48, "sources": ["niams.acne", "medlineplus.drug_information", "dailymed.labels"], "one": "Review acne antibiotic stewardship with product/source scope, duration caveat, topical combination context, and receipt.", "problem": "Agents need duration, drug, and reviewer receipts before routing acne antibiotic follow-up.", "receipts": ["patient_ref", "acne_antibiotic_ref", "duration_scope", "review_status", "decision"]},
    {"id": "dermatologybiologic.adalimumab_psoriasis_handoff_packet", "name": "Adalimumab Psoriasis Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.adalimumab", "niams.psoriasis", "hhs.hipaa_privacy_rule"], "one": "Prepare adalimumab psoriasis handoffs with drug/source scope, infection-risk caveat, care-team recipient, and receipt.", "problem": "Agents need biologic, diagnosis, risk, and recipient receipts before routing psoriasis biologic support.", "receipts": ["patient_ref", "adalimumab_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "dermatologybiologic.secukinumab_injection_handoff_packet", "name": "Secukinumab Injection Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.secukinumab", "niams.psoriasis", "hhs.hipaa_privacy_rule"], "one": "Prepare secukinumab injection handoffs with product/source scope, infection and injection caveat, care-team recipient, and receipt.", "problem": "Agents need biologic product, injection, and reviewer receipts before routing secukinumab starts.", "receipts": ["patient_ref", "secukinumab_ref", "injection_scope", "handoff_status", "decision"]},
    {"id": "dermatologybiologic.ustekinumab_infusion_injection_handoff_packet", "name": "Ustekinumab Infusion Injection Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.ustekinumab", "niams.psoriasis", "hhs.hipaa_privacy_rule"], "one": "Prepare ustekinumab infusion/injection handoffs with product/source scope, schedule caveat, site-of-care recipient, and receipt.", "problem": "Agents need ustekinumab, route, schedule, and site-of-care receipts before routing biologic handoffs.", "receipts": ["patient_ref", "ustekinumab_ref", "route_scope", "handoff_status", "decision"]},
    {"id": "dermatologybiologic.biologic_infection_risk_screen_packet", "name": "Dermatology Biologic Infection Risk Screen Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.adalimumab", "medlineplus.secukinumab", "fda.medwatch"], "one": "Screen dermatology biologic infection risk with product/source scope, immunosuppression caveat, vaccination/TB context, and receipt.", "problem": "Agents need biologic, infection-risk, vaccine/TB, and reviewer receipts before biologic support.", "receipts": ["patient_ref", "dermatology_biologic_ref", "infection_risk_scope", "review_status", "decision"]},
    {"id": "lighttherapy.phototherapy_referral_packet", "name": "Phototherapy Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["niams.psoriasis", "medlineplus.psoriasis", "hhs.hipaa_privacy_rule"], "one": "Prepare phototherapy referrals with diagnosis/source scope, photosensitivity and medication caveat, clinic recipient, and receipt.", "problem": "Agents need diagnosis, medication, photosensitivity, and recipient receipts before routing light-therapy support.", "receipts": ["patient_ref", "phototherapy_ref", "referral_scope", "handoff_status", "decision"]},
    {"id": "lighttherapy.home_uvb_device_training_packet", "name": "Home UVB Device Training Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.home_use_devices", "fda.medical_devices", "niams.psoriasis"], "one": "Coordinate home UVB device training with device/source scope, burn-risk caveat, caregiver boundary, and receipt.", "problem": "Agents need device, training, and safety receipts before routing home phototherapy workflows.", "receipts": ["patient_ref", "home_uvb_ref", "training_scope", "safety_status", "decision"]},
    {"id": "dermatologydispensing.topical_medication_dispense_education_packet", "name": "Topical Medication Dispense Education Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.calcipotriene", "medlineplus.tretinoin_topical", "fda.medication_guides"], "one": "Track topical dermatology dispensing with product/source scope, site and application education, and receipt.", "problem": "Agents need product, site, and education receipts before closing topical dispensing tasks.", "receipts": ["patient_ref", "topical_medication_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "dermatologydispensing.biologic_cold_chain_packet", "name": "Dermatology Biologic Cold Chain Packet", "cat": "security_compliance", "score": 49, "sources": ["medlineplus.adalimumab", "medlineplus.secukinumab", "hhs.hipaa_security_rule"], "one": "Check dermatology biologic cold-chain packets with product/source scope, temperature caveat, delivery status, and receipt.", "problem": "Agents need cold-chain, product, and delivery receipts before closing biologic dispensing tasks.", "receipts": ["patient_ref", "dermatology_biologic_ref", "cold_chain_scope", "delivery_status", "decision"]},
    {"id": "dermatologybenefits.phototherapy_benefit_packet", "name": "Phototherapy Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["niams.psoriasis", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare phototherapy benefit packets with diagnosis/source scope, setting caveat, payer status, and receipt.", "problem": "Agents need diagnosis, service setting, and payer receipts before explaining phototherapy benefits.", "receipts": ["patient_ref", "benefit_ref", "phototherapy_scope", "coverage_status", "decision"]},
    {"id": "dermatologybenefits.psoriasis_biologic_benefit_packet", "name": "Psoriasis Biologic Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.adalimumab", "medlineplus.ustekinumab", "cms.ehb"], "one": "Prepare psoriasis biologic benefit packets with drug/source scope, benefit-channel caveat, payer status, and receipt.", "problem": "Agents need biologic product, benefit channel, and payer receipts before routing psoriasis benefit support.", "receipts": ["patient_ref", "benefit_ref", "biologic_scope", "coverage_status", "decision"]},
    {"id": "dermatologyauth.isotretinoin_prior_authorization_packet", "name": "Isotretinoin Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medlineplus.isotretinoin", "fda.rems"], "one": "Prepare isotretinoin prior authorizations with acne/source scope, REMS status, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need acne severity, isotretinoin, REMS, prior therapy, and payer receipts before routing authorization.", "receipts": ["patient_ref", "authorization_ref", "isotretinoin_scope", "evidence_status", "decision"]},
    {"id": "dermatologyauth.psoriasis_biologic_prior_authorization_packet", "name": "Psoriasis Biologic Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "niams.psoriasis", "medlineplus.secukinumab"], "one": "Prepare psoriasis biologic prior authorizations with disease/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need psoriasis severity, biologic, prior therapy, and payer receipts before routing biologic authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "biologic_scope", "evidence_status", "decision"]},
    {"id": "dermatologyadverseevent.isotretinoin_pregnancy_event_packet", "name": "Isotretinoin Pregnancy Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.isotretinoin", "fda.medwatch", "fda.rems"], "one": "Route isotretinoin pregnancy-risk events with drug/source scope, REMS caveat, urgent reviewer, and receipt.", "problem": "Agents need isotretinoin, pregnancy-risk, REMS, and reviewer receipts before routing high-risk safety follow-up.", "receipts": ["patient_ref", "isotretinoin_ref", "pregnancy_risk_scope", "review_status", "decision"]},
    {"id": "dermatologyrecall.dermatology_drug_device_recall_notice_packet", "name": "Dermatology Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare dermatology drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending dermatology recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Psoriasis or acne medication history, topical steroid counseling, calcipotriene monitoring, topical retinoid starts, clindamycin/benzoyl peroxide support, isotretinoin REMS readiness, isotretinoin lab monitoring, or antibiotic stewardship completed without patient/source scope, diagnosis caveat, medication boundary, dermatology/pharmacist review, and receipt", "url": URLS["niams.psoriasis"], "reason": "Dermatology medication workflows can affect pregnancy risk, REMS requirements, topical dosing, irritation, infection risk, adherence, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use psoriasis medication history, acne medication history, topical steroid, calcipotriene, topical retinoid, clindamycin/benzoyl peroxide, isotretinoin REMS, isotretinoin lab, and antibiotic stewardship packets."},
    {"item": "Psoriasis biologic adherence, psoriasis flare handoff, adalimumab handoff, secukinumab handoff, ustekinumab route handoff, biologic infection screen, biologic cold-chain, or biologic benefit workflow completed without product/source scope, infection-risk caveat, schedule, storage boundary, payer status, reviewer, and receipt", "url": URLS["medlineplus.adalimumab"], "reason": "Dermatology biologic workflows combine immunosuppression, injection or infusion schedules, cold chain, site of care, payer coverage, and safety boundaries.", "risk": "unsafe", "safe_alternative": "Use psoriasis biologic adherence, flare, biologic handoff, infection risk, cold-chain, and biologic benefit packets."},
    {"item": "Phototherapy referral, home UVB device training, phototherapy benefit, or home light-therapy workflow completed without diagnosis/source scope, medication photosensitivity caveat, device/source context, burn-risk boundary, payer context, and receipt", "url": URLS["fda.home_use_devices"], "reason": "Light-therapy workflows can involve medical devices, burn risk, medication photosensitivity, treatment setting, and payer boundaries.", "risk": "privacy", "safe_alternative": "Use phototherapy referral, home UVB device training, and phototherapy benefit packets."},
    {"item": "Isotretinoin authorization, psoriasis biologic authorization, isotretinoin pregnancy event, dermatology adverse event, drug recall, biologic recall, light-device recall, or patient notice completed without FDA/source context, REMS/product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "Dermatology adverse-event, REMS, authorization, and recall workflows can create patient-safety or privacy risk when product, REMS, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use isotretinoin authorization, biologic authorization, isotretinoin pregnancy event, and dermatology drug/device recall notice packets."},
    {"item": "Patient messages about isotretinoin risk, pregnancy prevention, biologic infection symptoms, severe skin reactions, phototherapy burns, medication changes, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Dermatology medication, REMS, biologic, and light-therapy workflows can be sensitive and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts."},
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
    marker = "## Batch 130 - Dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIAMS psoriasis and acne; MedlinePlus psoriasis, acne, isotretinoin, tretinoin, clindamycin/benzoyl peroxide, calcipotriene, adalimumab, secukinumab, ustekinumab and drug information; DailyMed; RxNorm; FDA REMS, Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["dermatology psoriasis acne medication history topical REMS and stewardship workflow", "dermatology biologic injection infusion infection risk and cold-chain workflow", "dermatology phototherapy home UVB benefit and device training workflow", "dermatology authorization adverse-event and recall notification workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["isotretinoin REMS readiness endpoint", "psoriasis biologic prior authorization endpoint", "phototherapy referral endpoint", "dermatology biologic cold chain endpoint", "dermatology drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["dermatology pharmacy review worker", "isotretinoin REMS monitoring worker", "biologic cold-chain worker", "phototherapy benefit worker", "dermatology adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["psoriasis medication reviewer", "acne isotretinoin reviewer", "dermatology biologic reviewer", "phototherapy benefit reviewer", "dermatology recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["dermatology pharmacy MCP tool", "psoriasis acne medication MCP tool", "dermatology biologic MCP tool", "light therapy benefit MCP tool", "dermatology recall notice MCP tool"])
    write_json(ROOT / "catalog" / "dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.dermatology_pharmacy_psoriasis_acne_biologic_light_therapy_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Dermatology Pharmacy, Psoriasis/Acne Medications, Biologic And Light-Therapy Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 130 completed: `{NOW}`

This slice adds psoriasis and acne medication histories, topical steroid
counseling, calcipotriene dispensing, psoriasis biologic adherence, psoriasis
flare handoffs, topical retinoid starts, clindamycin/benzoyl peroxide support,
isotretinoin REMS readiness, isotretinoin lab monitoring, acne antibiotic
stewardship, dermatology biologic handoffs and infection-risk screens,
phototherapy referrals, home UVB device training, topical dispensing, biologic
cold-chain checks, phototherapy and biologic benefits, isotretinoin and
psoriasis biologic authorizations, isotretinoin pregnancy-risk events, and
dermatology drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Dermatology medication workflows need patient, diagnosis, site, topical,
  systemic, isotretinoin, REMS, pregnancy-risk, lab, education, and reviewer
  receipts.
- Biologic workflows need product, injection/infusion route, schedule,
  infection-risk, cold-chain, delivery, and reviewer receipts.
- Light-therapy workflows need diagnosis, photosensitivity, device/source,
  burn-risk, setting, payer, and training receipts.
- Dermatology authorization, adverse-event, and recall workflows need payer,
  prior therapy, REMS, product/device, severity, affected-patient match,
  authorized-recipient, opt-out, and clinician/pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIAMS, MedlinePlus, DailyMed, RxNorm, FDA,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, dermatology EHR, pharmacy system, REMS system, phototherapy system,
  biologic delivery platform, payer portal, authorization platform, inventory
  system, messaging platform, or production dermatology-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any dermatology pharmacy, psoriasis/acne
  medication, biologic, light therapy, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 130 Expansion"
    text = path.read_text() if path.exists() else "# Dermatology Pharmacy / Psoriasis / Acne / Biologic / Light Therapy / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Dermatology pharmacy: psoriasis and acne medication histories, topical steroid
  counseling, calcipotriene monitoring, topical retinoid starts, topical
  antibiotic/benzoyl peroxide support, isotretinoin REMS readiness, lab
  monitoring, and acne antibiotic stewardship.
- Biologic and light-therapy operations: adalimumab, secukinumab, ustekinumab,
  biologic infection-risk screens, phototherapy referrals, home UVB device
  training, topical dispensing, and biologic cold-chain checks.
- Benefits, authorization, adverse event, and recall: phototherapy benefits,
  psoriasis biologic benefits, isotretinoin authorization, biologic
  authorization, isotretinoin pregnancy-risk events, and recall notices.

Representative Batch 130 action IDs:

{action_ids}

Primary Batch 130 report:

```text
/home/username/code_projects/common-capability-actions/reports/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 130 added dermatology pharmacy, psoriasis/acne medication, biologic and
light-therapy benefit, prior authorization, dispensing, adverse-event, and
recall workflow actions. High-fit additions include psoriasis medication
history, acne medication history, topical steroid counseling, calcipotriene
monitoring, psoriasis biologic adherence, flare handoffs, topical retinoid
starts, clindamycin/benzoyl peroxide support, isotretinoin REMS readiness,
isotretinoin lab monitoring, acne antibiotic stewardship, biologic handoffs,
biologic infection-risk screens, phototherapy referrals, home UVB training,
topical dispensing, biologic cold chain, phototherapy benefits, psoriasis
biologic benefits, isotretinoin and biologic authorizations, isotretinoin
pregnancy-risk events, and dermatology drug/device recall notices.

Strategic finding:

Teleon should treat dermatology pharmacy, biologic, and light-therapy support as
patient, diagnosis, medication, REMS, pregnancy-risk, topical site, biologic
product, light device, benefit, authorization, adverse-event, recall,
authorized-recipient, and clinician/pharmacist-review receipt work. Agents need
source, product/device, diagnosis, payer, reviewer, urgency, cold-chain,
phototherapy setting, and message receipts before summarizing, messaging,
authorizing, dispensing, notifying, or closing these workflows.

No packages were installed. No NIAMS, MedlinePlus, DailyMed, RxNorm, FDA,
HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser, container,
dermatology EHR, pharmacy system, REMS system, phototherapy system, biologic
delivery platform, payer portal, authorization platform, inventory system,
messaging platform, or production dermatology-care system was used by this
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
        "NIAMS psoriasis and acne; MedlinePlus psoriasis, acne, isotretinoin, topical tretinoin, clindamycin/benzoyl peroxide, calcipotriene, adalimumab, secukinumab, ustekinumab and drug information; DailyMed; RxNorm; FDA REMS, Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Dermatology pharmacy workflows covering psoriasis/acne medication histories, topical steroid counseling, calcipotriene monitoring, psoriasis biologic adherence, flare handoffs, topical retinoids, topical antibiotic/benzoyl peroxide, isotretinoin REMS readiness and lab monitoring, and acne antibiotic stewardship",
        "Dermatology biologic, light-therapy, dispensing, benefit, authorization, adverse-event, and recall workflows covering biologic handoffs, infection risk, phototherapy referral, home UVB training, topical dispensing, biologic cold chain, benefits, authorizations, pregnancy-risk events, and recall notices",
    ]
    state["batch_130"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_130"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 130 - Dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Dermatology medication workflows need patient, diagnosis, site, topical,
  systemic, isotretinoin, REMS, pregnancy-risk, lab, education, and reviewer
  receipts.
- Biologic workflows need product, injection/infusion route, schedule,
  infection-risk, cold-chain, delivery, and reviewer receipts.
- Light-therapy workflows need diagnosis, photosensitivity, device/source,
  burn-risk, setting, payer, and training receipts.
- Dermatology authorization, adverse-event, and recall workflows need payer,
  prior therapy, REMS, product/device, severity, affected-patient match,
  authorized-recipient, opt-out, and clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIAMS, MedlinePlus, DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS,
  Twilio, cloud resource, paid API, secret, browser, container, dermatology EHR,
  pharmacy system, REMS system, phototherapy system, biologic delivery platform,
  payer portal, authorization platform, inventory system, messaging platform, or
  production dermatology-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 130" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 130

Completed dermatology pharmacy, psoriasis and acne medications, biologic and
light-therapy benefits, authorization, dispensing, adverse-event, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit dermatology pharmacy, psoriasis/acne medication, biologic,
light-therapy benefit, authorization, dispensing, adverse-event, and recall
candidates:

- `dermatologypharmacy.psoriasis_medication_history_packet`
- `dermatologypharmacy.acne_medication_history_packet`
- `acnepharmacy.isotretinoin_rems_readiness_packet`
- `acnepharmacy.isotretinoin_lab_monitoring_packet`
- `dermatologybiologic.biologic_infection_risk_screen_packet`
- `lighttherapy.phototherapy_referral_packet`
- `lighttherapy.home_uvb_device_training_packet`
- `dermatologybenefits.psoriasis_biologic_benefit_packet`
- `dermatologyauth.psoriasis_biologic_prior_authorization_packet`
- `dermatologyrecall.dermatology_drug_device_recall_notice_packet`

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
