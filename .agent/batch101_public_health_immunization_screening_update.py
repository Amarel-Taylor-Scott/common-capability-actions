#!/usr/bin/env python3
"""Append Batch 101 public health outreach, immunization, screening, community clinics, and prevention actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 101
SLICE = "public health outreach, immunization, screening, community clinics, and prevention workflows"
NEXT_SLICE = "pharmacy, medication access, prescriptions, prior authorization, and adherence workflows"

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
    ("cdc.vaccines", "CDC Vaccines and Immunizations", "https://www.cdc.gov/vaccines/", "CDC", "Official CDC context for vaccines and immunizations."),
    ("cdc.immunization_schedules", "CDC Immunization Schedules", "https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html", "CDC", "Official CDC context for immunization schedules."),
    ("cdc.vaccine_information_statements", "CDC Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for vaccine information statements."),
    ("cdc.vaccine_storage_handling", "CDC Vaccine Storage and Handling Toolkit", "https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/index.html", "CDC", "Official CDC context for vaccine storage and handling."),
    ("vaccinesgov.find_vaccines", "Vaccines.gov", "https://www.vaccines.gov/", "Vaccines.gov", "Official vaccine location finder context."),
    ("cdc.cancer_screening", "CDC Cancer Screening", "https://www.cdc.gov/cancer/screening/", "CDC", "Official CDC context for cancer screening."),
    ("cdc.high_blood_pressure", "CDC High Blood Pressure", "https://www.cdc.gov/high-blood-pressure/", "CDC", "Official CDC context for high blood pressure information and prevention."),
    ("cdc.diabetes_prevention", "CDC National Diabetes Prevention Program", "https://www.cdc.gov/diabetes-prevention/", "CDC", "Official CDC context for diabetes prevention."),
    ("cdc.hiv_testing", "CDC HIV Testing", "https://www.cdc.gov/hiv/testing/index.html", "CDC", "Official CDC context for HIV testing."),
    ("cdc.sti_testing", "CDC STI Testing", "https://www.cdc.gov/sti/testing/index.html", "CDC", "Official CDC context for STI testing."),
    ("cdc.tobacco_quit", "CDC Quit Smoking", "https://www.cdc.gov/tobacco/campaign/tips/quit-smoking/index.html", "CDC", "Official CDC context for quitting smoking."),
    ("cdc.lead_prevention", "CDC Lead Prevention", "https://www.cdc.gov/lead-prevention/", "CDC", "Official CDC context for childhood lead prevention."),
    ("cdc.older_adult_falls", "CDC Older Adult Falls", "https://www.cdc.gov/falls/", "CDC", "Official CDC context for older adult falls and prevention."),
    ("cdc.overdose_prevention", "CDC Overdose Prevention", "https://www.cdc.gov/overdose-prevention/", "CDC", "Official CDC context for overdose prevention."),
    ("cdc.health_literacy", "CDC Health Literacy", "https://www.cdc.gov/health-literacy/", "CDC", "Official CDC context for health literacy."),
    ("cdc.community_health_workers", "CDC Community Health Workers", "https://www.cdc.gov/chronic-disease/php/community-health-workers/index.html", "CDC", "Official CDC context for community health workers."),
    ("hrsa.find_health_center", "HRSA Find a Health Center", "https://findahealthcenter.hrsa.gov/", "HRSA", "Official HRSA health center locator."),
    ("hrsa.health_center_program", "HRSA Health Center Program", "https://bphc.hrsa.gov/about-health-centers/health-center-program", "HRSA", "Official HRSA context for the Health Center Program."),
    ("hrsa.sliding_fee_discount", "HRSA Sliding Fee Discount Program", "https://bphc.hrsa.gov/compliance/site-visits/site-visit-protocol/sliding-fee-discount-program", "HRSA", "Official HRSA context for health center sliding fee discount requirements."),
    ("hrsa.340b", "HRSA 340B Drug Pricing Program", "https://www.hrsa.gov/opa", "HRSA", "Official HRSA context for the 340B Drug Pricing Program."),
    ("hhs.civil_rights", "HHS Civil Rights for Individuals", "https://www.hhs.gov/civil-rights/for-individuals/index.html", "HHS Office for Civil Rights", "Official HHS civil-rights context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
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
        "deterministic_first_path": str(spec.get("det", "collect_public_health_immunization_screening_clinic_prevention_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_public_health_immunization_screening_clinic_or_prevention_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_client_household_event_vaccine_screening_clinic_or_prevention_scope_recorded",
            "consent_privacy_eligibility_language_access_clinical_referral_or_safety_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_client_household_event_vaccine_screening_clinic_or_prevention_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_public_health_prevention_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_public_health_immunization_screening_clinic_or_prevention_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_public_health_immunization_screening_clinic_or_prevention_action_without_consent_source_scope_and_reviewer_receipts",
                "expose_patient_client_vaccine_screening_health_location_language_access_or_clinic_data_without_authorized_recipient_review",
                "treat_unreviewed_clinical_public_health_prevention_or_screening_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_client_household_event_vaccine_screening_clinic_or_prevention_ref",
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
    {"id": "publichealth.outreach_campaign_consent_packet", "name": "Public Health Outreach Campaign Consent Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.health_literacy", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Prepare public-health outreach messages with audience, consent, language level, opt-out, privacy scope, and receipt.", "problem": "Agents need outreach, consent, and privacy receipts before sending public-health prevention messages.", "receipts": ["campaign_ref", "audience_ref", "consent_status", "message_scope", "decision"]},
    {"id": "publichealth.language_access_material_packet", "name": "Public Health Language Access Material Packet", "cat": "security_compliance", "score": 48, "sources": ["hhs.civil_rights", "cdc.health_literacy", "nist.privacy_framework"], "one": "Review public-health materials with language-access need, reading level, accessibility caveat, source, and receipt.", "problem": "Agents need language-access and source receipts before publishing or routing public-health materials.", "receipts": ["material_ref", "language_ref", "accessibility_status", "source_status", "decision"]},
    {"id": "publichealth.community_event_registration_packet", "name": "Public Health Community Event Registration Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cdc.health_literacy", "hrsa.find_health_center", "twilio.messaging_compliance"], "one": "Coordinate community health events with registration, location, reminder consent, service scope, and receipt.", "problem": "Agents need event and messaging receipts before registering clients for community health outreach.", "receipts": ["event_ref", "client_ref", "registration_status", "message_status", "decision"]},
    {"id": "publichealth.community_health_worker_followup_packet", "name": "Community Health Worker Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.community_health_workers", "hrsa.health_center_program", "nist.privacy_framework"], "one": "Route community health worker follow-ups with client goal, referral boundary, privacy scope, escalation owner, and receipt.", "problem": "Agents need CHW role and follow-up receipts before assigning prevention outreach tasks.", "receipts": ["client_ref", "chw_ref", "goal_status", "privacy_scope", "decision"]},
    {"id": "publichealth.health_equity_outreach_packet", "name": "Public Health Equity Outreach Packet", "cat": "context_verification", "score": 48, "sources": ["hhs.civil_rights", "cdc.health_literacy", "hrsa.health_center_program"], "one": "Review outreach plans for access barriers, service area, language need, clinic referral, and source receipt.", "problem": "Agents need equity and access receipts before prioritizing outreach segments or clinic referrals.", "receipts": ["outreach_ref", "community_ref", "barrier_status", "clinic_source", "decision"]},
    {"id": "immunization.schedule_review_packet", "name": "Immunization Schedule Review Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.immunization_schedules", "cdc.vaccines", "hhs.hipaa_privacy_rule"], "one": "Review immunization schedules with age/risk caveat, vaccine source, patient privacy scope, and clinician-review receipt.", "problem": "Agents need schedule-source and clinical-review receipts before summarizing vaccine needs.", "receipts": ["patient_ref", "schedule_ref", "risk_caveat", "review_status", "decision"]},
    {"id": "immunization.vaccine_finder_referral_packet", "name": "Vaccine Finder Referral Packet", "cat": "search_retrieval", "score": 49, "sources": ["vaccinesgov.find_vaccines", "cdc.vaccines", "twilio.messaging_compliance"], "one": "Route vaccine-location referrals with vaccine type, location source, eligibility caveat, message consent, and receipt.", "problem": "Agents need location and consent receipts before sending clients to vaccine providers.", "receipts": ["client_ref", "vaccine_ref", "location_source", "message_status", "decision"]},
    {"id": "immunization.vis_consent_packet", "name": "Vaccine Information Statement Consent Packet", "cat": "legal_ops", "score": 50, "sources": ["cdc.vaccine_information_statements", "cdc.vaccines", "hhs.hipaa_privacy_rule"], "one": "Prepare immunization consent with VIS source, patient/guardian status, vaccine, privacy scope, and receipt.", "problem": "Agents need VIS and consent receipts before immunization clinic administration workflows.", "receipts": ["patient_ref", "vaccine_ref", "vis_status", "consent_status", "decision"]},
    {"id": "immunization.storage_temperature_excursion_packet", "name": "Immunization Storage Temperature Excursion Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.vaccine_storage_handling", "cdc.vaccines", "nist.privacy_framework"], "one": "Record vaccine storage excursions with temperature log, affected lot scope, hold/use decision caveat, and reviewer receipt.", "problem": "Agents need storage and reviewer receipts before releasing or quarantining vaccine inventory.", "receipts": ["clinic_ref", "lot_ref", "temperature_log_status", "hold_status", "decision"]},
    {"id": "immunization.school_clinic_roster_packet", "name": "School Immunization Clinic Roster Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.immunization_schedules", "cdc.vaccine_information_statements", "hhs.hipaa_privacy_rule"], "one": "Prepare school clinic rosters with guardian consent, vaccine schedule source, minimum-necessary roster data, and receipt.", "problem": "Agents need consent and roster-scope receipts before coordinating school immunization clinics.", "receipts": ["clinic_ref", "student_roster_ref", "guardian_consent_status", "privacy_scope", "decision"]},
    {"id": "immunization.reminder_recall_packet", "name": "Immunization Reminder Recall Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.immunization_schedules", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send immunization reminders with schedule source, recipient consent, no-diagnosis message boundary, and receipt.", "problem": "Agents need reminder and privacy receipts before sending vaccine recall messages.", "receipts": ["patient_ref", "vaccine_ref", "message_consent_status", "privacy_boundary", "decision"]},
    {"id": "screening.cancer_referral_packet", "name": "Cancer Screening Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.cancer_screening", "hrsa.find_health_center", "hhs.hipaa_privacy_rule"], "one": "Route cancer-screening referrals with screening type, age/risk caveat, clinic source, privacy scope, and receipt.", "problem": "Agents need screening-source and clinic-referral receipts before recommending cancer screening resources.", "receipts": ["patient_ref", "screening_ref", "clinic_source", "privacy_scope", "decision"]},
    {"id": "screening.blood_pressure_followup_packet", "name": "Blood Pressure Screening Follow-Up Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.high_blood_pressure", "hrsa.find_health_center", "twilio.messaging_compliance"], "one": "Route blood-pressure screening follow-ups with reading category caveat, clinic referral, message consent, and receipt.", "problem": "Agents need non-diagnostic and referral receipts before following up on community blood-pressure screenings.", "receipts": ["client_ref", "screening_ref", "referral_status", "message_status", "decision"]},
    {"id": "screening.diabetes_prevention_referral_packet", "name": "Diabetes Prevention Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.diabetes_prevention", "hrsa.find_health_center", "twilio.messaging_compliance"], "one": "Route diabetes-prevention referrals with risk/screener caveat, recognized-program source, follow-up consent, and receipt.", "problem": "Agents need program-source and messaging receipts before sending diabetes-prevention referrals.", "receipts": ["client_ref", "risk_ref", "program_source", "message_status", "decision"]},
    {"id": "screening.hiv_sti_testing_referral_packet", "name": "HIV STI Testing Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.hiv_testing", "cdc.sti_testing", "nist.privacy_framework"], "one": "Route HIV/STI testing referrals with confidential contact, testing source, privacy boundary, and reviewer receipt.", "problem": "Agents need confidentiality and source receipts before routing sensitive testing referrals.", "receipts": ["client_ref", "testing_ref", "confidential_contact_status", "privacy_boundary", "decision"]},
    {"id": "screening.results_followup_boundary_packet", "name": "Screening Results Follow-Up Boundary Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Control screening-result follow-ups with authorized recipient, result scope, message boundary, escalation owner, and receipt.", "problem": "Agents need result-scope and privacy receipts before messaging or summarizing screening outcomes.", "receipts": ["patient_ref", "result_ref", "authorized_recipient_status", "message_boundary", "decision"]},
    {"id": "communityclinic.fqhc_locator_referral_packet", "name": "FQHC Locator Referral Packet", "cat": "search_retrieval", "score": 49, "sources": ["hrsa.find_health_center", "hrsa.health_center_program", "hhs.civil_rights"], "one": "Match clients to health centers with service need, location, language/access need, clinic source timestamp, and receipt.", "problem": "Agents need HRSA-source and access receipts before recommending community clinics.", "receipts": ["client_ref", "service_need", "clinic_ref", "source_timestamp", "decision"]},
    {"id": "communityclinic.sliding_fee_screening_packet", "name": "Community Clinic Sliding Fee Screening Packet", "cat": "finance_accounting", "score": 49, "sources": ["hrsa.sliding_fee_discount", "hrsa.health_center_program", "nist.privacy_framework"], "one": "Prepare sliding-fee screening with household size, income-document scope, privacy boundary, clinic policy caveat, and receipt.", "problem": "Agents need sliding-fee and privacy receipts before helping clients navigate clinic discounts.", "receipts": ["client_ref", "clinic_ref", "income_scope", "policy_caveat", "decision"]},
    {"id": "communityclinic.uninsured_new_patient_packet", "name": "Uninsured Community Clinic New Patient Packet", "cat": "healthcare_admin", "score": 49, "sources": ["hrsa.health_center_program", "hrsa.find_health_center", "hhs.hipaa_privacy_rule"], "one": "Prepare uninsured new-patient packets with clinic source, intake scope, privacy boundary, eligibility caveat, and receipt.", "problem": "Agents need clinic intake and privacy receipts before routing uninsured clients into care.", "receipts": ["client_ref", "clinic_ref", "intake_scope", "privacy_status", "decision"]},
    {"id": "communityclinic.mobile_clinic_event_packet", "name": "Mobile Community Clinic Event Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["hrsa.health_center_program", "cdc.health_literacy", "twilio.messaging_compliance"], "one": "Coordinate mobile clinic events with service menu, location, outreach language, reminder consent, and receipt.", "problem": "Agents need event and outreach receipts before scheduling clients into mobile clinic services.", "receipts": ["event_ref", "service_menu_ref", "location_ref", "message_status", "decision"]},
    {"id": "communityclinic.coverage_340b_boundary_packet", "name": "Community Clinic Coverage 340B Boundary Packet", "cat": "legal_ops", "score": 48, "sources": ["hrsa.340b", "hrsa.health_center_program", "nist.privacy_framework"], "one": "Review 340B or clinic coverage questions with program-source caveat, patient relationship boundary, privacy scope, and receipt.", "problem": "Agents need program-boundary receipts before summarizing 340B or clinic coverage context.", "receipts": ["clinic_ref", "patient_ref", "program_caveat", "privacy_scope", "decision"]},
    {"id": "prevention.tobacco_cessation_referral_packet", "name": "Tobacco Cessation Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.tobacco_quit", "hrsa.find_health_center", "twilio.messaging_compliance"], "one": "Route tobacco-cessation referrals with client goal, resource source, follow-up consent, and receipt.", "problem": "Agents need prevention-resource and messaging receipts before sending cessation referrals.", "receipts": ["client_ref", "goal_ref", "resource_source", "message_status", "decision"]},
    {"id": "prevention.lead_screening_referral_packet", "name": "Lead Screening Referral Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.lead_prevention", "hrsa.find_health_center", "hhs.hipaa_privacy_rule"], "one": "Route lead-screening referrals with child/household scope, exposure caveat, clinic source, privacy boundary, and receipt.", "problem": "Agents need child privacy and exposure-source receipts before routing lead-screening follow-ups.", "receipts": ["child_ref", "household_ref", "exposure_caveat", "clinic_source", "decision"]},
    {"id": "prevention.falls_prevention_referral_packet", "name": "Falls Prevention Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cdc.older_adult_falls", "cdc.community_health_workers", "hrsa.find_health_center"], "one": "Route falls-prevention referrals with risk factors, home-safety caveat, CHW/clinic source, and receipt.", "problem": "Agents need fall-risk and referral receipts before sending prevention resources to older adults.", "receipts": ["client_ref", "risk_ref", "resource_ref", "handoff_status", "decision"]},
    {"id": "prevention.naloxone_overdose_education_packet", "name": "Naloxone Overdose Education Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.overdose_prevention", "hrsa.find_health_center", "nist.privacy_framework"], "one": "Route overdose-prevention education with naloxone resource source, safety caveat, privacy boundary, and reviewer receipt.", "problem": "Agents need sensitive prevention and safety receipts before routing overdose education resources.", "receipts": ["client_ref", "resource_ref", "safety_caveat", "privacy_boundary", "decision"]},
]

QUARANTINE = [
    {"item": "Public-health outreach, language-access, community event, community-health-worker, or equity-prioritization action completed without source handles, consent, privacy scope, language/access caveat, and reviewer receipt", "url": URLS["cdc.health_literacy"], "reason": "Public-health outreach can reach large audiences and must preserve consent, access, source, and privacy boundaries.", "risk": "privacy", "safe_alternative": "Use outreach campaign, language-access, community event, CHW follow-up, and health-equity outreach packets."},
    {"item": "Immunization schedule, vaccine-location, VIS/consent, storage excursion, school roster, or reminder-recall action completed without CDC source, patient/guardian consent, lot/temperature scope, privacy boundary, and reviewer receipt", "url": URLS["cdc.vaccines"], "reason": "Immunization workflows combine clinical schedules, consent, inventory handling, school rosters, and protected health data.", "risk": "unsafe", "safe_alternative": "Use schedule review, vaccine finder, VIS consent, storage excursion, school roster, and reminder-recall packets."},
    {"item": "Cancer, blood-pressure, diabetes, HIV/STI, lead, falls, tobacco, or overdose prevention screening/referral action completed without non-diagnostic caveat, official source, clinic/referral handoff, privacy scope, and review receipt", "url": URLS["cdc.cancer_screening"], "reason": "Screening and prevention workflows can imply clinical diagnosis or expose sensitive results unless caveats and referral receipts are explicit.", "risk": "privacy", "safe_alternative": "Use source-backed screening and prevention referral packets with privacy and reviewer receipts."},
    {"item": "Community clinic, FQHC, sliding-fee, uninsured intake, mobile clinic, or 340B boundary action completed without HRSA source, income/document scope, clinic policy caveat, patient relationship boundary, and privacy receipt", "url": URLS["hrsa.health_center_program"], "reason": "Community clinic workflows cross access, coverage, income, health information, and program-boundary questions.", "risk": "privacy", "safe_alternative": "Use FQHC locator, sliding-fee, uninsured new-patient, mobile clinic event, and 340B boundary packets."},
    {"item": "Any public health, immunization, screening, clinic, or prevention message sent as a final clinical recommendation without authorized recipient, source handle, clinician/human-review boundary, opt-out, and receipt", "url": URLS["hhs.hipaa_privacy_rule"], "reason": "Agent-authored health communications can create clinical, privacy, and consent risk without explicit review boundaries.", "risk": "unsafe", "safe_alternative": "Route health messages through receipt-backed outreach, screening follow-up, reminder-recall, and human-review packets."},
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
    marker = "## Batch 101 - Public health outreach, immunization, screening, community clinics, and prevention workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC vaccines, immunization schedules, vaccine information statements, vaccine storage/handling, Vaccines.gov, CDC cancer screening, blood pressure, diabetes prevention, HIV/STI testing, tobacco cessation, lead prevention, falls, overdose prevention, health literacy, community health workers, HRSA health centers, sliding-fee, 340B, HHS civil rights and HIPAA privacy, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["public health outreach consent and language-access workflow", "immunization schedule consent storage and reminder workflow", "community screening referral and result-boundary workflow", "FQHC sliding-fee uninsured intake workflow", "prevention referral and sensitive resource handoff workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["public health outreach endpoint", "vaccine reminder-recall endpoint", "screening referral endpoint", "FQHC locator endpoint", "prevention resource referral endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["immunization reminder worker", "screening follow-up worker", "vaccine storage review worker", "community clinic referral worker", "prevention outreach follow-up worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["public health source caveat reviewer", "immunization schedule reviewer", "screening non-diagnostic caveat reviewer", "clinic sliding-fee boundary reviewer", "prevention referral safety reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["public health outreach MCP tool", "immunization reminder MCP tool", "screening referral MCP tool", "FQHC locator MCP tool", "prevention referral MCP tool"])
    write_json(ROOT / "catalog" / "public-health-immunization-screening-community-clinics-prevention-patterns.json", {"schema": "common-capability-actions.public_health_immunization_screening_community_clinics_prevention_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "public-health-immunization-screening-community-clinics-prevention-worker-actions.md").write_text(f"""# Public Health Outreach, Immunization, Screening, Community Clinics, And Prevention Worker Actions

