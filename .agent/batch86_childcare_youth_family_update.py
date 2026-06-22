#!/usr/bin/env python3
"""Append Batch 86 childcare, camp, youth, tutoring, after-school, and family-service actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 86
SLICE = "childcare, camps, youth programs, tutoring centers, after-school programs, and family-service workflows"
NEXT_SLICE = "pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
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
    ("childcaregov.health_safety_requirements", "ChildCare.gov Health and Safety Requirements", "https://childcare.gov/consumer-education/health-and-safety-requirements", "ChildCare.gov", "Official ChildCare.gov consumer context for child care health and safety requirements."),
    ("childcaregov.licensing_regulations", "ChildCare.gov Child Care Licensing and Regulations", "https://childcare.gov/consumer-education/child-care-licensing-and-regulations", "ChildCare.gov", "Official ChildCare.gov consumer context for child care licensing and regulation checks."),
    ("childcaregov.ratios_group_sizes", "ChildCare.gov Ratios and Group Sizes", "https://childcare.gov/consumer-education/ratios-and-group-sizes", "ChildCare.gov", "Official ChildCare.gov consumer context for child care ratios and group-size constraints."),
    ("childcaregov.background_checks", "ChildCare.gov Background Checks", "https://childcare.gov/consumer-education/background-checks", "ChildCare.gov", "Official ChildCare.gov consumer context for background-check expectations."),
    ("acf.occ", "ACF Office of Child Care", "https://www.acf.hhs.gov/occ", "Administration for Children and Families", "Official ACF Office of Child Care context for federal child care program administration."),
    ("acf.child_care_development_fund", "ACF Child Care and Development Fund", "https://www.acf.hhs.gov/occ/programs/child-care-and-development-fund", "Administration for Children and Families", "Official ACF context for Child Care and Development Fund program purpose and administration."),
    ("headstart.active_supervision", "Head Start Active Supervision", "https://eclkc.ohs.acf.hhs.gov/safety-practices/article/active-supervision", "Head Start ECLKC", "Official Head Start context for active supervision practices in child care settings."),
    ("cdc.early_care_education", "CDC Early Care and Education", "https://www.cdc.gov/early-care-education/", "CDC", "Official CDC context for health promotion and safety in early care and education settings."),
    ("cdc.immunization_schedules_child_adolescent", "CDC Child and Adolescent Immunization Schedule", "https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html", "CDC", "Official CDC context for child and adolescent immunization schedule review."),
    ("cdc.food_safety", "CDC Food Safety", "https://www.cdc.gov/food-safety/", "CDC", "Official CDC context for food safety and foodborne illness prevention."),
    ("cdc.mahc", "CDC Model Aquatic Health Code", "https://www.cdc.gov/model-aquatic-health-code/", "CDC", "Official CDC context for aquatic venue safety guidance."),
    ("cpsc.public_playground_safety_handbook", "CPSC Public Playground Safety Handbook", "https://www.cpsc.gov/s3fs-public/325.pdf", "U.S. Consumer Product Safety Commission", "Official CPSC handbook context for public playground safety review."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "U.S. Consumer Product Safety Commission", "Official CPSC context for consumer product recalls and recall notices."),
    ("nhtsa.child_passenger_safety", "NHTSA Car Seats and Booster Seats", "https://www.nhtsa.gov/vehicle-safety/car-seats-and-booster-seats", "NHTSA", "Official NHTSA context for car seats, booster seats, and child passenger safety."),
    ("fns.cacfp", "USDA FNS Child and Adult Care Food Program", "https://www.fns.usda.gov/cacfp", "USDA Food and Nutrition Service", "Official USDA FNS context for CACFP child and adult care meal program requirements."),
    ("ftc.coppa_rule", "FTC COPPA Rule", "https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa", "U.S. Federal Trade Commission", "Official FTC legal-library context for the Children's Online Privacy Protection Rule."),
    ("stopbullying.bullying_prevention", "StopBullying.gov", "https://www.stopbullying.gov/", "StopBullying.gov", "Official U.S. government context for bullying prevention and response resources."),
    ("childwelfare.mandatory_reporting", "Child Welfare Information Gateway Mandatory Reporting", "https://www.childwelfare.gov/topics/systemwide/laws-policies/statutes/manda/", "Child Welfare Information Gateway", "Official Child Welfare Information Gateway context for mandatory reporting of child abuse and neglect."),
    ("ferpa.student_privacy", "Student Privacy Policy Office FERPA", "https://studentprivacy.ed.gov/", "U.S. Department of Education", "Official U.S. Department of Education context for FERPA and student privacy."),
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointment, booking, service, and availability workflows."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles, contact data, and merchant customer records."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, hosted invoice pages, payment collection, and invoice lifecycle."),
    ("google.calendar.events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google", "Official Google Calendar API context for appointments, classes, invitees, times, recurrence, and event state."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant messaging, sender registration, opt-in, and messaging policy concepts."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
    ("fema.ready_business", "FEMA Ready Business", "https://www.ready.gov/business", "FEMA", "Official Ready Business context for continuity and preparedness planning."),
    ("ready.power_outages", "Ready.gov Power Outages", "https://www.ready.gov/power-outages", "Ready.gov", "Official Ready.gov context for power outage preparedness and response."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations, commercial facilities, and Title III responsibilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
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
        "deterministic_first_path": str(spec.get("det", "collect_childcare_youth_family_service_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_childcare_youth_family_service_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "child_guardian_program_roster_or_family_scope_recorded",
            "consent_safety_privacy_or_payment_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + child_or_family_ref + program_session_roster_or_case_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_childcare_youth_family_service_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_childcare_youth_family_service_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_childcare_youth_tutoring_or_family_service_action_without_guardian_consent_source_scope_and_reviewer_receipts",
                "expose_child_student_family_health_payment_or_case_data_without_authorized_recipient_review",
                "treat_unreviewed_childcare_youth_or_family_service_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "child_guardian_program_session_roster_or_case_ref",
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
    {"id": "childcare.license_capacity_ratio_packet", "name": "Childcare License Capacity Ratio Packet", "cat": "security_compliance", "score": 50, "sources": ["childcaregov.licensing_regulations", "childcaregov.ratios_group_sizes", "acf.occ"], "one": "Validate child care licensing, operating capacity, classroom ratios, group sizes, age bands, jurisdiction caveat, and supervisor approval receipt.", "problem": "Agents need license and ratio receipts before opening rooms, moving children, or reporting capacity.", "receipts": ["program_ref", "license_ref", "room_ref", "ratio_status", "decision"]},
    {"id": "childcare.staff_background_training_packet", "name": "Childcare Staff Background Training Packet", "cat": "security_compliance", "score": 50, "sources": ["childcaregov.background_checks", "childcaregov.health_safety_requirements"], "one": "Track staff role, background-check status, required training, renewal dates, supervised access, exception, and reviewer receipt.", "problem": "Agents need staff clearance receipts before assigning child-facing roles.", "receipts": ["staff_ref", "role_ref", "background_check_status", "training_status", "decision"]},
    {"id": "childcare.enrollment_guardian_emergency_contact_packet", "name": "Childcare Enrollment Guardian Emergency Contact Packet", "cat": "context_verification", "score": 49, "sources": ["square.customers_api", "nist.privacy_framework", "childcaregov.health_safety_requirements"], "one": "Collect enrollment with guardian identity, custody/release caveat, emergency contacts, authorized pickup list, communication preference, and privacy receipt.", "problem": "Agents need guardian and release receipts before accepting enrollment or releasing a child.", "receipts": ["child_ref", "guardian_ref", "emergency_contact_status", "authorized_pickup_status", "decision"]},
    {"id": "childcare.health_immunization_medication_packet", "name": "Childcare Health Immunization Medication Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.early_care_education", "cdc.immunization_schedules_child_adolescent", "nist.privacy_framework"], "one": "Review child health packet with immunization note, medication authorization, allergy/condition caveat, privacy scope, staff acknowledgement, and escalation route.", "problem": "Agents need health and medication receipts before reminders, room placement, or administration handoff.", "receipts": ["child_ref", "health_packet_ref", "immunization_status", "medication_authorization_status", "decision"]},
    {"id": "childcare.daily_attendance_release_authorization_packet", "name": "Childcare Daily Attendance Release Authorization Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Record daily attendance, check-in/out, authorized release person, timestamp, exception, notification status, and closeout receipt.", "problem": "Agents need attendance and release receipts before notifying guardians or closing daily rosters.", "receipts": ["child_ref", "attendance_ref", "release_person_ref", "notification_status", "decision"]},
    {"id": "childcare.incident_injury_parent_notification_packet", "name": "Childcare Incident Injury Parent Notification Packet", "cat": "notification_alerting", "score": 50, "sources": ["childcaregov.health_safety_requirements", "childwelfare.mandatory_reporting", "nist.privacy_framework"], "one": "Document incident or injury with child, location, witnesses, response, guardian notification, mandatory-reporting caveat, and follow-up receipt.", "problem": "Agents need incident severity and notification receipts before closing child safety events.", "receipts": ["incident_ref", "child_ref", "guardian_notification_status", "mandatory_reporting_review_status", "decision"]},
    {"id": "childcare.food_allergy_meal_cacfp_packet", "name": "Childcare Food Allergy Meal CACFP Packet", "cat": "healthcare_admin", "score": 49, "sources": ["fns.cacfp", "cdc.food_safety", "nist.privacy_framework"], "one": "Validate meal service with allergy note, menu/substitution, CACFP meal context, safe handling caveat, staff acknowledgement, and receipt.", "problem": "Agents need allergy and meal receipts before serving food or reporting meal participation.", "receipts": ["child_ref", "meal_ref", "allergy_status", "substitution_status", "decision"]},
    {"id": "childcare.safe_sleep_infant_room_packet", "name": "Childcare Safe Sleep Infant Room Packet", "cat": "security_compliance", "score": 50, "sources": ["childcaregov.health_safety_requirements", "headstart.active_supervision"], "one": "Review infant room safe-sleep and supervision packet with child age, sleep space, check cadence, staff assignment, exception, and supervisor receipt.", "problem": "Agents need safe-sleep and active-supervision receipts before closing infant-room logs.", "receipts": ["child_ref", "room_ref", "sleep_space_status", "supervision_status", "decision"]},
    {"id": "childcare.playground_safety_inspection_packet", "name": "Childcare Playground Safety Inspection Packet", "cat": "security_compliance", "score": 49, "sources": ["cpsc.public_playground_safety_handbook", "cpsc.recalls"], "one": "Inspect playgrounds with equipment, surfacing, age zone, hazards, recall check, closure/repair owner, and reopening receipt.", "problem": "Agents need playground hazard receipts before opening outdoor play areas.", "receipts": ["playground_ref", "equipment_ref", "hazard_status", "recall_status", "decision"]},
    {"id": "childcare.emergency_drill_reunification_packet", "name": "Childcare Emergency Drill Reunification Packet", "cat": "notification_alerting", "score": 49, "sources": ["fema.ready_business", "ready.power_outages", "childcaregov.health_safety_requirements"], "one": "Prepare emergency drills with scenario, roster, evacuation/shelter route, family reunification plan, outage caveat, notification, and after-action receipt.", "problem": "Agents need emergency and reunification receipts before marking drills complete.", "receipts": ["drill_ref", "roster_ref", "route_ref", "reunification_status", "decision"]},
    {"id": "camp.camper_registration_waiver_packet", "name": "Camper Registration Waiver Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["square.customers_api", "nist.privacy_framework", "childcaregov.health_safety_requirements"], "one": "Collect camp registration with camper profile, guardian, session, waiver/acknowledgement, emergency contacts, medical caveat, and privacy receipt.", "problem": "Agents need registration and waiver receipts before confirming camp sessions.", "receipts": ["camper_ref", "guardian_ref", "session_ref", "waiver_status", "decision"]},
    {"id": "camp.transportation_pickup_dropoff_packet", "name": "Camp Transportation Pickup Dropoff Packet", "cat": "security_compliance", "score": 49, "sources": ["nhtsa.child_passenger_safety", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Manage camp transportation with route, vehicle/seat caveat, pickup/dropoff roster, authorized person, notification channel, and exception receipt.", "problem": "Agents need transportation receipts before notifying families or closing pickup/dropoff routes.", "receipts": ["route_ref", "camper_ref", "vehicle_ref", "authorized_person_status", "decision"]},
    {"id": "camp.activity_risk_permission_packet", "name": "Camp Activity Risk Permission Packet", "cat": "human_approval_review", "score": 49, "sources": ["cpsc.public_playground_safety_handbook", "headstart.active_supervision", "nist.privacy_framework"], "one": "Review camp activity risks with activity, age/skill fit, supervision ratio, equipment/hazard note, guardian permission, and approval receipt.", "problem": "Agents need activity risk receipts before adding campers to higher-risk sessions.", "receipts": ["activity_ref", "camper_ref", "permission_status", "supervision_status", "decision"]},
    {"id": "camp.water_activity_swim_safety_packet", "name": "Camp Water Activity Swim Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.mahc", "headstart.active_supervision", "nist.privacy_framework"], "one": "Prepare swim or water activity records with venue, roster, swim ability, supervision, health/allergy caveat, emergency plan, and approval receipt.", "problem": "Agents need water safety receipts before approving swim participation.", "receipts": ["activity_ref", "venue_ref", "camper_ref", "swim_status", "decision"]},
    {"id": "camp.medication_allergy_care_packet", "name": "Camp Medication Allergy Care Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.early_care_education", "nist.privacy_framework"], "one": "Coordinate camp medication and allergy care with guardian authorization, dosage/storage note, allergy action plan, staff handoff, and escalation receipt.", "problem": "Agents need camp medication receipts before daily care handoffs.", "receipts": ["camper_ref", "medication_ref", "allergy_plan_status", "staff_handoff_status", "decision"]},
    {"id": "youth.program_staff_volunteer_screen_packet", "name": "Youth Program Staff Volunteer Screen Packet", "cat": "security_compliance", "score": 50, "sources": ["childcaregov.background_checks", "childwelfare.mandatory_reporting", "nist.privacy_framework"], "one": "Screen youth program staff and volunteers with role, background/training status, mandated-reporter caveat, access scope, supervision plan, and renewal receipt.", "problem": "Agents need staff and volunteer screening receipts before granting youth-program access.", "receipts": ["person_ref", "role_ref", "screening_status", "access_scope", "decision"]},
    {"id": "youth.digital_privacy_coppa_media_packet", "name": "Youth Digital Privacy COPPA Media Packet", "cat": "security_compliance", "score": 50, "sources": ["ftc.coppa_rule", "ferpa.student_privacy", "nist.privacy_framework"], "one": "Review youth digital, media, and online account use with age, guardian consent, FERPA/COPPA caveat, photo/video scope, retention, and approval receipt.", "problem": "Agents need child privacy receipts before creating online accounts, sharing media, or syncing student data.", "receipts": ["youth_ref", "guardian_ref", "digital_service_ref", "consent_status", "decision"]},
    {"id": "youth.behavior_bullying_incident_packet", "name": "Youth Behavior Bullying Incident Packet", "cat": "human_approval_review", "score": 49, "sources": ["stopbullying.bullying_prevention", "nist.privacy_framework", "childwelfare.mandatory_reporting"], "one": "Record youth behavior or bullying incidents with involved parties, severity, witnesses, response, guardian notification, escalation caveat, and follow-up receipt.", "problem": "Agents need incident severity and privacy receipts before notifications, discipline drafts, or closure.", "receipts": ["incident_ref", "youth_ref", "severity_status", "notification_status", "decision"]},
    {"id": "youth.field_trip_permission_roster_packet", "name": "Youth Field Trip Permission Roster Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["google.calendar.events", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Manage field trips with destination, itinerary, roster, guardian permission, transportation/medical caveat, notification status, and attendance receipt.", "problem": "Agents need field-trip receipts before confirming rosters or sending trip notices.", "receipts": ["trip_ref", "roster_ref", "permission_status", "notification_status", "decision"]},
    {"id": "tutoring.student_intake_learning_plan_packet", "name": "Tutoring Student Intake Learning Plan Packet", "cat": "context_verification", "score": 48, "sources": ["ferpa.student_privacy", "square.customers_api", "nist.privacy_framework"], "one": "Create tutoring intake with student/guardian, learning goals, data-sharing scope, baseline notes, schedule preferences, and privacy receipt.", "problem": "Agents need student privacy receipts before generating tutoring plans.", "receipts": ["student_ref", "guardian_ref", "learning_plan_ref", "privacy_scope", "decision"]},
    {"id": "tutoring.session_attendance_progress_packet", "name": "Tutoring Session Attendance Progress Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["square.bookings_api", "google.calendar.events", "ferpa.student_privacy"], "one": "Track tutoring session attendance, lesson objective, progress note, homework, guardian update, privacy scope, and next-step receipt.", "problem": "Agents need session receipts before sending progress updates or changing plans.", "receipts": ["student_ref", "session_ref", "progress_status", "guardian_update_status", "decision"]},
    {"id": "tutoring.assessment_accommodation_packet", "name": "Tutoring Assessment Accommodation Packet", "cat": "human_approval_review", "score": 49, "sources": ["ferpa.student_privacy", "ada.title_iii", "access_board.ada_standards"], "one": "Review tutoring assessments and accommodations with student need, accommodation request, accessibility caveat, guardian consent, evaluator note, and approval receipt.", "problem": "Agents need accommodation receipts before adjusting assessments or learning supports.", "receipts": ["student_ref", "assessment_ref", "accommodation_status", "guardian_consent_status", "decision"]},
    {"id": "afterschool.homework_pickup_snack_packet", "name": "After-School Homework Pickup Snack Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fns.cacfp", "square.bookings_api", "twilio.messaging_compliance"], "one": "Coordinate after-school homework, attendance, pickup authorization, snack/allergy note, family notification, and closeout receipt.", "problem": "Agents need after-school roster and snack receipts before closing daily sessions.", "receipts": ["student_ref", "session_ref", "pickup_status", "snack_status", "decision"]},
    {"id": "familyservices.referral_consent_case_note_packet", "name": "Family Services Referral Consent Case Note Packet", "cat": "context_verification", "score": 50, "sources": ["childwelfare.mandatory_reporting", "nist.privacy_framework"], "one": "Prepare family-service referrals and case notes with consent, authorized recipient, need category, source evidence, retention, mandated-reporting caveat, and receipt.", "problem": "Agents need consent and case-note receipts before sharing family-service referrals.", "receipts": ["family_ref", "case_note_ref", "consent_status", "recipient_authorization_status", "decision"]},
    {"id": "familyservices.subsidy_eligibility_document_packet", "name": "Family Services Subsidy Eligibility Document Packet", "cat": "finance_accounting", "score": 49, "sources": ["acf.child_care_development_fund", "stripe.invoicing", "nist.privacy_framework"], "one": "Assemble subsidy eligibility and billing document packets with family, program, income/document caveat, invoice/payment reference, source evidence, and review receipt.", "problem": "Agents need eligibility and payment-boundary receipts before subsidy or family billing decisions.", "receipts": ["family_ref", "subsidy_ref", "document_status", "invoice_ref", "decision"]},
]

QUARANTINE = [
    {"item": "Childcare enrollment, attendance, release, guardian, or emergency-contact action completed without guardian identity, authorized pickup list, custody/release caveat, emergency contact, attendance timestamp, and reviewer receipts", "url": URLS["childcaregov.health_safety_requirements"], "reason": "Childcare operations require reliable guardian, contact, attendance, and release evidence before agents can notify, release, or close rosters.", "risk": "privacy", "safe_alternative": "Use childcare enrollment, attendance/release, incident notification, and emergency drill packets."},
    {"item": "Staff, volunteer, background, training, ratio, or capacity action completed without jurisdiction/license source, background-check/training status, role assignment, supervision plan, and expiration/renewal receipts", "url": URLS["childcaregov.background_checks"], "reason": "Youth-facing staffing and capacity decisions are high-risk without source-backed screening and ratio evidence.", "risk": "unsafe", "safe_alternative": "Use childcare license/capacity/ratio, staff background/training, and youth volunteer screening packets."},
    {"item": "Health, immunization, medication, allergy, meal, safe-sleep, or water-activity action completed without guardian consent, medical/allergy note, official source caveat, staff authorization, incident/escalation path, and privacy receipts", "url": URLS["cdc.early_care_education"], "reason": "Child health, medication, food, infant sleep, and water activities can create direct safety risk if automated without receipts.", "risk": "unsafe", "safe_alternative": "Use health/immunization/medication, food allergy/CACFP, safe sleep, swim safety, and medication/allergy care packets."},
    {"item": "Youth digital, media, COPPA, FERPA, photo, field-trip, transport, bullying, or behavior action completed without guardian consent, student privacy scope, roster, destination/route, media use, incident severity, and notification receipts", "url": URLS["ftc.coppa_rule"], "reason": "Youth privacy, media, transportation, and incident workflows require guardian consent and authorized recipient controls.", "risk": "privacy", "safe_alternative": "Use youth digital privacy, behavior/bullying, field-trip roster, and camp transportation packets."},
    {"item": "Tutoring, after-school, family-service, subsidy, or referral action completed without guardian/client consent, student/family data scope, learning/accommodation plan, eligibility/source evidence, case-note retention, and authorized recipient receipts", "url": URLS["ferpa.student_privacy"], "reason": "Student and family-service workflows combine education records, family case notes, eligibility documents, payments, and referrals.", "risk": "privacy", "safe_alternative": "Use tutoring intake/progress/accommodation, after-school homework/pickup/snack, family referral, and subsidy eligibility packets."},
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
    marker = "## Batch 86 - Childcare, camps, youth programs, tutoring, after-school, and family-service workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for ChildCare.gov health/safety, licensing, ratios, and background-check contexts; ACF Office of Child Care and CCDF; Head Start active supervision; CDC early care, immunization, food safety, and aquatic safety contexts; CPSC playground and recall contexts; NHTSA child passenger safety; USDA FNS CACFP; FTC COPPA; StopBullying.gov; Child Welfare Information Gateway mandatory reporting; FERPA/student privacy; and Square, Stripe, Google Calendar, Twilio, NIST, FEMA/Ready.gov, ADA, and Access Board contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["childcare enrollment and release workflow", "camp registration and activity permission workflow", "youth program privacy and incident workflow", "tutoring progress and accommodation workflow", "family-service referral and subsidy workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["childcare attendance release endpoint", "camp registration waiver endpoint", "youth media consent endpoint", "tutoring progress update endpoint", "family subsidy document endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["childcare roster reconciliation worker", "camp field-trip roster worker", "youth incident escalation worker", "tutoring accommodation review worker", "family referral case-note worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["guardian consent checklist reviewer", "childcare ratio caveat reviewer", "youth privacy media reviewer", "student accommodation reviewer", "family-service case-note redactor"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["childcare roster MCP tool", "camp activity permission MCP tool", "youth privacy MCP tool", "tutoring session MCP tool", "family-service referral MCP tool"])
    write_json(ROOT / "catalog" / "childcare-camps-youth-tutoring-afterschool-family-services-patterns.json", {"schema": "common-capability-actions.childcare_camps_youth_tutoring_afterschool_family_services_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "childcare-camps-youth-tutoring-afterschool-family-services-worker-actions.md").write_text(f"""# Childcare, Camps, Youth, Tutoring, After-School, And Family-Service Worker Actions

