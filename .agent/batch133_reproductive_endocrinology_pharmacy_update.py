#!/usr/bin/env python3
"""Append Batch 133 menopause/reproductive endocrinology pharmacy, hormone/fertility, benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 133
SLICE = "menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows"
REPORT = "menopause-reproductive-endocrinology-pharmacy-hormone-fertility-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md"
PATTERNS = "menopause-reproductive-endocrinology-pharmacy-hormone-fertility-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json"
USE_CASE = "menopause-reproductive-endocrinology-pharmacy-hormone-fertility-device-benefits-authorization-dispensing-adverse-event-recall.md"

SOURCES = [
    ("womenshealth.menopause_treatment", "Women's Health Menopause Treatment", "https://www.womenshealth.gov/menopause/menopause-treatment", "Office on Women's Health", "Official OWH context for menopause treatment options."),
    ("medlineplus.menopause", "MedlinePlus Menopause", "https://medlineplus.gov/menopause.html", "National Library of Medicine", "Official MedlinePlus menopause context."),
    ("medlineplus.infertility", "MedlinePlus Infertility", "https://medlineplus.gov/infertility.html", "National Library of Medicine", "Official MedlinePlus infertility context."),
    ("nichd.infertility", "NICHD Infertility", "https://www.nichd.nih.gov/health/topics/infertility", "NICHD", "Official NICHD infertility topic context."),
    ("nichd.art", "NICHD Assisted Reproductive Technology", "https://www.nichd.nih.gov/health/topics/infertility/conditioninfo/treatments/art", "NICHD", "Official NICHD ART treatment context."),
    ("cdc.art", "CDC Assisted Reproductive Technology", "https://www.cdc.gov/art/", "CDC", "Official CDC ART context."),
    ("fda.menopause_medicines", "FDA Menopause Medicines To Help You", "https://www.fda.gov/consumers/free-publications-women/menopause-medicines-help-you", "FDA", "Official FDA consumer context for menopause medicines."),
    ("fda.fezolinetant_liver_warning", "FDA Fezolinetant Liver Injury Warning", "https://www.fda.gov/drugs/drug-safety-and-availability/fda-adds-warning-about-rare-occurrence-serious-liver-injury-use-veozah-fezolinetant-hot-flashes", "FDA", "Official FDA safety communication for fezolinetant liver injury warning."),
    ("fda.birth_control", "FDA Birth Control", "https://www.fda.gov/consumers/free-publications-women/birth-control", "FDA", "Official FDA birth-control consumer context."),
    ("medlineplus.estrogens", "MedlinePlus Estrogens", "https://medlineplus.gov/druginfo/meds/a682922.html", "National Library of Medicine", "Official MedlinePlus estrogen drug information."),
    ("medlineplus.progesterone", "MedlinePlus Progesterone", "https://medlineplus.gov/druginfo/meds/a604017.html", "National Library of Medicine", "Official MedlinePlus progesterone drug information."),
    ("medlineplus.clomiphene", "MedlinePlus Clomiphene", "https://medlineplus.gov/druginfo/meds/a682704.html", "National Library of Medicine", "Official MedlinePlus clomiphene drug information."),
    ("medlineplus.letrozole", "MedlinePlus Letrozole", "https://medlineplus.gov/druginfo/meds/a698004.html", "National Library of Medicine", "Official MedlinePlus letrozole drug information."),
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
        "deterministic_first_path": "collect_menopause_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_menopause_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_pharmacist_reproductive_endocrinology_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_menopause_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_reproductive_endocrinology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_menopause_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_menopause_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_reproductive_hormone_fertility_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_hormone_fertility_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_reproductive_endocrinology_hormone_fertility_device_benefit_authorization_recall_ref",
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
    {"id": "menopausepharmacy.menopause_symptom_medication_history_packet", "name": "Menopause Symptom Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["womenshealth.menopause_treatment", "medlineplus.menopause", "hhs.hipaa_privacy_rule"], "one": "Prepare menopause symptom medication histories with symptom/source scope, hormone/nonhormone caveat, reviewer, and receipt.", "problem": "Agents need symptom, medication, and reviewer receipts before routing menopause pharmacy support.", "receipts": ["patient_ref", "menopause_ref", "medication_scope", "review_status", "decision"]},
    {"id": "menopausepharmacy.systemic_hormone_therapy_eligibility_packet", "name": "Systemic Hormone Therapy Eligibility Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.menopause_medicines", "medlineplus.estrogens", "hhs.hipaa_privacy_rule"], "one": "Review systemic hormone therapy eligibility with hormone/source scope, risk caveat, clinician review, and receipt.", "problem": "Agents need risk and clinician receipts before routing systemic hormone therapy requests.", "receipts": ["patient_ref", "hormone_therapy_ref", "eligibility_scope", "review_status", "decision"]},
    {"id": "menopausepharmacy.vaginal_estrogen_dispense_education_packet", "name": "Vaginal Estrogen Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["fda.menopause_medicines", "medlineplus.estrogens", "fda.medication_guides"], "one": "Track vaginal estrogen dispensing with product/source scope, local-use caveat, education status, and receipt.", "problem": "Agents need product and counseling receipts before closing vaginal estrogen dispensing tasks.", "receipts": ["patient_ref", "vaginal_estrogen_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "menopausepharmacy.progestin_endometrial_protection_packet", "name": "Progestin Endometrial Protection Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.progesterone", "medlineplus.estrogens", "dailymed.labels"], "one": "Review progestin endometrial-protection packets with uterus/source scope, estrogen exposure caveat, pharmacist review, and receipt.", "problem": "Agents need uterus, estrogen, and progestin receipts before routing hormone therapy follow-up.", "receipts": ["patient_ref", "progestin_ref", "endometrial_protection_scope", "review_status", "decision"]},
    {"id": "menopausepharmacy.fezolinetant_liver_monitoring_packet", "name": "Fezolinetant Liver Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.fezolinetant_liver_warning", "fda.menopause_medicines", "fda.medwatch"], "one": "Route fezolinetant liver-monitoring packets with product/source scope, warning caveat, lab follow-up owner, and receipt.", "problem": "Agents need product, warning, lab, and reviewer receipts before routing nonhormonal hot-flash medication follow-up.", "receipts": ["patient_ref", "fezolinetant_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "menopausepharmacy.nonhormonal_hot_flash_therapy_packet", "name": "Nonhormonal Hot Flash Therapy Packet", "cat": "human_approval_review", "score": 48, "sources": ["womenshealth.menopause_treatment", "fda.menopause_medicines", "medlineplus.drug_information"], "one": "Review nonhormonal hot-flash therapy packets with symptom/source scope, medication class caveat, reviewer, and receipt.", "problem": "Agents need medication-class and reviewer receipts before routing nonhormonal menopause therapy support.", "receipts": ["patient_ref", "hot_flash_ref", "therapy_scope", "review_status", "decision"]},
    {"id": "hormonepharmacy.estrogen_risk_review_packet", "name": "Estrogen Risk Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.estrogens", "dailymed.labels", "fda.medwatch"], "one": "Review estrogen risk packets with drug/source scope, route and duration caveat, clinician review, and receipt.", "problem": "Agents need route, duration, risk, and reviewer receipts before routing estrogen therapy decisions.", "receipts": ["patient_ref", "estrogen_ref", "risk_scope", "review_status", "decision"]},
    {"id": "hormonepharmacy.progesterone_adherence_packet", "name": "Progesterone Adherence Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.progesterone", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route progesterone adherence packets with dose/source scope, sedation caveat, authorized message, and receipt.", "problem": "Agents need medication and outreach receipts before hormone adherence messaging.", "receipts": ["patient_ref", "progesterone_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "hormonepharmacy.compounded_bioidentical_hormone_review_packet", "name": "Compounded Bioidentical Hormone Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.menopause_medicines", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review compounded hormone requests with product/source scope, FDA-label caveat, prescriber/pharmacist review, and receipt.", "problem": "Agents need formulation and reviewer receipts before routing compounded hormone therapy questions.", "receipts": ["patient_ref", "compounded_hormone_ref", "product_scope", "review_status", "decision"]},
    {"id": "hormonepharmacy.postmenopausal_bleeding_escalation_packet", "name": "Postmenopausal Bleeding Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.menopause", "womenshealth.menopause_treatment", "twilio.messaging_compliance"], "one": "Escalate postmenopausal bleeding reports with symptom/source scope, urgent boundary, clinician recipient, and receipt.", "problem": "Agents need symptom and urgency receipts before routing menopause safety escalations.", "receipts": ["patient_ref", "bleeding_symptom_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "reproendopharmacy.infertility_medication_history_packet", "name": "Infertility Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nichd.infertility", "medlineplus.infertility", "hhs.hipaa_privacy_rule"], "one": "Prepare infertility medication histories with diagnosis/source scope, cycle caveat, reproductive-endocrinology review, and receipt.", "problem": "Agents need infertility, medication, cycle, and reviewer receipts before routing fertility pharmacy support.", "receipts": ["patient_ref", "infertility_ref", "medication_scope", "review_status", "decision"]},
    {"id": "fertilitypharmacy.clomiphene_cycle_safety_packet", "name": "Clomiphene Cycle Safety Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.clomiphene", "nichd.infertility", "fda.medwatch"], "one": "Review clomiphene cycle safety with drug/source scope, cycle-count caveat, clinician review, and receipt.", "problem": "Agents need cycle, medication, and reviewer receipts before routing ovulation-induction support.", "receipts": ["patient_ref", "clomiphene_ref", "cycle_scope", "review_status", "decision"]},
    {"id": "fertilitypharmacy.clomiphene_multiple_pregnancy_counseling_packet", "name": "Clomiphene Multiple Pregnancy Counseling Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.clomiphene", "nichd.infertility", "hhs.hipaa_privacy_rule"], "one": "Route clomiphene counseling packets with drug/source scope, multiple-pregnancy caveat, patient education, and receipt.", "problem": "Agents need counseling and reproductive-risk receipts before closing clomiphene education tasks.", "receipts": ["patient_ref", "clomiphene_ref", "counseling_scope", "education_status", "decision"]},
    {"id": "fertilitypharmacy.letrozole_reproductive_use_review_packet", "name": "Letrozole Reproductive Use Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.letrozole", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review reproductive-endocrinology letrozole use with drug/source scope, pregnancy-risk caveat, prescriber review, and receipt.", "problem": "Agents need source and prescriber receipts before routing off-label reproductive endocrine medication support.", "receipts": ["patient_ref", "letrozole_ref", "use_scope", "review_status", "decision"]},
    {"id": "fertilitypharmacy.ovulation_induction_lab_timing_packet", "name": "Ovulation Induction Lab Timing Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nichd.infertility", "medlineplus.clomiphene", "hhs.hipaa_privacy_rule"], "one": "Coordinate ovulation-induction lab timing with cycle/source scope, medication caveat, clinic recipient, and receipt.", "problem": "Agents need cycle and clinic-recipient receipts before routing lab timing workflows.", "receipts": ["patient_ref", "cycle_ref", "lab_timing_scope", "handoff_status", "decision"]},
    {"id": "fertilitypharmacy.gonadotropin_injection_training_packet", "name": "Gonadotropin Injection Training Packet", "cat": "human_approval_review", "score": 49, "sources": ["nichd.art", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route fertility injection training packets with medication/source scope, storage and administration caveat, educator review, and receipt.", "problem": "Agents need injection, storage, and training receipts before routing fertility medication education.", "receipts": ["patient_ref", "fertility_injection_ref", "training_scope", "education_status", "decision"]},
    {"id": "fertilitypharmacy.ohss_symptom_escalation_packet", "name": "OHSS Symptom Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nichd.art", "fda.medwatch", "twilio.messaging_compliance"], "one": "Escalate ovarian-hyperstimulation symptoms with ART/source scope, urgent boundary, clinic recipient, and receipt.", "problem": "Agents need symptom, fertility-medication, urgency, and recipient receipts before routing OHSS concerns.", "receipts": ["patient_ref", "ohss_symptom_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "fertilitydevice.home_ovulation_test_result_packet", "name": "Home Ovulation Test Result Packet", "cat": "data_validation", "score": 48, "sources": ["fda.home_use_devices", "nichd.infertility", "hhs.hipaa_security_rule"], "one": "Validate home ovulation-test results with device/source scope, cycle-day caveat, privacy boundary, and receipt.", "problem": "Agents need device and cycle-context receipts before routing home fertility test summaries.", "receipts": ["patient_ref", "ovulation_test_ref", "result_scope", "privacy_status", "decision"]},
    {"id": "fertilitydevice.embryo_storage_chain_of_custody_packet", "name": "Embryo Storage Chain Of Custody Packet", "cat": "security_compliance", "score": 50, "sources": ["nichd.art", "cdc.art", "hhs.hipaa_security_rule"], "one": "Prepare embryo-storage chain-of-custody packets with ART/source scope, consent boundary, storage owner, and receipt.", "problem": "Agents need custody, consent, and storage receipts before routing embryo-storage operations.", "receipts": ["patient_ref", "embryo_storage_ref", "custody_scope", "owner_status", "decision"]},
    {"id": "fertilitydevice.art_cycle_data_handoff_packet", "name": "ART Cycle Data Handoff Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.art", "nichd.art", "hhs.hipaa_privacy_rule"], "one": "Prepare ART cycle data handoffs with clinic/source scope, cycle stage caveat, authorized recipient, and receipt.", "problem": "Agents need ART cycle, source, and recipient receipts before moving fertility clinic data.", "receipts": ["patient_ref", "art_cycle_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "reprodispensing.hormone_medication_dispense_education_packet", "name": "Hormone Medication Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.estrogens", "medlineplus.progesterone", "fda.medication_guides"], "one": "Track hormone medication dispensing with product/source scope, route and warning education, and receipt.", "problem": "Agents need product and education receipts before closing hormone dispensing tasks.", "receipts": ["patient_ref", "hormone_medication_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "reprobenefits.fertility_treatment_benefit_packet", "name": "Fertility Treatment Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["nichd.art", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare fertility-treatment benefit packets with service/source scope, ART caveat, payer status, and receipt.", "problem": "Agents need service, ART, and payer receipts before explaining fertility treatment benefits.", "receipts": ["patient_ref", "benefit_ref", "fertility_service_scope", "coverage_status", "decision"]},
    {"id": "reproauth.hormone_therapy_prior_authorization_packet", "name": "Hormone Therapy Prior Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "fda.menopause_medicines", "dailymed.labels"], "one": "Prepare hormone-therapy prior authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need diagnosis, medication, evidence, and payer receipts before routing hormone therapy authorizations.", "receipts": ["patient_ref", "authorization_ref", "hormone_therapy_scope", "evidence_status", "decision"]},
    {"id": "reproadverseevent.hormone_fertility_drug_event_packet", "name": "Hormone Fertility Drug Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.estrogens", "medlineplus.clomiphene"], "one": "Route hormone/fertility drug adverse events with product/source scope, severity caveat, FDA context, and receipt.", "problem": "Agents need product, symptom, severity, and reviewer receipts before routing reproductive pharmacy safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "reprorecall.hormone_fertility_drug_device_recall_notice_packet", "name": "Hormone Fertility Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare hormone/fertility drug-device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending reproductive health recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Menopause medication history, hormone therapy eligibility, vaginal estrogen dispensing, progestin protection, fezolinetant monitoring, nonhormonal hot-flash therapy, estrogen risk review, progesterone adherence, compounded hormone review, or postmenopausal bleeding escalation completed without patient/source/symptom/hormone/risk/reviewer receipt", "url": URLS["fda.menopause_medicines"], "reason": "Menopause and hormone therapy workflows can affect thrombotic, cancer, liver, bleeding, adherence, counseling, and urgent symptom boundaries.", "risk": "unsafe", "safe_alternative": "Use menopause medication history, systemic hormone eligibility, vaginal estrogen education, progestin protection, fezolinetant monitoring, nonhormonal therapy, estrogen risk, progesterone adherence, compounded hormone, and bleeding escalation packets."},
    {"item": "Compounded or bioidentical hormone request treated as equivalent to labeled FDA-regulated product information without product/source/formulation/prescriber/pharmacist receipt", "url": URLS["fda.menopause_medicines"], "reason": "Compounded hormone workflows require formulation, labeling, evidence, and reviewer boundaries before patient-facing claims or substitutions.", "risk": "unsafe", "safe_alternative": "Use compounded bioidentical hormone review packets with source, formulation, prescriber, and pharmacist receipts."},
    {"item": "Infertility medication, clomiphene cycle, letrozole reproductive use, ovulation-induction timing, fertility injection training, or OHSS symptom escalation completed without diagnosis/source/cycle/lab/pregnancy-risk/multiple-pregnancy/urgent-review receipt", "url": URLS["nichd.infertility"], "reason": "Fertility medication workflows combine cycle timing, pregnancy risk, injection training, multiple pregnancy counseling, OHSS symptoms, and reproductive-endocrinology review.", "risk": "unsafe", "safe_alternative": "Use infertility history, clomiphene cycle safety, counseling, letrozole review, lab timing, injection training, and OHSS escalation packets."},
    {"item": "Home ovulation testing, embryo storage, ART cycle data handoff, fertility benefit, or authorization workflow completed without device/source/cycle/consent/custody/payer/authorized-recipient receipt", "url": URLS["cdc.art"], "reason": "ART and fertility device workflows can expose sensitive reproductive data, custody records, financial information, and clinic handoff boundaries.", "risk": "privacy", "safe_alternative": "Use home ovulation test, embryo storage custody, ART cycle handoff, fertility benefit, and authorization packets."},
    {"item": "Patient messages about hormone therapy changes, postmenopausal bleeding, fertility-cycle timing, injection training, OHSS symptoms, embryo storage, benefits, authorizations, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Reproductive health messaging can be urgent and highly sensitive, and can create unsafe delays or privacy leakage without recipient and content boundaries.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician/pharmacist-review receipts."},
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
    marker = "## Batch 133 - Menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for OWH menopause treatment; MedlinePlus menopause, infertility, estrogens, progesterone, clomiphene, letrozole and drug information; NICHD infertility and ART; CDC ART; FDA menopause medicines, fezolinetant liver warning, birth control, Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "menopause hormone therapy eligibility monitoring and bleeding escalation workflow",
        "reproductive endocrinology fertility medication cycle safety and OHSS escalation workflow",
        "ART device embryo storage custody and cycle handoff workflow",
        "hormone fertility benefit authorization adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "fezolinetant liver monitoring endpoint",
        "hormone therapy prior authorization endpoint",
        "clomiphene cycle safety endpoint",
        "fertility benefit packet endpoint",
        "hormone fertility recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "menopause hormone therapy review worker",
        "fertility medication cycle worker",
        "embryo storage custody worker",
        "reproductive health authorization worker",
        "hormone fertility adverse event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "menopause hormone therapy reviewer",
        "fezolinetant monitoring reviewer",
        "fertility medication cycle reviewer",
        "ART custody reviewer",
        "hormone fertility recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "menopause pharmacy MCP tool",
        "reproductive endocrinology medication MCP tool",
        "fertility ART custody MCP tool",
        "hormone authorization MCP tool",
        "hormone fertility recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.menopause_reproductive_endocrinology_pharmacy_hormone_fertility_device_benefits_authorization_dispensing_adverse_event_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Menopause And Reproductive Endocrinology Pharmacy, Hormone/Fertility Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 133 completed: `{NOW}`

This slice adds menopause medication histories, systemic hormone therapy
eligibility, vaginal estrogen education, progestin endometrial-protection
review, fezolinetant liver monitoring, nonhormonal hot-flash therapy review,
estrogen risk review, progesterone adherence, compounded hormone review,
postmenopausal bleeding escalation, infertility medication histories,
clomiphene cycle safety and counseling, letrozole reproductive-use review,
ovulation induction lab timing, fertility injection training, OHSS symptom
escalation, home ovulation-test validation, embryo-storage chain of custody,
ART cycle data handoffs, hormone dispensing education, fertility benefits,
hormone therapy authorizations, hormone/fertility adverse events, and
hormone/fertility drug-device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Menopause workflows need symptom, hormone product, route, duration, risk,
  lab-monitoring, bleeding, adherence, education, and clinician/pharmacist
  review receipts.
- Fertility medication workflows need infertility diagnosis, cycle, medication,
  lab timing, injection training, pregnancy-risk, multiple-pregnancy, OHSS, and
  reproductive-endocrinology review receipts.
- ART and fertility-device workflows need device identity, cycle day, clinic
  source, consent, custody, storage owner, authorized recipient, and privacy
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  product/device, prior therapy, service scope, severity, affected-patient
  match, authorized-recipient, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no OWH, MedlinePlus, NICHD, CDC, FDA, DailyMed,
  RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, reproductive endocrinology EHR, pharmacy system, fertility
  clinic system, ART lab, device platform, payer portal, authorization platform,
  inventory system, messaging platform, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any menopause, reproductive
  endocrinology, hormone therapy, fertility medication, ART, device, benefit,
  authorization, dispensing, adverse-event, messaging, recall, or production
  care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 133 Expansion"
    text = path.read_text() if path.exists() else "# Menopause / Reproductive Endocrinology / Hormone / Fertility / Device / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Menopause pharmacy: medication histories, systemic hormone therapy
  eligibility, vaginal estrogen education, progestin protection, fezolinetant
  monitoring, nonhormonal therapy review, estrogen risk, progesterone adherence,
  compounded hormone review, and postmenopausal bleeding escalation.
- Reproductive endocrinology and fertility pharmacy: infertility medication
  histories, clomiphene safety and counseling, letrozole review, ovulation lab
  timing, fertility injection training, and OHSS escalation.
- ART, benefits, authorization, dispensing, and safety: home ovulation-test
  validation, embryo storage custody, ART cycle handoffs, hormone dispensing,
  fertility benefits, hormone authorizations, adverse events, and recall notices.

Representative Batch 133 action IDs:

{action_ids}

Primary Batch 133 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 133 added menopause and reproductive endocrinology pharmacy, hormone and
fertility medication, ART/device benefit, prior authorization, dispensing,
adverse-event, and recall workflow actions. High-fit additions include
menopause symptom medication histories, systemic hormone therapy eligibility,
vaginal estrogen education, progestin protection, fezolinetant liver monitoring,
nonhormonal hot-flash therapy, estrogen risk, progesterone adherence,
compounded hormone review, postmenopausal bleeding escalation, infertility
medication histories, clomiphene safety and counseling, letrozole reproductive
use review, ovulation-induction lab timing, fertility injection training, OHSS
escalation, home ovulation-test validation, embryo-storage custody, ART cycle
handoffs, hormone dispensing, fertility benefits, hormone authorizations,
hormone/fertility adverse events, and hormone/fertility recall notices.

Strategic finding:

Teleon should treat menopause, reproductive endocrinology, fertility, and ART
support as patient, symptom, diagnosis, cycle, medication, hormone route,
product, device, consent, custody, benefit, authorization, adverse-event,
recall, authorized-recipient, and clinician/pharmacist-review receipt work.
Agents need source, product/device, diagnosis, payer, reviewer, urgency,
cycle/lab timing, custody, storage, pregnancy-risk, and message receipts before
summarizing, messaging, authorizing, dispensing, notifying, escalating, or
closing these workflows.

No packages were installed. No OWH, MedlinePlus, NICHD, CDC, FDA, DailyMed,
RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, reproductive endocrinology EHR, pharmacy system, fertility clinic
system, ART lab, device platform, payer portal, authorization platform,
inventory system, messaging platform, or production care system was used by
this batch.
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
        "OWH menopause treatment; MedlinePlus menopause, infertility, estrogens, progesterone, clomiphene, letrozole and drug information; NICHD infertility and ART; CDC ART; FDA menopause medicines, fezolinetant liver warning, birth control, Medication Guides, MedWatch, recalls and devices; DailyMed; RxNorm; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Menopause and hormone workflows covering symptom medication histories, systemic hormone therapy eligibility, vaginal estrogen, progestin protection, fezolinetant monitoring, nonhormonal hot-flash therapy, estrogen risk, progesterone adherence, compounded hormones, and bleeding escalation",
        "Reproductive endocrinology, fertility, ART, device, benefit, authorization, dispensing, adverse-event, and recall workflows covering infertility histories, clomiphene, letrozole, ovulation timing, injections, OHSS, ovulation tests, embryo custody, ART handoffs, benefits, authorizations, events, and recall notices",
    ]
    state["batch_133"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_133"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 133 - Menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows"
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

- Menopause workflows need symptom, hormone product, route, duration, risk,
  lab-monitoring, bleeding, adherence, education, and clinician/pharmacist
  review receipts.
- Fertility medication workflows need infertility diagnosis, cycle, medication,
  lab timing, injection training, pregnancy-risk, multiple-pregnancy, OHSS, and
  reproductive-endocrinology review receipts.
- ART and fertility-device workflows need device identity, cycle day, clinic
  source, consent, custody, storage owner, authorized recipient, and privacy
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  product/device, prior therapy, service scope, severity, affected-patient
  match, authorized-recipient, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No OWH, MedlinePlus, NICHD, CDC, FDA, DailyMed, RxNorm, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container,
  reproductive endocrinology EHR, pharmacy system, fertility clinic system, ART
  lab, device platform, payer portal, authorization platform, inventory system,
  messaging platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 133" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 133

Completed menopause and reproductive endocrinology pharmacy, hormone
medications, fertility and device benefits, authorization, dispensing,
adverse-event, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit menopause/reproductive endocrinology pharmacy, hormone/fertility,
ART/device benefit, authorization, dispensing, adverse-event, and recall
candidates:

- `menopausepharmacy.menopause_symptom_medication_history_packet`
- `menopausepharmacy.systemic_hormone_therapy_eligibility_packet`
- `menopausepharmacy.fezolinetant_liver_monitoring_packet`
- `hormonepharmacy.estrogen_risk_review_packet`
- `hormonepharmacy.postmenopausal_bleeding_escalation_packet`
- `reproendopharmacy.infertility_medication_history_packet`
- `fertilitypharmacy.clomiphene_cycle_safety_packet`
- `fertilitypharmacy.ohss_symptom_escalation_packet`
- `fertilitydevice.embryo_storage_chain_of_custody_packet`
- `reprorecall.hormone_fertility_drug_device_recall_notice_packet`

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