Batch 101 completed: `{NOW}`

This slice adds public-health outreach consent, language-access materials,
community event registration, community health worker follow-up, health-equity
outreach, immunization schedule review, vaccine finder referrals, VIS consent,
vaccine storage excursions, school clinic rosters, reminder-recall,
cancer-screening referrals, blood-pressure screening follow-up, diabetes
prevention referrals, HIV/STI testing referrals, screening-result follow-up
boundaries, FQHC locator referrals, sliding-fee screening, uninsured new-patient
packets, mobile clinic events, 340B/coverage boundaries, tobacco cessation,
lead screening, falls prevention, and overdose/naloxone education referrals.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Public-health outreach workflows need source, consent, language-access,
  opt-out, privacy, and accessibility receipts.
- Immunization workflows need CDC schedule, VIS, consent, roster, vaccine
  location, lot/storage, reminder, and reviewer receipts.
- Screening workflows need non-diagnostic caveats, clinic handoffs, result
  boundaries, confidential contact, privacy, and follow-up receipts.
- Community clinic and prevention workflows need HRSA source, service area,
  sliding-fee, uninsured intake, mobile-clinic, 340B/program-boundary, and
  sensitive prevention referral receipts.

## Honest Gaps

- No package was installed and no CDC, Vaccines.gov, HRSA, HHS, NIST, Twilio,
  cloud resource, paid API, secret, browser, container, immunization registry,
  EHR, lab system, community clinic system, vaccine inventory system, public
  health outreach platform, payment system, messaging system, or production
  prevention system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any public health, immunization,
  screening, community clinic, vaccine, lab, outreach, referral, messaging, or
  production prevention integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "public-health-immunization-screening-community-clinics-prevention.md"
    marker = "## Batch 101 Expansion"
    text = path.read_text() if path.exists() else "# Public Health / Immunization / Screening / Community Clinics / Prevention Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Public health outreach: consent, language access, health literacy, event
  registration, community health worker follow-up, and equity outreach.