Batch 86 completed: `{NOW}`

This slice adds childcare license/capacity/ratio, staff background/training,
enrollment and guardian emergency contacts, health/immunization/medication,
daily attendance and release authorization, incident and parent notification,
food allergy/CACFP meal, safe sleep, playground inspection, emergency drill and
reunification, camp registration/waiver, transportation, activity risk
permission, water activity and swim safety, camp medication/allergy care, youth
staff/volunteer screening, youth digital privacy/COPPA/media, behavior and
bullying incidents, field trips, tutoring intake, tutoring progress,
accommodations, after-school homework/pickup/snack, family-service referral,
and subsidy eligibility document workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Childcare workflows need license, ratio, room, guardian, custody/release,
  health, attendance, incident, pickup, meal, sleep, playground, emergency, and
  notification receipts before agents can close operational tasks.
- Camp and youth workflows need roster, permission, transportation, activity
  risk, swim safety, staff/volunteer screening, child privacy, media, behavior,
  bullying, field-trip, and escalation receipts.
- Tutoring and after-school workflows need student privacy, guardian consent,
  learning-plan, attendance, progress, accommodation, pickup, snack/allergy, and
  family notification receipts.
- Family-service workflows need consent, authorized recipient, mandatory
  reporting caveat, source evidence, case-note retention, subsidy eligibility,
  invoice/payment boundary, and reviewer receipts.

