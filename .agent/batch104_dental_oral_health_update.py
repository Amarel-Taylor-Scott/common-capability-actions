#!/usr/bin/env python3
"""Append Batch 104 dental, oral health, orthodontics, benefits, treatment-plan, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 104
SLICE = "dental, oral health, orthodontics, benefits, treatment plans, and recall workflows"
NEXT_SLICE = "vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows"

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
    ("cdc.oral_health", "CDC Oral Health", "https://www.cdc.gov/oral-health/", "CDC", "Official CDC context for oral health prevention and public-health guidance."),
    ("cdc.dental_sealants", "CDC Dental Sealants", "https://www.cdc.gov/oral-health/prevention/about-dental-sealants.html", "CDC", "Official CDC context for dental sealants and cavity prevention."),
    ("cdc.community_water_fluoridation", "CDC Community Water Fluoridation", "https://www.cdc.gov/fluoridation/", "CDC", "Official CDC context for community water fluoridation."),
    ("cdc.oral_cancer", "CDC Oral Cancer", "https://www.cdc.gov/oral-health/about/about-oral-cancer.html", "CDC", "Official CDC context for oral cancer risk and prevention."),
    ("cdc.dental_infection_control", "CDC Dental Infection Prevention and Control", "https://www.cdc.gov/dental-infection-control/hcp/index.html", "CDC", "Official CDC context for dental infection prevention and control."),
    ("cdc.tobacco_quit", "CDC Quit Smoking", "https://www.cdc.gov/tobacco/campaign/tips/quit-smoking/", "CDC", "Official CDC context for quitting tobacco use."),
    ("cdc.health_literacy", "CDC Health Literacy", "https://www.cdc.gov/health-literacy/", "CDC", "Official CDC context for plain-language and health-literacy practices."),
    ("nidcr.tooth_decay", "NIDCR Tooth Decay", "https://www.nidcr.nih.gov/health-info/tooth-decay", "National Institute of Dental and Craniofacial Research", "Official NIDCR patient context for tooth decay."),
    ("nidcr.gum_disease", "NIDCR Gum Disease", "https://www.nidcr.nih.gov/health-info/gum-disease", "National Institute of Dental and Craniofacial Research", "Official NIDCR patient context for periodontal disease."),
    ("nidcr.finding_dental_care", "NIDCR Finding Dental Care", "https://www.nidcr.nih.gov/health-info/finding-dental-care", "National Institute of Dental and Craniofacial Research", "Official NIDCR context for finding dental care and access options."),
    ("fda.dental_amalgam", "FDA Dental Amalgam Fillings", "https://www.fda.gov/medical-devices/dental-devices/dental-amalgam-fillings", "FDA", "Official FDA context for dental amalgam filling benefits, risks, and recommendations."),
    ("fda.dental_devices", "FDA Dental Devices", "https://www.fda.gov/medical-devices/products-and-medical-procedures/dental-devices", "FDA", "Official FDA context for dental devices."),
    ("medlineplus.orthodontia", "MedlinePlus Orthodontia", "https://medlineplus.gov/orthodontia.html", "National Library of Medicine", "Official MedlinePlus context for orthodontia."),
    ("medlineplus.dental_health", "MedlinePlus Dental Health", "https://medlineplus.gov/dentalhealth.html", "National Library of Medicine", "Official MedlinePlus context for dental health."),
    ("medicaid.dental_care", "Medicaid Dental Care", "https://www.medicaid.gov/medicaid/benefits/dental-care", "Centers for Medicare & Medicaid Services", "Official Medicaid context for dental-care benefits."),
    ("medicare.dental_services", "Medicare Dental Services", "https://www.medicare.gov/coverage/dental-services", "Medicare.gov", "Official Medicare context for dental services coverage."),
    ("healthcaregov.dental_coverage", "HealthCare.gov Dental Coverage", "https://www.healthcare.gov/coverage/dental-coverage/", "HealthCare.gov", "Official HealthCare.gov context for dental coverage."),
    ("osha.dentistry", "OSHA Dentistry", "https://www.osha.gov/dentistry", "OSHA", "Official OSHA context for dentistry workplace hazards and standards."),
    ("osha.bloodborne_pathogens", "OSHA Bloodborne Pathogens", "https://www.osha.gov/bloodborne-pathogens", "OSHA", "Official OSHA context for bloodborne pathogens exposure control."),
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
        "deterministic_first_path": str(spec.get("det", "collect_dental_oral_health_orthodontic_benefits_treatment_plan_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_dental_oral_health_orthodontic_benefits_treatment_plan_or_recall_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_dental_oral_health_orthodontic_benefits_treatment_plan_or_recall_scope_recorded",
            "consent_privacy_clinical_safety_financial_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_dental_plan_benefits_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_dental_oral_health_benefits_recall_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_dental_oral_health_orthodontic_benefits_treatment_plan_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_dental_oral_health_orthodontic_benefits_treatment_plan_or_recall_action_without_source_consent_scope_and_reviewer_receipts",
                "expose_patient_oral_health_financial_benefits_photo_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_dental_benefits_treatment_plan_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_dental_plan_benefits_recall_ref",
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
    {"id": "dental.patient_intake_medical_history_packet", "name": "Dental Patient Intake Medical History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.dental_health", "hhs.hipaa_privacy_rule", "cdc.health_literacy"], "one": "Prepare dental intake with patient identity, medical history, medications/allergies, privacy scope, and review receipt.", "problem": "Agents need consented patient-history receipts before routing dental intake or treatment-planning work.", "receipts": ["patient_ref", "intake_ref", "history_scope", "privacy_status", "decision"]},
    {"id": "dental.radiograph_consent_record_packet", "name": "Dental Radiograph Consent Record Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.dental_devices", "medlineplus.dental_health", "hhs.hipaa_privacy_rule"], "one": "Capture dental radiograph consent and record scope with device/source context, privacy boundary, and reviewer receipt.", "problem": "Agents need consent and record receipts before scheduling, explaining, or releasing dental imaging records.", "receipts": ["patient_ref", "radiograph_ref", "consent_status", "record_scope", "decision"]},
    {"id": "dental.infection_control_operatory_packet", "name": "Dental Infection Control Operatory Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.dental_infection_control", "osha.dentistry", "osha.bloodborne_pathogens"], "one": "Track dental operatory infection-control readiness with PPE, sterilization, exposure-control caveat, and receipt.", "problem": "Agents need infection-control and workplace-safety receipts before opening or closing dental operatory tasks.", "receipts": ["operatory_ref", "procedure_ref", "infection_control_status", "exposure_control_status", "decision"]},
    {"id": "dental.restorative_caries_treatment_plan_packet", "name": "Restorative Caries Treatment Plan Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nidcr.tooth_decay", "cdc.oral_health", "medlineplus.dental_health"], "one": "Assemble restorative caries treatment-plan evidence with diagnosis scope, alternatives, caveats, and dentist review receipt.", "problem": "Agents need caries and treatment-plan receipts before presenting restorative options or follow-up tasks.", "receipts": ["patient_ref", "tooth_or_surface_ref", "diagnosis_scope", "treatment_options", "decision"]},
    {"id": "dental.amalgam_material_risk_packet", "name": "Dental Amalgam Material Risk Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.dental_amalgam", "fda.dental_devices", "medlineplus.dental_health"], "one": "Prepare amalgam material-risk notes with FDA source, patient risk context, alternative materials, and dentist receipt.", "problem": "Agents need material-risk and clinician-review receipts before summarizing amalgam benefits or risks.", "receipts": ["patient_ref", "restoration_ref", "material_source", "risk_context", "decision"]},
    {"id": "dental.extraction_oral_surgery_referral_packet", "name": "Extraction Oral Surgery Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medlineplus.dental_health", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Route extraction or oral-surgery referrals with indication, records scope, consent, scheduling status, and receipt.", "problem": "Agents need referral and record-sharing receipts before coordinating oral-surgery handoffs.", "receipts": ["patient_ref", "referral_ref", "record_scope", "schedule_status", "decision"]},
    {"id": "dental.emergency_pain_triage_packet", "name": "Dental Emergency Pain Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.dental_health", "nidcr.finding_dental_care", "twilio.messaging_compliance"], "one": "Triage dental pain or swelling with urgency caveat, contact method, appointment/escalation status, and receipt.", "problem": "Agents need emergency boundary and escalation receipts before routing urgent dental-pain communications.", "receipts": ["patient_ref", "triage_ref", "urgency_caveat", "contact_status", "decision"]},
    {"id": "dental.claim_preestimate_packet", "name": "Dental Claim Preestimate Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.dental_coverage", "medicaid.dental_care", "medicare.dental_services"], "one": "Prepare dental preestimate packets with treatment-plan scope, payer source, coverage caveat, patient consent, and receipt.", "problem": "Agents need payer and financial-boundary receipts before creating or submitting dental preestimate workflows.", "receipts": ["patient_ref", "treatment_plan_ref", "payer_ref", "coverage_status", "decision"]},
    {"id": "oralhealth.caries_risk_prevention_packet", "name": "Caries Risk Prevention Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.oral_health", "nidcr.tooth_decay", "cdc.health_literacy"], "one": "Create caries-prevention packets with risk factors, prevention source, plain-language guidance, and review receipt.", "problem": "Agents need source-backed prevention receipts before generating oral-health education or reminders.", "receipts": ["patient_ref", "risk_ref", "prevention_source", "education_status", "decision"]},
    {"id": "oralhealth.fluoride_sealant_packet", "name": "Fluoride Sealant Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.dental_sealants", "cdc.community_water_fluoridation", "nidcr.tooth_decay"], "one": "Prepare fluoride and sealant recommendations with prevention source, eligibility caveat, consent status, and receipt.", "problem": "Agents need prevention-program receipts before routing fluoride or sealant education, scheduling, or outreach.", "receipts": ["patient_ref", "prevention_ref", "eligibility_status", "consent_status", "decision"]},
    {"id": "oralhealth.periodontal_screening_followup_packet", "name": "Periodontal Screening Follow-Up Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nidcr.gum_disease", "medlineplus.dental_health", "hhs.hipaa_privacy_rule"], "one": "Track periodontal screening follow-up with gum-disease source, findings scope, recall/escalation status, and receipt.", "problem": "Agents need periodontal-screening and follow-up receipts before routing hygiene or periodontist workflows.", "receipts": ["patient_ref", "screening_ref", "finding_scope", "followup_status", "decision"]},
    {"id": "oralhealth.oral_cancer_screening_referral_packet", "name": "Oral Cancer Screening Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.oral_cancer", "cdc.tobacco_quit", "hhs.hipaa_privacy_rule"], "one": "Route oral-cancer screening concerns with risk source, finding scope, referral status, privacy boundary, and receipt.", "problem": "Agents need cancer-screening and referral receipts before messaging or closing oral-lesion follow-up tasks.", "receipts": ["patient_ref", "screening_ref", "risk_source", "referral_status", "decision"]},
    {"id": "oralhealth.pregnancy_oral_health_packet", "name": "Pregnancy Oral Health Packet", "cat": "healthcare_admin", "score": 48, "sources": ["cdc.oral_health", "medlineplus.dental_health", "hhs.hipaa_privacy_rule"], "one": "Prepare pregnancy oral-health education with dental-care source, pregnancy-context caveat, privacy scope, and receipt.", "problem": "Agents need pregnancy-context and clinician-review receipts before generating dental-care guidance or follow-ups.", "receipts": ["patient_ref", "pregnancy_context_ref", "education_source", "privacy_status", "decision"]},
    {"id": "oralhealth.tobacco_cessation_dental_packet", "name": "Tobacco Cessation Dental Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.tobacco_quit", "cdc.oral_cancer", "cdc.health_literacy"], "one": "Create dental tobacco-cessation packets with oral-health risk source, quit-resource handoff, message scope, and receipt.", "problem": "Agents need oral-health and cessation-resource receipts before routing tobacco-related dental counseling prompts.", "receipts": ["patient_ref", "risk_ref", "quit_resource_ref", "message_status", "decision"]},
    {"id": "orthodontics.consult_records_packet", "name": "Orthodontic Consult Records Packet", "cat": "data_ingestion", "score": 49, "sources": ["medlineplus.orthodontia", "hhs.hipaa_privacy_rule", "fda.dental_devices"], "one": "Assemble orthodontic consult records with photos/radiographs/model scope, privacy boundary, and orthodontist receipt.", "problem": "Agents need scoped records receipts before preparing orthodontic consults or referrals.", "receipts": ["patient_ref", "consult_ref", "record_scope", "privacy_status", "decision"]},
    {"id": "orthodontics.treatment_plan_consent_packet", "name": "Orthodontic Treatment Plan Consent Packet", "cat": "legal_ops", "score": 50, "sources": ["medlineplus.orthodontia", "fda.dental_devices", "hhs.hipaa_privacy_rule"], "one": "Prepare orthodontic treatment-plan consent with appliance/source caveat, risks, alternatives, cost boundary, and receipt.", "problem": "Agents need consent and treatment-plan receipts before presenting orthodontic plan options.", "receipts": ["patient_ref", "treatment_plan_ref", "appliance_scope", "consent_status", "decision"]},
    {"id": "orthodontics.aligner_appliance_tracking_packet", "name": "Aligner Appliance Tracking Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.orthodontia", "fda.dental_devices", "twilio.messaging_compliance"], "one": "Track aligner or appliance workflow steps with device scope, delivery/use milestone, message consent, and receipt.", "problem": "Agents need appliance and communication receipts before sending orthodontic tracking reminders.", "receipts": ["patient_ref", "appliance_ref", "milestone_status", "message_status", "decision"]},
    {"id": "orthodontics.retainer_recall_packet", "name": "Retainer Recall Packet", "cat": "notification_alerting", "score": 48, "sources": ["medlineplus.orthodontia", "twilio.messaging_compliance", "cdc.health_literacy"], "one": "Send retainer recall or check-in reminders with appointment scope, opt-out boundary, plain-language copy, and receipt.", "problem": "Agents need recall and messaging receipts before sending orthodontic retainer reminders.", "receipts": ["patient_ref", "retainer_ref", "recall_scope", "message_status", "decision"]},
    {"id": "orthodontics.progress_photo_boundary_packet", "name": "Orthodontic Progress Photo Boundary Packet", "cat": "security_compliance", "score": 49, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_security_rule", "nist.privacy_framework"], "one": "Review orthodontic progress-photo capture/share boundaries with consent, storage, recipient scope, and receipt.", "problem": "Agents need privacy and security receipts before requesting, storing, or sharing orthodontic progress photos.", "receipts": ["patient_ref", "photo_ref", "consent_status", "storage_scope", "decision"]},
    {"id": "dentalbenefits.medicaid_coverage_packet", "name": "Dental Medicaid Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicaid.dental_care", "healthcaregov.dental_coverage", "cdc.health_literacy"], "one": "Summarize Medicaid dental coverage with state/payer source, service scope, eligibility caveat, and receipt.", "problem": "Agents need coverage-source receipts before explaining or routing Medicaid dental benefits.", "receipts": ["patient_ref", "payer_ref", "service_scope", "eligibility_status", "decision"]},
    {"id": "dentalbenefits.marketplace_dental_packet", "name": "Marketplace Dental Coverage Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.dental_coverage", "medicaid.dental_care", "medicare.dental_services"], "one": "Prepare Marketplace dental-coverage packets with plan source, adult/child caveat, service scope, and receipt.", "problem": "Agents need Marketplace plan and service-scope receipts before explaining dental coverage options.", "receipts": ["patient_ref", "plan_ref", "service_scope", "coverage_caveat", "decision"]},
    {"id": "dentalbenefits.medicare_exception_packet", "name": "Medicare Dental Exception Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.dental_services", "healthcaregov.dental_coverage", "nidcr.finding_dental_care"], "one": "Review Medicare dental-service exceptions with coverage source, treatment context, caveat, and receipt.", "problem": "Agents need Medicare exception and coverage receipts before routing dental-service billing explanations.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "exception_status", "decision"]},
    {"id": "treatmentplan.cost_estimate_financing_packet", "name": "Treatment Plan Cost Estimate Financing Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.dental_coverage", "medicaid.dental_care", "hhs.hipaa_privacy_rule"], "one": "Prepare treatment-plan cost estimates with procedure scope, payer caveat, financing consent, privacy boundary, and receipt.", "problem": "Agents need financial-consent and treatment-plan receipts before discussing dental costs or financing options.", "receipts": ["patient_ref", "treatment_plan_ref", "estimate_ref", "financial_consent_status", "decision"]},
    {"id": "dentalrecall.hygiene_recall_packet", "name": "Dental Hygiene Recall Packet", "cat": "notification_alerting", "score": 49, "sources": ["medlineplus.dental_health", "twilio.messaging_compliance", "cdc.health_literacy"], "one": "Send hygiene recall reminders with appointment scope, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.", "problem": "Agents need recall and messaging receipts before sending dental hygiene reminders.", "receipts": ["patient_ref", "recall_ref", "appointment_scope", "message_status", "decision"]},
    {"id": "dentalrecall.failed_appointment_followup_packet", "name": "Failed Appointment Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "cdc.health_literacy"], "one": "Route failed-appointment follow-ups with appointment scope, privacy-safe copy, opt-out boundary, and receipt.", "problem": "Agents need privacy and messaging receipts before contacting patients about missed dental appointments.", "receipts": ["patient_ref", "appointment_ref", "followup_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Dental intake, radiograph, infection-control, restorative, amalgam, extraction, emergency, or preestimate action completed without patient consent, source, radiograph/safety/privacy boundary, infection-control or material caveat, and clinician/reviewer receipt", "url": URLS["cdc.dental_infection_control"], "reason": "Dental clinical workflows combine patient history, consent, imaging records, infection control, dental materials, referrals, emergencies, and financial estimates.", "risk": "privacy", "safe_alternative": "Use dental intake, radiograph consent, infection-control, restorative, amalgam, extraction/referral, emergency triage, and claim-preestimate packets."},
    {"item": "Oral-health prevention, caries, sealant, fluoride, periodontal, oral-cancer, pregnancy, or tobacco action completed without source, non-diagnostic caveat, patient context, referral/follow-up, and reviewer receipt", "url": URLS["cdc.oral_health"], "reason": "Oral-health prevention and screening outputs must remain source-backed, non-diagnostic, privacy-aware, and reviewed when they affect care follow-up.", "risk": "unsafe", "safe_alternative": "Use caries prevention, fluoride/sealant, periodontal follow-up, oral cancer referral, pregnancy oral-health, and tobacco cessation packets."},
    {"item": "Orthodontic consult, treatment-plan, appliance, retainer, or progress-photo action completed without records scope, consent, device/appliance caveat, progress-photo privacy boundary, and orthodontist/reviewer receipt", "url": URLS["medlineplus.orthodontia"], "reason": "Orthodontic workflows involve treatment plans, devices/appliances, longitudinal reminders, and sensitive images.", "risk": "privacy", "safe_alternative": "Use orthodontic consult records, treatment-plan consent, appliance tracking, retainer recall, and progress-photo boundary packets."},
    {"item": "Dental benefits, Medicaid, Marketplace, Medicare, cost-estimate, or financing action completed without payer/coverage source, service code or treatment-plan scope, patient financial consent, disclaimer/caveat, and receipt", "url": URLS["healthcaregov.dental_coverage"], "reason": "Dental benefits and cost estimates vary by payer, plan, state, service scope, and treatment context.", "risk": "financial", "safe_alternative": "Use Medicaid coverage, Marketplace dental, Medicare exception, claim preestimate, and treatment-plan cost estimate packets."},
    {"item": "Dental recall, hygiene, failed-appointment, emergency, or follow-up message sent without authorized recipient, opt-out, no-sensitive-content boundary, appointment scope, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Dental reminders and follow-ups can disclose sensitive health or appointment context if message boundaries are not explicit.", "risk": "privacy", "safe_alternative": "Use hygiene recall, failed appointment follow-up, retainer recall, emergency triage, and privacy-safe message packets."},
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
    marker = "## Batch 104 - Dental, oral health, orthodontics, benefits, treatment plans, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC oral health, sealants, community water fluoridation, oral cancer, dental infection control, tobacco cessation, health literacy, NIDCR tooth decay/gum disease/finding care, FDA dental amalgam/devices, MedlinePlus orthodontia/dental health, Medicaid/Medicare/Marketplace dental coverage, OSHA dentistry and bloodborne pathogens, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging compliance contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["dental intake consent imaging infection-control and treatment-plan workflow", "oral-health prevention screening referral and education workflow", "orthodontic consult treatment appliance retainer and photo-boundary workflow", "dental benefits preestimate financing and coverage workflow", "dental recall hygiene reminder failed-appointment follow-up workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["dental intake packet endpoint", "oral-health prevention education endpoint", "orthodontic recall endpoint", "dental benefits preestimate endpoint", "failed dental appointment follow-up endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["dental treatment-plan review worker", "oral-cancer screening referral worker", "orthodontic appliance tracking worker", "dental benefits reconciliation worker", "dental recall message worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["dental treatment-plan caveat reviewer", "oral-health prevention source reviewer", "orthodontic consent boundary reviewer", "dental benefits coverage caveat reviewer", "recall message privacy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["dental intake MCP tool", "oral-health prevention MCP tool", "orthodontic appliance tracking MCP tool", "dental benefits MCP tool", "dental recall MCP tool"])
    write_json(ROOT / "catalog" / "dental-oral-health-orthodontics-benefits-treatment-plans-recall-patterns.json", {"schema": "common-capability-actions.dental_oral_health_orthodontics_benefits_treatment_plans_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "dental-oral-health-orthodontics-benefits-treatment-plans-recall-worker-actions.md").write_text(f"""# Dental, Oral Health, Orthodontics, Benefits, Treatment Plans, And Recall Worker Actions