- Immunization: schedule review, vaccine finder referral, VIS consent, storage
  excursion, school clinic roster, and reminder-recall messaging.
- Screening: cancer, blood pressure, diabetes prevention, HIV/STI testing, and
  result follow-up boundaries.
- Community clinics and prevention: FQHC locator, sliding-fee, uninsured intake,
  mobile clinic events, 340B boundaries, tobacco cessation, lead screening,
  falls prevention, and overdose/naloxone education.

Representative Batch 101 action IDs:

{action_ids}

Primary Batch 101 report:

```text
/home/username/code_projects/common-capability-actions/reports/public-health-immunization-screening-community-clinics-prevention-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 101 added public health outreach, immunization, screening, community
clinics, and prevention workflow actions. High-fit additions include outreach
consent, language-access materials, community event registration, CHW follow-up,
equity outreach, immunization schedule review, vaccine finder referrals, VIS
consent, storage excursions, school rosters, reminder-recall, cancer screening,
blood-pressure follow-up, diabetes prevention, HIV/STI testing, result
follow-up boundaries, FQHC locator, sliding-fee screening, uninsured intake,
mobile clinics, 340B boundaries, tobacco cessation, lead screening, falls
prevention, and naloxone/overdose education.

Strategic finding:

Teleon should treat public-health and prevention automation as consent,
official-source, language-access, non-diagnostic, clinic-referral, result-scope,
vaccine-storage, inventory, privacy, and human-review boundary work. Agents need
client, patient, event, roster, vaccine, screening, clinic, result, message,
resource, and source receipts before outreach, scheduling, messaging, referral,
inventory release, result follow-up, or prevention handoff.

No packages were installed. No CDC, Vaccines.gov, HRSA, HHS, NIST, Twilio,
cloud, paid API, secret, browser, container, immunization registry, EHR, lab
system, community clinic system, vaccine inventory system, public health
outreach platform, payment system, messaging system, or production prevention
system was used by this batch.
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
        "CDC vaccines, immunization schedules, vaccine information statements, vaccine storage/handling, Vaccines.gov, CDC cancer screening, blood pressure, diabetes prevention, HIV/STI testing, tobacco cessation, lead prevention, falls, overdose prevention, health literacy, community health workers, HRSA health centers/sliding-fee/340B, HHS civil rights and HIPAA privacy, NIST privacy, and Twilio messaging sources",
        "Public health and immunization workflows covering outreach consent, language access, community events, CHW follow-up, equity outreach, schedules, vaccine finder referrals, VIS consent, storage excursions, school rosters, and reminder-recall",
        "Screening, clinic, and prevention workflows covering cancer, blood pressure, diabetes prevention, HIV/STI testing, result boundaries, FQHC referral, sliding fee, uninsured intake, mobile clinic events, 340B boundaries, tobacco cessation, lead screening, falls prevention, and overdose education",
    ]
    state["batch_101"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/public-health-immunization-screening-community-clinics-prevention-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_101"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 101 - Public health outreach, immunization, screening, community clinics, and prevention workflows"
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
- Added `catalog/public-health-immunization-screening-community-clinics-prevention-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/public-health-immunization-screening-community-clinics-prevention-worker-actions.md`.
- Added `use-cases/public-health-immunization-screening-community-clinics-prevention.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Public-health outreach workflows need source, consent, language-access,
  opt-out, privacy, and accessibility receipts.
