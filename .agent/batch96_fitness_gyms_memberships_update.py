#!/usr/bin/env python3
"""Append Batch 96 fitness studios, gyms, memberships, classes, personal training, and wellness events actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 96
SLICE = "fitness studios, gyms, memberships, classes, personal training, and wellness events workflows"
NEXT_SLICE = "beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows"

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
    ("health.physical_activity_guidelines", "ODPHP Physical Activity Guidelines for Americans", "https://odphp.health.gov/our-work/nutrition-physical-activity/physical-activity-guidelines/current-guidelines", "U.S. Department of Health and Human Services", "Official ODPHP context for evidence-based physical activity guidance."),
    ("cdc.physical_activity", "CDC Physical Activity", "https://www.cdc.gov/physical-activity/index.html", "CDC", "Official CDC context for physical activity and health benefits."),
    ("cdc.hygiene_basics", "CDC Hygiene Basics", "https://www.cdc.gov/hygiene/about/index.html", "CDC", "Official CDC context for hygiene, cleaning, and cleanliness practices."),
    ("cdc.healthy_swimming", "CDC Healthy Swimming", "https://www.cdc.gov/healthy-swimming/", "CDC", "Official CDC context for healthy swimming, pool contamination response, and aquatics operations."),
    ("fda.dietary_supplements", "FDA Dietary Supplements", "https://www.fda.gov/food/dietary-supplements", "FDA", "Official FDA context for dietary supplement regulation and consumer information."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations and commercial facilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("nfpa.life_safety_code", "NFPA 101 Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101", "NFPA", "Primary NFPA context for life-safety code requirements and occupancy safety."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("osha.materials_handling_storage", "OSHA Materials Handling and Storage", "https://www.osha.gov/materials-handling-storage", "OSHA", "Official OSHA context for materials handling, storage, and manual material movement safety."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.emergency_preparedness", "OSHA Emergency Preparedness and Response", "https://www.osha.gov/emergency-preparedness", "OSHA", "Official OSHA context for emergency preparedness and response planning."),
    ("osha.heat", "OSHA Heat", "https://www.osha.gov/heat", "OSHA", "Official OSHA context for heat hazards relevant to outdoor fitness and wellness events."),
    ("osha.workplace_violence", "OSHA Workplace Violence", "https://www.osha.gov/workplace-violence", "OSHA", "Official OSHA context for workplace violence hazards and prevention."),
    ("ready.severe_weather", "Ready.gov Severe Weather", "https://www.ready.gov/severe-weather", "Ready.gov", "Official Ready.gov context for severe weather preparedness."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative-option programs."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("ftc.health_products_compliance", "FTC Health Products Compliance Guidance", "https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance", "U.S. Federal Trade Commission", "Official FTC business guidance for health-related advertising claims."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance for endorsements, influencers, and reviews."),
    ("ftc.consumer_reviews_rule", "FTC Consumer Reviews and Testimonials Rule", "https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials", "U.S. Federal Trade Commission", "Official FTC legal-library context for consumer reviews and testimonials."),
    ("ftc.coppa_rule", "FTC COPPA Rule", "https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa", "U.S. Federal Trade Commission", "Official FTC legal-library context for child privacy rules."),
    ("irs.publication_583", "IRS Publication 583", "https://www.irs.gov/publications/p583", "IRS", "Official IRS context for starting a business and keeping records."),
    ("irs.form_1099_k", "IRS Form 1099-K", "https://www.irs.gov/businesses/understanding-your-form-1099-k", "IRS", "Official IRS context for payment card and third-party network transaction reporting."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing and subscriptions."),
    ("stripe.checkout", "Stripe Checkout", "https://docs.stripe.com/payments/checkout", "Stripe", "Official Stripe context for hosted checkout flows."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("stripe.disputes", "Stripe Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for payment disputes."),
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointments, bookings, and class-adjacent scheduling records."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles and merchant customer records."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for disputes and dispute evidence workflows."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "CPSC", "Official CPSC context for recalled consumer products."),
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
        "deterministic_first_path": str(spec.get("det", "collect_fitness_gym_membership_training_wellness_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_fitness_gym_membership_training_or_wellness_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "member_class_trainer_facility_payment_or_incident_scope_recorded",
            "safety_privacy_membership_health_claim_accessibility_payment_or_consent_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + member_class_trainer_facility_order_or_incident_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_fitness_gym_membership_training_wellness_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_fitness_gym_membership_training_or_wellness_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_fitness_gym_membership_training_or_wellness_action_without_authorization_source_scope_and_reviewer_receipts",
                "expose_member_payment_health_goal_location_minor_or_incident_data_without_authorized_recipient_review",
                "treat_unreviewed_fitness_gym_membership_training_or_wellness_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "member_class_trainer_facility_order_or_incident_ref",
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
    {"id": "fitnessstudio.facility_accessibility_layout_packet", "name": "Fitness Studio Facility Accessibility Layout Packet", "cat": "legal_ops", "score": 49, "sources": ["ada.title_iii", "access_board.ada_standards", "osha.slips_trips_falls"], "one": "Review fitness studio layouts with accessible routes, equipment spacing, trip hazards, public-accommodation caveat, and receipt.", "problem": "Agents need accessibility and safety receipts before publishing layouts or opening studio areas.", "receipts": ["facility_ref", "layout_ref", "accessibility_status", "trip_hazard_status", "decision"]},
    {"id": "fitnessstudio.equipment_safety_maintenance_packet", "name": "Fitness Studio Equipment Safety Maintenance Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.materials_handling_storage", "cpsc.recalls", "osha.slips_trips_falls"], "one": "Track gym equipment safety with maintenance interval, recall check, inspection evidence, out-of-service state, and receipt.", "problem": "Agents need maintenance and recall receipts before returning equipment to member use.", "receipts": ["facility_ref", "equipment_ref", "maintenance_status", "recall_status", "decision"]},
    {"id": "fitnessstudio.cleaning_disinfection_schedule_packet", "name": "Fitness Studio Cleaning Disinfection Schedule Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.hygiene_basics", "osha.hazcom", "nist.privacy_framework"], "one": "Create studio cleaning schedules with surface zones, disinfectant/hazcom caveat, staff assignment, exception, and receipt.", "problem": "Agents need hygiene and chemical-safety receipts before closing cleaning tasks or reopening shared fitness spaces.", "receipts": ["facility_ref", "zone_ref", "cleaning_status", "chemical_caveat_status", "decision"]},
    {"id": "fitnessstudio.emergency_incident_response_packet", "name": "Fitness Studio Emergency Incident Response Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.emergency_preparedness", "osha.workplace_violence", "nist.privacy_framework"], "one": "Capture fitness studio incidents with location, event type, emergency response, privacy scope, escalation, and reviewer receipt.", "problem": "Agents need incident and privacy receipts before escalating, summarizing, or closing member safety reports.", "receipts": ["incident_ref", "facility_ref", "emergency_response_status", "privacy_scope", "decision"]},
    {"id": "fitnessstudio.heat_hydration_outdoor_class_packet", "name": "Fitness Studio Heat Hydration Outdoor Class Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.heat", "ready.severe_weather", "cdc.physical_activity"], "one": "Screen outdoor fitness classes with heat/weather threshold, hydration caveat, modification/cancel rule, and receipt.", "problem": "Agents need weather and heat receipts before running, modifying, or canceling outdoor fitness sessions.", "receipts": ["class_ref", "weather_status", "heat_risk_status", "decision"]},
    {"id": "gym.member_checkin_access_entitlement_packet", "name": "Gym Member Check-In Access Entitlement Packet", "cat": "security_compliance", "score": 49, "sources": ["stripe.subscriptions", "square.customers_api", "nist.privacy_framework"], "one": "Validate gym check-ins with membership entitlement, access time, customer identity, privacy scope, and receipt.", "problem": "Agents need entitlement and privacy receipts before granting gym access or overriding entry failures.", "receipts": ["member_ref", "membership_ref", "access_status", "privacy_scope", "decision"]},
    {"id": "gym.locker_room_privacy_lost_found_packet", "name": "Gym Locker Room Privacy Lost Found Packet", "cat": "context_verification", "score": 48, "sources": ["nist.privacy_framework", "cdc.hygiene_basics", "twilio.messaging_compliance"], "one": "Handle locker-room privacy and lost-found items with item class, hygiene caveat, owner contact consent, and custody receipt.", "problem": "Agents need privacy and custody receipts before messaging members or releasing locker-room property.", "receipts": ["member_ref", "item_ref", "custody_status", "contact_consent_status", "decision"]},
    {"id": "gym.pool_sauna_aquatics_safety_packet", "name": "Gym Pool Sauna Aquatics Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.healthy_swimming", "ada.title_iii", "osha.heat"], "one": "Review gym aquatic and sauna operations with water/sanitation caveat, heat exposure, accessibility, closure threshold, and receipt.", "problem": "Agents need aquatics and heat-safety receipts before opening pools, hot tubs, steam rooms, or saunas.", "receipts": ["facility_ref", "aquatics_ref", "sanitation_status", "heat_status", "decision"]},
    {"id": "gym.child_watch_minor_guardian_packet", "name": "Gym Child Watch Minor Guardian Packet", "cat": "human_approval_review", "score": 50, "sources": ["ftc.coppa_rule", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Review gym child-watch check-ins with minor profile, guardian authorization, messaging consent, pickup rule, and receipt.", "problem": "Agents need guardian and privacy receipts before processing minor child-watch data or release decisions.", "receipts": ["minor_ref", "guardian_ref", "checkin_status", "pickup_authorization_status", "decision"]},
    {"id": "gym.facility_capacity_classroom_packet", "name": "Gym Facility Capacity Classroom Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nfpa.life_safety_code", "square.bookings_api", "ada.title_iii"], "one": "Set room capacity for classes with booking count, egress/accessibility caveat, room status, and hold/release receipt.", "problem": "Agents need capacity receipts before opening class inventory or changing studio-room assignments.", "receipts": ["facility_ref", "room_ref", "booking_count_status", "capacity_status", "decision"]},
    {"id": "membership.pause_cancel_refund_packet", "name": "Fitness Membership Pause Cancel Refund Packet", "cat": "finance_accounting", "score": 50, "sources": ["ftc.negative_option_rule", "stripe.subscriptions", "stripe.refunds"], "one": "Process membership pause, cancellation, and refunds with recurring billing status, policy, customer notice, and receipt.", "problem": "Agents need negative-option and refund receipts before changing recurring fitness memberships.", "receipts": ["member_ref", "subscription_ref", "cancel_or_pause_status", "refund_status", "decision"]},
    {"id": "membership.intro_offer_trial_disclosure_packet", "name": "Fitness Membership Intro Offer Trial Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.negative_option_rule", "ftc.junk_fees_rule", "stripe.checkout"], "one": "Review intro offers and trials with price, fees, renewal date, cancellation path, checkout text, and receipt.", "problem": "Agents need trial and fee disclosure receipts before launching membership offers or checkout flows.", "receipts": ["offer_ref", "checkout_ref", "fee_disclosure_status", "renewal_disclosure_status", "decision"]},
    {"id": "membership.contract_waiver_acknowledgement_packet", "name": "Fitness Membership Contract Waiver Acknowledgement Packet", "cat": "legal_ops", "score": 48, "sources": ["square.customers_api", "nist.privacy_framework", "health.physical_activity_guidelines"], "one": "Capture membership contract and waiver acknowledgement with member profile, activity caveat, data scope, and receipt.", "problem": "Agents need acknowledgement and privacy receipts before activating memberships or class access.", "receipts": ["member_ref", "contract_ref", "acknowledgement_status", "data_scope", "decision"]},
    {"id": "membership.chargeback_dispute_packet", "name": "Fitness Membership Chargeback Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.disputes", "square.disputes_api", "pci.dss_standards"], "one": "Resolve membership payment disputes with subscription/order evidence, check-in history, refund state, card-data boundary, and receipt.", "problem": "Agents need payment and evidence receipts before contesting fitness membership disputes.", "receipts": ["member_ref", "payment_ref", "evidence_status", "dispute_status", "decision"]},
    {"id": "membership.tax_receipt_revenue_closeout_packet", "name": "Fitness Membership Tax Receipt Revenue Closeout Packet", "cat": "finance_accounting", "score": 48, "sources": ["irs.publication_583", "irs.form_1099_k", "square.orders"], "one": "Close fitness revenue periods with orders, payment channels, taxes/fees, 1099-K caveat, refunds, and receipt.", "problem": "Agents need sales and tax-reporting receipts before summarizing gym revenue or closing books.", "receipts": ["period_ref", "order_total_status", "tax_reporting_caveat", "refund_status", "decision"]},
    {"id": "classbooking.schedule_waitlist_packet", "name": "Fitness Class Schedule Waitlist Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Manage class bookings and waitlists with schedule, roster, capacity, message consent, privacy scope, and receipt.", "problem": "Agents need booking and consent receipts before moving members from waitlists or changing class schedules.", "receipts": ["class_ref", "member_ref", "waitlist_status", "notification_status", "decision"]},
    {"id": "classbooking.attendance_no_show_late_cancel_packet", "name": "Fitness Class Attendance No-Show Late Cancel Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.bookings_api", "ftc.junk_fees_rule", "stripe.refunds"], "one": "Handle class attendance, no-shows, and late cancellations with booking evidence, fee/refund policy, and customer notice receipt.", "problem": "Agents need attendance and fee receipts before charging no-show fees or granting credits.", "receipts": ["class_ref", "booking_ref", "attendance_status", "fee_or_refund_status", "decision"]},
    {"id": "classbooking.instructor_substitute_credential_packet", "name": "Fitness Class Instructor Substitute Credential Packet", "cat": "human_approval_review", "score": 48, "sources": ["health.physical_activity_guidelines", "square.bookings_api", "nist.privacy_framework"], "one": "Approve substitute instructors with class type, role/credential source, member notice, schedule change, and reviewer receipt.", "problem": "Agents need instructor and schedule receipts before changing class staffing or notifying attendees.", "receipts": ["class_ref", "instructor_ref", "credential_status", "notice_status", "decision"]},
    {"id": "classbooking.intensity_readiness_modification_packet", "name": "Fitness Class Intensity Readiness Modification Packet", "cat": "healthcare_admin", "score": 49, "sources": ["health.physical_activity_guidelines", "cdc.physical_activity", "nist.privacy_framework"], "one": "Review class intensity and modifications with member readiness caveat, privacy scope, instructor note, and receipt.", "problem": "Agents need readiness and modification receipts before personalizing class intensity or storing health-adjacent notes.", "receipts": ["class_ref", "member_ref", "readiness_caveat", "privacy_scope", "decision"]},
    {"id": "classbooking.media_testimonial_release_packet", "name": "Fitness Class Media Testimonial Release Packet", "cat": "legal_ops", "score": 48, "sources": ["ftc.consumer_reviews_rule", "ftc.endorsements", "nist.privacy_framework"], "one": "Review class photos, testimonials, and transformation stories with release, incentive status, privacy scope, and approval receipt.", "problem": "Agents need media and testimonial receipts before publishing member content or reviews.", "receipts": ["member_ref", "media_ref", "release_status", "testimonial_review_status", "decision"]},
    {"id": "personaltraining.intake_goal_contraindication_packet", "name": "Personal Training Intake Goal Contraindication Packet", "cat": "healthcare_admin", "score": 50, "sources": ["health.physical_activity_guidelines", "cdc.physical_activity", "nist.privacy_framework"], "one": "Collect personal training intake with goals, limitations, contraindication caveat, privacy scope, and trainer review receipt.", "problem": "Agents need intake and privacy receipts before creating personal training plans or storing health-adjacent goals.", "receipts": ["client_ref", "trainer_ref", "goal_status", "contraindication_caveat", "decision"]},
    {"id": "personaltraining.progress_plan_packet", "name": "Personal Training Progress Plan Packet", "cat": "context_verification", "score": 49, "sources": ["health.physical_activity_guidelines", "square.bookings_api", "nist.privacy_framework"], "one": "Update personal training plans with goals, sessions, progress evidence, privacy scope, modification, and receipt.", "problem": "Agents need plan and progress receipts before changing client programming or reporting outcomes.", "receipts": ["client_ref", "trainer_ref", "plan_ref", "progress_status", "decision"]},
    {"id": "personaltraining.client_messaging_consent_packet", "name": "Personal Training Client Messaging Consent Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "nist.privacy_framework", "ftc.endorsements"], "one": "Manage trainer-client messaging with consent, content type, testimonial/endorsement caveat, opt-out path, and receipt.", "problem": "Agents need messaging and consent receipts before sending coaching reminders or requesting testimonials.", "receipts": ["client_ref", "trainer_ref", "message_consent_status", "opt_out_status", "decision"]},
    {"id": "personaltraining.injury_incident_referral_packet", "name": "Personal Training Injury Incident Referral Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.emergency_preparedness", "cdc.physical_activity", "nist.privacy_framework"], "one": "Document personal training injuries with session, incident type, response/referral caveat, privacy scope, and reviewer receipt.", "problem": "Agents need incident and referral receipts before closing training injury reports or changing plans.", "receipts": ["client_ref", "session_ref", "incident_status", "referral_caveat", "decision"]},
    {"id": "wellnessevents.health_claim_supplement_review_packet", "name": "Wellness Event Health Claim Supplement Review Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.health_products_compliance", "fda.dietary_supplements", "ftc.endorsements"], "one": "Review wellness event health, supplement, and transformation claims with substantiation caveat, endorsement status, and receipt.", "problem": "Agents need health-claim and supplement receipts before publishing wellness event copy or vendor promotions.", "receipts": ["event_ref", "claim_ref", "supplement_caveat", "endorsement_status", "decision"]},
]

QUARANTINE = [
    {"item": "Fitness studio facility, equipment, cleaning, incident, heat, weather, pool, sauna, or emergency action completed without facility, equipment, source, safety, hygiene, accessibility, incident, and reviewer receipts", "url": URLS["osha.slips_trips_falls"], "reason": "Fitness facilities combine public-accommodation, equipment, cleaning, pool/sauna, heat, weather, and incident safety risks.", "risk": "unsafe", "safe_alternative": "Use facility accessibility/layout, equipment safety/maintenance, cleaning/disinfection, emergency incident, heat/hydration, aquatics, and capacity packets."},
    {"item": "Gym access, child-watch, locker-room, lost-found, check-in, guardian, or member identity action completed without entitlement, guardian authorization, privacy, custody, communication, and release receipts", "url": URLS["nist.privacy_framework"], "reason": "Gym operations expose member identity, location, child/minor, locker-room, lost-property, access, and contact data.", "risk": "privacy", "safe_alternative": "Use member check-in entitlement, locker-room privacy/lost-found, child-watch guardian, and capacity packets."},
    {"item": "Fitness membership trial, intro offer, pause, cancel, refund, contract, waiver, chargeback, dispute, or revenue closeout action completed without recurring-billing disclosure, fee, consent, refund, evidence, payment boundary, and tax receipts", "url": URLS["ftc.negative_option_rule"], "reason": "Fitness memberships commonly involve recurring billing, cancellation friction, fee disputes, waivers, and payment reporting.", "risk": "privacy", "safe_alternative": "Use membership pause/cancel/refund, intro offer disclosure, contract acknowledgement, chargeback dispute, and revenue closeout packets."},
    {"item": "Class booking, waitlist, no-show fee, late cancel, substitute instructor, intensity modification, media release, testimonial, or transformation story action completed without schedule, consent, fee/refund, credential, readiness, privacy, and review receipts", "url": URLS["ftc.consumer_reviews_rule"], "reason": "Class workflows can mishandle capacity, fees, substitutions, health-adjacent readiness, member media, and testimonial claims.", "risk": "privacy", "safe_alternative": "Use schedule/waitlist, attendance/no-show/late-cancel, instructor substitute, readiness modification, and media/testimonial release packets."},
    {"item": "Personal training or wellness event intake, goals, contraindication, progress, messaging, injury, referral, supplement, health claim, or endorsement action completed without client consent, privacy scope, claim substantiation, supplement caveat, incident, and reviewer receipts", "url": URLS["ftc.health_products_compliance"], "reason": "Training and wellness workflows can collect health-adjacent data, overclaim outcomes, mishandle supplements, or skip injury escalation.", "risk": "unsafe", "safe_alternative": "Use personal training intake, progress plan, client messaging consent, injury referral, and wellness health-claim supplement review packets."},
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
    marker = "## Batch 96 - Fitness studios, gyms, memberships, classes, personal training, and wellness events workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for ODPHP physical activity guidelines, CDC physical activity, hygiene, and healthy swimming, FDA dietary supplements, ADA/Access Board, NFPA, OSHA slips/trips/falls, materials handling, HazCom, emergency preparedness, heat, workplace violence, Ready.gov severe weather, FTC negative-option, fee, health-products, endorsement, review, and COPPA guidance, IRS records and 1099-K, Stripe subscriptions/checkout/refunds/disputes, Square bookings/customers/orders/disputes, Twilio, NIST, PCI, and CPSC recall contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["fitness facility safety and cleaning workflow", "gym access child-watch and aquatics workflow", "fitness membership billing cancellation workflow", "class booking attendance and readiness workflow", "personal training intake progress and incident workflow", "wellness event health-claim review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["fitness equipment inspection endpoint", "gym member check-in endpoint", "membership cancellation endpoint", "class waitlist endpoint", "training intake endpoint", "wellness claim review endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["fitness cleaning schedule worker", "gym access entitlement worker", "membership dispute reconciliation worker", "class waitlist notification worker", "personal training incident review worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["fitness safety reviewer", "membership disclosure reviewer", "class readiness reviewer", "training incident reviewer", "wellness health-claim reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["fitness equipment inspection MCP tool", "gym access entitlement MCP tool", "membership cancellation MCP tool", "class waitlist MCP tool", "wellness claim review MCP tool"])
    write_json(ROOT / "catalog" / "fitness-studios-gyms-memberships-classes-personal-training-wellness-events-patterns.json", {"schema": "common-capability-actions.fitness_studios_gyms_memberships_classes_personal_training_wellness_events_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "fitness-studios-gyms-memberships-classes-personal-training-wellness-events-worker-actions.md").write_text(f"""# Fitness Studios, Gyms, Memberships, Classes, Personal Training, And Wellness Events Worker Actions