## Honest Gaps

- No package was installed and no ChildCare.gov, ACF, Head Start, CDC, CPSC,
  NHTSA, USDA FNS, FTC, StopBullying.gov, Child Welfare Information Gateway,
  Student Privacy/FERPA, Square, Stripe, Google Calendar, Twilio, NIST, FEMA,
  Ready.gov, ADA, Access Board, cloud resource, paid API, secret, browser,
  container, childcare system, camp system, youth program system, tutoring
  system, after-school platform, family-service case system, POS, payment
  processor, or production education/family-service system was executed or
  called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any childcare, youth, camp, tutoring,
  after-school, family-service, subsidy, payment, or notification integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "childcare-camps-youth-tutoring-afterschool-family-services.md"
    marker = "## Batch 86 Expansion"
    text = path.read_text() if path.exists() else "# Childcare / Camps / Youth / Tutoring / After-School / Family-Service Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Childcare operations: licensing, capacity/ratios, staff background/training,
  enrollment, guardian emergency contacts, attendance, release authorization,
  incidents, health packets, meals, safe sleep, playgrounds, and emergency
  reunification.
- Camp and youth programs: registration, waivers, transportation, activity
  permission, water safety, medication/allergy care, staff/volunteer screening,
  youth digital privacy, behavior/bullying incidents, and field trips.