Batch 104 completed: `{NOW}`

This slice adds dental intake, radiograph consent, infection-control operatory
checks, restorative caries treatment plans, amalgam material-risk notes,
extraction/oral-surgery referrals, emergency pain triage, claim preestimates,
caries prevention, fluoride/sealant packets, periodontal follow-up,
oral-cancer screening referrals, pregnancy oral-health education, tobacco
cessation dental packets, orthodontic consult records, orthodontic consent,
aligner/appliance tracking, retainer recall, progress-photo boundaries,
Medicaid dental coverage, Marketplace dental coverage, Medicare dental
exceptions, treatment-plan cost estimates, hygiene recall, and failed
appointment follow-up.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Dental workflows need intake, medical history, consent, imaging record,
  infection-control, procedure, material, referral, emergency, and financial
  receipts.
- Oral-health workflows need prevention, caries, fluoride, sealant, periodontal,
  oral-cancer, pregnancy, tobacco, plain-language, referral, and follow-up
  receipts.
- Orthodontic workflows need consult records, treatment-plan consent, appliance
  milestones, retainer recall, photo privacy, device caveat, and orthodontist
  review receipts.
- Benefits and recall workflows need payer/source, plan/service scope, cost
  estimate, financial consent, authorized-recipient, opt-out, no-sensitive-copy,
  appointment, and message receipts.