Batch 96 completed: `{NOW}`

This slice adds fitness studio accessibility/layout, equipment safety and
maintenance, cleaning/disinfection schedules, emergency incident response,
heat/hydration for outdoor classes, gym member check-in entitlements,
locker-room privacy and lost-found, pool/sauna/aquatics safety, child-watch
minor/guardian check-in, room capacity, membership pause/cancel/refund,
intro-offer trial disclosures, contract/waiver acknowledgements, chargeback
disputes, revenue closeout, class schedule/waitlist, attendance/no-show/late
cancel, instructor substitute credentials, intensity/readiness modifications,
media/testimonial release, personal training intake, progress plans, client
messaging consent, injury incident referral, and wellness event health-claim and
supplement review.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Fitness facilities need accessibility, equipment, recall, cleaning,
  disinfectant, emergency, incident, heat, weather, pool/sauna, capacity, and
  safety receipts.
- Gym and membership workflows need entitlement, check-in, guardian, privacy,
  recurring billing, cancellation, refund, fee, waiver, chargeback, and revenue
  receipts.
- Class and personal training workflows need schedule, waitlist, attendance,
  instructor, readiness, goal, progress, injury, referral, messaging consent,
  and privacy receipts.
- Wellness event workflows need health-claim, supplement, endorsement,
  testimonial, substantiation, member media, and reviewer receipts.