- Tutoring and after-school: student intake, learning plans, session
  attendance, progress notes, accommodations, homework, pickup, and snack
  workflows.
- Family services: referral consent, case notes, mandatory-reporting caveats,
  subsidy eligibility, document evidence, invoices, and authorized-recipient
  controls.

Representative Batch 86 action IDs:

{action_ids}

Primary Batch 86 report:

```text
/home/username/code_projects/common-capability-actions/reports/childcare-camps-youth-tutoring-afterschool-family-services-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 86 added childcare, camps, youth programs, tutoring centers,
after-school programs, and family-service workflow actions. High-fit additions
include license/capacity/ratio packets, staff background and training packets,
enrollment/guardian emergency contact packets, health/immunization/medication
packets, daily attendance and release authorization, incident and parent
notification, food allergy/CACFP meal review, safe sleep, playground safety,
emergency drills and reunification, camp registration/waivers, transportation,
activity risk permission, water activity safety, medication/allergy care, youth
staff/volunteer screening, youth digital privacy/COPPA/media review, behavior
and bullying incident review, field-trip rosters, tutoring intake/progress,
accommodations, after-school homework/pickup/snack, family-service referral,
and subsidy eligibility document packets.

Strategic finding:

Teleon should treat child, youth, student, and family-service workflows as
guardian-consent, safety, privacy, roster, authorized-recipient, escalation,
case-note, and payment-boundary work. Agents need child, guardian, family,
program, room, roster, staff, volunteer, activity, trip, session, health,
incident, subsidy, invoice, and source receipts before enrolling, notifying,
releasing, transporting, publishing, assessing, referring, billing, or closing
work.

No packages were installed. No ChildCare.gov, ACF, Head Start, CDC, CPSC,
NHTSA, USDA FNS, FTC, StopBullying.gov, Child Welfare Information Gateway,
Student Privacy/FERPA, Square, Stripe, Google Calendar, Twilio, NIST, FEMA,
Ready.gov, ADA, Access Board, cloud, paid API, secret, browser, container,
childcare system, camp system, youth program system, tutoring system,
after-school platform, family-service case system, POS, payment processor, or
production education/family-service system was used by this batch.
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
        "ChildCare.gov health/safety, licensing, ratios, and background-check contexts; ACF Office of Child Care and CCDF; Head Start active supervision; CDC early care, immunization, food safety, and aquatic safety; CPSC playground safety and recalls; NHTSA child passenger safety; USDA FNS CACFP; FTC COPPA; StopBullying.gov; Child Welfare mandatory reporting; FERPA/student privacy; Square, Stripe, Google Calendar, Twilio, NIST, FEMA/Ready.gov, ADA, and Access Board sources",
        "Childcare workflows covering licensing, ratios, staff screening, enrollment, emergency contacts, health packets, attendance/release, incidents, meals/allergies, safe sleep, playground inspections, and emergency reunification",
        "Camp, youth, tutoring, after-school, and family-service workflows covering registrations, waivers, transportation, activity permission, water safety, medication/allergy care, volunteer screening, COPPA/media, bullying incidents, field trips, student intake/progress/accommodations, pickup/snack, referrals, and subsidy eligibility",
    ]
    state["batch_86"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/childcare-camps-youth-tutoring-afterschool-family-services-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_86"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 86 - Childcare, camps, youth programs, tutoring, after-school, and family-service workflows"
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
- Added `catalog/childcare-camps-youth-tutoring-afterschool-family-services-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/childcare-camps-youth-tutoring-afterschool-family-services-worker-actions.md`.
- Added `use-cases/childcare-camps-youth-tutoring-afterschool-family-services.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Childcare workflows need license, ratio, guardian, pickup, health, attendance,
  incident, meal, safe-sleep, playground, emergency, and notification receipts.
