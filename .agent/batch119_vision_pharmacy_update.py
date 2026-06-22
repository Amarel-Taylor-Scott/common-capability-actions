#!/usr/bin/env python3
"""Append Batch 119 vision pharmacy, ophthalmic medication, optometry support, benefits, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 119
SLICE = "vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("cdc.vision_health", "CDC Vision And Eye Health", "https://www.cdc.gov/vision-health/", "CDC", "Official CDC context for vision and eye health."),
    ("nei.dilated_eye_exam", "NEI Dilated Eye Exam", "https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam", "National Eye Institute", "Official NEI context for dilated eye exams."),
    ("nei.diabetic_retinopathy", "NEI Diabetic Retinopathy", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy", "National Eye Institute", "Official NEI context for diabetic retinopathy."),
    ("nei.glaucoma", "NEI Glaucoma", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/glaucoma", "National Eye Institute", "Official NEI context for glaucoma."),
    ("nei.cataracts", "NEI Cataracts", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts", "National Eye Institute", "Official NEI context for cataracts."),
    ("nei.amd", "NEI Age-Related Macular Degeneration", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration", "National Eye Institute", "Official NEI context for age-related macular degeneration."),
    ("nei.low_vision", "NEI Low Vision", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/low-vision", "National Eye Institute", "Official NEI context for low vision."),
    ("nei.childrens_vision", "NEI Children's Vision", "https://www.nei.nih.gov/eye-health-information/healthy-vision/childrens-vision", "National Eye Institute", "Official NEI context for children's vision."),
    ("fda.contact_lenses", "FDA Contact Lenses", "https://www.fda.gov/medical-devices/consumer-products/contact-lenses", "FDA", "Official FDA context for contact lenses and lens-care products."),
    ("ftc.eyeglass_rule", "FTC Eyeglass Rule", "https://www.ftc.gov/business-guidance/resources/complying-eyeglass-rule", "FTC", "Official FTC context for eyeglass prescriptions."),
    ("ftc.contact_lens_rule", "FTC Contact Lens Rule", "https://www.ftc.gov/business-guidance/resources/contact-lens-rule-guide-prescribers-sellers", "FTC", "Official FTC context for contact lens prescription rules."),
    ("medlineplus.eye_care", "MedlinePlus Eye Care", "https://medlineplus.gov/eyecare.html", "National Library of Medicine", "Official MedlinePlus context for eye care."),
    ("medlineplus.eye_diseases", "MedlinePlus Eye Diseases", "https://medlineplus.gov/eyediseases.html", "National Library of Medicine", "Official MedlinePlus context for eye diseases."),
    ("medlineplus.eye_injuries", "MedlinePlus Eye Injuries", "https://medlineplus.gov/eyeinjuries.html", "National Library of Medicine", "Official MedlinePlus context for eye injuries."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid EPSDT context."),
    ("medicare.eye_exams", "Medicare Eye Exams", "https://www.medicare.gov/coverage/eye-exams", "Medicare.gov", "Official Medicare context for eye-exam coverage."),
    ("medicare.glaucoma_tests", "Medicare Glaucoma Tests", "https://www.medicare.gov/coverage/glaucoma-tests", "Medicare.gov", "Official Medicare context for glaucoma-test coverage."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("cms.ehb", "CMS Essential Health Benefits", "https://www.cms.gov/marketplace/resources/data/essential-health-benefits", "Centers for Medicare & Medicaid Services", "Official CMS essential-health-benefits data context."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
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
        "deterministic_first_path": str(spec.get("det", "collect_vision_pharmacy_ophthalmic_optometry_optical_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_vision_pharmacy_ophthalmic_optometry_optical_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_optometrist_ophthalmologist_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_eye_condition_medication_device_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_eye_condition_medication_device_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_vision_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_vision_pharmacy_ophthalmic_optometry_optical_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_vision_pharmacy_ophthalmic_optometry_optical_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_eye_condition_medication_device_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_vision_pharmacy_ophthalmic_optometry_optical_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_eye_condition_medication_device_benefit_authorization_recall_ref",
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
    {"id": "visionpharmacy.ophthalmic_medication_history_packet", "name": "Ophthalmic Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.eye_care", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare ophthalmic medication-history packets with active eye medication scope, allergy/condition caveat, optometrist/ophthalmologist/pharmacist review, and receipt.", "problem": "Agents need eye-medication history and reviewer receipts before routing ophthalmic care, benefit, or refill support.", "receipts": ["patient_ref", "eye_medication_list_ref", "history_scope", "review_status", "decision"]},
    {"id": "visionpharmacy.eye_drop_administration_counseling_packet", "name": "Eye Drop Administration Counseling Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.eye_care", "dailymed.labels", "fda.medication_guides"], "one": "Prepare eye-drop administration counseling with drug/source scope, technique caveat, patient questions, reviewer, and receipt.", "problem": "Agents need drug, technique, and review receipts before sending patient-facing eye-drop counseling.", "receipts": ["patient_ref", "eye_drop_ref", "counseling_scope", "review_status", "decision"]},
    {"id": "visionpharmacy.glaucoma_drop_adherence_packet", "name": "Glaucoma Drop Adherence Packet", "cat": "human_approval_review", "score": 50, "sources": ["nei.glaucoma", "dailymed.labels", "medicare.glaucoma_tests"], "one": "Route glaucoma drop adherence packets with diagnosis/source scope, refill evidence, pressure-test caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need glaucoma, adherence, and review receipts before outreach or prescriber handoff.", "receipts": ["patient_ref", "glaucoma_ref", "drop_adherence_scope", "review_status", "decision"]},
    {"id": "visionpharmacy.dry_eye_therapy_review_packet", "name": "Dry Eye Therapy Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.eye_diseases", "dailymed.labels", "twilio.messaging_compliance"], "one": "Review dry-eye therapy with symptom/source scope, medication/product caveat, authorized message boundary, and receipt.", "problem": "Agents need symptom, product, and message receipts before routing dry-eye follow-up.", "receipts": ["patient_ref", "dry_eye_ref", "therapy_scope", "message_status", "decision"]},
    {"id": "visionpharmacy.contact_lens_solution_safety_packet", "name": "Contact Lens Solution Safety Packet", "cat": "healthcare_admin", "score": 49, "sources": ["fda.contact_lenses", "ftc.contact_lens_rule", "medlineplus.eye_care"], "one": "Prepare contact-lens solution safety packets with product/source scope, hygiene caveat, prescription/device boundary, and receipt.", "problem": "Agents need product and device receipts before routing contact-lens solution or hygiene support.", "receipts": ["patient_ref", "contact_lens_solution_ref", "product_scope", "review_status", "decision"]},
    {"id": "visionpharmacy.ocular_allergy_medication_packet", "name": "Ocular Allergy Medication Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.eye_diseases", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare ocular-allergy medication packets with symptom/drug source scope, contraindication caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need allergy-medication and symptom-scope receipts before patient-facing support.", "receipts": ["patient_ref", "ocular_allergy_ref", "medication_scope", "review_status", "decision"]},
    {"id": "ophthalmicpharmacy.post_cataract_drop_schedule_packet", "name": "Post Cataract Drop Schedule Packet", "cat": "human_approval_review", "score": 50, "sources": ["nei.cataracts", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate post-cataract drop schedules with procedure/source scope, regimen caveat, authorized reminder boundary, and receipt.", "problem": "Agents need procedure, medication, and message receipts before sending postoperative drop reminders.", "receipts": ["patient_ref", "procedure_ref", "drop_schedule_scope", "message_status", "decision"]},
    {"id": "ophthalmicpharmacy.anti_infective_eye_drop_review_packet", "name": "Anti-Infective Eye Drop Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.eye_diseases", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route anti-infective eye-drop review with infection/source scope, drug caveat, escalation criteria, clinician review, and receipt.", "problem": "Agents need infection and anti-infective receipts before routing ophthalmic medication follow-up.", "receipts": ["patient_ref", "anti_infective_ref", "infection_scope", "review_status", "decision"]},
    {"id": "ophthalmicpharmacy.steroid_eye_drop_monitoring_packet", "name": "Steroid Eye Drop Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "fda.medwatch", "hhs.hipaa_privacy_rule"], "one": "Monitor steroid eye-drop workflows with drug/source scope, risk caveat, follow-up owner, adverse-event context, and receipt.", "problem": "Agents need steroid-risk and follow-up receipts before routing monitoring tasks.", "receipts": ["patient_ref", "steroid_drop_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "ophthalmicpharmacy.retinal_injection_premedication_packet", "name": "Retinal Injection Premedication Packet", "cat": "human_approval_review", "score": 49, "sources": ["nei.amd", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare retinal-injection premedication packets with condition/procedure source scope, medication caveat, consent/review status, and receipt.", "problem": "Agents need retinal condition, procedure, and medication receipts before routing injection-support workflows.", "receipts": ["patient_ref", "retinal_procedure_ref", "premedication_scope", "consent_status", "decision"]},
    {"id": "ophthalmicpharmacy.pediatric_ophthalmic_medication_packet", "name": "Pediatric Ophthalmic Medication Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nei.childrens_vision", "dailymed.labels", "medicaid.epsdt"], "one": "Prepare pediatric ophthalmic medication packets with child/source scope, guardian consent, benefit caveat, clinician review, and receipt.", "problem": "Agents need pediatric, guardian, and medication receipts before routing child eye-medication support.", "receipts": ["patient_ref", "guardian_ref", "pediatric_medication_scope", "consent_status", "decision"]},
    {"id": "optometrypharmacy.contact_lens_red_eye_triage_packet", "name": "Contact Lens Red Eye Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.contact_lenses", "medlineplus.eye_injuries", "twilio.messaging_compliance"], "one": "Route contact-lens red-eye triage with symptom/device source scope, urgent caveat, authorized message, and receipt.", "problem": "Agents need symptom, device, urgency, and message receipts before routing contact-lens red-eye follow-up.", "receipts": ["patient_ref", "contact_lens_ref", "red_eye_scope", "triage_status", "decision"]},
    {"id": "optometrypharmacy.myopia_control_medication_packet", "name": "Myopia Control Medication Packet", "cat": "human_approval_review", "score": 48, "sources": ["nei.childrens_vision", "medlineplus.eye_care", "hhs.hipaa_privacy_rule"], "one": "Prepare myopia-control medication packets with child/source scope, treatment caveat, guardian consent, and clinician receipt.", "problem": "Agents need pediatric vision and consent receipts before routing myopia-control medication workflows.", "receipts": ["patient_ref", "guardian_ref", "myopia_control_scope", "review_status", "decision"]},
    {"id": "optometrypharmacy.diabetic_eye_medication_handoff_packet", "name": "Diabetic Eye Medication Handoff Packet", "cat": "human_approval_review", "score": 49, "sources": ["nei.diabetic_retinopathy", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare diabetic-eye medication handoffs with condition/source scope, medication caveat, care-team recipient, and receipt.", "problem": "Agents need diabetic-eye, medication, and authorized-recipient receipts before routing care-team handoffs.", "receipts": ["patient_ref", "diabetic_eye_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "optometrypharmacy.low_vision_medication_review_packet", "name": "Low Vision Medication Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["nei.low_vision", "medlineplus.eye_diseases", "hhs.hipaa_privacy_rule"], "one": "Review low-vision medication support with functional/source scope, medication-access caveat, clinician/pharmacist review, and receipt.", "problem": "Agents need functional-vision and medication receipts before routing low-vision support.", "receipts": ["patient_ref", "low_vision_ref", "medication_access_scope", "review_status", "decision"]},
    {"id": "opticaldispensing.contact_lens_solution_dispense_packet", "name": "Contact Lens Solution Dispense Packet", "cat": "healthcare_admin", "score": 48, "sources": ["fda.contact_lenses", "ftc.contact_lens_rule", "hhs.hipaa_privacy_rule"], "one": "Track contact-lens solution dispensing with product/source scope, lens-prescription boundary, patient education, and receipt.", "problem": "Agents need product, prescription-boundary, and dispensing receipts before routing optical product support.", "receipts": ["patient_ref", "solution_ref", "dispensing_scope", "review_status", "decision"]},
    {"id": "opticaldispensing.ophthalmic_sample_log_packet", "name": "Ophthalmic Sample Log Packet", "cat": "security_compliance", "score": 49, "sources": ["dailymed.labels", "hhs.hipaa_security_rule", "fda.medication_guides"], "one": "Maintain ophthalmic sample logs with product/source scope, custody, patient assignment, security boundary, and receipt.", "problem": "Agents need custody and assignment receipts before routing sample inventory or patient handoff tasks.", "receipts": ["clinic_ref", "sample_ref", "custody_scope", "assignment_status", "decision"]},
    {"id": "opticaldispensing.eye_drop_storage_expiry_packet", "name": "Eye Drop Storage Expiry Packet", "cat": "security_compliance", "score": 49, "sources": ["dailymed.labels", "fda.drug_recalls", "hhs.hipaa_security_rule"], "one": "Check eye-drop storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.", "problem": "Agents need storage, expiry, and recall receipts before routing ophthalmic stock follow-up.", "receipts": ["clinic_ref", "eye_drop_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "visionadverseevent.eye_drop_adverse_event_packet", "name": "Eye Drop Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route eye-drop adverse events with drug/source scope, severity caveat, FDA reporting context, clinician/pharmacist review, and receipt.", "problem": "Agents need adverse-event and review receipts before routing eye-drop safety follow-up.", "receipts": ["patient_ref", "eye_drop_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "visionadverseevent.contact_lens_solution_reaction_packet", "name": "Contact Lens Solution Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.contact_lenses", "fda.medwatch", "medlineplus.eye_injuries"], "one": "Route contact-lens solution reactions with product/device source scope, severity caveat, urgent escalation, and review receipt.", "problem": "Agents need product, device, event, and escalation receipts before routing contact-lens reaction workflows.", "receipts": ["patient_ref", "solution_ref", "reaction_scope", "review_status", "decision"]},
    {"id": "visionadverseevent.ophthalmic_device_medication_event_packet", "name": "Ophthalmic Device Medication Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.contact_lenses", "fda.medwatch", "dailymed.labels"], "one": "Route ophthalmic device plus medication events with device/drug source scope, severity caveat, reviewer, and receipt.", "problem": "Agents need device, medication, and safety-event receipts before routing combined ophthalmic follow-up.", "receipts": ["patient_ref", "device_ref", "event_scope", "review_status", "decision"]},
    {"id": "visionbenefits.ophthalmic_medication_coverage_packet", "name": "Ophthalmic Medication Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.eye_exams", "medicaid.epsdt", "healthcaregov.essential_health_benefits"], "one": "Prepare ophthalmic medication coverage packets with payer/source scope, service/drug caveat, consent, and receipt.", "problem": "Agents need payer and scope receipts before explaining ophthalmic medication or eye-service coverage.", "receipts": ["patient_ref", "payer_ref", "coverage_scope", "consent_status", "decision"]},
    {"id": "visionbenefits.contact_lens_solution_benefit_packet", "name": "Contact Lens Solution Benefit Packet", "cat": "finance_accounting", "score": 47, "sources": ["fda.contact_lenses", "ftc.contact_lens_rule", "healthcaregov.essential_health_benefits"], "one": "Prepare contact-lens solution benefit packets with product/source scope, plan caveat, prescription boundary, and receipt.", "problem": "Agents need product, prescription, and benefit receipts before routing optical supply cost explanations.", "receipts": ["patient_ref", "benefit_ref", "product_scope", "coverage_status", "decision"]},
    {"id": "visionauth.ophthalmic_medication_prior_authorization_packet", "name": "Ophthalmic Medication Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "dailymed.labels"], "one": "Prepare ophthalmic medication prior-authorizations with drug/source scope, clinical evidence, payer caveat, and receipt.", "problem": "Agents need medication, evidence, and payer receipts before routing ophthalmic prior authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "visionrecall.ophthalmic_drug_device_recall_notice_packet", "name": "Ophthalmic Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "fda.contact_lenses"], "one": "Prepare ophthalmic drug/device recall notices with product/source scope, affected patient match, authorized message, and review receipt.", "problem": "Agents need recall, product, patient-match, and recipient receipts before sending ophthalmic recall notices.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Vision pharmacy medication history, eye-drop counseling, glaucoma adherence, dry-eye therapy, contact-lens solution, or ocular allergy action completed without patient/source scope, medication/product caveat, ophthalmologist/optometrist/pharmacist review, and receipt", "url": URLS["dailymed.labels"], "reason": "Vision pharmacy workflows can affect eye medication safety, adherence, contact-lens product use, symptoms, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use ophthalmic medication history, eye-drop counseling, glaucoma adherence, dry-eye therapy, contact-lens solution safety, and ocular allergy medication packets."},
    {"item": "Ophthalmic postop cataract drops, anti-infective drops, steroid drop monitoring, retinal injection premedication, or pediatric ophthalmic medication workflow completed without procedure/condition/source scope, monitoring caveat, authorized caregiver where relevant, clinician review, and receipt", "url": URLS["nei.cataracts"], "reason": "Ophthalmic medication workflows can blur postoperative, infectious, steroid-monitoring, retinal, pediatric, consent, and caregiver boundaries.", "risk": "unsafe", "safe_alternative": "Use post-cataract drop schedule, anti-infective eye-drop review, steroid eye-drop monitoring, retinal injection premedication, and pediatric ophthalmic medication packets."},
    {"item": "Optometry red-eye triage, myopia-control medication, diabetic-eye medication handoff, low-vision medication review, contact-lens solution dispensing, sample log, or storage-expiry workflow completed without eye-condition/source scope, device/product scope, privacy/security boundary, reviewer, and receipt", "url": URLS["fda.contact_lenses"], "reason": "Optometry and optical workflows need eye-condition, device, product, storage, custody, and reviewer receipts before routing messages or inventory actions.", "risk": "privacy", "safe_alternative": "Use contact-lens red-eye triage, myopia-control medication, diabetic-eye medication handoff, low-vision medication review, contact-lens solution dispense, sample log, and storage-expiry packets."},
    {"item": "Eye-drop adverse event, contact-lens solution reaction, ophthalmic device-medication event, drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, clinician/pharmacist review, and receipt", "url": URLS["fda.medwatch"], "reason": "Ophthalmic adverse-event and recall workflows can create patient-safety or privacy risk when product, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use eye-drop adverse event, contact-lens solution reaction, ophthalmic device-medication event, and ophthalmic drug/device recall notice packets."},
    {"item": "Ophthalmic medication benefit, contact-lens solution benefit, medication prior authorization, pediatric coverage, or patient message completed without payer/source context, product/service scope, evidence, financial consent, authorized recipient, and receipt", "url": URLS["healthcaregov.essential_health_benefits"], "reason": "Vision benefits and authorization workflows vary by payer, product, service, plan, evidence, patient consent, and authorized recipient.", "risk": "financial", "safe_alternative": "Use ophthalmic medication coverage, contact-lens solution benefit, and ophthalmic medication prior-authorization packets."},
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
    marker = "## Batch 119 - Vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC vision health, NEI eye-condition context, FDA contact lenses, FTC prescription rules, MedlinePlus eye/drug context, Medicaid EPSDT, Medicare eye exams/glaucoma tests, HealthCare.gov/CMS essential health benefits, DailyMed, RxNorm, FDA MedWatch, recalls, Medication Guides, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["vision pharmacy ophthalmic medication history counseling adherence and allergy workflow", "ophthalmic postop anti-infective steroid retinal injection and pediatric medication workflow", "optometry red-eye myopia diabetic eye and low-vision medication handoff workflow", "optical dispensing sample log storage expiry and product safety workflow", "vision adverse event benefit authorization and recall notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["ophthalmic medication history review endpoint", "glaucoma adherence review endpoint", "contact lens solution safety endpoint", "eye drop adverse event routing endpoint", "ophthalmic drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["ophthalmic medication review worker", "post cataract drop reminder worker", "contact lens red eye triage worker", "ophthalmic sample log worker", "vision recall notice worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["ophthalmic medication-history reviewer", "glaucoma drop adherence reviewer", "post-cataract drop schedule reviewer", "contact-lens reaction reviewer", "vision benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["ophthalmic medication review MCP tool", "contact lens solution safety MCP tool", "eye drop adverse event MCP tool", "vision benefit authorization MCP tool", "ophthalmic recall notice MCP tool"])
    write_json(ROOT / "catalog" / "vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.vision_pharmacy_ophthalmic_optometry_optical_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Vision Pharmacy, Ophthalmic Medications, Optometry Medication Support, Optical Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 119 completed: `{NOW}`

This slice adds ophthalmic medication-history review, eye-drop administration
counseling, glaucoma drop adherence, dry-eye therapy review, contact-lens
solution safety, ocular-allergy medication support, post-cataract drop
schedules, anti-infective eye-drop review, steroid eye-drop monitoring, retinal
injection premedication, pediatric ophthalmic medication support, contact-lens
red-eye triage, myopia-control medication, diabetic-eye medication handoffs,
low-vision medication review, contact-lens solution dispensing, ophthalmic
sample logs, eye-drop storage and expiry checks, eye-drop adverse events,
contact-lens solution reactions, ophthalmic device-medication events,
ophthalmic medication coverage, contact-lens solution benefits, ophthalmic
medication prior authorization, and ophthalmic drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Vision pharmacy workflows need eye-medication, product, allergy, symptom,
  adherence, condition, and optometrist/ophthalmologist/pharmacist review
  receipts.
- Ophthalmic procedure workflows need cataract, infection, steroid-monitoring,
  retinal, pediatric, consent, guardian, and reminder-message receipts.
- Optometry and optical dispensing workflows need contact-lens, red-eye,
  myopia, diabetic-eye, low-vision, sample-custody, storage, expiry, and product
  safety receipts.
- Vision adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Vision benefit and authorization workflows need payer/source, product/service,
  clinical-evidence, financial-consent, and authorization receipts.

## Honest Gaps

- No package was installed and no CDC, NEI, FDA, FTC, DailyMed, RxNorm,
  MedlinePlus, Medicaid, Medicare, HealthCare.gov, CMS, HHS, NIST, Twilio,
  cloud resource, paid API, secret, browser, container, eye-care EHR,
  optometry system, ophthalmology system, optical dispensing system, pharmacy
  system, payer portal, authorization platform, inventory system, messaging
  platform, or production vision/pharmacy system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any vision pharmacy, ophthalmic,
  optometry, optical, benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 119 Expansion"
    text = path.read_text() if path.exists() else "# Vision Pharmacy / Ophthalmic / Optometry / Optical Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Vision pharmacy: ophthalmic medication history, eye-drop counseling, glaucoma
  adherence, dry-eye therapy, contact-lens solution safety, and ocular allergy
  medication support.
- Ophthalmic pharmacy: post-cataract drop schedules, anti-infective eye-drop
  review, steroid monitoring, retinal injection premedication, and pediatric
  ophthalmic medication support.
- Optometry and optical dispensing: contact-lens red-eye triage, myopia-control
  medication, diabetic-eye medication handoffs, low-vision medication review,
  contact-lens solution dispensing, sample logs, and storage/expiry checks.
- Adverse event, benefits, authorization, and recall: eye-drop adverse events,
  contact-lens solution reactions, ophthalmic device-medication events,
  ophthalmic medication coverage, contact-lens solution benefits, prior
  authorization, and drug/device recall notices.

Representative Batch 119 action IDs:

{action_ids}

Primary Batch 119 report:

```text
/home/username/code_projects/common-capability-actions/reports/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred nineteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 119 added vision pharmacy, ophthalmic medication, optometry medication
support, optical benefits, prior authorization, dispensing, adverse-event, and
recall workflow actions. High-fit additions include ophthalmic medication
history review, eye-drop counseling, glaucoma adherence, dry-eye therapy,
contact-lens solution safety, ocular-allergy medication support, post-cataract
drop schedules, anti-infective eye-drop review, steroid monitoring, retinal
injection premedication, pediatric ophthalmic medication, contact-lens red-eye
triage, myopia-control medication, diabetic-eye handoffs, low-vision medication
review, optical dispensing packets, ophthalmic sample logs, storage/expiry
checks, adverse-event packets, vision benefit packets, prior authorization, and
ophthalmic drug/device recall notices.

Strategic finding:

Teleon should treat vision pharmacy work as patient, eye condition, medication,
device, product, procedure, benefit, authorization, adverse-event, recall,
authorized-recipient, and clinician/pharmacist-review receipt work. Agents need
source, medication, product, payer, reviewer, and message receipts before
summarizing, messaging, authorizing, dispensing, notifying, or closing these
workflows.

No packages were installed. No CDC, NEI, FDA, FTC, DailyMed, RxNorm,
MedlinePlus, Medicaid, Medicare, HealthCare.gov, CMS, HHS, NIST, Twilio,
cloud, paid API, secret, browser, container, eye-care EHR, optometry system,
ophthalmology system, optical dispensing system, pharmacy system, payer portal,
authorization platform, inventory system, messaging platform, or production
vision/pharmacy system was used by this batch.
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
        "CDC vision health, NEI eye condition, FDA contact lenses, FTC eyeglass/contact lens rules, MedlinePlus eye/drug context, Medicaid EPSDT, Medicare eye exams/glaucoma tests, HealthCare.gov/CMS essential health benefits, DailyMed, RxNorm, FDA MedWatch, recalls, Medication Guides, HHS HIPAA, NIST, and Twilio sources",
        "Vision pharmacy and ophthalmic medication workflows covering ophthalmic medication history, eye-drop counseling, glaucoma adherence, dry-eye therapy, contact-lens solution safety, ocular allergy, post-cataract drops, anti-infectives, steroids, retinal injection premedication, and pediatric eye medications",
        "Optometry, optical dispensing, adverse-event, benefits, authorization, and recall workflows covering red-eye triage, myopia-control medication, diabetic-eye handoff, low-vision medication review, solution dispensing, sample logs, storage/expiry, adverse events, payer packets, prior authorization, and recall notices",
    ]
    state["batch_119"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_119"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 119 - Vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Vision pharmacy workflows need eye-medication, product, allergy, symptom,
  adherence, condition, and optometrist/ophthalmologist/pharmacist review
  receipts.
- Ophthalmic procedure workflows need cataract, infection, steroid-monitoring,
  retinal, pediatric, consent, guardian, and reminder-message receipts.
- Optometry and optical dispensing workflows need contact-lens, red-eye,
  myopia, diabetic-eye, low-vision, sample-custody, storage, expiry, and product
  safety receipts.
- Vision adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Vision benefit and authorization workflows need payer/source, product/service,
  clinical-evidence, financial-consent, and authorization receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, NEI, FDA, FTC, DailyMed, RxNorm, MedlinePlus, Medicaid, Medicare,
  HealthCare.gov, CMS, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, eye-care EHR, optometry system, ophthalmology system,
  optical dispensing system, pharmacy system, payer portal, authorization
  platform, inventory system, messaging platform, or production vision/pharmacy
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 119" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 119

Completed vision pharmacy, ophthalmic medications, optometry medication support,
optical benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit vision pharmacy, ophthalmic, optometry, optical dispensing,
benefits, authorization, adverse-event, and recall candidates:

- `visionpharmacy.ophthalmic_medication_history_packet`
- `visionpharmacy.glaucoma_drop_adherence_packet`
- `ophthalmicpharmacy.post_cataract_drop_schedule_packet`
- `ophthalmicpharmacy.steroid_eye_drop_monitoring_packet`
- `optometrypharmacy.contact_lens_red_eye_triage_packet`
- `optometrypharmacy.diabetic_eye_medication_handoff_packet`
- `opticaldispensing.ophthalmic_sample_log_packet`
- `visionadverseevent.eye_drop_adverse_event_packet`
- `visionauth.ophthalmic_medication_prior_authorization_packet`
- `visionrecall.ophthalmic_drug_device_recall_notice_packet`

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