## Honest Gaps

- No package was installed and no ODPHP, CDC, FDA, ADA, Access Board, NFPA,
  OSHA, Ready.gov, FTC, IRS, Stripe, Square, Twilio, NIST, PCI, CPSC, cloud
  resource, paid API, secret, browser, container, fitness studio, gym access
  system, booking system, personal training system, membership billing system,
  pool/aquatics system, payment processor, messaging system, or production
  wellness system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any fitness, gym, membership, booking,
  class, training, wellness, payment, messaging, cleaning, pool, or incident
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "fitness-studios-gyms-memberships-classes-personal-training-wellness-events.md"
    marker = "## Batch 96 Expansion"
    text = path.read_text() if path.exists() else "# Fitness Studios / Gyms / Memberships / Classes / Personal Training / Wellness Events Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Fitness studios: layout/accessibility, equipment safety, cleaning,
  disinfection, incident response, heat/weather, aquatics, and room capacity.
- Gyms and memberships: check-in entitlements, child-watch, locker-room privacy,
  recurring billing, cancellations, refunds, waivers, disputes, and revenue
  closeout.
- Classes and personal training: bookings, waitlists, attendance, no-shows,
  substitutes, readiness, progress plans, injury referrals, and messaging
  consent.
- Wellness events: health-claim, supplement, endorsement, testimonial, media,
  substantiation, and reviewer receipts.

