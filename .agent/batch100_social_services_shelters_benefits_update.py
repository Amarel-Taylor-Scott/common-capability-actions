#!/usr/bin/env python3
"""Append Batch 100 community social services, shelters, benefits navigation, case management, and resource referral actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 100
SLICE = "community social services, shelters, benefits navigation, case management, and resource referral workflows"
NEXT_SLICE = "public health outreach, immunization, screening, community clinics, and prevention workflows"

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
    ("usagov.benefits", "USA.gov Benefits", "https://www.usa.gov/benefits", "USA.gov", "Official USA.gov context for government benefits information."),
    ("benefitsgov.benefit_finder", "Benefits.gov Benefit Finder", "https://www.benefits.gov/benefit-finder", "Benefits.gov", "Official Benefits.gov screening context for benefit discovery."),
    ("usagov.food_assistance", "USA.gov Food Assistance", "https://www.usa.gov/food-help", "USA.gov", "Official USA.gov context for food assistance programs."),
    ("usagov.housing_help", "USA.gov Housing Help", "https://www.usa.gov/housing-help", "USA.gov", "Official USA.gov context for housing help and housing assistance."),
    ("usagov.utility_bills", "USA.gov Help With Utility Bills", "https://www.usa.gov/help-with-utility-bills", "USA.gov", "Official USA.gov context for utility bill assistance."),
    ("hud.continuum_of_care", "HUD Continuum of Care Program", "https://www.hud.gov/program_offices/comm_planning/coc", "HUD", "Official HUD context for Continuum of Care homelessness assistance."),
    ("hud.hmis", "HUD Homeless Management Information Systems", "https://www.hud.gov/program_offices/comm_planning/hmis", "HUD", "Official HUD context for HMIS data systems."),
    ("hud.emergency_solutions_grants", "HUD Emergency Solutions Grants Program", "https://www.hud.gov/program_offices/comm_planning/esg", "HUD", "Official HUD context for Emergency Solutions Grants homelessness assistance."),
    ("usda.snap", "USDA Supplemental Nutrition Assistance Program", "https://www.fns.usda.gov/snap/supplemental-nutrition-assistance-program", "USDA Food and Nutrition Service", "Official USDA FNS context for SNAP."),
    ("usda.wic", "USDA WIC", "https://www.fns.usda.gov/wic", "USDA Food and Nutrition Service", "Official USDA FNS context for WIC."),
    ("usda.tefap", "USDA Emergency Food Assistance Program", "https://www.fns.usda.gov/tefap/emergency-food-assistance-program", "USDA Food and Nutrition Service", "Official USDA FNS context for TEFAP."),
    ("medicaid.medicaid", "Medicaid.gov Medicaid", "https://www.medicaid.gov/medicaid/index.html", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid."),
    ("ssa.ssi", "SSA Supplemental Security Income", "https://www.ssa.gov/ssi/", "Social Security Administration", "Official SSA context for Supplemental Security Income."),
    ("ssa.disability", "SSA Disability Benefits", "https://www.ssa.gov/disability/", "Social Security Administration", "Official SSA context for disability benefits."),
    ("va.homeless", "VA Homeless Veterans", "https://www.va.gov/homeless/", "U.S. Department of Veterans Affairs", "Official VA context for homeless veteran programs."),
    ("fema.individual_assistance", "FEMA Individual Assistance", "https://www.fema.gov/assistance/individual", "FEMA", "Official FEMA context for disaster individual assistance."),
    ("irs.vita", "IRS Free Tax Return Preparation", "https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers", "IRS", "Official IRS context for VITA/TCE free tax preparation."),
    ("acf.tanf", "ACF Temporary Assistance for Needy Families", "https://www.acf.hhs.gov/ofa/programs/temporary-assistance-needy-families-tanf", "Administration for Children and Families", "Official ACF context for TANF."),
    ("acf.family_violence_prevention", "ACF Family Violence Prevention and Services Act", "https://www.acf.hhs.gov/ofvps/programs/fvpsa", "Administration for Children and Families", "Official ACF context for family violence prevention and services."),
    ("samhsa.find_help_988", "SAMHSA 988 Suicide & Crisis Lifeline", "https://www.samhsa.gov/find-help/988", "SAMHSA", "Official SAMHSA context for 988 crisis support."),
    ("twooneone.211", "211", "https://www.211.org/", "211", "Primary 211 resource and referral context for community services."),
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
        "deterministic_first_path": str(spec.get("det", "collect_social_services_shelter_benefits_referral_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_social_services_shelter_benefits_case_management_or_referral_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "client_household_case_benefit_shelter_referral_or_resource_scope_recorded",
            "consent_privacy_eligibility_safety_confidentiality_or_followup_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + client_household_case_benefit_shelter_referral_or_resource_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_social_services_benefits_referral_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_social_services_shelter_benefits_case_management_or_referral_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_social_services_shelter_benefits_case_management_or_referral_action_without_consent_source_scope_and_reviewer_receipts",
                "expose_client_household_housing_income_health_domestic_violence_immigration_benefit_or_location_data_without_authorized_recipient_review",
                "treat_unreviewed_eligibility_safety_or_resource_referral_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "client_household_case_benefit_shelter_referral_or_resource_ref",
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
    {"id": "socialservices.community_needs_intake_packet", "name": "Community Needs Intake Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["usagov.benefits", "twooneone.211", "nist.privacy_framework"], "one": "Collect community-service intake with household needs, consent, referral scope, privacy boundary, and source receipt.", "problem": "Agents need needs, consent, and privacy receipts before routing clients to community service workflows.", "receipts": ["client_ref", "household_ref", "need_categories", "consent_status", "decision"]},
    {"id": "socialservices.release_information_consent_packet", "name": "Social Services Release Information Consent Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "nist.privacy_framework", "twooneone.211"], "one": "Prepare release-of-information packets with recipient, purpose, data scope, expiration, revocation path, and receipt.", "problem": "Agents need consent and data-scope receipts before sharing case or referral information across agencies.", "receipts": ["client_ref", "recipient_ref", "data_scope", "expiration_status", "decision"]},
    {"id": "socialservices.multi_agency_case_plan_packet", "name": "Multi-Agency Social Services Case Plan Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["usagov.benefits", "twooneone.211", "nist.privacy_framework"], "one": "Coordinate multi-agency case plans with goals, responsible parties, consent boundaries, follow-up cadence, and receipt.", "problem": "Agents need case-plan receipts before assigning or summarizing cross-agency social-service tasks.", "receipts": ["case_ref", "agency_refs", "goal_status", "consent_boundary", "decision"]},
    {"id": "socialservices.benefits_screening_prioritization_packet", "name": "Social Services Benefits Screening Prioritization Packet", "cat": "context_verification", "score": 49, "sources": ["benefitsgov.benefit_finder", "usagov.benefits", "nist.privacy_framework"], "one": "Prioritize benefits screening with household facts, official program source, uncertainty caveat, privacy scope, and receipt.", "problem": "Agents need source-backed screening receipts before telling clients which benefits to pursue first.", "receipts": ["client_ref", "screening_ref", "program_sources", "uncertainty_caveat", "decision"]},
    {"id": "socialservices.transportation_voucher_referral_packet", "name": "Social Services Transportation Voucher Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["twooneone.211", "usagov.benefits", "twilio.messaging_compliance"], "one": "Route transportation-voucher referrals with appointment purpose, eligibility caveat, pickup/contact scope, and message receipt.", "problem": "Agents need referral, eligibility, and communication receipts before arranging transportation support.", "receipts": ["client_ref", "appointment_ref", "voucher_ref", "message_status", "decision"]},
    {"id": "shelter.emergency_bed_intake_packet", "name": "Shelter Emergency Bed Intake Packet", "cat": "human_approval_review", "score": 50, "sources": ["hud.emergency_solutions_grants", "twooneone.211", "nist.privacy_framework"], "one": "Prepare emergency shelter bed intake with household composition, safety flags, eligibility caveat, privacy scope, and receipt.", "problem": "Agents need shelter intake and safety receipts before routing clients to emergency beds.", "receipts": ["client_ref", "shelter_ref", "bed_request_status", "safety_flag_status", "decision"]},
    {"id": "shelter.coordinated_entry_hmis_packet", "name": "Shelter Coordinated Entry HMIS Packet", "cat": "data_ingestion", "score": 50, "sources": ["hud.continuum_of_care", "hud.hmis", "nist.privacy_framework"], "one": "Prepare coordinated-entry and HMIS records with consent, assessment scope, prioritization caveat, data-sharing boundary, and receipt.", "problem": "Agents need HMIS and coordinated-entry receipts before entering or sharing homelessness-assistance data.", "receipts": ["client_ref", "assessment_ref", "hmis_scope", "consent_status", "decision"]},
    {"id": "shelter.diversion_safety_plan_packet", "name": "Shelter Diversion Safety Plan Packet", "cat": "human_approval_review", "score": 49, "sources": ["hud.emergency_solutions_grants", "hud.continuum_of_care", "samhsa.find_help_988"], "one": "Review shelter diversion options with safe-contact plan, alternative housing resource, crisis caveat, and reviewer receipt.", "problem": "Agents need safety and reviewer receipts before suggesting diversion alternatives to shelter entry.", "receipts": ["client_ref", "diversion_ref", "safe_contact_status", "crisis_caveat", "decision"]},
    {"id": "shelter.domestic_violence_safe_referral_packet", "name": "Shelter Domestic Violence Safe Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["acf.family_violence_prevention", "samhsa.find_help_988", "nist.privacy_framework"], "one": "Route domestic-violence shelter referrals with safe-contact boundary, confidential location handling, crisis caveat, and receipt.", "problem": "Agents need safety and confidentiality receipts before routing domestic-violence-related shelter or service referrals.", "receipts": ["client_ref", "referral_ref", "safe_contact_status", "confidentiality_status", "decision"]},
    {"id": "shelter.veteran_homelessness_referral_packet", "name": "Shelter Veteran Homelessness Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["va.homeless", "hud.continuum_of_care", "twooneone.211"], "one": "Route veteran homelessness referrals with veteran status source, housing need, program fit, consent, and receipt.", "problem": "Agents need veteran-service and referral receipts before sending housing requests to VA or community partners.", "receipts": ["client_ref", "veteran_status_scope", "program_ref", "consent_status", "decision"]},
    {"id": "benefitsnav.snap_document_packet", "name": "SNAP Benefits Document Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["usda.snap", "usagov.food_assistance", "benefitsgov.benefit_finder"], "one": "Prepare SNAP document checklists with household, income, identity, state-application caveat, and receipt.", "problem": "Agents need official-source and document-scope receipts before helping clients prepare SNAP applications.", "receipts": ["client_ref", "household_ref", "document_checklist_status", "program_source", "decision"]},
    {"id": "benefitsnav.wic_referral_packet", "name": "WIC Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["usda.wic", "usagov.food_assistance", "twilio.messaging_compliance"], "one": "Route WIC referrals with participant category, clinic/contact source, eligibility caveat, message consent, and receipt.", "problem": "Agents need program and communication receipts before routing WIC referrals.", "receipts": ["client_ref", "participant_category", "clinic_ref", "message_status", "decision"]},
    {"id": "benefitsnav.tanf_cash_assistance_packet", "name": "TANF Cash Assistance Packet", "cat": "finance_accounting", "score": 49, "sources": ["acf.tanf", "usagov.benefits", "benefitsgov.benefit_finder"], "one": "Prepare TANF cash-assistance navigation with household facts, state-program caveat, document checklist, and receipt.", "problem": "Agents need source-backed TANF receipts before advising clients on cash-assistance application steps.", "receipts": ["client_ref", "household_ref", "state_program_caveat", "document_status", "decision"]},
    {"id": "benefitsnav.medicaid_application_packet", "name": "Medicaid Application Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medicaid.medicaid", "benefitsgov.benefit_finder", "hhs.hipaa_privacy_rule"], "one": "Prepare Medicaid application support with household facts, eligibility caveat, health-data privacy scope, and receipt.", "problem": "Agents need Medicaid source and privacy receipts before helping clients navigate health coverage applications.", "receipts": ["client_ref", "application_ref", "eligibility_caveat", "privacy_scope", "decision"]},
    {"id": "benefitsnav.ssi_disability_packet", "name": "SSI Disability Benefits Packet", "cat": "finance_accounting", "score": 49, "sources": ["ssa.ssi", "ssa.disability", "benefitsgov.benefit_finder"], "one": "Prepare SSI/disability benefit packets with identity, disability/work caveat, document checklist, and receipt.", "problem": "Agents need SSA source receipts before helping clients organize disability or SSI application materials.", "receipts": ["client_ref", "benefit_ref", "document_checklist_status", "ssa_source_status", "decision"]},
    {"id": "benefitsnav.liheap_utility_assistance_packet", "name": "LIHEAP Utility Assistance Packet", "cat": "finance_accounting", "score": 48, "sources": ["usagov.utility_bills", "benefitsgov.benefit_finder", "twooneone.211"], "one": "Route utility-assistance requests with bill type, shutoff risk, household caveat, local provider source, and receipt.", "problem": "Agents need local resource and benefit receipts before routing utility-bill assistance referrals.", "receipts": ["client_ref", "utility_bill_ref", "shutoff_risk_status", "provider_ref", "decision"]},
    {"id": "benefitsnav.fema_disaster_assistance_packet", "name": "FEMA Disaster Assistance Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fema.individual_assistance", "twooneone.211", "nist.privacy_framework"], "one": "Prepare disaster-assistance packets with incident, household impact, FEMA source, privacy boundary, and receipt.", "problem": "Agents need disaster, household, and privacy receipts before helping clients pursue disaster assistance.", "receipts": ["client_ref", "incident_ref", "assistance_source", "privacy_boundary", "decision"]},
    {"id": "foodassistance.food_pantry_tefap_packet", "name": "Food Pantry TEFAP Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["usda.tefap", "usagov.food_assistance", "twooneone.211"], "one": "Route food-pantry or TEFAP referrals with household size, dietary/access needs, pantry source, and receipt.", "problem": "Agents need resource and household receipts before routing emergency food referrals.", "receipts": ["client_ref", "household_ref", "food_resource_ref", "access_need_status", "decision"]},
    {"id": "casemanagement.goal_service_plan_packet", "name": "Case Management Goal Service Plan Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["usagov.benefits", "twooneone.211", "nist.privacy_framework"], "one": "Create case-management service plans with goals, tasks, responsible parties, consent boundaries, review date, and receipt.", "problem": "Agents need service-plan receipts before assigning case-management tasks across resources.", "receipts": ["case_ref", "goal_ref", "task_owner_status", "review_date", "decision"]},
    {"id": "casemanagement.appointment_reminder_followup_packet", "name": "Case Management Appointment Reminder Follow-Up Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "twooneone.211", "nist.privacy_framework"], "one": "Send case-management reminders with client consent, appointment scope, no-sensitive-content boundary, and receipt.", "problem": "Agents need communication and privacy receipts before sending social-service appointment reminders.", "receipts": ["client_ref", "appointment_ref", "message_consent_status", "privacy_boundary", "decision"]},
    {"id": "casemanagement.client_document_vault_packet", "name": "Case Management Client Document Vault Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.privacy_framework", "hhs.hipaa_privacy_rule", "benefitsgov.benefit_finder"], "one": "Manage client document vaults with document class, benefit purpose, access scope, retention caveat, and receipt.", "problem": "Agents need document classification and access receipts before storing client eligibility paperwork.", "receipts": ["client_ref", "document_ref", "access_scope", "retention_caveat", "decision"]},
    {"id": "casemanagement.referral_warm_handoff_packet", "name": "Case Management Referral Warm Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["twooneone.211", "usagov.benefits", "twilio.messaging_compliance"], "one": "Create referral warm handoffs with client consent, receiving provider, handoff summary, contact method, and receipt.", "problem": "Agents need warm-handoff receipts before transferring a client to another resource or provider.", "receipts": ["client_ref", "provider_ref", "handoff_summary_status", "contact_status", "decision"]},
    {"id": "resourcereferral.211_service_match_packet", "name": "211 Service Match Packet", "cat": "search_retrieval", "score": 49, "sources": ["twooneone.211", "usagov.benefits", "nist.privacy_framework"], "one": "Match 211-style service needs to resource categories with location, eligibility caveat, source timestamp, and receipt.", "problem": "Agents need source-backed resource matching receipts before recommending local services.", "receipts": ["client_ref", "resource_query", "location_scope", "source_timestamp", "decision"]},
    {"id": "resourcereferral.closed_loop_referral_packet", "name": "Closed Loop Resource Referral Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["twooneone.211", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Track closed-loop referrals with consent, receiving provider, status updates, follow-up cadence, and receipt.", "problem": "Agents need closed-loop referral receipts before marking social-service referrals complete.", "receipts": ["client_ref", "referral_ref", "provider_ref", "status_update", "decision"]},
    {"id": "community.vita_tax_prep_referral_packet", "name": "Community VITA Tax Prep Referral Packet", "cat": "finance_accounting", "score": 48, "sources": ["irs.vita", "twooneone.211", "nist.privacy_framework"], "one": "Route VITA/TCE tax-prep referrals with income caveat, document checklist, privacy boundary, appointment source, and receipt.", "problem": "Agents need tax-prep and privacy receipts before referring clients to free tax preparation support.", "receipts": ["client_ref", "tax_year", "document_checklist_status", "appointment_ref", "decision"]},
]

QUARANTINE = [
    {"item": "Community intake, release-of-information, multi-agency case plan, benefits screening, transportation voucher, or appointment reminder action completed without client consent, data scope, source handles, privacy boundary, and reviewer receipt", "url": URLS["usagov.benefits"], "reason": "Community social-service workflows combine household, income, health, housing, location, and referral data across agencies.", "risk": "privacy", "safe_alternative": "Use community intake, release-of-information, multi-agency case plan, benefits screening, transportation voucher, and reminder packets."},
    {"item": "Emergency shelter, coordinated entry, HMIS, shelter diversion, domestic-violence, or veteran homelessness referral action completed without safety review, consent, confidential-location handling, eligibility caveat, and source receipt", "url": URLS["hud.continuum_of_care"], "reason": "Shelter and homelessness workflows are high-risk because they can expose locations, household composition, safety concerns, and vulnerability data.", "risk": "unsafe", "safe_alternative": "Use shelter intake, coordinated-entry HMIS, diversion safety, domestic-violence safe referral, and veteran homelessness packets."},
    {"item": "SNAP, WIC, TANF, Medicaid, SSI/disability, LIHEAP, FEMA, TEFAP, or VITA benefit action completed without official program source, state/local caveat, document scope, privacy boundary, and review receipt", "url": URLS["benefitsgov.benefit_finder"], "reason": "Benefits navigation can misstate eligibility, collect sensitive documents, or route clients to wrong state/local programs.", "risk": "privacy", "safe_alternative": "Use program-specific benefits navigation packets with official source and document receipts."},
    {"item": "Case-management service plan, client document vault, warm handoff, 211 match, or closed-loop referral completed without consent, authorized provider, source timestamp, follow-up status, privacy scope, and receipt", "url": URLS["twooneone.211"], "reason": "Resource referrals can fail silently or expose sensitive client context unless handoffs and status updates are receipt-backed.", "risk": "privacy", "safe_alternative": "Use service-plan, document-vault, warm-handoff, 211-match, and closed-loop referral packets."},
    {"item": "Domestic violence, crisis, homelessness, shutoff, disaster, or emergency food action completed without safety caveat, crisis boundary, safe-contact method, confidentiality scope, and human-review receipt", "url": URLS["samhsa.find_help_988"], "reason": "Crisis-adjacent social-service workflows need human review and safe-contact handling before messages, referrals, or summaries are sent.", "risk": "unsafe", "safe_alternative": "Route emergency and safety-sensitive actions through human-reviewed shelter, crisis, disaster, utility, and food assistance packets."},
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
    marker = "## Batch 100 - Community social services, shelters, benefits navigation, case management, and resource referral workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for USA.gov benefits, food assistance, housing help, and utility assistance, Benefits.gov benefit screening, HUD CoC/HMIS/ESG, USDA SNAP/WIC/TEFAP, Medicaid, SSA SSI/disability, VA homeless veteran programs, FEMA individual assistance, IRS VITA/TCE, ACF TANF/FVPSA, SAMHSA 988, 211, HHS HIPAA privacy, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["community social services intake and consent workflow", "shelter coordinated entry and HMIS workflow", "benefits navigation document checklist workflow", "case management warm handoff workflow", "closed-loop resource referral workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["community intake endpoint", "shelter bed intake endpoint", "benefits screening endpoint", "211 resource match endpoint", "closed-loop referral status endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["benefits document checklist worker", "HMIS consent review worker", "closed-loop referral follow-up worker", "case plan reminder worker", "resource directory freshness worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["benefits eligibility caveat reviewer", "shelter safety boundary reviewer", "release-of-information scope reviewer", "closed-loop referral status reviewer", "client document privacy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["community intake MCP tool", "benefits screening MCP tool", "shelter referral MCP tool", "211 resource match MCP tool", "case management handoff MCP tool"])
    write_json(ROOT / "catalog" / "community-social-services-shelters-benefits-case-management-resource-referral-patterns.json", {"schema": "common-capability-actions.community_social_services_shelters_benefits_case_management_resource_referral_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "community-social-services-shelters-benefits-case-management-resource-referral-worker-actions.md").write_text(f"""# Community Social Services, Shelters, Benefits Navigation, Case Management, And Resource Referral Worker Actions