## Honest Gaps

- No package was installed and no CDC, NIDCR, FDA, MedlinePlus, Medicaid,
  Medicare, HealthCare.gov, OSHA, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, dental practice-management system, EHR, imaging
  system, payer portal, benefits platform, messaging system, orthodontic lab,
  financing portal, or production dental/oral-health system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any dental, oral-health, orthodontic,
  benefits, financing, recall, messaging, payer, or production practice
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "dental-oral-health-orthodontics-benefits-treatment-plans-recall.md"
    marker = "## Batch 104 Expansion"
    text = path.read_text() if path.exists() else "# Dental / Oral Health / Orthodontics / Benefits / Treatment Plans / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Dental practice operations: patient intake, medical history, radiograph
  consent, infection-control readiness, restorative/caries plans, material-risk
  notes, extraction/oral-surgery referrals, emergency triage, and claim
  preestimates.
- Oral health: caries prevention, fluoride/sealant eligibility, periodontal
  screening, oral-cancer referrals, pregnancy oral-health education, and tobacco
  cessation packets.
- Orthodontics: consult records, treatment-plan consent, appliance tracking,
  retainer recall, and progress-photo privacy boundaries.
- Benefits and recall: Medicaid/Marketplace/Medicare coverage, treatment-plan
  cost estimates, hygiene recalls, and failed-appointment follow-up.