Representative Batch 96 action IDs:

{action_ids}

Primary Batch 96 report:

```text
/home/username/code_projects/common-capability-actions/reports/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 96 added fitness studios, gyms, memberships, classes, personal training,
and wellness events workflow actions. High-fit additions include accessibility
layouts, equipment safety/maintenance, cleaning/disinfection, emergency incident
response, heat/hydration for outdoor classes, member check-in entitlements,
locker-room privacy/lost-found, aquatics/pool/sauna safety, child-watch
guardian check-in, facility capacity, membership pause/cancel/refund, trial
disclosures, waiver acknowledgements, chargeback disputes, revenue closeout,
class waitlists, no-show/late-cancel handling, instructor substitution,
readiness modifications, media/testimonial releases, personal training intake,
progress plans, client messaging consent, injury referral, and wellness event
health-claim/supplement review.

Strategic finding:

Teleon should treat fitness operations as safety, access, recurring billing,
privacy, health-claim, scheduling, incident, consent, and payment-boundary work.
Agents need member, trainer, class, facility, equipment, booking, subscription,
payment, incident, waiver, guardian, consent, and source receipts before
granting access, changing memberships, collecting health-adjacent notes,
running classes, publishing claims, refunding, or closing incidents.

No packages were installed. No ODPHP, CDC, FDA, ADA, Access Board, NFPA, OSHA,
Ready.gov, FTC, IRS, Stripe, Square, Twilio, NIST, PCI, CPSC, cloud, paid API,
secret, browser, container, fitness studio, gym access system, booking system,
personal training system, membership billing system, pool/aquatics system,
payment processor, messaging system, or production wellness system was used by
this batch.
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
        "ODPHP physical activity guidelines, CDC physical activity, hygiene, and healthy swimming, FDA dietary supplements, ADA/Access Board, NFPA, OSHA safety, Ready.gov severe weather, FTC recurring billing/fees/health claims/endorsements/reviews/COPPA, IRS records/1099-K, Stripe, Square, Twilio, NIST, PCI, and CPSC sources",
        "Fitness studio and gym workflows covering accessibility, equipment maintenance, cleaning/disinfection, emergency incidents, heat/weather, access entitlements, locker-room privacy, aquatics, child-watch, and capacity",
        "Membership, class, personal training, and wellness event workflows covering recurring billing, cancellations/refunds, trial disclosures, waivers, disputes, waitlists, no-shows, substitutes, readiness, media releases, intake/progress, injury referral, messaging consent, and health-claim supplement review",
    ]
    state["batch_96"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_96"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 96 - Fitness studios, gyms, memberships, classes, personal training, and wellness events workflows"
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
- Added `catalog/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-worker-actions.md`.
- Added `use-cases/fitness-studios-gyms-memberships-classes-personal-training-wellness-events.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Fitness facilities need accessibility, equipment, recall, cleaning,
  disinfectant, emergency, incident, heat, weather, pool/sauna, capacity, and
  safety receipts.
