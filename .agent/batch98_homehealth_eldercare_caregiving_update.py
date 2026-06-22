#!/usr/bin/env python3
"""Append Batch 98 home health, elder care, caregiving, care coordination, and patient-family support actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 98
SLICE = "home health, elder care, caregiving, care coordination, and patient-family support workflows"
NEXT_SLICE = "mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows"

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
    ("medicare.home_health_services", "Medicare Home Health Services Coverage", "https://www.medicare.gov/coverage/home-health-services", "Medicare.gov", "Official Medicare context for home health coverage, eligibility, services, costs, and provider requirements."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("hhs.hipaa_right_of_access", "HHS HIPAA Right of Access", "https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html", "HHS Office for Civil Rights", "Official HHS context for individual access to health information."),
    ("acl.national_family_caregiver_support", "ACL National Family Caregiver Support Program", "https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program", "Administration for Community Living", "Official ACL context for the National Family Caregiver Support Program."),
    ("acl.elder_justice", "ACL Elder Justice", "https://acl.gov/programs/elder-justice", "Administration for Community Living", "Official ACL context for elder justice and prevention of elder abuse, neglect, and exploitation."),
    ("cdc.steadi", "CDC STEADI Older Adult Fall Prevention", "https://www.cdc.gov/steadi/", "CDC", "Official CDC context for older adult fall prevention."),
    ("cdc.older_adult_falls", "CDC Older Adult Falls", "https://www.cdc.gov/falls/", "CDC", "Official CDC context for older adult falls and prevention."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("medlineplus.home_care_services", "MedlinePlus Home Care Services", "https://medlineplus.gov/homecareservices.html", "National Library of Medicine", "Official MedlinePlus context for home care services."),
    ("osha.home_healthcare", "OSHA Home Healthcare", "https://www.osha.gov/home-healthcare", "OSHA", "Official OSHA context for home healthcare worker hazards."),
    ("osha.bloodborne_pathogens", "OSHA Bloodborne Pathogens", "https://www.osha.gov/bloodborne-pathogens", "OSHA", "Official OSHA context for bloodborne pathogens exposure control."),
    ("osha.workplace_violence", "OSHA Workplace Violence", "https://www.osha.gov/workplace-violence", "OSHA", "Official OSHA context for workplace violence hazards and prevention."),
    ("ahrq.care_coordination", "AHRQ Care Coordination", "https://www.ahrq.gov/ncepcr/care/coordination.html", "Agency for Healthcare Research and Quality", "Official AHRQ context for care coordination."),
    ("ahrq.patient_family_engagement", "AHRQ Patient and Family Engagement", "https://www.ahrq.gov/patient-safety/patients-families/engagingfamilies/index.html", "Agency for Healthcare Research and Quality", "Official AHRQ context for patient and family engagement."),
    ("cms.advance_care_planning", "CMS Advance Care Planning", "https://www.cms.gov/medicare/coverage/advance-care-planning", "Centers for Medicare & Medicaid Services", "Official CMS context for advance care planning coverage."),
    ("samhsa.find_help_988", "SAMHSA 988 Suicide & Crisis Lifeline", "https://www.samhsa.gov/find-help/988", "SAMHSA", "Official SAMHSA context for 988 crisis support."),
    ("fcc.988_lifeline", "FCC 988 Suicide & Crisis Lifeline", "https://www.fcc.gov/988-suicide-and-crisis-lifeline", "FCC", "Official FCC context for 988 dialing and crisis lifeline routing."),
    ("cdc.food_safety", "CDC Food Safety", "https://www.cdc.gov/food-safety/index.html", "CDC", "Official CDC context for food-safety caveats."),
    ("cdc.hygiene_basics", "CDC Hygiene Basics", "https://www.cdc.gov/hygiene/about/index.html", "CDC", "Official CDC context for hygiene, cleaning, and cleanliness practices."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and stop planning."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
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
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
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
        "deterministic_first_path": str(spec.get("det", "collect_homehealth_eldercare_caregiving_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_homehealth_eldercare_caregiving_carecoordination_or_patient_family_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_client_caregiver_visit_medication_care_plan_or_family_scope_recorded",
            "authorization_privacy_hipaa_safety_coverage_consent_or_escalation_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_client_caregiver_visit_medication_care_plan_or_family_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_homehealth_eldercare_caregiving_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_homehealth_eldercare_caregiving_carecoordination_or_patient_family_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_homehealth_eldercare_caregiving_carecoordination_or_patient_family_action_without_authorization_source_scope_and_reviewer_receipts",
                "expose_patient_client_caregiver_health_payment_location_medication_family_or_crisis_data_without_authorized_recipient_review",
                "treat_unreviewed_homehealth_eldercare_caregiving_carecoordination_or_patient_family_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_client_caregiver_visit_medication_care_plan_or_family_ref",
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
    {"id": "homehealth.eligibility_referral_intake_packet", "name": "Home Health Eligibility Referral Intake Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.home_health_services", "ahrq.care_coordination", "hhs.hipaa_privacy_rule"], "one": "Prepare home health intake with referral, homebound/skilled-service caveat, agency/provider requirement, privacy scope, and receipt.", "problem": "Agents need eligibility and referral receipts before starting home health coordination.", "receipts": ["patient_ref", "referral_ref", "eligibility_caveat", "privacy_scope", "decision"]},
    {"id": "homehealth.care_plan_visit_schedule_packet", "name": "Home Health Care Plan Visit Schedule Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medicare.home_health_services", "ahrq.care_coordination", "twilio.messaging_compliance"], "one": "Coordinate home health visit schedules with ordered services, visit frequency, provider update, patient notice, and receipt.", "problem": "Agents need care-plan and notice receipts before scheduling or changing home health visits.", "receipts": ["patient_ref", "care_plan_ref", "visit_schedule_status", "notice_status", "decision"]},
    {"id": "homehealth.skilled_nursing_wound_monitor_packet", "name": "Home Health Skilled Nursing Wound Monitor Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.home_health_services", "hhs.hipaa_privacy_rule", "osha.home_healthcare"], "one": "Track skilled nursing wound monitoring with ordered service, observation note, worker safety caveat, privacy scope, and receipt.", "problem": "Agents need clinical-order, safety, and privacy receipts before routing wound-care updates.", "receipts": ["patient_ref", "visit_ref", "wound_monitor_status", "privacy_scope", "decision"]},
    {"id": "homehealth.medication_reconciliation_reminder_packet", "name": "Home Health Medication Reconciliation Reminder Packet", "cat": "notification_alerting", "score": 50, "sources": ["cdc.medication_safety", "hhs.hipaa_right_of_access", "twilio.messaging_compliance"], "one": "Coordinate medication reminders and reconciliation prompts with medication source, recipient consent, access caveat, and receipt.", "problem": "Agents need medication and communication receipts before sending reminders or reconciliation tasks.", "receipts": ["patient_ref", "medication_ref", "recipient_consent_status", "message_status", "decision"]},
    {"id": "homehealth.dme_supply_delivery_packet", "name": "Home Health DME Supply Delivery Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.home_health_services", "square.orders", "google.maps_routes"], "one": "Route home health supplies or durable equipment with order, coverage caveat, delivery route, handoff proof, and receipt.", "problem": "Agents need supply, coverage, and route receipts before dispatching home equipment or supplies.", "receipts": ["patient_ref", "order_ref", "coverage_caveat", "delivery_status", "decision"]},
    {"id": "homehealth.worker_safety_home_visit_packet", "name": "Home Health Worker Safety Home Visit Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.home_healthcare", "osha.bloodborne_pathogens", "osha.workplace_violence"], "one": "Screen home visits for worker safety with biological, lifting, violence, driving, and home-environment hazards plus receipt.", "problem": "Agents need worker-safety receipts before assigning or escalating home visits.", "receipts": ["worker_ref", "visit_ref", "hazard_screen_status", "escalation_status", "decision"]},
    {"id": "eldercare.fall_risk_home_safety_packet", "name": "Elder Care Fall Risk Home Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.steadi", "cdc.older_adult_falls", "osha.home_healthcare"], "one": "Review elder fall risk with home hazards, mobility aids, medication caveat, caregiver notes, and action receipt.", "problem": "Agents need fall-risk and home-safety receipts before recommending changes or routing support.", "receipts": ["client_ref", "home_ref", "fall_risk_status", "hazard_status", "decision"]},
    {"id": "eldercare.elder_abuse_safeguarding_packet", "name": "Elder Care Abuse Safeguarding Packet", "cat": "human_approval_review", "score": 50, "sources": ["acl.elder_justice", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Escalate elder abuse, neglect, or exploitation concerns with observed indicators, privacy scope, mandatory-review flag, and receipt.", "problem": "Agents need safeguarding and privacy receipts before routing elder-abuse concerns.", "receipts": ["client_ref", "concern_ref", "safeguarding_status", "privacy_scope", "decision"]},
    {"id": "eldercare.advance_care_planning_packet", "name": "Elder Care Advance Care Planning Packet", "cat": "human_approval_review", "score": 49, "sources": ["cms.advance_care_planning", "ahrq.patient_family_engagement", "hhs.hipaa_privacy_rule"], "one": "Prepare advance care planning meeting packets with participants, document status, goals, privacy scope, and reviewer receipt.", "problem": "Agents need human-reviewed planning receipts before summarizing or routing advance-care conversations.", "receipts": ["patient_ref", "meeting_ref", "document_status", "participant_scope", "decision"]},
    {"id": "eldercare.cognitive_impairment_wandering_packet", "name": "Elder Care Cognitive Impairment Wandering Packet", "cat": "human_approval_review", "score": 49, "sources": ["acl.national_family_caregiver_support", "cdc.steadi", "nist.privacy_framework"], "one": "Create wandering-risk packets with cognitive concern, caregiver plan, location/privacy boundary, emergency contact, and receipt.", "problem": "Agents need caregiver and privacy receipts before routing wandering-risk alerts or family plans.", "receipts": ["client_ref", "caregiver_ref", "risk_plan_status", "privacy_boundary", "decision"]},
    {"id": "caregiving.family_support_referral_packet", "name": "Family Caregiver Support Referral Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["acl.national_family_caregiver_support", "ahrq.patient_family_engagement", "twilio.messaging_compliance"], "one": "Route family caregiver support referrals with caregiver needs, support category, message consent, and receipt.", "problem": "Agents need support-program and consent receipts before sending caregiver referrals.", "receipts": ["caregiver_ref", "client_ref", "support_category", "referral_status", "decision"]},
    {"id": "caregiving.respite_schedule_authorization_packet", "name": "Caregiving Respite Schedule Authorization Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["acl.national_family_caregiver_support", "ahrq.care_coordination", "hhs.hipaa_privacy_rule"], "one": "Coordinate respite schedules with caregiver authorization, substitute caregiver, care scope, privacy boundary, and receipt.", "problem": "Agents need authorization and scope receipts before changing respite care schedules.", "receipts": ["caregiver_ref", "client_ref", "respite_schedule_status", "authorization_status", "decision"]},
    {"id": "caregiving.task_handoff_shift_packet", "name": "Caregiving Task Handoff Shift Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ahrq.care_coordination", "hhs.hipaa_security_rule", "twilio.messaging_compliance"], "one": "Create caregiver shift handoffs with tasks, risks, escalation contacts, secure communication caveat, and receipt.", "problem": "Agents need handoff and security receipts before transferring caregiving tasks across shifts.", "receipts": ["shift_ref", "caregiver_ref", "task_status", "secure_comm_status", "decision"]},
    {"id": "caregiving.training_safety_packet", "name": "Caregiving Training Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.home_healthcare", "acl.national_family_caregiver_support", "cdc.hygiene_basics"], "one": "Track caregiver training with lifting, hygiene, household hazard, emergency, and client-specific caveats plus receipt.", "problem": "Agents need training and safety receipts before assigning caregivers to new care tasks.", "receipts": ["caregiver_ref", "training_ref", "hazard_training_status", "hygiene_status", "decision"]},
    {"id": "caregiving.meal_hygiene_nutrition_prompt_packet", "name": "Caregiving Meal Hygiene Nutrition Prompt Packet", "cat": "healthcare_admin", "score": 48, "sources": ["cdc.food_safety", "cdc.hygiene_basics", "acl.national_family_caregiver_support"], "one": "Prepare caregiver meal prompts with food-safety caveat, hygiene instruction, preferences, caregiver authorization, and receipt.", "problem": "Agents need food and hygiene receipts before issuing meal-prep reminders or family updates.", "receipts": ["client_ref", "caregiver_ref", "meal_prompt_status", "hygiene_caveat", "decision"]},
    {"id": "carecoordination.provider_appointment_transport_packet", "name": "Care Coordination Provider Appointment Transport Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ahrq.care_coordination", "google.maps_routes", "hhs.hipaa_privacy_rule"], "one": "Coordinate appointments and transport with provider, route, caregiver/patient consent, privacy scope, and receipt.", "problem": "Agents need appointment, route, and privacy receipts before messaging or arranging care transport.", "receipts": ["patient_ref", "appointment_ref", "route_status", "privacy_scope", "decision"]},
    {"id": "carecoordination.discharge_followup_transition_packet", "name": "Care Coordination Discharge Follow-Up Transition Packet", "cat": "healthcare_admin", "score": 50, "sources": ["ahrq.care_coordination", "medicare.home_health_services", "hhs.hipaa_right_of_access"], "one": "Prepare discharge follow-up with transition tasks, home health referral caveat, record access, family/caregiver scope, and receipt.", "problem": "Agents need transition and access receipts before routing discharge follow-up tasks.", "receipts": ["patient_ref", "discharge_ref", "transition_task_status", "record_access_scope", "decision"]},
    {"id": "carecoordination.patient_record_request_release_packet", "name": "Care Coordination Patient Record Request Release Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_right_of_access", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Manage patient record requests with requester identity, authorization, data scope, delivery method, and privacy receipt.", "problem": "Agents need right-of-access and privacy receipts before routing records to patients or caregivers.", "receipts": ["patient_ref", "requester_ref", "authorization_status", "data_scope", "decision"]},
    {"id": "carecoordination.medication_pickup_adherence_packet", "name": "Care Coordination Medication Pickup Adherence Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.medication_safety", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Coordinate medication pickup and adherence nudges with authorized recipient, reminder consent, privacy scope, and receipt.", "problem": "Agents need medication, authorization, and messaging receipts before sending pickup reminders.", "receipts": ["patient_ref", "medication_ref", "authorized_recipient_status", "message_consent_status", "decision"]},
    {"id": "carecoordination.remote_monitoring_alert_triage_packet", "name": "Care Coordination Remote Monitoring Alert Triage Packet", "cat": "human_approval_review", "score": 50, "sources": ["hhs.hipaa_security_rule", "ahrq.care_coordination", "nist.privacy_framework"], "one": "Triage remote monitoring alerts with alert source, threshold, escalation owner, privacy/security scope, and reviewer receipt.", "problem": "Agents need security and escalation receipts before routing home monitoring alerts.", "receipts": ["patient_ref", "alert_ref", "threshold_status", "escalation_status", "decision"]},
    {"id": "patientfamily.family_update_consent_packet", "name": "Patient Family Update Consent Packet", "cat": "security_compliance", "score": 49, "sources": ["hhs.hipaa_privacy_rule", "hhs.hipaa_right_of_access", "twilio.messaging_compliance"], "one": "Send patient-family updates with authorized recipient, topic scope, message consent, privacy caveat, and receipt.", "problem": "Agents need family authorization and privacy receipts before sending care updates.", "receipts": ["patient_ref", "family_ref", "authorized_recipient_status", "message_status", "decision"]},
    {"id": "patientfamily.caregiver_portal_access_packet", "name": "Patient Family Caregiver Portal Access Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.hipaa_security_rule", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Grant caregiver portal access with identity, role, least-privilege scope, MFA/security caveat, and receipt.", "problem": "Agents need access-control and privacy receipts before enabling caregiver portals.", "receipts": ["patient_ref", "caregiver_ref", "role_scope", "security_status", "decision"]},
    {"id": "patientfamily.crisis_escalation_988_packet", "name": "Patient Family Crisis Escalation 988 Packet", "cat": "human_approval_review", "score": 50, "sources": ["samhsa.find_help_988", "fcc.988_lifeline", "twilio.messaging_compliance"], "one": "Escalate patient-family crisis concerns with crisis resource caveat, communication path, human review, and receipt.", "problem": "Agents need crisis-routing and human-review receipts before responding to mental-health or safety escalation signals.", "receipts": ["patient_ref", "crisis_ref", "routing_status", "human_review_status", "decision"]},
    {"id": "patientfamily.goals_of_care_meeting_packet", "name": "Patient Family Goals Of Care Meeting Packet", "cat": "human_approval_review", "score": 49, "sources": ["cms.advance_care_planning", "ahrq.patient_family_engagement", "hhs.hipaa_privacy_rule"], "one": "Prepare goals-of-care meetings with family participants, care preferences, documentation scope, privacy caveat, and reviewer receipt.", "problem": "Agents need meeting and privacy receipts before summarizing sensitive family-care discussions.", "receipts": ["patient_ref", "meeting_ref", "participant_scope", "document_status", "decision"]},
    {"id": "patientfamily.billing_coverage_abn_packet", "name": "Patient Family Billing Coverage ABN Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.home_health_services", "stripe.refunds", "square.orders"], "one": "Review home health billing and coverage with noncovered-service caveat, patient/family notice, payment/refund path, and receipt.", "problem": "Agents need coverage and billing receipts before estimating charges or issuing refunds.", "receipts": ["patient_ref", "billing_ref", "coverage_caveat", "refund_status", "decision"]},
]

QUARANTINE = [
    {"item": "Home health intake, eligibility, care plan, skilled nursing, wound monitoring, medication, DME, supply, or home visit action completed without provider order/source, authorization, privacy/HIPAA, coverage, visit, safety, and reviewer receipts", "url": URLS["medicare.home_health_services"], "reason": "Home health workflows combine eligibility, provider orders, care plans, clinical notes, coverage, medications, home visits, and worker safety.", "risk": "privacy", "safe_alternative": "Use eligibility/referral intake, care plan visit schedule, skilled nursing wound monitor, medication reconciliation, DME delivery, and worker safety packets."},
    {"item": "Elder care fall, home safety, abuse, neglect, exploitation, advance care planning, cognitive impairment, wandering, or emergency family action completed without client authorization, privacy, safeguarding, family/caregiver scope, and human review receipts", "url": URLS["acl.elder_justice"], "reason": "Elder care workflows can expose vulnerable adults to privacy, safety, exploitation, and high-stakes family decision risks.", "risk": "unsafe", "safe_alternative": "Use fall risk, safeguarding, advance care planning, and cognitive/wandering packets with explicit human review."},
    {"item": "Caregiving referral, respite, handoff, training, meal, hygiene, nutrition, or family caregiver support action completed without caregiver authorization, scope, safety training, food/hygiene caveat, secure communication, and receipt trail", "url": URLS["acl.national_family_caregiver_support"], "reason": "Caregiving workflows often cross family, volunteer, paid-caregiver, meal, hygiene, respite, and shift handoff boundaries.", "risk": "privacy", "safe_alternative": "Use family support referral, respite authorization, task handoff, training safety, and meal hygiene packets."},
    {"item": "Care coordination appointment, transport, discharge, record request, medication pickup, adherence, remote monitoring, or alert triage action completed without patient authorization, HIPAA/access scope, route, medication, escalation, and reviewer receipts", "url": URLS["ahrq.care_coordination"], "reason": "Care coordination workflows can move PHI, medications, routes, appointments, discharge tasks, and monitoring alerts across multiple parties.", "risk": "privacy", "safe_alternative": "Use provider appointment/transport, discharge transition, record request, medication pickup, and remote monitoring triage packets."},
    {"item": "Patient-family update, caregiver portal access, crisis escalation, goals-of-care meeting, billing, coverage, or ABN-like notice action completed without authorized recipient, role scope, privacy/security, crisis human-review, document, coverage, and payment receipts", "url": URLS["hhs.hipaa_privacy_rule"], "reason": "Patient-family support workflows blend PHI, caregiver access, crisis escalation, goals-of-care, billing, coverage, and payment risks.", "risk": "privacy", "safe_alternative": "Use family update consent, caregiver portal access, 988 crisis escalation, goals-of-care meeting, and billing coverage packets."},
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
    marker = "## Batch 98 - Home health, elder care, caregiving, care coordination, and patient-family support workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare home health coverage, HHS HIPAA privacy/security/right-of-access, ACL caregiver support and elder justice, CDC STEADI, older adult falls, medication safety, food safety, and hygiene, MedlinePlus home care services, OSHA home healthcare, bloodborne pathogens, and workplace violence, AHRQ care coordination and patient/family engagement, CMS advance care planning, SAMHSA/FCC 988, Twilio, Google Routes, NIST, Stripe, and Square contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["home health intake care plan and visit workflow", "elder care fall safeguarding and planning workflow", "caregiver referral respite and handoff workflow", "care coordination appointment discharge and records workflow", "patient family portal crisis and billing workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["home health intake endpoint", "elder fall risk endpoint", "caregiver handoff endpoint", "patient record request endpoint", "family update consent endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["home health visit schedule worker", "elder safeguarding review worker", "caregiver respite schedule worker", "remote monitoring triage worker", "caregiver portal access worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["home health eligibility reviewer", "elder safeguarding reviewer", "caregiver handoff reviewer", "HIPAA access scope reviewer", "patient family update reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["home health intake MCP tool", "elder fall risk MCP tool", "caregiver handoff MCP tool", "patient record request MCP tool", "crisis escalation MCP tool"])
    write_json(ROOT / "catalog" / "home-health-elder-care-caregiving-care-coordination-patient-family-support-patterns.json", {"schema": "common-capability-actions.home_health_elder_care_caregiving_care_coordination_patient_family_support_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "home-health-elder-care-caregiving-care-coordination-patient-family-support-worker-actions.md").write_text(f"""# Home Health, Elder Care, Caregiving, Care Coordination, And Patient-Family Support Worker Actions

