#!/usr/bin/env python3
"""Append Batch 106 audiology, hearing aids, ENT referrals, benefits, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 106
SLICE = "audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows"
NEXT_SLICE = "durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows"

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
    ("nidcd.hearing_aids", "NIDCD Hearing Aids", "https://www.nidcd.nih.gov/health/hearing-aids", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for hearing aids."),
    ("nidcd.assistive_devices", "NIDCD Assistive Devices", "https://www.nidcd.nih.gov/health/assistive-devices-people-hearing-voice-speech-or-language-disorders", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for assistive devices for communication disorders."),
    ("nidcd.age_related_hearing_loss", "NIDCD Age-Related Hearing Loss", "https://www.nidcd.nih.gov/health/age-related-hearing-loss", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for age-related hearing loss."),
    ("nidcd.noise_induced_hearing_loss", "NIDCD Noise-Induced Hearing Loss", "https://www.nidcd.nih.gov/health/noise-induced-hearing-loss", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for noise-induced hearing loss."),
    ("nidcd.tinnitus", "NIDCD Tinnitus", "https://www.nidcd.nih.gov/health/tinnitus", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for tinnitus."),
    ("nidcd.ear_infections_children", "NIDCD Ear Infections In Children", "https://www.nidcd.nih.gov/health/ear-infections-children", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for ear infections in children."),
    ("nidcd.sudden_deafness", "NIDCD Sudden Deafness", "https://www.nidcd.nih.gov/health/sudden-deafness", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for sudden sensorineural hearing loss."),
    ("nidcd.cochlear_implants", "NIDCD Cochlear Implants", "https://www.nidcd.nih.gov/health/cochlear-implants", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for cochlear implants."),
    ("nidcd.balance_disorders", "NIDCD Balance Disorders", "https://www.nidcd.nih.gov/health/balance-disorders", "National Institute on Deafness and Other Communication Disorders", "Official NIDCD context for balance disorders."),
    ("fda.hearing_aids", "FDA Hearing Aids", "https://www.fda.gov/medical-devices/consumer-products/hearing-aids", "FDA", "Official FDA context for hearing aids as medical devices."),
    ("fda.otc_hearing_aids", "FDA OTC Hearing Aids", "https://www.fda.gov/medical-devices/consumer-products/otc-hearing-aids-what-you-should-know", "FDA", "Official FDA context for over-the-counter hearing aids."),
    ("fda.cochlear_implants", "FDA Cochlear Implants", "https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants", "FDA", "Official FDA context for cochlear implants as implanted medical devices."),
    ("cdc.hearing_loss_children", "CDC Hearing Loss In Children", "https://www.cdc.gov/hearing-loss-children/", "CDC", "Official CDC context for hearing loss in children."),
    ("cdc.niosh_noise", "CDC NIOSH Noise And Hearing Loss Prevention", "https://www.cdc.gov/niosh/noise/", "CDC/NIOSH", "Official CDC/NIOSH context for occupational noise and hearing loss prevention."),
    ("osha.noise", "OSHA Occupational Noise Exposure", "https://www.osha.gov/noise", "OSHA", "Official OSHA context for occupational noise exposure."),
    ("medlineplus.hearing_disorders", "MedlinePlus Hearing Disorders And Deafness", "https://medlineplus.gov/hearingdisordersanddeafness.html", "National Library of Medicine", "Official MedlinePlus context for hearing disorders and deafness."),
    ("medlineplus.hearing_aids", "MedlinePlus Hearing Aids", "https://medlineplus.gov/hearingaids.html", "National Library of Medicine", "Official MedlinePlus context for hearing aids."),
    ("medlineplus.dizziness_vertigo", "MedlinePlus Dizziness And Vertigo", "https://medlineplus.gov/dizzinessandvertigo.html", "National Library of Medicine", "Official MedlinePlus context for dizziness and vertigo."),
    ("medicare.hearing_aids", "Medicare Hearing Aids", "https://www.medicare.gov/coverage/hearing-aids", "Medicare.gov", "Official Medicare context for hearing aid coverage."),
    ("medicare.hearing_balance_exams", "Medicare Hearing And Balance Exams", "https://www.medicare.gov/coverage/hearing-balance-exams", "Medicare.gov", "Official Medicare context for hearing and balance exam coverage."),
    ("medicaid.epsdt", "Medicaid EPSDT", "https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid context for EPSDT screening and treatment benefits."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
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
        "deterministic_first_path": str(spec.get("det", "collect_audiology_hearing_aid_ent_benefits_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_audiology_hearing_aid_ent_benefits_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_hearing_screening_device_referral_benefits_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_hearing_device_referral_benefits_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_audiology_hearing_benefits_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_audiology_hearing_aid_ent_benefits_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_audiology_hearing_aid_ent_benefits_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_hearing_audiogram_device_benefits_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_hearing_screening_device_benefits_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_hearing_device_referral_benefits_recall_ref",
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
    {"id": "audiology.intake_case_history_packet", "name": "Audiology Intake Case History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nidcd.age_related_hearing_loss", "medlineplus.hearing_disorders", "hhs.hipaa_privacy_rule"], "one": "Prepare audiology intake with hearing history, communication goals, medications/exposures, privacy scope, and receipt.", "problem": "Agents need consented hearing-history receipts before routing audiology assessment or device workflows.", "receipts": ["patient_ref", "intake_ref", "history_scope", "privacy_status", "decision"]},
    {"id": "audiology.hearing_screening_packet", "name": "Hearing Screening Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.hearing_loss_children", "nidcd.age_related_hearing_loss", "medlineplus.hearing_disorders"], "one": "Track hearing screening with age/context, screening source, result scope, referral caveat, and receipt.", "problem": "Agents need screening and referral receipts before closing hearing-screening tasks.", "receipts": ["patient_ref", "screening_ref", "age_context", "referral_status", "decision"]},
    {"id": "audiology.comprehensive_audiogram_packet", "name": "Comprehensive Audiogram Packet", "cat": "data_ingestion", "score": 50, "sources": ["nidcd.hearing_aids", "medlineplus.hearing_disorders", "hhs.hipaa_privacy_rule"], "one": "Assemble audiogram records with test scope, thresholds, interpretation caveat, privacy boundary, and audiologist receipt.", "problem": "Agents need audiogram and interpretation receipts before summarizing or routing hearing results.", "receipts": ["patient_ref", "audiogram_ref", "test_scope", "review_status", "decision"]},
    {"id": "audiology.speech_recognition_assessment_packet", "name": "Speech Recognition Assessment Packet", "cat": "healthcare_admin", "score": 48, "sources": ["nidcd.hearing_aids", "medlineplus.hearing_disorders", "hhs.hipaa_privacy_rule"], "one": "Capture speech-recognition assessment results with listening context, test caveat, communication goal, and receipt.", "problem": "Agents need functional hearing receipts before routing hearing-aid fitting or communication plans.", "receipts": ["patient_ref", "assessment_ref", "listening_context", "goal_scope", "decision"]},
    {"id": "audiology.tympanometry_middle_ear_packet", "name": "Tympanometry Middle Ear Packet", "cat": "human_approval_review", "score": 49, "sources": ["nidcd.ear_infections_children", "medlineplus.hearing_disorders", "hhs.hipaa_privacy_rule"], "one": "Route middle-ear assessment findings with test scope, pediatric/adult context, referral caveat, and receipt.", "problem": "Agents need middle-ear and clinician-review receipts before routing ENT or follow-up workflows.", "receipts": ["patient_ref", "test_ref", "middle_ear_context", "referral_status", "decision"]},
    {"id": "audiology.tinnitus_assessment_referral_packet", "name": "Tinnitus Assessment Referral Packet", "cat": "human_approval_review", "score": 49, "sources": ["nidcd.tinnitus", "medlineplus.hearing_disorders", "twilio.messaging_compliance"], "one": "Prepare tinnitus assessment/referral packets with symptom scope, non-diagnostic caveat, follow-up path, and receipt.", "problem": "Agents need tinnitus symptom and referral receipts before routing education or follow-up messages.", "receipts": ["patient_ref", "symptom_ref", "referral_status", "message_status", "decision"]},
    {"id": "audiology.noise_exposure_conservation_packet", "name": "Noise Exposure Conservation Packet", "cat": "security_compliance", "score": 50, "sources": ["nidcd.noise_induced_hearing_loss", "cdc.niosh_noise", "osha.noise"], "one": "Build noise-exposure and hearing-conservation packets with source, exposure context, protection plan, and receipt.", "problem": "Agents need occupational/safety source receipts before routing hearing-conservation recommendations.", "receipts": ["person_ref", "exposure_ref", "protection_plan_status", "source_scope", "decision"]},
    {"id": "audiology.pediatric_hearing_screening_packet", "name": "Pediatric Hearing Screening Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.hearing_loss_children", "medicaid.epsdt", "nidcd.ear_infections_children"], "one": "Prepare pediatric hearing-screening packets with caregiver consent, age/source context, EPSDT caveat, and receipt.", "problem": "Agents need caregiver, screening, and benefits receipts before routing pediatric hearing workflows.", "receipts": ["patient_ref", "caregiver_ref", "screening_ref", "benefit_context", "decision"]},
    {"id": "audiology.ear_infection_ent_referral_packet", "name": "Ear Infection ENT Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nidcd.ear_infections_children", "medlineplus.hearing_disorders", "hhs.hipaa_privacy_rule"], "one": "Route recurrent or concerning ear-infection referrals with symptom/source scope, records, consent, and receipt.", "problem": "Agents need record-sharing and referral receipts before routing ENT handoffs.", "receipts": ["patient_ref", "referral_ref", "record_scope", "recipient_status", "decision"]},
    {"id": "audiology.sudden_hearing_loss_triage_packet", "name": "Sudden Hearing Loss Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["nidcd.sudden_deafness", "medlineplus.hearing_disorders", "twilio.messaging_compliance"], "one": "Triage sudden hearing-loss reports with urgency caveat, contact method, escalation status, and receipt.", "problem": "Agents need emergency boundary and escalation receipts before routing sudden-hearing-loss communications.", "receipts": ["patient_ref", "triage_ref", "urgency_caveat", "escalation_status", "decision"]},
    {"id": "hearingaid.otc_eligibility_packet", "name": "OTC Hearing Aid Eligibility Packet", "cat": "legal_ops", "score": 50, "sources": ["fda.otc_hearing_aids", "fda.hearing_aids", "nidcd.hearing_aids"], "one": "Assess OTC hearing-aid eligibility boundaries with FDA source, adult/self-fit caveat, red-flag referral, and receipt.", "problem": "Agents need device, eligibility, and referral receipts before routing OTC hearing-aid guidance.", "receipts": ["patient_ref", "device_ref", "eligibility_scope", "red_flag_status", "decision"]},
    {"id": "hearingaid.prescription_fit_verification_packet", "name": "Prescription Hearing Aid Fit Verification Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nidcd.hearing_aids", "fda.hearing_aids", "medlineplus.hearing_aids"], "one": "Verify prescription hearing-aid fitting with audiogram scope, device source, fitting goals, follow-up status, and receipt.", "problem": "Agents need fitting and device receipts before routing hearing-aid fitting or adjustment workflows.", "receipts": ["patient_ref", "device_ref", "audiogram_scope", "fit_status", "decision"]},
    {"id": "hearingaid.device_orientation_packet", "name": "Hearing Aid Device Orientation Packet", "cat": "customer_support", "score": 48, "sources": ["nidcd.hearing_aids", "fda.hearing_aids", "medlineplus.hearing_aids"], "one": "Create hearing-aid orientation packets with device model scope, care/use instructions, safety caveat, and receipt.", "problem": "Agents need source-backed orientation receipts before sending hearing-aid education.", "receipts": ["patient_ref", "device_ref", "instruction_scope", "education_status", "decision"]},
    {"id": "hearingaid.followup_adjustment_packet", "name": "Hearing Aid Follow-Up Adjustment Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nidcd.hearing_aids", "medlineplus.hearing_aids", "twilio.messaging_compliance"], "one": "Track hearing-aid follow-up adjustments with listening goal, issue scope, appointment/message boundary, and receipt.", "problem": "Agents need adjustment and messaging receipts before routing hearing-aid follow-up workflows.", "receipts": ["patient_ref", "device_ref", "issue_scope", "message_status", "decision"]},
    {"id": "hearingaid.battery_supplies_reorder_packet", "name": "Hearing Aid Battery Supplies Reorder Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.hearing_aids", "fda.hearing_aids", "twilio.messaging_compliance"], "one": "Route hearing-aid battery or supply reorders with device compatibility, order scope, message boundary, and receipt.", "problem": "Agents need compatibility and communication receipts before routing hearing-aid supply reorders.", "receipts": ["patient_ref", "device_ref", "supply_scope", "order_status", "decision"]},
    {"id": "hearingaid.loss_damage_repair_packet", "name": "Hearing Aid Loss Damage Repair Packet", "cat": "customer_support", "score": 48, "sources": ["fda.hearing_aids", "medlineplus.hearing_aids", "hhs.hipaa_privacy_rule"], "one": "Coordinate hearing-aid loss/damage repair with device identity, warranty/benefit caveat, privacy scope, and receipt.", "problem": "Agents need device, benefits, and privacy receipts before opening hearing-aid repair or replacement workflows.", "receipts": ["patient_ref", "device_ref", "repair_ref", "benefit_scope", "decision"]},
    {"id": "hearingaid.assistive_listening_device_packet", "name": "Assistive Listening Device Packet", "cat": "healthcare_admin", "score": 48, "sources": ["nidcd.assistive_devices", "medlineplus.hearing_aids", "hhs.hipaa_privacy_rule"], "one": "Prepare assistive-listening device options with communication goals, source caveat, privacy boundary, and receipt.", "problem": "Agents need goal and device-source receipts before routing assistive-listening recommendations.", "receipts": ["patient_ref", "device_option_ref", "communication_goal", "review_status", "decision"]},
    {"id": "cochlear.candidacy_referral_packet", "name": "Cochlear Implant Candidacy Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["nidcd.cochlear_implants", "fda.cochlear_implants", "hhs.hipaa_privacy_rule"], "one": "Route cochlear-implant candidacy referrals with audiogram/source scope, device caveat, consent, and specialist receipt.", "problem": "Agents need implant-device and referral receipts before routing cochlear implant candidacy workflows.", "receipts": ["patient_ref", "referral_ref", "audiogram_scope", "specialist_status", "decision"]},
    {"id": "cochlear.device_mapping_followup_packet", "name": "Cochlear Device Mapping Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nidcd.cochlear_implants", "fda.cochlear_implants", "twilio.messaging_compliance"], "one": "Track cochlear-device mapping follow-ups with device/program scope, appointment state, message boundary, and receipt.", "problem": "Agents need implanted-device and messaging receipts before routing mapping follow-ups.", "receipts": ["patient_ref", "device_ref", "mapping_scope", "message_status", "decision"]},
    {"id": "ent.balance_dizziness_referral_packet", "name": "Balance Dizziness ENT Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nidcd.balance_disorders", "medlineplus.dizziness_vertigo", "medicare.hearing_balance_exams"], "one": "Prepare balance/dizziness referrals with symptom scope, exam coverage caveat, records, and receipt.", "problem": "Agents need symptom, benefit, and referral receipts before routing vestibular or ENT handoffs.", "receipts": ["patient_ref", "referral_ref", "symptom_scope", "coverage_context", "decision"]},
    {"id": "ent.medical_clearance_hearing_aid_packet", "name": "Medical Clearance Hearing Aid Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.hearing_aids", "nidcd.hearing_aids", "hhs.hipaa_privacy_rule"], "one": "Prepare hearing-aid medical-clearance packets with red-flag review, waiver/consent status, records scope, and receipt.", "problem": "Agents need medical-clearance and consent receipts before routing prescription hearing-aid workflows.", "receipts": ["patient_ref", "clearance_ref", "red_flag_status", "consent_status", "decision"]},
    {"id": "hearingbenefits.medicare_coverage_packet", "name": "Medicare Hearing Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.hearing_aids", "medicare.hearing_balance_exams", "nidcd.hearing_aids"], "one": "Review Medicare hearing coverage with device/exam source, service scope, exception caveat, and receipt.", "problem": "Agents need Medicare coverage receipts before routing hearing aid or hearing/balance exam benefit explanations.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "exception_status", "decision"]},
    {"id": "hearingbenefits.medicaid_epsdt_packet", "name": "Medicaid EPSDT Hearing Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicaid.epsdt", "cdc.hearing_loss_children", "nidcd.ear_infections_children"], "one": "Summarize Medicaid hearing context with EPSDT source, pediatric screening/treatment scope, eligibility caveat, and receipt.", "problem": "Agents need Medicaid and pediatric benefit receipts before explaining hearing-screening coverage.", "receipts": ["patient_ref", "payer_ref", "service_scope", "eligibility_status", "decision"]},
    {"id": "hearingbenefits.marketplace_benefit_packet", "name": "Marketplace Hearing Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.essential_health_benefits", "medicare.hearing_aids", "medicaid.epsdt"], "one": "Prepare Marketplace hearing benefit packets with plan/source scope, pediatric/adult caveat, service boundary, and receipt.", "problem": "Agents need Marketplace and service-scope receipts before explaining hearing benefit options.", "receipts": ["patient_ref", "plan_ref", "benefit_scope", "coverage_caveat", "decision"]},
    {"id": "hearingrecall.annual_hearing_check_packet", "name": "Annual Hearing Check Recall Packet", "cat": "notification_alerting", "score": 49, "sources": ["nidcd.age_related_hearing_loss", "twilio.messaging_compliance", "medlineplus.hearing_disorders"], "one": "Send annual hearing-check recall reminders with due status, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need recall and messaging receipts before sending hearing-check reminders.", "receipts": ["patient_ref", "recall_ref", "due_status", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Audiology intake, hearing screening, audiogram, speech recognition, tympanometry, tinnitus, noise, pediatric, ear infection, or sudden hearing-loss action completed without patient consent, source, test/result scope, clinical caveat, referral/escalation state, and reviewer receipt", "url": URLS["nidcd.hearing_aids"], "reason": "Audiology workflows combine patient history, tests, symptoms, referrals, occupational exposure, urgent escalation, and regulated health information.", "risk": "privacy", "safe_alternative": "Use audiology intake, screening, audiogram, speech recognition, tympanometry, tinnitus, noise conservation, pediatric screening, ENT referral, and sudden hearing-loss triage packets."},
    {"item": "OTC hearing aid, prescription hearing aid, device orientation, adjustment, supply reorder, repair, assistive listening device, or medical-clearance action completed without device/source context, eligibility, red-flag review, consent, safety caveat, and receipt", "url": URLS["fda.hearing_aids"], "reason": "Hearing-aid workflows involve medical devices, OTC boundaries, fitting, supplies, repairs, red flags, and patient education.", "risk": "unsafe", "safe_alternative": "Use OTC eligibility, prescription fit verification, orientation, adjustment, supplies reorder, loss/damage repair, assistive-listening, and medical-clearance packets."},
    {"item": "Cochlear implant candidacy, implanted-device mapping, hearing implant record exchange, or specialty referral completed without specialist review, device caveat, consent, record scope, and receipt", "url": URLS["fda.cochlear_implants"], "reason": "Cochlear implant workflows involve implanted medical devices and specialist-supervised candidacy, mapping, and follow-up.", "risk": "unsafe", "safe_alternative": "Use cochlear implant candidacy referral and device mapping follow-up packets."},
    {"item": "ENT balance/dizziness referral, hearing/balance exam, Medicare/Medicaid/Marketplace benefit, or device coverage action completed without payer/source context, service scope, patient financial consent, coverage caveat, and receipt", "url": URLS["medicare.hearing_balance_exams"], "reason": "Hearing, balance, and device benefits vary by payer, service, condition, age, plan, and medical-necessity context.", "risk": "financial", "safe_alternative": "Use ENT balance referral, Medicare hearing, Medicaid EPSDT hearing, and Marketplace hearing benefit packets."},
    {"item": "Annual hearing check, device adjustment, battery reorder, tinnitus follow-up, sudden hearing-loss triage, or ENT referral message sent without authorized recipient, opt-out, no-sensitive-content boundary, appointment/symptom scope, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Hearing reminders and follow-ups can disclose sensitive health, appointment, device, or symptom context if message boundaries are weak.", "risk": "privacy", "safe_alternative": "Use annual hearing check recall, adjustment, supplies reorder, tinnitus referral, sudden hearing-loss triage, and ENT referral packets."},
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
    marker = "## Batch 106 - Audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDCD hearing aids, assistive devices, age-related hearing loss, noise-induced hearing loss, tinnitus, ear infections, sudden deafness, cochlear implants, and balance disorders; FDA hearing aids, OTC hearing aids, and cochlear implants; CDC hearing loss in children and NIOSH noise; OSHA noise; MedlinePlus hearing disorders, hearing aids, dizziness/vertigo; Medicare hearing aids and hearing/balance exams; Medicaid EPSDT; HealthCare.gov essential health benefits; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["audiology intake screening audiogram and referral workflow", "hearing aid eligibility fitting orientation adjustment and repair workflow", "cochlear implant referral mapping and specialist follow-up workflow", "ENT hearing balance referral and benefit workflow", "annual hearing recall and message-boundary workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["audiology intake packet endpoint", "hearing screening follow-up endpoint", "OTC hearing aid eligibility endpoint", "hearing benefits coverage endpoint", "annual hearing recall endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["audiogram ingestion worker", "noise exposure hearing conservation worker", "hearing aid adjustment worker", "cochlear mapping follow-up worker", "hearing benefits reconciliation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["hearing screening source and referral reviewer", "OTC hearing aid eligibility caveat reviewer", "audiogram summary reviewer", "cochlear implant referral boundary reviewer", "hearing benefits coverage caveat reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["audiology intake MCP tool", "hearing aid fit verification MCP tool", "cochlear referral MCP tool", "ENT hearing balance MCP tool", "hearing benefits MCP tool"])
    write_json(ROOT / "catalog" / "audiology-hearing-aids-ent-referrals-hearing-benefits-recall-patterns.json", {"schema": "common-capability-actions.audiology_hearing_aids_ent_referrals_hearing_benefits_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "audiology-hearing-aids-ent-referrals-hearing-benefits-recall-worker-actions.md").write_text(f"""# Audiology, Hearing Aids, ENT Referrals, Hearing Benefits, And Recall Worker Actions