- Camp and youth workflows need roster, permission, transportation, activity,
  water safety, staff/volunteer screening, privacy/media, behavior, bullying,
  field-trip, and escalation receipts.
- Tutoring and after-school workflows need student privacy, guardian consent,
  learning plans, progress, accommodations, pickup, snack/allergy, and family
  notification receipts.
- Family-service workflows need consent, authorized recipient, mandatory
  reporting caveat, case-note retention, source evidence, subsidy eligibility,
  and payment-boundary receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ChildCare.gov, ACF, Head Start, CDC, CPSC, NHTSA, USDA FNS, FTC,
  StopBullying.gov, Child Welfare Information Gateway, Student Privacy/FERPA,
  Square, Stripe, Google Calendar, Twilio, NIST, FEMA, Ready.gov, ADA, Access
  Board, cloud resource, paid API, secret, browser, container, childcare
  system, camp system, youth program system, tutoring system, after-school
  platform, family-service case system, POS, payment processor, or production
  education/family-service system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 86" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 86

Completed childcare, camps, youth programs, tutoring centers, after-school
programs, and family-service workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/childcare-camps-youth-tutoring-afterschool-family-services-worker-actions.md
```

New high-fit childcare, camp, youth, tutoring, after-school, and family-service
candidates:

- `childcare.license_capacity_ratio_packet`
- `childcare.staff_background_training_packet`
- `childcare.enrollment_guardian_emergency_contact_packet`
- `childcare.health_immunization_medication_packet`
- `childcare.incident_injury_parent_notification_packet`
- `childcare.food_allergy_meal_cacfp_packet`
- `childcare.safe_sleep_infant_room_packet`
- `childcare.playground_safety_inspection_packet`
- `camp.transportation_pickup_dropoff_packet`
- `camp.water_activity_swim_safety_packet`
- `youth.program_staff_volunteer_screen_packet`
- `youth.digital_privacy_coppa_media_packet`
- `youth.behavior_bullying_incident_packet`
- `tutoring.student_intake_learning_plan_packet`
- `tutoring.assessment_accommodation_packet`
- `afterschool.homework_pickup_snack_packet`
- `familyservices.referral_consent_case_note_packet`
- `familyservices.subsidy_eligibility_document_packet`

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