Batch 100 completed: `{NOW}`

This slice adds community-service intake, release-of-information, multi-agency
case planning, benefits screening, transportation voucher referral, emergency
shelter bed intake, coordinated entry and HMIS, shelter diversion, domestic
violence safe referral, veteran homelessness referral, SNAP, WIC, TANF,
Medicaid, SSI/disability, LIHEAP/utility assistance, FEMA disaster assistance,
TEFAP/food pantry referral, case-management service planning, appointment
follow-up, client document vaults, referral warm handoffs, 211 service matching,
closed-loop referrals, and VITA/TCE tax-prep referrals.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Community-service workflows need consent, data-scope, household, income,
  housing, health, location, referral, and privacy receipts.
- Shelter and homelessness workflows need coordinated-entry, HMIS, safety,
  safe-contact, confidential-location, household, eligibility, and human-review
  receipts.
- Benefits navigation workflows need official program source, state/local
  caveats, document checklists, household facts, privacy boundaries, and review
  receipts.
- Case-management and resource-referral workflows need warm-handoff,
  closed-loop status, source timestamp, provider, follow-up, and client consent
  receipts.

## Honest Gaps

- No package was installed and no USA.gov, Benefits.gov, HUD, USDA, Medicaid,
  SSA, VA, FEMA, IRS, ACF, SAMHSA, 211, HHS, NIST, Twilio, cloud resource, paid
  API, secret, browser, container, HMIS, shelter management system, benefits
  eligibility system, case-management system, resource directory, payment
  system, messaging system, or production social-services system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any community social services, shelter,
  benefits, case-management, referral, HMIS, tax, utility, food, housing, crisis,
  messaging, or production resource-navigation integration is configured or
  healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "community-social-services-shelters-benefits-case-management-resource-referral.md"
    marker = "## Batch 100 Expansion"
    text = path.read_text() if path.exists() else "# Community Social Services / Shelters / Benefits / Case Management / Resource Referral Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Community social services: intake, consent, release of information,
  multi-agency case planning, benefits screening, transportation vouchers, and
  appointment reminders.