Batch 106 completed: `{NOW}`

This slice adds audiology intake, hearing screening, comprehensive audiograms,
speech-recognition assessments, tympanometry/middle-ear routing, tinnitus
assessment/referral, noise-exposure hearing conservation, pediatric hearing
screening, ear-infection ENT referrals, sudden hearing-loss triage, OTC
hearing-aid eligibility, prescription fit verification, device orientation,
follow-up adjustment, battery/supply reorder, loss/damage repair, assistive
listening devices, cochlear implant candidacy, cochlear mapping follow-up, ENT
balance/dizziness referral, medical clearance for hearing aids, Medicare
hearing coverage, Medicaid EPSDT hearing packets, Marketplace hearing benefit
packets, and annual hearing-check recall.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Audiology workflows need intake, screening, audiogram, test scope,
  interpretation, referral, noise exposure, pediatric, urgent triage, and
  clinician review receipts.
- Hearing-aid workflows need device/source, OTC eligibility, red-flag review,
  fitting, orientation, adjustment, repair, supplies, and patient education
  receipts.
- Cochlear and ENT workflows need implanted-device caveats, specialist review,
  mapping, balance/dizziness symptom scope, record-sharing, and referral
  receipts.
- Benefits and recall workflows need payer/source, plan/service scope, device
  coverage caveat, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, appointment, and message receipts.