Batch 98 completed: `{NOW}`

This slice adds home health eligibility/referral intake, care-plan visit
scheduling, skilled nursing wound monitoring, medication reconciliation
reminders, DME/supply delivery, worker-safety home visits, elder fall-risk home
safety, elder-abuse safeguarding, advance care planning, cognitive impairment
wandering plans, caregiver support referrals, respite scheduling, task handoffs,
caregiver safety training, meal hygiene prompts, appointment/transport
coordination, discharge follow-up, patient record requests, medication pickup
and adherence, remote monitoring triage, family update consent, caregiver portal
access, 988 crisis escalation, goals-of-care meetings, and billing/coverage
review.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Home health workflows need eligibility, provider order, care-plan, visit,
  clinical note, medication, coverage, supply, worker-safety, and HIPAA receipts.
- Elder care workflows need fall-risk, safeguarding, advance-care, cognitive
  risk, wandering, caregiver/family, privacy, and human-review receipts.
- Caregiving workflows need referral, respite, task handoff, training, hygiene,
  meal, communication, and authorization receipts.
- Care coordination and patient-family workflows need appointment, transport,
  discharge, record access, medication pickup, monitoring alert, family update,
  portal access, crisis, goals-of-care, billing, and coverage receipts.

## Honest Gaps

- No package was installed and no Medicare, HHS, ACL, CDC, MedlinePlus, OSHA,
  AHRQ, CMS, SAMHSA, FCC, Twilio, Google Routes, NIST, Stripe, Square, cloud
  resource, paid API, secret, browser, container, EHR, home health agency,
  caregiver portal, remote monitoring system, medication system, billing system,
  route system, messaging system, or production care-coordination system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home health, elder care, caregiving,
  care coordination, patient-family, clinical, coverage, crisis, payment,
  routing, messaging, portal, or monitoring integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "home-health-elder-care-caregiving-care-coordination-patient-family-support.md"
    marker = "## Batch 98 Expansion"
    text = path.read_text() if path.exists() else "# Home Health / Elder Care / Caregiving / Care Coordination / Patient-Family Support Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Home health: intake, eligibility, care plans, visits, skilled nursing, wound
  monitoring, medication reconciliation, supplies/DME, and worker safety.