- Shelter and homelessness: emergency bed intake, coordinated entry, HMIS,
  diversion, domestic-violence safe referral, and veteran homelessness referral.
- Benefits navigation: SNAP, WIC, TANF, Medicaid, SSI/disability, LIHEAP,
  disaster assistance, food pantry/TEFAP, and VITA/TCE referrals.
- Case management and referrals: client document vaults, service plans, warm
  handoffs, 211 matching, and closed-loop referral follow-up.

Representative Batch 100 action IDs:

{action_ids}

Primary Batch 100 report:

```text
/home/username/code_projects/common-capability-actions/reports/community-social-services-shelters-benefits-case-management-resource-referral-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 100 added community social services, shelters, benefits navigation, case
management, and resource-referral workflow actions. High-fit additions include
community intake, release-of-information, multi-agency case planning, benefits
screening, transportation-voucher referral, shelter bed intake, coordinated
entry/HMIS, shelter diversion, domestic-violence safe referral, veteran
homelessness referral, SNAP, WIC, TANF, Medicaid, SSI/disability, LIHEAP, FEMA
disaster assistance, food pantry/TEFAP, service plans, appointment reminders,
client document vaults, warm handoffs, 211 matching, closed-loop referral, and
VITA/TCE tax-prep referral.

Strategic finding:

Teleon should treat social-services automation as consent, privacy, eligibility,
official-source, safety, referral, data-sharing, and follow-up boundary work.
Agents need client, household, case, benefit, shelter, resource, provider,
document, message, status, and source receipts before screening, scheduling,
messaging, sharing data, storing documents, routing referrals, or marking a
service complete.

No packages were installed. No USA.gov, Benefits.gov, HUD, USDA, Medicaid, SSA,
VA, FEMA, IRS, ACF, SAMHSA, 211, HHS, NIST, Twilio, cloud, paid API, secret,
browser, container, HMIS, shelter management system, benefits eligibility
system, case-management system, resource directory, payment system, messaging
system, or production social-services system was used by this batch.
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
        "USA.gov benefits/food/housing/utility pages, Benefits.gov Benefit Finder, HUD CoC/HMIS/ESG, USDA SNAP/WIC/TEFAP, Medicaid, SSA SSI/disability, VA homeless veteran, FEMA individual assistance, IRS VITA/TCE, ACF TANF/FVPSA, SAMHSA 988, 211, HHS HIPAA privacy, NIST privacy, and Twilio messaging sources",
        "Community social services and shelter workflows covering intake, release-of-information, case planning, benefits screening, transportation vouchers, emergency bed intake, coordinated entry, HMIS, shelter diversion, domestic-violence safe referral, and veteran homelessness referral",
        "Benefits navigation, case management, and resource referral workflows covering SNAP, WIC, TANF, Medicaid, SSI/disability, LIHEAP, FEMA, food pantry/TEFAP, VITA/TCE, document vaults, warm handoffs, 211 matching, and closed-loop referral status",
    ]
    state["batch_100"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/community-social-services-shelters-benefits-case-management-resource-referral-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_100"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 100 - Community social services, shelters, benefits navigation, case management, and resource referral workflows"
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
- Added `catalog/community-social-services-shelters-benefits-case-management-resource-referral-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/community-social-services-shelters-benefits-case-management-resource-referral-worker-actions.md`.
- Added `use-cases/community-social-services-shelters-benefits-case-management-resource-referral.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Community-service workflows need consent, data-scope, household, income,
  housing, health, location, referral, and privacy receipts.