## Honest Gaps

- No package was installed and no NIDCD, FDA, CDC, NIOSH, OSHA, MedlinePlus,
  Medicare, Medicaid, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, audiology practice-management system, EHR,
  audiometer, hearing-aid programming system, device vendor, payer portal,
  benefits platform, messaging system, cochlear implant clinic, ENT practice,
  or production hearing-care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any audiology, hearing aid, cochlear,
  ENT, benefits, recall, messaging, payer, or production hearing-care
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "audiology-hearing-aids-ent-referrals-hearing-benefits-recall.md"
    marker = "## Batch 106 Expansion"
    text = path.read_text() if path.exists() else "# Audiology / Hearing Aids / ENT Referrals / Hearing Benefits / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Audiology operations: intake, hearing screening, audiograms, speech
  recognition, tympanometry, tinnitus referral, noise-exposure conservation,
  pediatric screening, ear-infection referrals, and sudden hearing-loss triage.
- Hearing aids and devices: OTC eligibility, prescription fitting, orientation,
  follow-up adjustment, battery/supply reorders, loss/damage repair, assistive
  listening devices, and medical clearance.
- Cochlear and ENT referrals: cochlear implant candidacy, device mapping
  follow-up, and balance/dizziness referrals.
- Benefits and recall: Medicare hearing, Medicaid EPSDT hearing, Marketplace
  hearing benefit packets, and annual hearing-check recall.

