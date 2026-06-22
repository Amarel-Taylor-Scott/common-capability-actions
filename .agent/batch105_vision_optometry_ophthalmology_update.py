#!/usr/bin/env python3
"""Append Batch 105 vision, optometry, ophthalmology, eyewear, benefits, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 105
SLICE = "vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows"
NEXT_SLICE = "audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows"

SCORE_FIELDS = [
    "frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability",
    "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("cdc.vision_health", "CDC Vision Health", "https://www.cdc.gov/vision-health/", "CDC", "Official CDC context for vision health and eye disorders."),
    ("nei.dilated_eye_exam", "NEI Get A Dilated Eye Exam", "https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam", "National Eye Institute", "Official NEI context for comprehensive dilated eye exams."),
    ("nei.diabetic_retinopathy", "NEI Diabetic Retinopathy", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy", "National Eye Institute", "Official NEI context for diabetic eye disease."),
    ("nei.glaucoma", "NEI Glaucoma", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/glaucoma", "National Eye Institute", "Official NEI context for glaucoma."),
    ("nei.cataracts", "NEI Cataracts", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts", "National Eye Institute", "Official NEI context for cataracts."),
    ("nei.amd", "NEI Age-Related Macular Degeneration", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration", "National Eye Institute", "Official NEI context for age-related macular degeneration."),
    ("nei.low_vision", "NEI Low Vision", "https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/low-vision", "National Eye Institute", "Official NEI context for low vision."),
    ("nei.childrens_vision", "NEI Children's Vision", "https://www.nei.nih.gov/eye-health-information/healthy-vision/childrens-vision", "National Eye Institute", "Official NEI context for children's vision."),
    ("fda.contact_lenses", "FDA Contact Lenses", "https://www.fda.gov/medical-devices/consumer-products/contact-lenses", "FDA", "Official FDA context for contact lenses as medical devices."),
    ("ftc.eyeglass_rule", "FTC Complying With The Eyeglass Rule", "https://www.ftc.gov/business-guidance/resources/complying-eyeglass-rule", "Federal Trade Commission", "Official FTC context for eyeglass prescription release."),
    ("ftc.contact_lens_rule", "FTC Contact Lens Rule", "https://www.ftc.gov/business-guidance/resources/contact-lens-rule-guide-prescribers-sellers", "Federal Trade Commission", "Official FTC context for contact lens prescription release and verification."),
    ("medlineplus.eye_care", "MedlinePlus Eye Care", "https://medlineplus.gov/eyecare.html", "National Library of Medicine", "Official MedlinePlus context for eye care."),
    ("medlineplus.eye_diseases", "MedlinePlus Eye Diseases", "https://medlineplus.gov/eyediseases.html", "National Library of Medicine", "Official MedlinePlus context for eye diseases."),
    ("medlineplus.eye_injuries", "MedlinePlus Eye Injuries", "https://medlineplus.gov/eyeinjuries.html", "National Library of Medicine", "Official MedlinePlus context for eye injuries."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("medicare.eye_exams", "Medicare Eye Exams", "https://www.medicare.gov/coverage/eye-exams", "Medicare.gov", "Official Medicare context for eye exam coverage."),
    ("medicare.glaucoma_tests", "Medicare Glaucoma Tests", "https://www.medicare.gov/coverage/glaucoma-tests", "Medicare.gov", "Official Medicare context for glaucoma test coverage."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("cms.ehb", "CMS Essential Health Benefits", "https://www.cms.gov/marketplace/resources/data/essential-health-benefits", "Centers for Medicare & Medicaid Services", "Official CMS context for essential health benefit data."),
    ("osha.eye_face_protection", "OSHA Eye And Face Protection", "https://www.osha.gov/eye-face-protection", "OSHA", "Official OSHA context for eye and face protection."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("hl7.fhir", "HL7 FHIR", "https://hl7.org/fhir/", "HL7 International", "Primary HL7 FHIR standard source for healthcare data exchange."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_or_primary_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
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
        "deterministic_first_path": str(spec.get("det", "collect_vision_optometry_ophthalmology_eyewear_benefits_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_vision_optometry_ophthalmology_eyewear_benefits_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_exam_condition_eyewear_benefits_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_vision_exam_eyewear_benefits_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_vision_optometry_benefits_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_vision_optometry_ophthalmology_eyewear_benefits_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_vision_optometry_ophthalmology_eyewear_benefits_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_eye_health_prescription_image_benefits_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_eye_exam_condition_benefits_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_vision_exam_eyewear_benefits_recall_ref",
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
    {"id": "vision.eye_exam_intake_packet", "name": "Eye Exam Intake Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.vision_health", "nei.dilated_eye_exam", "hhs.hipaa_privacy_rule"], "one": "Prepare eye-exam intake with patient history, vision concerns, medications/allergies, consent, privacy scope, and receipt.", "problem": "Agents need consented eye-history receipts before routing optometry or ophthalmology exam work.", "receipts": ["patient_ref", "exam_ref", "history_scope", "privacy_status", "decision"]},
    {"id": "vision.visual_acuity_screening_packet", "name": "Visual Acuity Screening Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.vision_health", "nei.childrens_vision", "medlineplus.eye_care"], "one": "Track visual-acuity screening with age/context, screening source, result scope, referral caveat, and receipt.", "problem": "Agents need screening and referral receipts before closing vision-screening workflows.", "receipts": ["patient_ref", "screening_ref", "age_context", "referral_status", "decision"]},
    {"id": "vision.refraction_prescription_packet", "name": "Refraction Prescription Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.eyeglass_rule", "medlineplus.eye_care", "hhs.hipaa_privacy_rule"], "one": "Prepare refraction prescription records with prescription scope, release requirement source, patient request, and receipt.", "problem": "Agents need prescription-release and privacy receipts before routing eyewear prescription requests.", "receipts": ["patient_ref", "prescription_ref", "release_status", "recipient_scope", "decision"]},
    {"id": "vision.eyeglass_order_fit_packet", "name": "Eyeglass Order Fit Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ftc.eyeglass_rule", "medlineplus.eye_care", "hhs.hipaa_privacy_rule"], "one": "Coordinate eyeglass order and fit with prescription scope, lens/frame order state, fitting caveat, and receipt.", "problem": "Agents need prescription and order receipts before routing eyeglass fulfillment or adjustment tasks.", "receipts": ["patient_ref", "prescription_ref", "order_ref", "fit_status", "decision"]},
    {"id": "vision.contact_lens_fit_safety_packet", "name": "Contact Lens Fit Safety Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.contact_lenses", "ftc.contact_lens_rule", "medlineplus.eye_care"], "one": "Prepare contact-lens fit and safety packets with prescription source, device caveat, hygiene instructions, and receipt.", "problem": "Agents need medical-device, fitting, and prescription receipts before routing contact-lens orders or reminders.", "receipts": ["patient_ref", "contact_lens_ref", "fit_status", "safety_caveat", "decision"]},
    {"id": "vision.dilated_eye_exam_packet", "name": "Dilated Eye Exam Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nei.dilated_eye_exam", "cdc.vision_health", "medlineplus.eye_care"], "one": "Prepare dilated-eye-exam packets with risk/source context, exam scope, patient instructions, and clinician receipt.", "problem": "Agents need exam-scope and source receipts before scheduling or explaining dilated eye exams.", "receipts": ["patient_ref", "exam_ref", "risk_context", "instruction_status", "decision"]},
    {"id": "vision.diabetic_eye_exam_recall_packet", "name": "Diabetic Eye Exam Recall Packet", "cat": "notification_alerting", "score": 50, "sources": ["nei.diabetic_retinopathy", "medicare.eye_exams", "twilio.messaging_compliance"], "one": "Send diabetic-eye-exam recall with due status, coverage/source caveat, authorized recipient, opt-out, and receipt.", "problem": "Agents need care-gap, source, and messaging receipts before recalling patients for diabetic eye exams.", "receipts": ["patient_ref", "care_gap_ref", "coverage_source", "message_status", "decision"]},
    {"id": "vision.glaucoma_screening_followup_packet", "name": "Glaucoma Screening Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["nei.glaucoma", "medicare.glaucoma_tests", "twilio.messaging_compliance"], "one": "Route glaucoma screening follow-up with risk/source context, test scope, urgency caveat, message boundary, and receipt.", "problem": "Agents need screening and follow-up receipts before messaging or closing glaucoma-risk tasks.", "receipts": ["patient_ref", "screening_ref", "risk_context", "followup_status", "decision"]},
    {"id": "vision.cataract_referral_packet", "name": "Cataract Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nei.cataracts", "medlineplus.eye_diseases", "hhs.hipaa_privacy_rule"], "one": "Prepare cataract referral packets with symptom/source context, exam records, recipient scope, and receipt.", "problem": "Agents need record-sharing and referral receipts before routing cataract consults.", "receipts": ["patient_ref", "referral_ref", "record_scope", "recipient_status", "decision"]},
    {"id": "vision.macular_degeneration_monitor_packet", "name": "Macular Degeneration Monitor Packet", "cat": "human_approval_review", "score": 49, "sources": ["nei.amd", "medlineplus.eye_diseases", "twilio.messaging_compliance"], "one": "Track macular degeneration monitoring with condition source, symptom-change caveat, follow-up status, and receipt.", "problem": "Agents need condition-monitoring and escalation receipts before routing AMD reminders or follow-ups.", "receipts": ["patient_ref", "condition_ref", "monitoring_status", "followup_status", "decision"]},
    {"id": "vision.dry_eye_followup_packet", "name": "Dry Eye Follow-Up Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.eye_diseases", "medlineplus.eye_care", "twilio.messaging_compliance"], "one": "Route dry-eye follow-up with symptom scope, non-diagnostic caveat, treatment-plan owner, message boundary, and receipt.", "problem": "Agents need symptom and clinician-review receipts before routing dry-eye education or follow-up tasks.", "receipts": ["patient_ref", "symptom_ref", "plan_owner", "message_status", "decision"]},
    {"id": "vision.pediatric_vision_screening_packet", "name": "Pediatric Vision Screening Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nei.childrens_vision", "medicaid.epsdt", "healthcaregov.essential_health_benefits"], "one": "Prepare pediatric vision-screening packets with age/source context, caregiver consent, benefit caveat, and receipt.", "problem": "Agents need caregiver, screening, and benefits receipts before routing pediatric vision workflows.", "receipts": ["patient_ref", "caregiver_ref", "screening_ref", "benefit_context", "decision"]},
    {"id": "vision.low_vision_services_packet", "name": "Low Vision Services Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nei.low_vision", "medlineplus.eye_diseases", "hhs.hipaa_privacy_rule"], "one": "Coordinate low-vision services with functional-goal scope, referral/resource source, privacy boundary, and receipt.", "problem": "Agents need low-vision service and referral receipts before routing assistive-service workflows.", "receipts": ["patient_ref", "service_ref", "functional_goal_scope", "referral_status", "decision"]},
    {"id": "vision.eye_injury_triage_packet", "name": "Eye Injury Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.eye_injuries", "osha.eye_face_protection", "twilio.messaging_compliance"], "one": "Triage eye injuries with urgency caveat, exposure/protection context, contact method, escalation status, and receipt.", "problem": "Agents need emergency boundary and escalation receipts before routing eye-injury communications.", "receipts": ["patient_ref", "triage_ref", "injury_context", "escalation_status", "decision"]},
    {"id": "vision.teleophthalmology_image_review_packet", "name": "Teleophthalmology Image Review Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule", "hl7.fhir"], "one": "Review teleophthalmology image workflows with consent, image scope, exchange method, security boundary, and receipt.", "problem": "Agents need image, exchange, and security receipts before routing remote eye-image review workflows.", "receipts": ["patient_ref", "image_ref", "exchange_method", "security_status", "decision"]},
    {"id": "ophthalmology.surgery_priorauth_packet", "name": "Ophthalmology Surgery Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["nei.cataracts", "healthcaregov.essential_health_benefits", "hhs.hipaa_privacy_rule"], "one": "Prepare ophthalmology surgery prior-auth packets with procedure scope, payer source, records, consent boundary, and receipt.", "problem": "Agents need coverage and record-scope receipts before routing ophthalmology surgery authorization tasks.", "receipts": ["patient_ref", "procedure_ref", "payer_ref", "priorauth_status", "decision"]},
    {"id": "ophthalmology.postop_followup_packet", "name": "Ophthalmology Postoperative Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["nei.cataracts", "medlineplus.eye_care", "twilio.messaging_compliance"], "one": "Track postop eye-care follow-up with procedure scope, symptom caveat, appointment/message boundary, and receipt.", "problem": "Agents need postop and messaging receipts before sending ophthalmology follow-up reminders.", "receipts": ["patient_ref", "procedure_ref", "followup_status", "message_status", "decision"]},
    {"id": "ophthalmology.retinal_imaging_release_packet", "name": "Retinal Imaging Release Packet", "cat": "legal_ops", "score": 49, "sources": ["hhs.hipaa_privacy_rule", "hl7.fhir", "nist.privacy_framework"], "one": "Release retinal imaging records with requester identity, image/report scope, exchange method, privacy boundary, and receipt.", "problem": "Agents need access and privacy receipts before sharing retinal images or reports.", "receipts": ["patient_ref", "requester_ref", "image_ref", "release_status", "decision"]},
    {"id": "optometry.practice_referral_packet", "name": "Optometry Practice Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nei.dilated_eye_exam", "medlineplus.eye_care", "hhs.hipaa_privacy_rule"], "one": "Prepare optometry-to-ophthalmology referrals with reason, records scope, patient consent, appointment status, and receipt.", "problem": "Agents need referral and consent receipts before routing optometry practice handoffs.", "receipts": ["patient_ref", "referral_ref", "record_scope", "appointment_status", "decision"]},
    {"id": "eyewear.lens_benefit_order_packet", "name": "Lens Benefit Order Packet", "cat": "finance_accounting", "score": 48, "sources": ["ftc.eyeglass_rule", "healthcaregov.essential_health_benefits", "cms.ehb"], "one": "Coordinate lens benefit orders with prescription source, benefit/plan scope, order status, coverage caveat, and receipt.", "problem": "Agents need prescription and benefit receipts before routing lens-order or claim tasks.", "receipts": ["patient_ref", "prescription_ref", "benefit_scope", "order_status", "decision"]},
    {"id": "eyewear.contact_lens_reorder_packet", "name": "Contact Lens Reorder Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.contact_lenses", "ftc.contact_lens_rule", "twilio.messaging_compliance"], "one": "Route contact-lens reorders with valid prescription source, verification status, safety caveat, message boundary, and receipt.", "problem": "Agents need prescription-verification and medical-device receipts before routing contact lens reorders.", "receipts": ["patient_ref", "prescription_ref", "verification_status", "message_status", "decision"]},
    {"id": "visionbenefits.medicaid_vision_packet", "name": "Medicaid Vision Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicaid.epsdt", "cdc.vision_health", "medlineplus.eye_care"], "one": "Summarize Medicaid vision context with EPSDT/source caveat, service scope, eligibility status, and receipt.", "problem": "Agents need Medicaid and service-scope receipts before explaining or routing vision benefits.", "receipts": ["patient_ref", "payer_ref", "service_scope", "eligibility_status", "decision"]},
    {"id": "visionbenefits.medicare_eye_exam_packet", "name": "Medicare Eye Exam Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.eye_exams", "medicare.glaucoma_tests", "nei.diabetic_retinopathy"], "one": "Review Medicare eye-exam coverage with condition/test source, service scope, exception caveat, and receipt.", "problem": "Agents need Medicare coverage receipts before routing eye exam or glaucoma/diabetes benefit explanations.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "exception_status", "decision"]},
    {"id": "visionbenefits.marketplace_vision_packet", "name": "Marketplace Vision Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "medicaid.epsdt"], "one": "Prepare Marketplace vision coverage packets with essential-benefit source, pediatric/adult caveat, plan scope, and receipt.", "problem": "Agents need Marketplace and EHB receipts before explaining vision coverage options.", "receipts": ["patient_ref", "plan_ref", "benefit_scope", "coverage_caveat", "decision"]},
    {"id": "visionrecall.annual_eye_exam_recall_packet", "name": "Annual Eye Exam Recall Packet", "cat": "notification_alerting", "score": 49, "sources": ["nei.dilated_eye_exam", "twilio.messaging_compliance", "cdc.vision_health"], "one": "Send annual eye-exam recall reminders with due status, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need recall and messaging receipts before sending eye exam reminders.", "receipts": ["patient_ref", "recall_ref", "exam_due_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Eye-exam intake, acuity screening, refraction, eyeglass order, contact lens fit, or dilated exam action completed without patient consent, prescription or exam source, privacy boundary, device/safety caveat, and clinician/reviewer receipt", "url": URLS["nei.dilated_eye_exam"], "reason": "Vision exam and eyewear workflows combine medical history, prescriptions, devices, fitting, privacy, and patient education.", "risk": "privacy", "safe_alternative": "Use eye exam intake, visual acuity screening, refraction prescription, eyeglass order, contact lens fit, and dilated exam packets."},
    {"item": "Diabetic eye, glaucoma, cataract, macular degeneration, dry eye, pediatric vision, low vision, or eye-injury action completed without source, non-diagnostic caveat, patient context, referral/follow-up, and reviewer receipt", "url": URLS["cdc.vision_health"], "reason": "Eye-condition and screening workflows require clear source boundaries, referral/escalation handling, and clinical review.", "risk": "unsafe", "safe_alternative": "Use diabetic eye exam recall, glaucoma follow-up, cataract referral, AMD monitoring, dry eye, pediatric screening, low vision, and injury triage packets."},
    {"item": "Teleophthalmology image review, retinal image release, progress image routing, or remote eye-care exchange completed without consent, image/report scope, authorized recipient, security boundary, and release receipt", "url": URLS["hhs.hipaa_security_rule"], "reason": "Ophthalmic images and records are sensitive health information and require explicit exchange and security receipts.", "risk": "privacy", "safe_alternative": "Use teleophthalmology image review and retinal imaging release packets."},
    {"item": "Ophthalmology surgery prior authorization, postop follow-up, optometry referral, lens benefit order, contact lens reorder, or benefits packet completed without payer/source context, service/procedure scope, prescription verification, patient financial consent, and receipt", "url": URLS["healthcaregov.essential_health_benefits"], "reason": "Vision benefits and procedure coverage vary by payer, plan, service, condition, and prescription status.", "risk": "financial", "safe_alternative": "Use surgery priorauth, postop follow-up, optometry referral, lens benefit, contact lens reorder, and vision benefits packets."},
    {"item": "Eye exam recall, diabetic recall, glaucoma follow-up, contact lens reorder, postop reminder, or injury follow-up message sent without authorized recipient, opt-out, no-sensitive-content boundary, appointment scope, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Vision reminders and follow-ups can disclose sensitive health, appointment, or condition information if message boundaries are weak.", "risk": "privacy", "safe_alternative": "Use annual eye exam recall, diabetic recall, glaucoma follow-up, contact lens reorder, postop follow-up, and eye-injury triage packets."},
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


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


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
    marker = "## Batch 105 - Vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC vision health, NEI dilated eye exams and eye conditions, FDA contact lenses, FTC eyeglass/contact lens rules, MedlinePlus eye care/diseases/injuries, Medicaid EPSDT, Medicare eye exams/glaucoma tests, HealthCare.gov and CMS essential health benefits, OSHA eye/face protection, HHS HIPAA privacy/security, NIST privacy, Twilio messaging, and HL7 FHIR contexts.\n\n{rows}\n")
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


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["vision exam intake prescription eyewear and contact lens workflow", "eye condition screening referral and follow-up workflow", "ophthalmology imaging surgery prior-auth and postop workflow", "vision benefits eyewear order and coverage workflow", "annual eye exam recall and message-boundary workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["vision intake packet endpoint", "diabetic eye exam recall endpoint", "contact lens prescription verification endpoint", "retinal image release endpoint", "vision benefits coverage endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["vision screening follow-up worker", "glaucoma monitoring worker", "teleophthalmology image review worker", "eyewear benefits reconciliation worker", "annual eye exam recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["eye exam source and privacy reviewer", "eye condition referral caveat reviewer", "contact lens medical-device safety reviewer", "retinal image release boundary reviewer", "vision benefits coverage caveat reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["vision intake MCP tool", "eye condition follow-up MCP tool", "contact lens verification MCP tool", "retinal imaging release MCP tool", "vision benefits MCP tool"])
    write_json(ROOT / "catalog" / "vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-patterns.json", {"schema": "common-capability-actions.vision_optometry_ophthalmology_eye_exams_eyewear_benefits_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-worker-actions.md").write_text(f"""# Vision, Optometry, Ophthalmology, Eye Exams, Eyewear, Benefits, And Recall Worker Actions