- Shelter and homelessness workflows need coordinated-entry, HMIS, safety,
  safe-contact, confidential-location, household, eligibility, and human-review
  receipts.
- Benefits navigation workflows need official program source, state/local
  caveats, document checklists, household facts, privacy boundaries, and review
  receipts.
- Case-management and resource-referral workflows need warm-handoff,
  closed-loop status, source timestamp, provider, follow-up, and client consent
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No USA.gov, Benefits.gov, HUD, USDA, Medicaid, SSA, VA, FEMA, IRS, ACF,
  SAMHSA, 211, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, HMIS, shelter management system, benefits eligibility system,
  case-management system, resource directory, payment system, messaging system,
  or production social-services system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 100" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 100

Completed community social services, shelters, benefits navigation, case
management, and resource referral workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/community-social-services-shelters-benefits-case-management-resource-referral-worker-actions.md
```

New high-fit community social services, shelter, benefits, case-management, and
resource-referral candidates:

- `socialservices.release_information_consent_packet`
- `socialservices.multi_agency_case_plan_packet`
- `shelter.emergency_bed_intake_packet`
- `shelter.coordinated_entry_hmis_packet`
- `shelter.domestic_violence_safe_referral_packet`
- `benefitsnav.snap_document_packet`
- `benefitsnav.medicaid_application_packet`
- `benefitsnav.ssi_disability_packet`
- `casemanagement.client_document_vault_packet`
- `casemanagement.referral_warm_handoff_packet`
- `resourcereferral.211_service_match_packet`
- `resourcereferral.closed_loop_referral_packet`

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