Representative Batch 106 action IDs:

{action_ids}

Primary Batch 106 report:

```text
/home/username/code_projects/common-capability-actions/reports/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 106 added audiology, hearing-aid, ENT referral, hearing-benefits, and
recall workflow actions. High-fit additions include audiology intake, hearing
screening, audiogram packets, speech recognition, tympanometry, tinnitus
referrals, noise exposure/hearing conservation, pediatric hearing screening,
ear-infection ENT referrals, sudden hearing-loss triage, OTC hearing-aid
eligibility, prescription hearing-aid fit verification, orientation, adjustment,
supplies reorder, loss/damage repair, assistive-listening devices, cochlear
implant candidacy, cochlear mapping follow-up, ENT balance/dizziness referral,
medical clearance, Medicare hearing, Medicaid EPSDT hearing, Marketplace
hearing benefits, and annual hearing-check recall.

Strategic finding:

Teleon should treat hearing-care work as consent, source, test, audiogram,
device, red-flag, clinical review, referral, implanted-device, payer, financial
consent, recall, and message-boundary work. Agents need patient, test, device,
referral, benefit, appointment, recipient, source, review, and message receipts
before summarizing, messaging, estimating, ordering, fitting, repairing,
referring, or closing these workflows.

No packages were installed. No NIDCD, FDA, CDC, NIOSH, OSHA, MedlinePlus,
Medicare, Medicaid, HealthCare.gov, HHS, Twilio, cloud, paid API, secret,
browser, container, audiology system, EHR, audiometer, hearing-aid programming
system, device vendor, payer portal, benefits platform, messaging system,
cochlear implant clinic, ENT practice, or production hearing-care system was
used by this batch.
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
        "NIDCD hearing aids, assistive devices, age-related hearing loss, noise-induced hearing loss, tinnitus, ear infections, sudden deafness, cochlear implants, and balance disorders; FDA hearing aids, OTC hearing aids, and cochlear implants; CDC hearing loss in children and NIOSH noise; OSHA noise; MedlinePlus hearing disorders, hearing aids, dizziness/vertigo; Medicare hearing aids and hearing/balance exams; Medicaid EPSDT; HealthCare.gov essential health benefits; HHS HIPAA; and Twilio messaging sources",
        "Audiology workflows covering intake, screening, audiograms, speech recognition, tympanometry, tinnitus, noise exposure, pediatric screening, ear-infection referrals, and sudden hearing-loss triage",
        "Hearing-aid, cochlear, ENT, benefits, and recall workflows covering OTC eligibility, prescription fitting, orientation, adjustment, supplies, repair, assistive devices, cochlear candidacy/mapping, balance/dizziness referrals, medical clearance, coverage packets, and annual recall",
    ]
    state["batch_106"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_106"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 106 - Audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows"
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
- Added `catalog/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-worker-actions.md`.
- Added `use-cases/audiology-hearing-aids-ent-referrals-hearing-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Audiology workflows need intake, screening, audiogram, test scope,
  interpretation, referral, noise exposure, pediatric, urgent triage, and
  clinician review receipts.
