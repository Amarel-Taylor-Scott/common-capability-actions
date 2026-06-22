#!/usr/bin/env python3
"""Append Batch 110 rehabilitation therapy, PT, OT, SLP, benefits, authorization, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 110
SLICE = "rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows"
NEXT_SLICE = "behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows"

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
    ("medicare.physical_therapy", "Medicare Physical Therapy Services", "https://www.medicare.gov/coverage/physical-therapy-services", "Medicare.gov", "Official Medicare context for physical therapy services coverage."),
    ("medicare.occupational_therapy", "Medicare Occupational Therapy Services", "https://www.medicare.gov/coverage/occupational-therapy-services", "Medicare.gov", "Official Medicare context for occupational therapy services coverage."),
    ("medicare.speech_language_pathology", "Medicare Speech-Language Pathology Services", "https://www.medicare.gov/coverage/speech-language-pathology-services", "Medicare.gov", "Official Medicare context for speech-language pathology services coverage."),
    ("medicare.home_health_services", "Medicare Home Health Services", "https://www.medicare.gov/coverage/home-health-services", "Medicare.gov", "Official Medicare context for home health services."),
    ("medicare.dme", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare context for durable medical equipment coverage."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov context for prior authorization."),
    ("cdc.steadi", "CDC STEADI", "https://www.cdc.gov/steadi/", "CDC", "Official CDC context for older-adult fall prevention and screening resources."),
    ("medlineplus.falls", "MedlinePlus Falls", "https://medlineplus.gov/falls.html", "National Library of Medicine", "Official MedlinePlus context for falls."),
    ("medlineplus.rehabilitation", "MedlinePlus Rehabilitation", "https://medlineplus.gov/rehabilitation.html", "National Library of Medicine", "Official MedlinePlus context for rehabilitation."),
    ("medlineplus.physical_therapy", "MedlinePlus Physical Therapy", "https://medlineplus.gov/physicaltherapy.html", "National Library of Medicine", "Official MedlinePlus context for physical therapy."),
    ("medlineplus.speech_communication", "MedlinePlus Speech And Communication Disorders", "https://medlineplus.gov/speechandcommunicationdisorders.html", "National Library of Medicine", "Official MedlinePlus context for speech and communication disorders."),
    ("medlineplus.swallowing_disorders", "MedlinePlus Swallowing Disorders", "https://medlineplus.gov/swallowingdisorders.html", "National Library of Medicine", "Official MedlinePlus context for swallowing disorders."),
    ("medlineplus.aphasia", "MedlinePlus Aphasia", "https://medlineplus.gov/aphasia.html", "National Library of Medicine", "Official MedlinePlus context for aphasia."),
    ("medlineplus.voice_disorders", "MedlinePlus Voice Disorders", "https://medlineplus.gov/voicedisorders.html", "National Library of Medicine", "Official MedlinePlus context for voice disorders."),
    ("medlineplus.stroke", "MedlinePlus Stroke", "https://medlineplus.gov/stroke.html", "National Library of Medicine", "Official MedlinePlus context for stroke and rehabilitation context."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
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
        "deterministic_first_path": str(spec.get("det", "collect_rehab_pt_ot_slp_benefits_authorization_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_rehab_pt_ot_slp_benefits_authorization_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_therapy_plan_visit_benefits_authorization_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_therapy_plan_visit_benefits_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_rehab_therapy_benefits_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_rehab_pt_ot_slp_benefits_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_rehab_pt_ot_slp_benefits_authorization_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_therapy_functional_status_benefits_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_therapy_plan_benefits_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_therapy_plan_visit_benefits_recall_ref",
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
    {"id": "rehabtherapy.intake_plan_of_care_packet", "name": "Rehabilitation Intake Plan Of Care Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.rehabilitation", "medicare.physical_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare rehab intake with referral/order, diagnosis/function scope, plan-of-care owner, consent, and receipt.", "problem": "Agents need referral and plan-of-care receipts before routing therapy services.", "receipts": ["patient_ref", "referral_ref", "plan_of_care_scope", "review_status", "decision"]},
    {"id": "rehabtherapy.functional_status_assessment_packet", "name": "Functional Status Assessment Packet", "cat": "data_validation", "score": 49, "sources": ["medlineplus.rehabilitation", "medicare.occupational_therapy", "hhs.hipaa_privacy_rule"], "one": "Track functional status with baseline/current measures, activity limits, non-diagnostic caveat, and receipt.", "problem": "Agents need functional-status receipts before summarizing therapy progress or care needs.", "receipts": ["patient_ref", "assessment_ref", "baseline_scope", "current_status", "decision"]},
    {"id": "rehabtherapy.home_exercise_program_packet", "name": "Home Exercise Program Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.physical_therapy", "medicare.physical_therapy", "twilio.messaging_compliance"], "one": "Prepare home exercise program packets with therapist instructions, precautions, adherence message boundary, and receipt.", "problem": "Agents need instruction and messaging receipts before sending therapy home-program reminders.", "receipts": ["patient_ref", "program_ref", "precaution_scope", "message_status", "decision"]},
    {"id": "rehabtherapy.progress_note_packet", "name": "Rehabilitation Progress Note Packet", "cat": "data_ingestion", "score": 49, "sources": ["medicare.physical_therapy", "medicare.occupational_therapy", "hhs.hipaa_privacy_rule"], "one": "Assemble therapy progress notes with visit count, goals, objective measures, clinician review, and receipt.", "problem": "Agents need progress-note receipts before routing benefit, authorization, or care-transition updates.", "receipts": ["patient_ref", "visit_ref", "goal_status", "review_status", "decision"]},
    {"id": "rehabtherapy.discharge_transition_packet", "name": "Rehabilitation Discharge Transition Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.rehabilitation", "medicare.home_health_services", "hhs.hipaa_privacy_rule"], "one": "Coordinate rehab discharge with functional status, home program, equipment/referral needs, privacy scope, and receipt.", "problem": "Agents need transition receipts before closing therapy episodes or routing home-care handoffs.", "receipts": ["patient_ref", "discharge_ref", "transition_scope", "handoff_status", "decision"]},
    {"id": "physicaltherapy.initial_eval_packet", "name": "Physical Therapy Initial Evaluation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.physical_therapy", "medlineplus.physical_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare PT initial evaluation packets with referral/order, mobility/pain/function scope, goals, and receipt.", "problem": "Agents need PT evaluation receipts before routing visits, home programs, or authorizations.", "receipts": ["patient_ref", "evaluation_ref", "function_scope", "goal_status", "decision"]},
    {"id": "physicaltherapy.gait_balance_training_packet", "name": "Gait Balance Training Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.steadi", "medlineplus.falls", "medicare.physical_therapy"], "one": "Track gait/balance training with fall-risk source, assistive device scope, precautions, and therapist receipt.", "problem": "Agents need fall-risk and training receipts before routing gait/balance instructions or follow-up.", "receipts": ["patient_ref", "training_ref", "fall_risk_scope", "precaution_status", "decision"]},
    {"id": "physicaltherapy.postop_protocol_packet", "name": "Postoperative PT Protocol Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.physical_therapy", "medlineplus.rehabilitation", "hhs.hipaa_privacy_rule"], "one": "Route postop PT protocols with procedure/source scope, restrictions, surgeon/therapist review, and receipt.", "problem": "Agents need protocol and restriction receipts before routing postoperative therapy plans.", "receipts": ["patient_ref", "procedure_ref", "protocol_scope", "review_status", "decision"]},
    {"id": "physicaltherapy.fall_risk_followup_packet", "name": "Fall Risk Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.steadi", "medlineplus.falls", "twilio.messaging_compliance"], "one": "Route fall-risk follow-up with screening source, action plan, urgent caveat, authorized message boundary, and receipt.", "problem": "Agents need fall-risk and messaging receipts before contacting patients or caregivers.", "receipts": ["patient_ref", "fall_risk_ref", "action_plan_status", "message_status", "decision"]},
    {"id": "physicaltherapy.durable_equipment_referral_packet", "name": "PT Durable Equipment Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.dme", "medicare.physical_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare PT DME referrals with functional need, device type, payer/source caveat, consent, and receipt.", "problem": "Agents need equipment and benefit receipts before routing walker, cane, brace, or mobility referrals.", "receipts": ["patient_ref", "device_ref", "functional_need_scope", "coverage_status", "decision"]},
    {"id": "occupationaltherapy.adl_iadl_assessment_packet", "name": "OT ADL IADL Assessment Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.occupational_therapy", "medlineplus.rehabilitation", "hhs.hipaa_privacy_rule"], "one": "Prepare OT ADL/IADL assessments with self-care/home-task scope, goals, privacy boundary, and receipt.", "problem": "Agents need occupation/function receipts before routing OT plans or home-safety support.", "receipts": ["patient_ref", "assessment_ref", "adl_iadl_scope", "goal_status", "decision"]},
    {"id": "occupationaltherapy.home_safety_assessment_packet", "name": "OT Home Safety Assessment Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.steadi", "medlineplus.falls", "medicare.occupational_therapy"], "one": "Coordinate home-safety assessments with fall-risk source, hazard/action scope, caregiver task boundary, and receipt.", "problem": "Agents need safety and caregiver receipts before routing home-modification or equipment tasks.", "receipts": ["patient_ref", "home_safety_ref", "hazard_scope", "action_status", "decision"]},
    {"id": "occupationaltherapy.splint_orthosis_training_packet", "name": "OT Splint Orthosis Training Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medicare.dme", "medicare.occupational_therapy", "fda.medical_devices"], "one": "Prepare splint/orthosis training with device source, wear schedule, skin/safety caveat, and receipt.", "problem": "Agents need device and instruction receipts before routing splint or orthosis education.", "receipts": ["patient_ref", "device_ref", "wear_schedule", "safety_caveat", "decision"]},
    {"id": "occupationaltherapy.cognitive_function_packet", "name": "OT Cognitive Function Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.occupational_therapy", "medlineplus.stroke", "hhs.hipaa_privacy_rule"], "one": "Track OT cognitive-function support with activity scope, safety/caregiver caveat, clinician review, and receipt.", "problem": "Agents need cognitive and privacy receipts before routing activity or caregiver support tasks.", "receipts": ["patient_ref", "cognitive_ref", "activity_scope", "review_status", "decision"]},
    {"id": "occupationaltherapy.work_hardening_packet", "name": "OT Work Hardening Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medicare.occupational_therapy", "medlineplus.rehabilitation", "hhs.hipaa_privacy_rule"], "one": "Prepare work-hardening packets with job-task scope, restrictions, progression plan, privacy boundary, and receipt.", "problem": "Agents need task and restriction receipts before routing return-to-work therapy workflows.", "receipts": ["patient_ref", "work_task_ref", "restriction_scope", "progression_status", "decision"]},
    {"id": "speechtherapy.swallowing_dysphagia_packet", "name": "SLP Swallowing Dysphagia Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.speech_language_pathology", "medlineplus.swallowing_disorders", "hhs.hipaa_privacy_rule"], "one": "Route dysphagia packets with swallowing assessment scope, diet/safety caveat, clinician review, and receipt.", "problem": "Agents need swallowing safety and SLP-review receipts before routing dysphagia instructions.", "receipts": ["patient_ref", "assessment_ref", "swallowing_scope", "review_status", "decision"]},
    {"id": "speechtherapy.communication_eval_packet", "name": "SLP Communication Evaluation Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicare.speech_language_pathology", "medlineplus.speech_communication", "hhs.hipaa_privacy_rule"], "one": "Prepare speech/communication evaluations with communication context, goals, privacy scope, and SLP receipt.", "problem": "Agents need communication evaluation receipts before routing speech therapy plans.", "receipts": ["patient_ref", "evaluation_ref", "communication_scope", "goal_status", "decision"]},
    {"id": "speechtherapy.cognitive_linguistic_packet", "name": "SLP Cognitive Linguistic Packet", "cat": "human_approval_review", "score": 49, "sources": ["medicare.speech_language_pathology", "medlineplus.aphasia", "medlineplus.stroke"], "one": "Track cognitive-linguistic therapy with impairment/source scope, functional goals, caregiver boundary, and receipt.", "problem": "Agents need cognitive-linguistic and caregiver receipts before routing SLP follow-up tasks.", "receipts": ["patient_ref", "therapy_ref", "impairment_scope", "goal_status", "decision"]},
    {"id": "speechtherapy.voice_therapy_packet", "name": "SLP Voice Therapy Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medicare.speech_language_pathology", "medlineplus.voice_disorders", "hhs.hipaa_privacy_rule"], "one": "Prepare voice therapy packets with symptom/source scope, vocal hygiene instructions, referral caveat, and receipt.", "problem": "Agents need voice-disorder and instruction receipts before routing voice therapy education.", "receipts": ["patient_ref", "voice_ref", "instruction_scope", "referral_status", "decision"]},
    {"id": "speechtherapy.augmentative_communication_packet", "name": "AAC Augmentative Communication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.speech_language_pathology", "medlineplus.speech_communication", "fda.medical_devices"], "one": "Route AAC packets with communication goals, device/source scope, training plan, privacy boundary, and receipt.", "problem": "Agents need device and SLP receipts before routing AAC evaluation, device, or training workflows.", "receipts": ["patient_ref", "device_ref", "communication_goal", "training_status", "decision"]},
    {"id": "therapybenefits.medicare_therapy_services_packet", "name": "Medicare Therapy Services Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.physical_therapy", "medicare.occupational_therapy", "medicare.speech_language_pathology"], "one": "Summarize Medicare PT/OT/SLP coverage with discipline, visit/service scope, medical-necessity caveat, and receipt.", "problem": "Agents need Medicare coverage receipts before explaining therapy benefits or routing billing tasks.", "receipts": ["patient_ref", "coverage_ref", "discipline_scope", "medical_necessity_status", "decision"]},
    {"id": "therapybenefits.medicaid_epsdt_packet", "name": "Medicaid EPSDT Therapy Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.epsdt", "medicare.speech_language_pathology", "medlineplus.rehabilitation"], "one": "Summarize Medicaid EPSDT therapy context with pediatric service scope, eligibility caveat, and receipt.", "problem": "Agents need Medicaid and pediatric service-scope receipts before explaining therapy benefit options.", "receipts": ["patient_ref", "payer_ref", "service_scope", "eligibility_status", "decision"]},
    {"id": "therapybenefits.marketplace_rehab_packet", "name": "Marketplace Rehab Therapy Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.essential_health_benefits", "medicare.physical_therapy", "medlineplus.rehabilitation"], "one": "Prepare Marketplace rehab benefit packets with plan/source scope, therapy-service caveat, and receipt.", "problem": "Agents need plan and service-scope receipts before explaining Marketplace therapy benefits.", "receipts": ["patient_ref", "plan_ref", "service_scope", "coverage_caveat", "decision"]},
    {"id": "therapyauth.prior_authorization_packet", "name": "Therapy Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.physical_therapy", "medicare.occupational_therapy"], "one": "Prepare therapy prior-authorization packets with referral/order, progress evidence, visit request, payer caveat, and receipt.", "problem": "Agents need authorization and evidence receipts before submitting or tracking therapy visit requests.", "receipts": ["patient_ref", "authorization_ref", "visit_request_scope", "evidence_status", "decision"]},
    {"id": "therapyrecall.missed_visit_followup_packet", "name": "Therapy Missed Visit Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medicare.home_health_services"], "one": "Send missed-therapy-visit follow-ups with appointment scope, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need appointment and messaging receipts before contacting patients about missed therapy visits.", "receipts": ["patient_ref", "visit_ref", "followup_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Rehab intake, functional status, home exercise, progress note, discharge, or missed-visit action completed without referral/order source, patient consent, plan-of-care scope, privacy boundary, therapist review, and receipt", "url": URLS["medlineplus.rehabilitation"], "reason": "Rehabilitation workflows combine plans of care, functional measures, home programs, progress notes, transitions, visits, and sensitive health information.", "risk": "privacy", "safe_alternative": "Use rehab intake, functional status, home exercise, progress note, discharge transition, and missed visit packets."},
    {"item": "Physical therapy evaluation, gait/balance, postop protocol, fall-risk, or DME referral completed without clinical source, precautions, functional goal, equipment scope, fall-risk boundary, and therapist receipt", "url": URLS["medicare.physical_therapy"], "reason": "PT workflows can create safety risks when mobility, post-op restrictions, fall risk, or device guidance lacks review and evidence.", "risk": "unsafe", "safe_alternative": "Use PT initial evaluation, gait/balance, postop protocol, fall-risk follow-up, and DME referral packets."},
    {"item": "Occupational therapy ADL/IADL, home safety, splint/orthosis, cognitive support, or work-hardening action completed without task scope, device/source caveat, caregiver/safety boundary, privacy scope, and OT receipt", "url": URLS["medicare.occupational_therapy"], "reason": "OT workflows involve home safety, cognition, ADLs, work tasks, splints/devices, caregiver activity, and privacy exposure.", "risk": "privacy", "safe_alternative": "Use OT ADL/IADL, home safety, splint/orthosis, cognitive function, and work-hardening packets."},
    {"item": "Speech therapy swallowing, communication, cognitive-linguistic, voice, or AAC action completed without SLP review, swallowing/communication safety caveat, device/source scope, consent, and receipt", "url": URLS["medicare.speech_language_pathology"], "reason": "SLP workflows may affect swallowing safety, communication access, cognitive support, voice care, AAC devices, and caregiver instructions.", "risk": "unsafe", "safe_alternative": "Use SLP swallowing, communication evaluation, cognitive-linguistic, voice therapy, and AAC packets."},
    {"item": "Therapy Medicare, Medicaid, Marketplace, prior authorization, visit request, or patient message completed without payer/source context, discipline/service scope, medical necessity or plan-of-care evidence, financial consent, authorized recipient, opt-out, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Therapy benefits and authorizations vary by discipline, payer, plan, visit count, medical necessity, and documentation.", "risk": "financial", "safe_alternative": "Use Medicare therapy, Medicaid EPSDT therapy, Marketplace rehab, therapy prior authorization, and missed visit follow-up packets."},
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
    marker = "## Batch 110 - Rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare PT/OT/speech-language pathology/home health/DME, Medicaid EPSDT, HealthCare.gov EHB and prior authorization, CDC STEADI, MedlinePlus falls, rehabilitation, physical therapy, speech/communication, swallowing, aphasia, voice disorders, stroke, FDA medical devices/recalls, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["rehab intake plan-of-care progress discharge and missed-visit workflow", "physical therapy evaluation gait balance postop fall-risk and DME workflow", "occupational therapy ADL home safety splint cognitive and work-hardening workflow", "speech therapy swallowing communication cognitive voice and AAC workflow", "therapy benefits prior authorization and recall message-boundary workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["rehab intake packet endpoint", "therapy prior authorization endpoint", "fall risk follow-up endpoint", "SLP swallowing safety endpoint", "therapy missed visit follow-up endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["therapy progress note reconciliation worker", "PT fall-risk follow-up worker", "OT home safety routing worker", "SLP AAC device workflow worker", "therapy benefits coverage worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["rehab plan-of-care reviewer", "PT fall-risk precaution reviewer", "OT ADL home-safety reviewer", "SLP dysphagia safety reviewer", "therapy authorization evidence reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["rehab intake MCP tool", "PT fall-risk MCP tool", "OT home-safety MCP tool", "SLP swallowing MCP tool", "therapy benefits MCP tool"])
    write_json(ROOT / "catalog" / "rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.rehabilitation_therapy_physical_occupational_speech_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-worker-actions.md").write_text(f"""# Rehabilitation Therapy, Physical Therapy, Occupational Therapy, Speech Therapy, Benefits, Authorization, And Recall Worker Actions