- Elder care: falls, home safety, abuse safeguarding, advance care planning,
  cognitive impairment, wandering, caregiver support, and family review.
- Caregiving and coordination: referrals, respite, handoffs, training, meal
  hygiene, appointments, transport, discharge follow-up, records, medication
  pickup, monitoring alerts, and secure updates.
- Patient-family support: family update consent, caregiver portal access, 988
  crisis escalation, goals-of-care meetings, and billing/coverage notices.

Representative Batch 98 action IDs:

{action_ids}

Primary Batch 98 report:

```text
/home/username/code_projects/common-capability-actions/reports/home-health-elder-care-caregiving-care-coordination-patient-family-support-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 98 added home health, elder care, caregiving, care coordination, and
patient-family support workflow actions. High-fit additions include home health
intake, care-plan scheduling, skilled nursing wound monitoring, medication
reconciliation, DME/supply delivery, worker-safety visits, elder fall risk,
elder-abuse safeguarding, advance care planning, wandering-risk planning,
caregiver referrals, respite, shift handoffs, caregiver training, meal hygiene,
appointments/transport, discharge transitions, record requests, medication
pickup/adherence, remote monitoring triage, family updates, caregiver portal
access, 988 crisis escalation, goals-of-care, and billing/coverage review.

Strategic finding:

Teleon should treat home care as eligibility, authorization, care-plan,
privacy/HIPAA, worker-safety, medication, family-access, crisis, coverage, and
care-transition boundary work. Agents need patient, client, caregiver, provider,
family, visit, medication, record, portal, alert, crisis, billing, and source
receipts before scheduling, messaging, granting access, routing records,
changing care tasks, escalating concerns, or summarizing care status.

No packages were installed. No Medicare, HHS, ACL, CDC, MedlinePlus, OSHA, AHRQ,
CMS, SAMHSA, FCC, Twilio, Google Routes, NIST, Stripe, Square, cloud, paid API,
secret, browser, container, EHR, home health agency, caregiver portal, remote
monitoring system, medication system, billing system, route system, messaging
system, or production care-coordination system was used by this batch.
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
        "Medicare home health coverage, HHS HIPAA privacy/security/right-of-access, ACL caregiver support and elder justice, CDC STEADI/falls/medication safety/food safety/hygiene, MedlinePlus home care services, OSHA home healthcare/bloodborne/workplace violence, AHRQ care coordination and patient/family engagement, CMS advance care planning, SAMHSA/FCC 988, Twilio, Google Routes, NIST, Stripe, and Square sources",
        "Home health and elder care workflows covering eligibility, care plans, visits, skilled nursing, wound monitoring, medication reconciliation, DME/supplies, worker safety, falls, safeguarding, advance care planning, and wandering risk",
        "Caregiving, care coordination, and patient-family workflows covering support referrals, respite, handoffs, training, meal hygiene, appointments, transport, discharge, record requests, medication pickup, monitoring alerts, family updates, portal access, crisis escalation, goals-of-care, and billing coverage",
    ]
    state["batch_98"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/home-health-elder-care-caregiving-care-coordination-patient-family-support-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_98"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 98 - Home health, elder care, caregiving, care coordination, and patient-family support workflows"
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
- Added `catalog/home-health-elder-care-caregiving-care-coordination-patient-family-support-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-health-elder-care-caregiving-care-coordination-patient-family-support-worker-actions.md`.
- Added `use-cases/home-health-elder-care-caregiving-care-coordination-patient-family-support.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Home health workflows need eligibility, provider order, care-plan, visit,
  clinical note, medication, coverage, supply, worker-safety, and HIPAA receipts.
