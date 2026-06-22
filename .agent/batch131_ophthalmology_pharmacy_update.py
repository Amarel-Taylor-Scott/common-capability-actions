#!/usr/bin/env python3
"""Append Batch 131 ophthalmology pharmacy, glaucoma/retinal, injection/device benefit, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 131
SLICE = "ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("nei.glaucoma", "NEI Glaucoma", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/glaucoma", "National Eye Institute", "Official NEI context for glaucoma."),
    ("nei.age_related_macular_degeneration", "NEI Age-Related Macular Degeneration", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/age-related-macular-degeneration", "National Eye Institute", "Official NEI context for age-related macular degeneration."),
    ("nei.diabetic_retinopathy", "NEI Diabetic Retinopathy", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy", "National Eye Institute", "Official NEI context for diabetic retinopathy."),
    ("nei.dilated_eye_exam", "NEI Dilated Eye Exam", "https://www.nei.nih.gov/learn-about-eye-health/eye-health-data-and-statistics/dilated-eye-exams", "National Eye Institute", "Official NEI context for dilated eye exams."),
    ("cdc.vision_health", "CDC Vision Health Initiative", "https://www.cdc.gov/vision-health/", "CDC", "Official CDC vision health context."),
    ("medlineplus.glaucoma", "MedlinePlus Glaucoma", "https://medlineplus.gov/glaucoma.html", "National Library of Medicine", "Official MedlinePlus glaucoma context."),
    ("medlineplus.macular_degeneration", "MedlinePlus Macular Degeneration", "https://medlineplus.gov/maculardegeneration.html", "National Library of Medicine", "Official MedlinePlus macular degeneration context."),
    ("medlineplus.diabetic_eye_problems", "MedlinePlus Diabetic Eye Problems", "https://medlineplus.gov/diabeticeyeproblems.html", "National Library of Medicine", "Official MedlinePlus diabetic eye problems context."),
    ("medlineplus.latanoprost_ophthalmic", "MedlinePlus Latanoprost Ophthalmic", "https://medlineplus.gov/druginfo/meds/a697003.html", "National Library of Medicine", "Official MedlinePlus latanoprost ophthalmic drug information."),
    ("medlineplus.timolol_ophthalmic", "MedlinePlus Timolol Ophthalmic", "https://medlineplus.gov/druginfo/meds/a682043.html", "National Library of Medicine", "Official MedlinePlus timolol ophthalmic drug information."),
    ("medlineplus.ranibizumab", "MedlinePlus Ranibizumab Injection", "https://medlineplus.gov/druginfo/meds/a607044.html", "National Library of Medicine", "Official MedlinePlus ranibizumab injection drug information."),
    ("medlineplus.aflibercept", "MedlinePlus Aflibercept Injection", "https://medlineplus.gov/druginfo/meds/a612004.html", "National Library of Medicine", "Official MedlinePlus aflibercept injection drug information."),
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
    ("medicare.glaucoma_tests", "Medicare Glaucoma Tests", "https://www.medicare.gov/coverage/glaucoma-tests", "Medicare.gov", "Official Medicare context for glaucoma test coverage."),
    ("medicare.eye_exams", "Medicare Eye Exams", "https://www.medicare.gov/coverage/eye-exams", "Medicare.gov", "Official Medicare context for eye exam coverage."),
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
        "deterministic_first_path": str(spec.get("det", "collect_ophthalmology_glaucoma_retinal_medication_injection_device_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_ophthalmology_glaucoma_retinal_medication_injection_device_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_eye_care_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_eye_condition_medication_injection_device_benefit_authorization_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_eye_condition_medication_injection_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_ophthalmology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_ophthalmology_glaucoma_retinal_medication_injection_device_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_ophthalmology_glaucoma_retinal_medication_injection_device_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_eye_medication_injection_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_ophthalmology_medication_injection_device_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_eye_condition_medication_injection_device_benefit_authorization_recall_ref",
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
    {"id": "ophthalmologypharmacy.glaucoma_medication_history_packet", "name": "Glaucoma Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nei.glaucoma", "medlineplus.glaucoma", "hhs.hipaa_privacy_rule"], "one": "Prepare glaucoma medication-history packets with eye-drop scope, intraocular-pressure caveat, eye-care/pharmacist review, and receipt.", "problem": "Agents need glaucoma diagnosis and medication receipts before routing eye-drop workflows.", "receipts": ["patient_ref", "glaucoma_ref", "medication_scope", "review_status", "decision"]},
    {"id": "ophthalmologypharmacy.retinal_medication_history_packet", "name": "Retinal Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nei.age_related_macular_degeneration", "nei.diabetic_retinopathy", "hhs.hipaa_privacy_rule"], "one": "Prepare retinal medication-history packets with AMD/diabetic-retinopathy source scope, injection caveat, reviewer, and receipt.", "problem": "Agents need retinal diagnosis, medication, and injection-history receipts before routing retina pharmacy support.", "receipts": ["patient_ref", "retinal_condition_ref", "medication_scope", "review_status", "decision"]},
    {"id": "glaucomapharmacy.latanoprost_adherence_packet", "name": "Latanoprost Adherence Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.latanoprost_ophthalmic", "nei.glaucoma", "twilio.messaging_compliance"], "one": "Route latanoprost adherence packets with eye/source scope, missed-dose caveat, authorized message, and receipt.", "problem": "Agents need eye-drop, schedule, and message receipts before glaucoma adherence outreach.", "receipts": ["patient_ref", "latanoprost_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "glaucomapharmacy.timolol_safety_review_packet", "name": "Timolol Ophthalmic Safety Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.timolol_ophthalmic", "dailymed.labels", "fda.medwatch"], "one": "Review ophthalmic timolol with medication/source scope, cardiopulmonary caveat, pharmacist review, and receipt.", "problem": "Agents need eye-drop and systemic-safety receipts before routing timolol follow-up.", "receipts": ["patient_ref", "timolol_ref", "safety_scope", "review_status", "decision"]},
    {"id": "glaucomapharmacy.eye_drop_technique_check_packet", "name": "Eye Drop Technique Check Packet", "cat": "human_approval_review", "score": 49, "sources": ["nei.glaucoma", "medlineplus.latanoprost_ophthalmic", "hhs.hipaa_privacy_rule"], "one": "Validate eye-drop technique with medication/source scope, contamination and punctal-occlusion caveat, education status, and receipt.", "problem": "Agents need technique and education receipts before concluding glaucoma medication nonresponse.", "receipts": ["patient_ref", "eye_drop_ref", "technique_scope", "education_status", "decision"]},
    {"id": "glaucomapharmacy.glaucoma_test_followup_packet", "name": "Glaucoma Test Follow-Up Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.glaucoma_tests", "nei.glaucoma", "hhs.hipaa_privacy_rule"], "one": "Coordinate glaucoma test follow-up with screening/source scope, medication caveat, care-team recipient, and receipt.", "problem": "Agents need screening, medication, and care-team receipts before routing glaucoma follow-up.", "receipts": ["patient_ref", "glaucoma_test_ref", "followup_scope", "handoff_status", "decision"]},
    {"id": "retinapharmacy.anti_vegf_injection_history_packet", "name": "Anti-VEGF Injection History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.ranibizumab", "medlineplus.aflibercept", "nei.age_related_macular_degeneration"], "one": "Prepare anti-VEGF injection-history packets with drug/source scope, eye/laterality caveat, interval context, and receipt.", "problem": "Agents need drug, eye, interval, and reviewer receipts before routing retinal injection support.", "receipts": ["patient_ref", "anti_vegf_ref", "injection_scope", "review_status", "decision"]},
    {"id": "retinapharmacy.amd_injection_handoff_packet", "name": "AMD Injection Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["nei.age_related_macular_degeneration", "medlineplus.ranibizumab", "hhs.hipaa_privacy_rule"], "one": "Prepare AMD injection handoffs with diagnosis/source scope, eye laterality, medication interval, retina-clinic recipient, and receipt.", "problem": "Agents need AMD, eye, injection, interval, and recipient receipts before routing retina handoffs.", "receipts": ["patient_ref", "amd_ref", "injection_scope", "handoff_status", "decision"]},
    {"id": "retinapharmacy.diabetic_retinopathy_injection_handoff_packet", "name": "Diabetic Retinopathy Injection Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["nei.diabetic_retinopathy", "medlineplus.aflibercept", "hhs.hipaa_privacy_rule"], "one": "Prepare diabetic-retinopathy injection handoffs with diabetes/eye source scope, injection caveat, clinic recipient, and receipt.", "problem": "Agents need retinal diagnosis, diabetes context, medication, and recipient receipts before routing injection follow-up.", "receipts": ["patient_ref", "diabetic_retinopathy_ref", "injection_scope", "handoff_status", "decision"]},
    {"id": "retinapharmacy.post_injection_symptom_escalation_packet", "name": "Post-Injection Symptom Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.ranibizumab", "medlineplus.aflibercept", "twilio.messaging_compliance"], "one": "Escalate post-injection eye symptoms with symptom/source scope, endophthalmitis caveat, urgent boundary, and receipt.", "problem": "Agents need symptom, injection, urgency, and recipient receipts before routing post-injection safety follow-up.", "receipts": ["patient_ref", "post_injection_symptom_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "retinapharmacy.dilated_exam_retinal_followup_packet", "name": "Dilated Exam Retinal Follow-Up Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nei.dilated_eye_exam", "nei.diabetic_retinopathy", "medicare.eye_exams"], "one": "Coordinate dilated retinal exam follow-up with exam/source scope, diabetes or retinal caveat, care-team recipient, and receipt.", "problem": "Agents need exam and condition receipts before routing retinal follow-up tasks.", "receipts": ["patient_ref", "dilated_exam_ref", "retinal_scope", "handoff_status", "decision"]},
    {"id": "ophthalmologyinjection.ranibizumab_prior_dose_packet", "name": "Ranibizumab Prior Dose Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.ranibizumab", "dailymed.labels", "fda.medwatch"], "one": "Review ranibizumab prior-dose packets with eye/source scope, injection interval caveat, safety review, and receipt.", "problem": "Agents need prior-dose, interval, eye, and safety receipts before routing injection scheduling.", "receipts": ["patient_ref", "ranibizumab_ref", "dose_scope", "review_status", "decision"]},
    {"id": "ophthalmologyinjection.aflibercept_interval_review_packet", "name": "Aflibercept Interval Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.aflibercept", "dailymed.labels", "fda.medwatch"], "one": "Review aflibercept injection intervals with drug/source scope, eye laterality, missed-visit caveat, and receipt.", "problem": "Agents need injection interval and missed-visit receipts before routing retinal medication follow-up.", "receipts": ["patient_ref", "aflibercept_ref", "interval_scope", "review_status", "decision"]},
    {"id": "ophthalmologydevice.oct_device_result_handoff_packet", "name": "OCT Device Result Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.medical_devices", "nei.age_related_macular_degeneration", "hhs.hipaa_privacy_rule"], "one": "Prepare OCT result handoffs with device/source scope, image date caveat, retina-clinic recipient, and receipt.", "problem": "Agents need device, image-date, and recipient receipts before routing OCT result summaries.", "receipts": ["patient_ref", "oct_device_ref", "result_scope", "handoff_status", "decision"]},
    {"id": "ophthalmologydevice.home_tonometry_device_packet", "name": "Home Tonometry Device Packet", "cat": "data_validation", "score": 48, "sources": ["fda.home_use_devices", "nei.glaucoma", "hhs.hipaa_security_rule"], "one": "Validate home tonometry device packets with device/source scope, reading context, privacy boundary, and review receipt.", "problem": "Agents need device and reading-context receipts before routing home eye-pressure summaries.", "receipts": ["patient_ref", "tonometry_device_ref", "reading_scope", "privacy_status", "decision"]},
    {"id": "ophthalmologydispensing.glaucoma_drop_dispense_education_packet", "name": "Glaucoma Drop Dispense Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.latanoprost_ophthalmic", "medlineplus.timolol_ophthalmic", "fda.medication_guides"], "one": "Track glaucoma drop dispensing with product/source scope, technique and contamination education, and receipt.", "problem": "Agents need product and education receipts before closing eye-drop dispensing tasks.", "receipts": ["patient_ref", "glaucoma_drop_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "ophthalmologydispensing.ophthalmic_drop_storage_packet", "name": "Ophthalmic Drop Storage Packet", "cat": "security_compliance", "score": 48, "sources": ["dailymed.labels", "fda.drug_recalls", "hhs.hipaa_security_rule"], "one": "Check ophthalmic drop storage and expiry with product/source scope, contamination caveat, quarantine owner, and receipt.", "problem": "Agents need storage, expiry, and recall receipts before routing ophthalmic inventory follow-up.", "receipts": ["clinic_ref", "ophthalmic_drop_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "ophthalmologydispensing.intravitreal_drug_cold_chain_packet", "name": "Intravitreal Drug Cold Chain Packet", "cat": "security_compliance", "score": 49, "sources": ["medlineplus.ranibizumab", "medlineplus.aflibercept", "hhs.hipaa_security_rule"], "one": "Check intravitreal drug cold-chain packets with product/source scope, temperature caveat, delivery status, and receipt.", "problem": "Agents need cold-chain, product, and delivery receipts before closing retinal injection medication tasks.", "receipts": ["clinic_ref", "intravitreal_drug_ref", "cold_chain_scope", "delivery_status", "decision"]},
    {"id": "ophthalmologybenefits.glaucoma_test_benefit_packet", "name": "Glaucoma Test Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.glaucoma_tests", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare glaucoma test benefit packets with screening/source scope, risk-factor caveat, payer status, and receipt.", "problem": "Agents need screening, risk, and payer receipts before explaining glaucoma test coverage.", "receipts": ["patient_ref", "benefit_ref", "glaucoma_test_scope", "coverage_status", "decision"]},
    {"id": "ophthalmologybenefits.retinal_injection_benefit_packet", "name": "Retinal Injection Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["medlineplus.ranibizumab", "medlineplus.aflibercept", "cms.ehb"], "one": "Prepare retinal injection benefit packets with drug/source scope, diagnosis and site-of-care caveat, payer status, and receipt.", "problem": "Agents need drug, diagnosis, site-of-care, and payer receipts before routing retinal injection benefits.", "receipts": ["patient_ref", "benefit_ref", "retinal_injection_scope", "coverage_status", "decision"]},
    {"id": "ophthalmologyauth.glaucoma_drop_prior_authorization_packet", "name": "Glaucoma Drop Prior Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.prior_authorization", "medlineplus.latanoprost_ophthalmic", "dailymed.labels"], "one": "Prepare glaucoma drop prior authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need diagnosis, eye-drop, prior therapy, and payer receipts before routing glaucoma authorizations.", "receipts": ["patient_ref", "authorization_ref", "glaucoma_drop_scope", "evidence_status", "decision"]},
    {"id": "ophthalmologyauth.anti_vegf_prior_authorization_packet", "name": "Anti-VEGF Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "medlineplus.ranibizumab", "nei.age_related_macular_degeneration"], "one": "Prepare anti-VEGF prior authorizations with retinal diagnosis/source scope, injection history, payer caveat, and receipt.", "problem": "Agents need retinal diagnosis, medication, injection evidence, and payer receipts before routing anti-VEGF authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "anti_vegf_scope", "evidence_status", "decision"]},
    {"id": "ophthalmologyadverseevent.eye_drop_adverse_event_packet", "name": "Eye Drop Adverse Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medwatch", "medlineplus.timolol_ophthalmic", "dailymed.labels"], "one": "Route eye-drop adverse events with product/source scope, ocular/systemic severity caveat, FDA context, and receipt.", "problem": "Agents need eye-drop product, symptom, severity, and reviewer receipts before routing safety-event follow-up.", "receipts": ["patient_ref", "eye_drop_ref", "event_scope", "review_status", "decision"]},
    {"id": "ophthalmologyadverseevent.intravitreal_injection_event_packet", "name": "Intravitreal Injection Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.ranibizumab", "medlineplus.aflibercept"], "one": "Route intravitreal injection events with drug/source scope, vision-symptom severity caveat, FDA context, and receipt.", "problem": "Agents need retinal injection, symptom, severity, and reviewer receipts before routing urgent safety follow-up.", "receipts": ["patient_ref", "intravitreal_injection_ref", "event_scope", "review_status", "decision"]},
    {"id": "ophthalmologyrecall.ophthalmic_drug_device_recall_notice_packet", "name": "Ophthalmic Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare ophthalmic drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending ophthalmology recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Glaucoma or retinal medication history, latanoprost adherence, timolol safety review, eye-drop technique check, glaucoma test follow-up, anti-VEGF injection history, AMD handoff, diabetic-retinopathy handoff, post-injection symptom escalation, or dilated exam follow-up completed without patient/source scope, eye/laterality caveat, medication/injection boundary, eye-care/pharmacist review, and receipt", "url": URLS["nei.glaucoma"], "reason": "Ophthalmology medication workflows can affect vision, glaucoma control, retinal disease, intravitreal injection safety, urgent symptoms, adherence, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use glaucoma medication history, retinal medication history, latanoprost adherence, timolol safety, eye-drop technique, glaucoma test, anti-VEGF history, AMD/diabetic-retinopathy handoff, post-injection escalation, and dilated exam packets."},
    {"item": "Ranibizumab or aflibercept prior-dose/interval review, OCT result handoff, home tonometry validation, intravitreal drug cold-chain, retinal injection benefit, or retinal injection authorization completed without drug/device/source scope, eye laterality, image/date, temperature, diagnosis, payer context, and receipt", "url": URLS["medlineplus.ranibizumab"], "reason": "Retinal injection and eye-device workflows combine intravitreal drugs, imaging devices, laterality, injection intervals, cold chain, site of care, and payer boundaries.", "risk": "financial", "safe_alternative": "Use ranibizumab prior-dose, aflibercept interval, OCT handoff, tonometry validation, cold-chain, retinal injection benefit, and anti-VEGF authorization packets."},
    {"item": "Glaucoma drop dispensing, ophthalmic drop storage, glaucoma test benefit, glaucoma drop authorization, eye-drop adverse event, intravitreal injection event, ophthalmic drug recall, or ophthalmic device recall completed without product/source scope, affected patient match, severity caveat, authorized recipient, opt-out, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "Ophthalmic dispensing, authorization, adverse-event, and recall workflows can create vision-safety or privacy risk when product, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use glaucoma drop dispense, ophthalmic storage, glaucoma benefit/auth, eye-drop adverse-event, intravitreal injection event, and ophthalmic recall notice packets."},
    {"item": "Home vision, OCT, tonometry, fundus camera, ophthalmic injector, implant, or eye-device result treated as clinical source data without device identity, source handle, date, reviewer, privacy boundary, and receipt", "url": URLS["fda.medical_devices"], "reason": "Eye-device data can be sensitive and can drive urgent or costly care decisions when device identity, date, and reviewer context are missing.", "risk": "privacy", "safe_alternative": "Use OCT result handoff, home tonometry device packet, device benefit, and reviewer receipts before acting on device data."},
    {"item": "Patient messages about vision loss, eye pain, post-injection symptoms, glaucoma nonadherence, retinal injection scheduling, eye-drop changes, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Ophthalmology symptoms and retinal injection workflows can be urgent and messages may expose protected health information or create unsafe delays.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts."},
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
    marker = "## Batch 131 - Ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NEI glaucoma, age-related macular degeneration, diabetic retinopathy and dilated eye exams; CDC vision health; MedlinePlus glaucoma, macular degeneration, diabetic eye problems, latanoprost, timolol, ranibizumab, aflibercept and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; Medicare glaucoma tests and eye exams; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["ophthalmology glaucoma medication adherence technique test and safety workflow", "retinal anti-VEGF injection history handoff interval and symptom escalation workflow", "ophthalmology device OCT tonometry cold-chain and result handoff workflow", "ophthalmology benefit authorization adverse-event and recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["latanoprost adherence endpoint", "post injection eye symptom escalation endpoint", "anti VEGF prior authorization endpoint", "home tonometry validation endpoint", "ophthalmic drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["ophthalmology pharmacy review worker", "retinal injection interval worker", "eye device data validation worker", "ophthalmology authorization worker", "ophthalmology adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["glaucoma medication reviewer", "retinal injection reviewer", "eye device data reviewer", "ophthalmology prior authorization reviewer", "ophthalmic recall notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["ophthalmology pharmacy MCP tool", "glaucoma retinal medication MCP tool", "ophthalmology device benefit MCP tool", "anti VEGF authorization MCP tool", "ophthalmic recall notice MCP tool"])
    write_json(ROOT / "catalog" / "ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.ophthalmology_pharmacy_glaucoma_retinal_injection_device_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Ophthalmology Pharmacy, Glaucoma/Retinal Medications, Injection And Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 131 completed: `{NOW}`

This slice adds glaucoma medication histories, retinal medication histories,
latanoprost adherence, timolol safety reviews, eye-drop technique checks,
glaucoma test follow-up, anti-VEGF injection histories, AMD and diabetic
retinopathy injection handoffs, post-injection symptom escalation, dilated exam
follow-up, ranibizumab prior-dose review, aflibercept interval review, OCT
result handoffs, home tonometry validation, glaucoma drop dispensing,
ophthalmic drop storage, intravitreal drug cold-chain checks, glaucoma test and
retinal injection benefits, glaucoma drop and anti-VEGF authorizations, eye-drop
and intravitreal injection adverse events, and ophthalmic drug/device recall
notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Glaucoma workflows need patient, eye, laterality, drop product, adherence,
  intraocular-pressure, technique, education, and eye-care/pharmacist-review
  receipts.
- Retinal workflows need AMD/diabetic-retinopathy diagnosis, injection drug,
  interval, laterality, OCT/exam date, urgent symptom, and retina-clinic
  receipts.
- Ophthalmology device and cold-chain workflows need device identity, source,
  reading/image date, privacy, product, temperature, delivery, and reviewer
  receipts.
- Ophthalmology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and clinician-review
  receipts.

## Honest Gaps

- No package was installed and no NEI, CDC, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, ophthalmology EHR, pharmacy system, retina clinic system,
  device platform, payer portal, authorization platform, inventory system,
  messaging platform, or production eye-care system was executed or called by
  this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any ophthalmology pharmacy,
  glaucoma/retinal medication, injection, device, benefit, authorization,
  dispensing, adverse-event, messaging, recall, or production care integration
  is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 131 Expansion"
    text = path.read_text() if path.exists() else "# Ophthalmology Pharmacy / Glaucoma / Retina / Injection / Device / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Ophthalmology pharmacy: glaucoma and retinal medication histories, latanoprost
  adherence, timolol safety, eye-drop technique, glaucoma test follow-up, and
  dilated retinal exam follow-up.
- Retinal injection operations: anti-VEGF injection histories, AMD and diabetic
  retinopathy handoffs, post-injection escalation, ranibizumab prior-dose
  review, aflibercept interval review, and intravitreal cold-chain checks.
- Device, benefits, authorization, adverse event, and recall: OCT handoffs,
  home tonometry validation, glaucoma/retinal benefits, glaucoma and anti-VEGF
  authorizations, eye-drop/injection events, and recall notices.

Representative Batch 131 action IDs:

{action_ids}

Primary Batch 131 report:

```text
/home/username/code_projects/common-capability-actions/reports/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 131 added ophthalmology pharmacy, glaucoma/retinal medication, injection
and device benefit, prior authorization, dispensing, adverse-event, and recall
workflow actions. High-fit additions include glaucoma medication history,
retinal medication history, latanoprost adherence, timolol safety, eye-drop
technique, glaucoma test follow-up, anti-VEGF injection history, AMD and
diabetic-retinopathy injection handoffs, post-injection escalation, dilated exam
follow-up, ranibizumab prior-dose review, aflibercept interval review, OCT
handoffs, home tonometry validation, glaucoma drop dispensing, ophthalmic drop
storage, intravitreal cold chain, glaucoma and retinal benefits, glaucoma and
anti-VEGF authorizations, eye-drop/injection adverse events, and ophthalmic
drug/device recall notices.

Strategic finding:

Teleon should treat ophthalmology pharmacy and retina support as patient, eye,
laterality, diagnosis, medication, injection, device, imaging, cold-chain,
benefit, authorization, adverse-event, recall, authorized-recipient, and
clinician/pharmacist-review receipt work. Agents need source, product/device,
diagnosis, payer, reviewer, urgency, interval, reading/image date, and message
receipts before summarizing, messaging, authorizing, dispensing, notifying, or
closing these workflows.

No packages were installed. No NEI, CDC, MedlinePlus, DailyMed, RxNorm, FDA,
Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API, secret, browser,
container, ophthalmology EHR, pharmacy system, retina clinic system, device
platform, payer portal, authorization platform, inventory system, messaging
platform, or production eye-care system was used by this batch.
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
        "NEI glaucoma, age-related macular degeneration, diabetic retinopathy and dilated eye exams; CDC vision health; MedlinePlus glaucoma, macular degeneration, diabetic eye problems, latanoprost, timolol, ranibizumab, aflibercept and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; Medicare glaucoma tests and eye exams; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio sources",
        "Ophthalmology pharmacy workflows covering glaucoma medication history, retinal medication history, latanoprost adherence, timolol safety, eye-drop technique, glaucoma testing, anti-VEGF histories, AMD/diabetic-retinopathy handoffs, post-injection escalation, and dilated exam follow-up",
        "Ophthalmology injection, device, dispensing, benefit, authorization, adverse-event, and recall workflows covering ranibizumab/aflibercept intervals, OCT handoffs, home tonometry, eye-drop dispensing/storage, intravitreal cold chain, benefits, authorizations, adverse events, and recall notices",
    ]
    state["batch_131"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_131"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 131 - Ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Glaucoma workflows need patient, eye, laterality, drop product, adherence,
  intraocular-pressure, technique, education, and eye-care/pharmacist-review
  receipts.
- Retinal workflows need AMD/diabetic-retinopathy diagnosis, injection drug,
  interval, laterality, OCT/exam date, urgent symptom, and retina-clinic
  receipts.
- Ophthalmology device and cold-chain workflows need device identity, source,
  reading/image date, privacy, product, temperature, delivery, and reviewer
  receipts.
- Ophthalmology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and clinician-review
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NEI, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  ophthalmology EHR, pharmacy system, retina clinic system, device platform,
  payer portal, authorization platform, inventory system, messaging platform, or
  production eye-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 131" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 131

Completed ophthalmology pharmacy, glaucoma and retinal medications, injection
and device benefits, authorization, dispensing, adverse-event, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit ophthalmology pharmacy, glaucoma/retinal medication,
injection/device benefit, authorization, dispensing, adverse-event, and recall
candidates:

- `ophthalmologypharmacy.glaucoma_medication_history_packet`
- `ophthalmologypharmacy.retinal_medication_history_packet`
- `glaucomapharmacy.eye_drop_technique_check_packet`
- `retinapharmacy.anti_vegf_injection_history_packet`
- `retinapharmacy.amd_injection_handoff_packet`
- `retinapharmacy.post_injection_symptom_escalation_packet`
- `ophthalmologydevice.oct_device_result_handoff_packet`
- `ophthalmologybenefits.retinal_injection_benefit_packet`
- `ophthalmologyauth.anti_vegf_prior_authorization_packet`
- `ophthalmologyrecall.ophthalmic_drug_device_recall_notice_packet`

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