Batch 110 completed: `{NOW}`

This slice adds rehabilitation intake and plan-of-care packets, functional
status assessment, home exercise program, progress notes, discharge transition,
PT initial evaluation, gait/balance training, postoperative protocol, fall-risk
follow-up, PT DME referrals, OT ADL/IADL assessment, OT home safety assessment,
splint/orthosis training, OT cognitive function, work hardening, SLP swallowing
and dysphagia, communication evaluation, cognitive-linguistic therapy, voice
therapy, AAC, Medicare therapy services, Medicaid EPSDT therapy, Marketplace
rehab benefits, therapy prior authorization, and missed-visit follow-up.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Rehabilitation workflows need referral, plan-of-care, functional status,
  home program, progress, discharge, visit, and privacy receipts.
- PT workflows need mobility, fall-risk, postop restriction, equipment,
  precaution, and therapist review receipts.
- OT workflows need ADL/IADL, home safety, device/splint, cognition, work-task,
  caregiver, and privacy receipts.
- SLP workflows need swallowing safety, communication goals,
  cognitive-linguistic function, voice, AAC device, and clinician review
  receipts.
- Benefits and authorization workflows need payer/source, discipline/service
  scope, visit evidence, plan-of-care, financial consent, authorized-recipient,
  opt-out, no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no Medicare, Medicaid, HealthCare.gov, CDC,
  MedlinePlus, FDA, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, therapy EMR, rehab practice-management system, home-health
  agency system, payer portal, authorization platform, DME supplier, messaging
  system, or production rehabilitation/PT/OT/SLP system was executed or called
  by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any rehabilitation, therapy, benefits,
  authorization, messaging, payer, supplier, or production care integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall.md"
    marker = "## Batch 110 Expansion"
    text = path.read_text() if path.exists() else "# Rehabilitation Therapy / PT / OT / SLP / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Rehab operations: intake, plan of care, functional status, home exercise,
  progress notes, discharge transition, and missed visit follow-up.