Representative Batch 104 action IDs:

{action_ids}

Primary Batch 104 report:

```text
/home/username/code_projects/common-capability-actions/reports/dental-oral-health-orthodontics-benefits-treatment-plans-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 104 added dental, oral-health, orthodontics, benefits, treatment-plan,
and recall workflow actions. High-fit additions include dental patient intake,
radiograph consent, infection-control operatory checks, restorative caries
treatment planning, amalgam material-risk notes, oral-surgery referrals,
emergency dental-pain triage, claim preestimates, caries prevention,
fluoride/sealant packets, periodontal follow-up, oral-cancer screening
referrals, pregnancy oral-health education, tobacco cessation dental packets,
orthodontic consult records, treatment-plan consent, aligner/appliance
tracking, retainer recall, progress-photo boundaries, Medicaid/Marketplace/
Medicare dental coverage, cost estimates, hygiene recall, and failed-appointment
follow-up.

Strategic finding:

Teleon should treat dental and oral-health work as consent, source, patient
history, imaging, infection-control, material-risk, referral, prevention,
orthodontic device, photo privacy, payer, financial consent, recall, and
message-boundary work. Agents need patient, procedure, plan, device, payer,
record, appointment, recipient, source, review, and message receipts before
planning, messaging, estimating, routing, or closing these workflows.

No packages were installed. No CDC, NIDCR, FDA, MedlinePlus, Medicaid, Medicare,
HealthCare.gov, OSHA, HHS, NIST, Twilio, cloud, paid API, secret, browser,
container, practice-management system, EHR, payer portal, benefits platform,
messaging system, financing portal, orthodontic lab, or production dental/oral
health system was used by this batch.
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
        "CDC oral health, sealants, community water fluoridation, oral cancer, dental infection control, tobacco cessation, and health literacy; NIDCR tooth decay, gum disease, and finding dental care; FDA dental amalgam and dental devices; MedlinePlus orthodontia and dental health; Medicaid, Medicare, and HealthCare.gov dental coverage; OSHA dentistry and bloodborne pathogens; HHS HIPAA privacy/security, NIST privacy, and Twilio messaging sources",
        "Dental practice workflows covering intake, medical history, radiograph consent, infection control, caries treatment plans, amalgam material risk, oral-surgery referrals, emergency pain triage, and claim preestimates",
        "Oral-health, orthodontic, benefits, treatment-plan, recall, and messaging workflows covering prevention, fluoride/sealant eligibility, periodontal follow-up, oral-cancer screening referrals, pregnancy oral health, tobacco cessation, consult records, appliance tracking, photo privacy, payer coverage, estimates, hygiene recall, and failed-appointment follow-up",
    ]
    state["batch_104"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/dental-oral-health-orthodontics-benefits-treatment-plans-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_104"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 104 - Dental, oral health, orthodontics, benefits, treatment plans, and recall workflows"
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
- Added `catalog/dental-oral-health-orthodontics-benefits-treatment-plans-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dental-oral-health-orthodontics-benefits-treatment-plans-recall-worker-actions.md`.
- Added `use-cases/dental-oral-health-orthodontics-benefits-treatment-plans-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Dental workflows need intake, consent, radiograph, infection-control,
  restorative, material-risk, referral, emergency, preestimate, and clinician
  review receipts.