- Elder care workflows need fall-risk, safeguarding, advance-care, cognitive
  risk, wandering, caregiver/family, privacy, and human-review receipts.
- Caregiving workflows need referral, respite, task handoff, training, hygiene,
  meal, communication, and authorization receipts.
- Care coordination and patient-family workflows need appointment, transport,
  discharge, record access, medication pickup, monitoring alert, family update,
  portal access, crisis, goals-of-care, billing, and coverage receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, HHS, ACL, CDC, MedlinePlus, OSHA, AHRQ, CMS, SAMHSA, FCC,
  Twilio, Google Routes, NIST, Stripe, Square, cloud resource, paid API, secret,
  browser, container, EHR, home health agency, caregiver portal, remote
  monitoring system, medication system, billing system, route system, messaging
  system, or production care-coordination system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 98" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 98

Completed home health, elder care, caregiving, care coordination, and
patient-family support workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/home-health-elder-care-caregiving-care-coordination-patient-family-support-worker-actions.md
```

New high-fit home health, elder care, caregiving, coordination, and family
support candidates:

- `homehealth.eligibility_referral_intake_packet`
- `homehealth.care_plan_visit_schedule_packet`
- `homehealth.medication_reconciliation_reminder_packet`
- `homehealth.worker_safety_home_visit_packet`
- `eldercare.fall_risk_home_safety_packet`
- `eldercare.elder_abuse_safeguarding_packet`
- `eldercare.advance_care_planning_packet`
- `caregiving.family_support_referral_packet`
- `caregiving.respite_schedule_authorization_packet`
- `caregiving.task_handoff_shift_packet`
- `carecoordination.discharge_followup_transition_packet`
- `carecoordination.patient_record_request_release_packet`
- `carecoordination.remote_monitoring_alert_triage_packet`
- `patientfamily.caregiver_portal_access_packet`
- `patientfamily.crisis_escalation_988_packet`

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