- Physical therapy: initial evaluation, gait/balance, postop protocols,
  fall-risk follow-up, and DME referral.
- Occupational therapy: ADL/IADL, home safety, splint/orthosis training,
  cognitive function, and work hardening.
- Speech therapy: dysphagia, communication, cognitive-linguistic therapy, voice
  therapy, and augmentative communication.
- Benefits and authorization: Medicare, Medicaid, Marketplace, prior
  authorization, and visit evidence packets.

Representative Batch 110 action IDs:

{action_ids}

Primary Batch 110 report:

```text
/home/username/code_projects/common-capability-actions/reports/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred ten bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 110 added rehabilitation, physical therapy, occupational therapy, speech
therapy, benefits, authorization, and recall workflow actions. High-fit
additions include rehab intake, functional status, home exercise programs,
progress notes, discharge transition, PT evaluation, gait/balance training,
postop protocols, fall-risk follow-up, DME referrals, OT ADL/IADL, home safety,
splint/orthosis training, cognitive function, work hardening, SLP swallowing,
communication evaluation, cognitive-linguistic therapy, voice therapy, AAC,
Medicare therapy benefits, Medicaid EPSDT therapy, Marketplace rehab benefits,
therapy prior authorization, and missed visit follow-up.

Strategic finding:

Teleon should treat rehabilitation work as referral, plan-of-care, functional
status, discipline, visit, goal, device, safety, caregiver, payer,
authorization, and message-boundary work. Agents need patient, therapy, visit,
goal, device, authorization, benefit, appointment, recipient, source, review,
and message receipts before summarizing, messaging, authorizing, prescribing
home programs, routing equipment, or closing these workflows.

No packages were installed. No Medicare, Medicaid, HealthCare.gov, CDC,
MedlinePlus, FDA, HHS, NIST, Twilio, cloud, paid API, secret, browser,
container, therapy EMR, rehab practice-management system, home-health agency
system, payer portal, authorization platform, DME supplier, messaging system, or
production rehabilitation/PT/OT/SLP system was used by this batch.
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
        "Medicare physical therapy, occupational therapy, speech-language pathology, home health, DME; Medicaid EPSDT; HealthCare.gov EHB and prior authorization; CDC STEADI; MedlinePlus falls, rehabilitation, physical therapy, speech/communication, swallowing, aphasia, voice disorders, stroke; FDA medical devices/recalls; HHS HIPAA; NIST privacy; and Twilio messaging sources",
        "Rehabilitation and PT workflows covering intake, plan of care, functional status, home exercise, progress notes, discharge, initial PT evaluation, gait/balance, postop protocols, fall-risk, and DME referrals",
        "OT, SLP, benefits, authorization, and recall workflows covering ADL/IADL, home safety, splint/orthosis, cognition, work hardening, dysphagia, communication, cognitive-linguistic therapy, voice, AAC, coverage packets, prior authorization, and missed-visit follow-up",
    ]
    state["batch_110"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_110"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 110 - Rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows"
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
- Added `catalog/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Rehabilitation workflows need referral, plan-of-care, functional status,
  home program, progress, discharge, visit, and privacy receipts.