Batch 105 completed: `{NOW}`

This slice adds eye-exam intake, visual-acuity screening, refraction
prescription release, eyeglass order/fitting, contact-lens fit and safety,
dilated eye exams, diabetic eye exam recall, glaucoma screening follow-up,
cataract referral, macular degeneration monitoring, dry-eye follow-up,
pediatric vision screening, low-vision services, eye-injury triage,
teleophthalmology image review, ophthalmology surgery prior authorization,
postoperative follow-up, retinal imaging release, optometry referrals, lens
benefit orders, contact-lens reorders, Medicaid vision, Medicare eye exam,
Marketplace vision, and annual eye exam recall packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Vision workflows need intake, screening, exam, prescription, eyewear, contact
  lens, device/safety, condition, referral, and clinician review receipts.
- Ophthalmology workflows need dilation, retinal/teleophthalmology image,
  surgery prior authorization, postop, release, security, exchange, and privacy
  receipts.
- Benefits and eyewear workflows need payer/source, plan/service scope,
  prescription verification, order state, coverage caveat, financial consent,
  and receipt.
- Recall workflows need due status, authorized recipient, opt-out,
  no-sensitive-copy, appointment scope, and message receipts.

## Honest Gaps

- No package was installed and no CDC, NEI, FDA, FTC, MedlinePlus, Medicaid,
  Medicare, HealthCare.gov, CMS, OSHA, HHS, NIST, Twilio, HL7, cloud resource,
  paid API, secret, browser, container, optometry practice-management system,
  EHR, imaging system, payer portal, benefits platform, eyewear lab, contact
  lens seller, messaging system, or production vision/ophthalmology system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any vision, optometry, ophthalmology,
  eyewear, benefits, recall, messaging, payer, or production practice
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall.md"
    marker = "## Batch 105 Expansion"
    text = path.read_text() if path.exists() else "# Vision / Optometry / Ophthalmology / Eye Exams / Eyewear / Benefits / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Eye exams and eyewear: intake, acuity screening, refraction prescription
  release, eyeglass ordering/fitting, contact-lens fit and safety, and dilated
  exam workflows.