- Immunization workflows need CDC schedule, VIS, consent, roster, vaccine
  location, lot/storage, reminder, and reviewer receipts.
- Screening workflows need non-diagnostic caveats, clinic handoffs, result
  boundaries, confidential contact, privacy, and follow-up receipts.
- Community clinic and prevention workflows need HRSA source, service area,
  sliding-fee, uninsured intake, mobile-clinic, 340B/program-boundary, and
  sensitive prevention referral receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, Vaccines.gov, HRSA, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, immunization registry, EHR, lab system, community
  clinic system, vaccine inventory system, public health outreach platform,
  payment system, messaging system, or production prevention system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 101" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 101

Completed public health outreach, immunization, screening, community clinics,
and prevention workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/public-health-immunization-screening-community-clinics-prevention-worker-actions.md
```

New high-fit public health, immunization, screening, clinic, and prevention
candidates:

- `publichealth.outreach_campaign_consent_packet`
- `publichealth.community_health_worker_followup_packet`
- `immunization.schedule_review_packet`
- `immunization.vis_consent_packet`
- `immunization.storage_temperature_excursion_packet`
- `immunization.reminder_recall_packet`
- `screening.hiv_sti_testing_referral_packet`
- `screening.results_followup_boundary_packet`
- `communityclinic.fqhc_locator_referral_packet`
- `communityclinic.sliding_fee_screening_packet`
- `prevention.lead_screening_referral_packet`
- `prevention.naloxone_overdose_education_packet`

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