- PT workflows need mobility, fall-risk, postop restriction, equipment,
  precaution, and therapist review receipts.
- OT workflows need ADL/IADL, home safety, device/splint, cognition, work-task,
  caregiver, and privacy receipts.
- SLP workflows need swallowing safety, communication goals,
  cognitive-linguistic function, voice, AAC device, and clinician review
  receipts.
- Benefits and authorization workflows need payer/source, discipline/service
  scope, visit evidence, plan-of-care, financial consent, authorized-recipient,
  opt-out, no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, Medicaid, HealthCare.gov, CDC, MedlinePlus, FDA, HHS, NIST,
  Twilio, cloud resource, paid API, secret, browser, container, therapy EMR,
  rehab practice-management system, home-health agency system, payer portal,
  authorization platform, DME supplier, messaging system, or production
  rehabilitation/PT/OT/SLP system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 110" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 110

Completed rehabilitation therapy, physical therapy, occupational therapy, speech
therapy, benefits, authorization, and recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-worker-actions.md
```

New high-fit rehabilitation, PT, OT, SLP, benefits, authorization, and recall
candidates:

- `rehabtherapy.intake_plan_of_care_packet`
- `physicaltherapy.initial_eval_packet`
- `physicaltherapy.fall_risk_followup_packet`
- `occupationaltherapy.adl_iadl_assessment_packet`
- `speechtherapy.swallowing_dysphagia_packet`
- `speechtherapy.augmentative_communication_packet`
- `therapybenefits.medicare_therapy_services_packet`
- `therapyauth.prior_authorization_packet`
- `therapyrecall.missed_visit_followup_packet`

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