- Oral-health workflows need prevention, sealant/fluoride, periodontal,
  oral-cancer, pregnancy, tobacco, source, plain-language, referral, and
  follow-up receipts.
- Orthodontic workflows need consult records, consent, appliance milestone,
  retainer recall, progress-photo privacy, device, and reviewer receipts.
- Dental benefits and recall workflows need payer/source, plan/service scope,
  estimate, financial consent, authorized-recipient, opt-out, no-sensitive-copy,
  appointment, and message receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, NIDCR, FDA, MedlinePlus, Medicaid, Medicare, HealthCare.gov, OSHA,
  HHS, NIST, Twilio, cloud resource, paid API, secret, browser, container,
  dental practice-management system, EHR, imaging system, payer portal,
  benefits platform, messaging system, orthodontic lab, financing portal, or
  production dental/oral-health system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 104" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 104

Completed dental, oral health, orthodontics, benefits, treatment plans, and
recall workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/dental-oral-health-orthodontics-benefits-treatment-plans-recall-worker-actions.md
```

New high-fit dental, oral-health, orthodontics, benefits, treatment-plan, and
recall candidates:

- `dental.patient_intake_medical_history_packet`
- `dental.infection_control_operatory_packet`
- `dental.restorative_caries_treatment_plan_packet`
- `dental.emergency_pain_triage_packet`
- `oralhealth.oral_cancer_screening_referral_packet`
- `orthodontics.treatment_plan_consent_packet`
- `orthodontics.progress_photo_boundary_packet`
- `dentalbenefits.medicaid_coverage_packet`
- `treatmentplan.cost_estimate_financing_packet`
- `dentalrecall.hygiene_recall_packet`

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