- Gym and membership workflows need entitlement, check-in, guardian, privacy,
  recurring billing, cancellation, refund, fee, waiver, chargeback, and revenue
  receipts.
- Class and personal training workflows need schedule, waitlist, attendance,
  instructor, readiness, goal, progress, injury, referral, messaging consent,
  and privacy receipts.
- Wellness event workflows need health-claim, supplement, endorsement,
  testimonial, substantiation, member media, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ODPHP, CDC, FDA, ADA, Access Board, NFPA, OSHA, Ready.gov, FTC, IRS,
  Stripe, Square, Twilio, NIST, PCI, CPSC, cloud resource, paid API, secret,
  browser, container, fitness studio, gym access system, booking system,
  personal training system, membership billing system, pool/aquatics system,
  payment processor, messaging system, or production wellness system was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 96" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 96

Completed fitness studios, gyms, memberships, classes, personal training, and
wellness events workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-worker-actions.md
```

New high-fit fitness, gym, membership, class, training, and wellness candidates:

- `fitnessstudio.facility_accessibility_layout_packet`
- `fitnessstudio.equipment_safety_maintenance_packet`
- `fitnessstudio.cleaning_disinfection_schedule_packet`
- `fitnessstudio.emergency_incident_response_packet`
- `gym.member_checkin_access_entitlement_packet`
- `gym.pool_sauna_aquatics_safety_packet`
- `gym.child_watch_minor_guardian_packet`
- `membership.pause_cancel_refund_packet`
- `membership.intro_offer_trial_disclosure_packet`
- `classbooking.schedule_waitlist_packet`
- `classbooking.attendance_no_show_late_cancel_packet`
- `classbooking.intensity_readiness_modification_packet`
- `personaltraining.intake_goal_contraindication_packet`
- `personaltraining.injury_incident_referral_packet`
- `wellnessevents.health_claim_supplement_review_packet`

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