- Hearing-aid workflows need device/source, OTC eligibility, red-flag review,
  fitting, orientation, adjustment, repair, supplies, and patient education
  receipts.
- Cochlear and ENT workflows need implanted-device caveats, specialist review,
  mapping, balance/dizziness symptom scope, record-sharing, and referral
  receipts.
- Benefits and recall workflows need payer/source, plan/service scope, device
  coverage caveat, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, appointment, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDCD, FDA, CDC, NIOSH, OSHA, MedlinePlus, Medicare, Medicaid,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, audiology practice-management system, EHR, audiometer, hearing-aid
  programming system, device vendor, payer portal, benefits platform, messaging
  system, cochlear implant clinic, ENT practice, or production hearing-care
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 106" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 106

Completed audiology, hearing aids, ENT referrals, hearing benefits, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-worker-actions.md
```

New high-fit audiology, hearing-aid, ENT, benefits, and recall candidates:

- `audiology.intake_case_history_packet`
- `audiology.comprehensive_audiogram_packet`
- `audiology.noise_exposure_conservation_packet`
- `audiology.sudden_hearing_loss_triage_packet`
- `hearingaid.otc_eligibility_packet`
- `hearingaid.prescription_fit_verification_packet`
- `cochlear.candidacy_referral_packet`
- `ent.balance_dizziness_referral_packet`
- `hearingbenefits.medicare_coverage_packet`
- `hearingrecall.annual_hearing_check_packet`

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