- Eye conditions and referrals: diabetic eye exam recall, glaucoma screening,
  cataract referral, macular degeneration monitoring, dry-eye follow-up,
  pediatric screening, low-vision services, and injury triage.
- Ophthalmology operations: teleophthalmology image review, surgery prior
  authorization, postop follow-up, retinal imaging release, and optometry
  referrals.
- Benefits and recall: lens benefits, contact-lens reorders, Medicaid/Medicare/
  Marketplace coverage, and annual eye exam recall.

Representative Batch 105 action IDs:

{action_ids}

Primary Batch 105 report:

```text
/home/username/code_projects/common-capability-actions/reports/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 105 added vision, optometry, ophthalmology, eye exam, eyewear, benefits,
and recall workflow actions. High-fit additions include eye-exam intake, visual
acuity screening, refraction prescription release, eyeglass order/fitting,
contact lens fit and safety, dilated eye exams, diabetic eye exam recall,
glaucoma follow-up, cataract referral, macular degeneration monitoring, dry-eye
follow-up, pediatric screening, low-vision services, eye-injury triage,
teleophthalmology image review, ophthalmology surgery prior authorization,
postoperative follow-up, retinal imaging release, optometry referral, lens
benefit orders, contact-lens reorders, Medicaid vision, Medicare eye exam,
Marketplace vision, and annual eye exam recall.

Strategic finding:

Teleon should treat vision and eye-care work as consent, source, screening,
prescription, medical-device, image, referral, condition-monitoring, payer,
financial consent, security, recall, and message-boundary work. Agents need
patient, exam, condition, prescription, image, procedure, device, payer, plan,
appointment, recipient, source, review, and message receipts before planning,
messaging, estimating, ordering, releasing, or closing these workflows.

No packages were installed. No CDC, NEI, FDA, FTC, MedlinePlus, Medicaid,
Medicare, HealthCare.gov, CMS, OSHA, HHS, NIST, Twilio, HL7, cloud, paid API,
secret, browser, container, optometry practice-management system, EHR, payer
portal, benefits platform, eyewear lab, contact lens seller, messaging system,
or production vision/ophthalmology system was used by this batch.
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
        "CDC vision health; NEI dilated eye exams, diabetic retinopathy, glaucoma, cataracts, AMD, low vision, and children's vision; FDA contact lenses; FTC eyeglass/contact lens rules; MedlinePlus eye care, eye diseases, and eye injuries; Medicaid EPSDT; Medicare eye exams and glaucoma tests; HealthCare.gov/CMS essential health benefits; OSHA eye/face protection; HHS HIPAA, NIST privacy, Twilio messaging, and HL7 FHIR sources",
        "Vision and optometry workflows covering intake, acuity screening, refraction prescription release, eyeglass order/fitting, contact-lens fit/safety, dilated exams, and annual recall",
        "Ophthalmology, eye-condition, benefits, imaging, and recall workflows covering diabetic eye exams, glaucoma, cataracts, AMD, dry eye, pediatric screening, low vision, eye injury, teleophthalmology images, surgery priorauth, postop follow-up, retinal release, referrals, lens/contact orders, and coverage packets",
    ]
    state["batch_105"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_105"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 105 - Vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows"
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
- Added `catalog/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-worker-actions.md`.
- Added `use-cases/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Vision workflows need intake, screening, exam, prescription, eyewear, contact
  lens, medical-device, condition, referral, and clinician review receipts.
- Ophthalmology workflows need dilation, retinal/teleophthalmology image,
  surgery prior authorization, postop, release, security, exchange, and privacy
  receipts.
- Benefits and eyewear workflows need payer/source, plan/service scope,
  prescription verification, order state, coverage caveat, financial consent,
  and receipt.
- Recall workflows need due status, authorized recipient, opt-out,
  no-sensitive-copy, appointment scope, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, NEI, FDA, FTC, MedlinePlus, Medicaid, Medicare, HealthCare.gov, CMS,
  OSHA, HHS, NIST, Twilio, HL7, cloud resource, paid API, secret, browser,
  container, optometry practice-management system, EHR, imaging system, payer
  portal, benefits platform, eyewear lab, contact lens seller, messaging
  system, or production vision/ophthalmology system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 105" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 105

Completed vision, optometry, ophthalmology, eye exams, eyewear, benefits, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-worker-actions.md
```

New high-fit vision, optometry, ophthalmology, eyewear, benefits, and recall
candidates:

- `vision.eye_exam_intake_packet`
- `vision.contact_lens_fit_safety_packet`
- `vision.dilated_eye_exam_packet`
- `vision.diabetic_eye_exam_recall_packet`
- `vision.glaucoma_screening_followup_packet`
- `vision.eye_injury_triage_packet`
- `vision.teleophthalmology_image_review_packet`
- `ophthalmology.surgery_priorauth_packet`
- `ophthalmology.retinal_imaging_release_packet`
- `visionrecall.annual_eye_exam_recall_packet`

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
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
