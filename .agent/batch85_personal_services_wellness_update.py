#!/usr/bin/env python3
"""Append Batch 85 personal services, wellness, salon, fitness, coaching, and class actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T06:20:23Z"
BATCH = 85
SLICE = "personal services, wellness providers, salons, fitness, coaching, classes, and appointment-based local service workflows"
NEXT_SLICE = "childcare, camps, youth programs, tutoring centers, after-school programs, and family-service workflows"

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
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointment, booking, team member, service, and availability workflows."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles, contact data, and merchant customer records."),
    ("square.loyalty_api", "Square Loyalty API", "https://developer.squareup.com/reference/square/loyalty-api", "Square", "Official Square API context for loyalty accounts, programs, points, and rewards."),
    ("square.gift_cards_api", "Square Gift Cards API", "https://developer.squareup.com/reference/square/gift-cards-api", "Square", "Official Square API context for gift card creation, activities, balances, and redemption evidence."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, tenders, taxes, discounts, and fulfillment-adjacent order records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for catalog objects, items, variations, modifiers, taxes, discounts, and pricing data."),
    ("calendly.api", "Calendly Developer API", "https://developer.calendly.com/", "Calendly", "Official Calendly developer context for scheduling, event types, invitees, and booking automation."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing, subscriptions, and membership billing schedules."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, hosted invoice pages, payment collection, and invoice lifecycle."),
    ("stripe.terminal", "Stripe Terminal", "https://docs.stripe.com/terminal", "Stripe", "Official Stripe context for in-person point-of-sale payments, readers, and Terminal integrations."),
    ("google.calendar.events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google", "Official Google Calendar API context for appointments, classes, invitees, times, recurrence, and event state."),
    ("google.drive_files", "Google Drive API Files", "https://developers.google.com/drive/api/reference/rest/v3/files", "Google", "Official Google Drive API context for files, metadata, permissions-adjacent file operations, and document storage."),
    ("google.drive_changes", "Google Drive API Changes", "https://developers.google.com/drive/api/reference/rest/v3/changes", "Google", "Official Google Drive API context for change tracking and document update detection."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant messaging, sender registration, opt-in, and messaging policy concepts."),
    ("mailchimp.members", "Mailchimp Marketing API List Members", "https://mailchimp.com/developer/marketing/api/list-members/", "Mailchimp", "Official Mailchimp context for audience members, subscription status, and marketing consent-like contact records."),
    ("schema.event", "Schema.org Event", "https://schema.org/Event", "Schema.org", "Official Schema.org vocabulary context for events, class sessions, times, locations, offers, and attendance metadata."),
    ("schema.member_program", "Schema.org MemberProgram", "https://schema.org/MemberProgram", "Schema.org", "Official Schema.org vocabulary context for membership program structure and benefits."),
    ("schema.reservation", "Schema.org Reservation", "https://schema.org/Reservation", "Schema.org", "Official Schema.org vocabulary context for bookings and reservation records."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising, claims, disclosures, and consumer-facing offers."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance context for endorsements, reviews, testimonials, and disclosure practices."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for negative-option programs, subscriptions, recurring billing, disclosures, and cancellation practices."),
    ("ftc.health_products_compliance", "FTC Health Products Compliance Guidance", "https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance", "U.S. Federal Trade Commission", "Official FTC business guidance context for health-product advertising claims, substantiation, and disclosures."),
    ("fda.cosmetics_us_law", "FDA Cosmetics Under U.S. Law", "https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law", "FDA", "Official FDA context for cosmetics, labeling, safety responsibilities, and U.S. cosmetics law."),
    ("fda.tattoos_permanent_makeup", "FDA Tattoos and Permanent Makeup Fact Sheet", "https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet", "FDA", "Official FDA context for tattoos, permanent makeup, pigments, infections, allergic reactions, and consumer safety information."),
    ("cdc.physical_activity_basics", "CDC Physical Activity Basics", "https://www.cdc.gov/physical-activity-basics/", "CDC", "Official CDC context for physical activity basics and public-health framing for activity guidance."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, safety data sheets, and chemical hazards."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations, commercial facilities, and Title III responsibilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("sba.licenses_permits", "SBA Apply for Licenses and Permits", "https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits", "U.S. Small Business Administration", "Official SBA business-guide context for federal, state, local, and industry-specific licenses and permits."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "U.S. Consumer Product Safety Commission", "Official CPSC context for consumer product recalls and recall notices."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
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
        "deterministic_first_path": str(spec.get("det", "collect_personal_services_wellness_salon_fitness_coaching_class_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_personal_services_wellness_salon_fitness_coaching_or_class_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "client_appointment_membership_class_service_or_payment_scope_recorded", "consent_safety_privacy_billing_or_service_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + client_booking_service_membership_class_package_payment_or_incident_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_personal_services_wellness_salon_fitness_coaching_class_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_personal_services_wellness_salon_fitness_coaching_or_class_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "book_charge_treat_publish_or_close_personal_services_action_without_source_scope_terms_consent_and_approval_receipts",
                "expose_client_health_payment_image_minor_or_sensitive_service_data_without_authorized_recipient_review",
                "treat_unreviewed_personal_services_wellness_salon_fitness_coaching_or_class_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "client_booking_service_membership_class_package_payment_or_incident_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "personalservices.client_intake_privacy_profile_packet", "name": "Client Intake Privacy Profile Packet", "cat": "context_verification", "score": 49, "sources": ["square.customers_api", "mailchimp.members", "nist.privacy_framework"], "one": "Collect personal-service client intake with profile, contact preferences, service history, sensitive-data scope, marketing consent, and retention receipt.", "problem": "Agents need privacy receipts before using client profiles, service notes, or marketing lists.", "receipts": ["client_ref", "profile_status", "contact_preference_status", "sensitive_data_scope", "decision"], "forbidden": ["create_or_use_client_profile_without_identity_contact_preference_sensitive_scope_marketing_consent_and_retention_receipts", "store_unneeded_health_or_body_service_notes", "reuse_service_notes_for_marketing_without consent"]},
    {"id": "personalservices.appointment_booking_reschedule_packet", "name": "Personal Service Appointment Booking Reschedule Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "calendly.api", "google.calendar.events", "schema.reservation"], "one": "Book or reschedule appointments with service, provider, location, duration, timezone, availability, client confirmation, and reminder status.", "problem": "Agents need booking receipts before changing provider calendars or sending reminders.", "receipts": ["booking_ref", "client_ref", "service_ref", "provider_ref", "decision"], "forbidden": ["book_or_reschedule_personal_service_without_service_provider_location_duration_timezone_availability_and_client_confirmation_receipts", "double_book_provider_or_room", "notify_unapproved_channel"]},
    {"id": "personalservices.deposit_cancellation_no_show_packet", "name": "Personal Service Deposit Cancellation No-Show Packet", "cat": "legal_ops", "score": 49, "sources": ["square.bookings_api", "stripe.terminal", "ftc.advertising_marketing_internet"], "one": "Review deposits, cancellation windows, no-show fees, payment authorization, reminders, exception reason, and refund/waiver decision.", "problem": "Agents need fee receipts before charging deposits, no-show fees, or waivers.", "receipts": ["booking_ref", "client_ref", "fee_terms_status", "authorization_status", "decision"], "forbidden": ["charge_deposit_cancellation_or_no_show_fee_without_terms_authorization_reminder_exception_and_approval_receipts", "hide_fee_or_cancellation_window", "store_card_details_outside_payment_processor"]},
    {"id": "personalservices.package_membership_billing_packet", "name": "Package Membership Billing Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.subscriptions", "ftc.negative_option_rule", "schema.member_program"], "one": "Validate packages and memberships with terms, sessions/credits, billing frequency, renewal, cancellation path, consent, access state, and receipt.", "problem": "Agents need package and recurring-billing receipts before selling memberships or granting access.", "receipts": ["client_ref", "membership_ref", "billing_terms_status", "consent_status", "decision"], "forbidden": ["activate_or_bill_membership_without_terms_credits_frequency_renewal_cancel_path_consent_and_access_receipts", "hide_auto_renewal_or_expiration", "grant_access_to_wrong_member"]},
    {"id": "personalservices.gift_card_package_redemption_packet", "name": "Gift Card Package Redemption Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.gift_cards_api", "square.orders", "pci.dss_standards"], "one": "Redeem gift cards and service packages with card/package reference, balance, service eligibility, order, partial use, fraud check, and receipt.", "problem": "Agents need balance receipts before redeeming packages, gift cards, or service credits.", "receipts": ["client_ref", "gift_card_or_package_ref", "order_ref", "balance_status", "decision"], "forbidden": ["redeem_or_adjust_package_or_gift_card_without_reference_balance_service_eligibility_order_and_fraud_receipts", "expose_full_card_or_secret", "allow_duplicate_or_wrong_client_redemption"]},
    {"id": "personalservices.waitlist_fill_notification_packet", "name": "Waitlist Fill Notification Packet", "cat": "notification_alerting", "score": 47, "sources": ["square.bookings_api", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Fill cancellations from waitlists with service/class, client order, availability, contact consent, expiration, acceptance, and audit receipt.", "problem": "Agents need waitlist receipts before notifying clients or promoting a slot.", "receipts": ["waitlist_ref", "client_ref", "slot_ref", "contact_consent_status", "decision"], "forbidden": ["notify_or_assign_waitlist_slot_without_order_availability_contact_consent_expiration_acceptance_and_receipts", "skip_waitlist_priority_without_review", "send_to_unapproved_channel"]},
    {"id": "personalservices.minor_guardian_consent_packet", "name": "Minor Guardian Consent Packet", "cat": "security_compliance", "score": 50, "sources": ["square.customers_api", "nist.privacy_framework", "ada.title_iii"], "one": "Validate services for minors with client age flag, guardian identity, consent, service scope, emergency contact, accessibility/accommodation note, and approval.", "problem": "Agents need guardian receipts before booking or delivering minor-facing services.", "receipts": ["client_ref", "guardian_ref", "consent_status", "service_scope_status", "decision"], "forbidden": ["book_or_deliver_minor_service_without_guardian_identity_consent_service_scope_emergency_contact_and_review_receipts", "expose_minor_data_without_authorized_scope", "ignore_accommodation_or_safety_note"]},
    {"id": "personalservices.photo_media_release_packet", "name": "Photo Media Release Packet", "cat": "security_compliance", "score": 49, "sources": ["ftc.endorsements", "nist.privacy_framework", "google.drive_files"], "one": "Approve before/after photos and testimonials with client release, use scope, platform, edits, disclosure, retention, revocation route, and publication receipt.", "problem": "Agents need media-release receipts before posting client images, testimonials, or transformations.", "receipts": ["client_ref", "media_ref", "release_status", "usage_scope_status", "decision"], "forbidden": ["publish_or_reuse_client_photo_testimonial_without_release_scope_platform_edit_disclosure_and_retention_receipts", "publish_minor_or_sensitive_image_without_guardian_review", "hide_paid_or_incentivized_testimonial"]},
    {"id": "personalservices.incident_injury_report_packet", "name": "Incident Injury Report Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.recordkeeping", "osha.slips_trips_falls", "nist.privacy_framework"], "one": "Record service incidents with client/staff, location, activity, injury/near-miss, first aid/escalation, witness, privacy scope, and follow-up.", "problem": "Agents need incident receipts before closing safety events or notifying stakeholders.", "receipts": ["incident_ref", "location_ref", "client_or_staff_ref", "follow_up_status", "decision"], "forbidden": ["close_incident_without_person_location_activity_injury_response_witness_privacy_and_follow_up_receipts", "hide_reportable_or_repeat_hazard", "share_sensitive_incident_data_beyond_scope"]},
    {"id": "personalservices.client_notes_retention_packet", "name": "Client Notes Retention Packet", "cat": "context_verification", "score": 48, "sources": ["nist.privacy_framework", "square.customers_api", "google.drive_changes"], "one": "Manage client notes with service purpose, sensitive fields, retention policy, authorized staff, change history, redaction, export/delete route, and receipt.", "problem": "Agents need retention receipts before storing, updating, exporting, or deleting personal-service notes.", "receipts": ["client_ref", "note_set_ref", "retention_status", "authorized_staff_status", "decision"], "forbidden": ["store_update_export_or_delete_client_notes_without_purpose_sensitivity_retention_access_change_and_redaction_receipts", "leave_sensitive_notes_in_uncontrolled_documents", "delete_notes_against_policy_or_hold"]},
    {"id": "salon.cosmetic_product_label_safety_packet", "name": "Cosmetic Product Label Safety Packet", "cat": "data_validation", "score": 48, "sources": ["fda.cosmetics_us_law", "square.catalog"], "one": "Screen cosmetic products with product, label/ingredient source, intended use, warnings, lot/batch, retail/service use, and client notice.", "problem": "Agents need product-label receipts before using or selling cosmetics in services.", "receipts": ["product_ref", "label_status", "lot_or_batch_ref", "warning_status", "decision"], "forbidden": ["use_or_sell_cosmetic_without_product_label_ingredient_warning_lot_use_scope_and_notice_receipts", "make_unsubstantiated_treatment_claim", "hide_known_adverse_or_recall_issue"]},
    {"id": "salon.sanitation_tool_disinfection_packet", "name": "Sanitation Tool Disinfection Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.hazcom", "osha.ppe", "sba.licenses_permits"], "one": "Track sanitation with tool/station, disinfectant/SDS, contact time, PPE, staff, service window, exception, and closeout receipt.", "problem": "Agents need sanitation receipts before marking salon stations or tools ready.", "receipts": ["station_ref", "tool_ref", "disinfectant_status", "ppe_status", "decision"], "forbidden": ["mark_tool_or_station_ready_without_tool_disinfectant_sds_contact_time_ppe_staff_and_exception_receipts", "reuse_single_use_or_untracked_tool", "hide_lapsed_sanitation_log"]},
    {"id": "salon.chemical_patch_test_contraindication_packet", "name": "Chemical Patch Test Contraindication Packet", "cat": "human_approval_review", "score": 48, "sources": ["fda.cosmetics_us_law", "osha.hazcom", "nist.privacy_framework"], "one": "Review chemical services with product, client history, patch/test note, contraindication, SDS/warning, waiver caveat, and proceed/decline decision.", "problem": "Agents need contraindication receipts before hair, skin, nail, or chemical services.", "receipts": ["client_ref", "service_ref", "product_ref", "contraindication_status", "decision"], "forbidden": ["proceed_with_chemical_service_without_product_client_history_patch_or_warning_contraindication_and_review_receipts", "claim_medical_safety", "ignore_adverse_reaction_history"]},
    {"id": "salon.license_roster_renewal_packet", "name": "Salon License Roster Renewal Packet", "cat": "data_validation", "score": 48, "sources": ["sba.licenses_permits", "square.bookings_api"], "one": "Maintain provider licenses with role, license/jurisdiction, expiration, allowed services, continuing-education caveat, renewal owner, and scheduling gate.", "problem": "Agents need license-roster receipts before assigning regulated personal-service work.", "receipts": ["provider_ref", "license_ref", "jurisdiction", "expiration_status", "decision"], "forbidden": ["schedule_or_advertise_regulated_service_without_provider_license_jurisdiction_expiration_allowed_service_and_review_receipts", "hide_lapsed_or_wrong_jurisdiction_license", "treat_internal_profile_as_license_verification"]},
    {"id": "salon.tattoo_permanent_makeup_consent_packet", "name": "Tattoo Permanent Makeup Consent Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.tattoos_permanent_makeup", "nist.privacy_framework", "sba.licenses_permits"], "one": "Prepare tattoo/permanent-makeup consent with service area, pigment/source, infection/allergy warning, age/ID, aftercare, permit caveat, and approval.", "problem": "Agents need consent and safety receipts before body-art or permanent-makeup workflows.", "receipts": ["client_ref", "service_ref", "pigment_ref", "consent_status", "decision"], "forbidden": ["perform_or_schedule_tattoo_permanent_makeup_without_service_area_pigment_warning_age_id_aftercare_permit_and_consent_receipts", "hide_infection_or_allergy_warning", "serve_minor_without_guardian_or_jurisdiction_review"]},
    {"id": "fitness.class_capacity_attendance_packet", "name": "Fitness Class Capacity Attendance Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["square.bookings_api", "schema.event", "ada.title_iii"], "one": "Manage classes with event, instructor, capacity, waitlist, attendance, accessibility/accommodation note, cancellation rule, and closeout receipt.", "problem": "Agents need class-capacity receipts before admitting, waitlisting, or closing attendance.", "receipts": ["class_ref", "instructor_ref", "capacity_status", "attendance_status", "decision"], "forbidden": ["admit_or_close_class_without_event_instructor_capacity_attendance_accessibility_and_cancellation_receipts", "exceed_capacity_or_ignore_waitlist", "hide_accommodation_request"]},
    {"id": "fitness.member_waiver_readiness_packet", "name": "Fitness Member Waiver Readiness Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.privacy_framework", "cdc.physical_activity_basics", "square.customers_api"], "one": "Validate fitness participation readiness with member profile, waiver/acknowledgement, emergency contact, limitations note, accommodation caveat, and approval.", "problem": "Agents need readiness receipts before onboarding members or enabling class participation.", "receipts": ["member_ref", "waiver_ref", "emergency_contact_status", "readiness_status", "decision"], "forbidden": ["enable_fitness_participation_without_profile_waiver_emergency_contact_limitations_accommodation_and_review_receipts", "give_medical_clearance_or_diagnosis", "hide_safety_limitation_note"]},
    {"id": "fitness.personal_training_plan_progress_packet", "name": "Personal Training Plan Progress Packet", "cat": "context_verification", "score": 48, "sources": ["cdc.physical_activity_basics", "google.calendar.events", "nist.privacy_framework"], "one": "Track training plans with goals, sessions, exercises, progress notes, limitations, review cadence, privacy scope, and client acknowledgement.", "problem": "Agents need plan receipts before changing workouts or reporting progress.", "receipts": ["client_ref", "plan_ref", "session_ref", "progress_status", "decision"], "forbidden": ["change_or_report_training_plan_without_goal_session_exercise_progress_limitations_review_and_privacy_receipts", "make_medical_or_weight_loss_guarantee", "share_progress_without_client_scope"]},
    {"id": "fitness.equipment_room_safety_inspection_packet", "name": "Fitness Equipment Room Safety Inspection Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.slips_trips_falls", "cpsc.recalls", "ada.title_iii"], "one": "Inspect fitness rooms with equipment, layout, trip hazards, recalls, accessibility route, maintenance issue, owner, and closure receipt.", "problem": "Agents need room and equipment receipts before opening spaces or closing maintenance tasks.", "receipts": ["room_ref", "equipment_ref", "hazard_status", "maintenance_status", "decision"], "forbidden": ["open_or_close_fitness_room_without_equipment_layout_trip_hazard_recall_accessibility_and_maintenance_receipts", "hide_broken_or_recalled_equipment", "block_accessible_route"]},
    {"id": "fitness.subscription_pause_cancel_packet", "name": "Fitness Subscription Pause Cancel Packet", "cat": "finance_accounting", "score": 49, "sources": ["ftc.negative_option_rule", "stripe.subscriptions", "twilio.messaging_compliance"], "one": "Process subscription pause/cancel requests with member, plan, terms, effective date, confirmation, retention offer consent, and billing adjustment receipt.", "problem": "Agents need cancellation receipts before changing fitness memberships or billing.", "receipts": ["member_ref", "subscription_ref", "cancel_or_pause_request_ref", "confirmation_status", "decision"], "forbidden": ["pause_cancel_or_retain_subscription_without_member_plan_terms_effective_date_confirmation_consent_and_billing_receipts", "delay_cancellation_with_unapproved_friction", "send_retention_offer_without_contact_consent"]},
    {"id": "wellness.health_claim_advertising_review_packet", "name": "Health Claim Advertising Review Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.health_products_compliance", "ftc.advertising_marketing_internet", "ftc.endorsements"], "one": "Review wellness claims with service/product, claim, substantiation, disclosure, testimonial context, limitations, approval, and publication receipt.", "problem": "Agents need claim-substantiation receipts before publishing wellness marketing.", "receipts": ["campaign_ref", "claim_ref", "substantiation_status", "disclosure_status", "decision"], "forbidden": ["publish_wellness_claim_without_claim_source_substantiation_disclosure_testimonial_context_limitations_and_approval_receipts", "promise_cure_or_guaranteed_result_without_authority", "hide_material_connection_or_limitation"]},
    {"id": "wellness.treatment_consent_contraindication_packet", "name": "Wellness Treatment Consent Contraindication Packet", "cat": "human_approval_review", "score": 49, "sources": ["nist.privacy_framework", "ftc.health_products_compliance", "fda.cosmetics_us_law"], "one": "Review wellness services with client intake, treatment scope, contraindications, product/device caveat, consent, referral/escalation path, and closeout.", "problem": "Agents need consent and contraindication receipts before treatment-like wellness services.", "receipts": ["client_ref", "service_ref", "intake_ref", "contraindication_status", "decision"], "forbidden": ["perform_or_close_wellness_treatment_without_intake_scope_contraindication_product_caveat_consent_and_referral_receipts", "diagnose_or_treat_medical_condition", "ignore_adverse_reaction_or_referral_signal"]},
    {"id": "coaching.goal_session_progress_packet", "name": "Coaching Goal Session Progress Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["square.bookings_api", "google.calendar.events", "nist.privacy_framework"], "one": "Manage coaching sessions with client goals, session plan, notes, assignments, boundaries, next step, privacy scope, and acknowledgement.", "problem": "Agents need session receipts before sending coaching plans, reminders, or progress summaries.", "receipts": ["client_ref", "session_ref", "goal_ref", "next_step_status", "decision"], "forbidden": ["send_or_update_coaching_plan_without_goal_session_notes_assignment_boundary_next_step_and_privacy_receipts", "present_coaching_as_medical_legal_or_financial_advice_without_scope", "share_session_notes_without_authorization"]},
    {"id": "coaching.program_outcome_claim_review_packet", "name": "Coaching Program Outcome Claim Review Packet", "cat": "legal_ops", "score": 48, "sources": ["ftc.advertising_marketing_internet", "ftc.endorsements", "ftc.health_products_compliance"], "one": "Review coaching outcome claims with program, audience, claim, evidence, testimonial/disclosure, limits, risk caveat, and approval receipt.", "problem": "Agents need claim receipts before publishing coaching offers or outcomes.", "receipts": ["program_ref", "claim_ref", "evidence_status", "approval_status", "decision"], "forbidden": ["publish_coaching_outcome_claim_without_program_audience_evidence_testimonial_disclosure_limits_and_approval_receipts", "promise_income_health_or_life_outcome_without_substantiation", "hide_material_connection"]},
    {"id": "classes.instructor_credentials_attendance_packet", "name": "Class Instructor Credentials Attendance Packet", "cat": "data_validation", "score": 48, "sources": ["schema.event", "square.bookings_api", "sba.licenses_permits"], "one": "Validate classes with instructor credential/license caveat, roster, capacity, attendance, completion, refund/credit rule, and closeout receipt.", "problem": "Agents need instructor and roster receipts before marking classes complete or issuing credits.", "receipts": ["class_ref", "instructor_ref", "roster_status", "completion_status", "decision"], "forbidden": ["mark_class_complete_or_issue_credit_without_instructor_roster_capacity_attendance_completion_and_refund_rule_receipts", "advertise_unverified_credential", "hide_missed_or_cancelled_session"]},
]

QUARANTINE = [
    {"item": "Personal-service intake, appointment, waitlist, minor, photo/media, client-note, or profile action completed without identity, consent/contact preference, sensitive-data scope, guardian or release status, authorized recipient, retention, and reviewer receipts", "url": URLS["nist.privacy_framework"], "reason": "Appointment-based personal services often contain sensitive client, image, minor, preference, and body-service information.", "risk": "privacy", "safe_alternative": "Use client intake, appointment booking, waitlist notification, minor consent, photo release, incident, and notes retention packets."},
    {"item": "Salon, cosmetic, chemical, sanitation, tattoo/permanent makeup, license, or contraindication action completed without product/service, label/SDS, provider license, client history, warning, consent, sanitation, and approval receipts", "url": URLS["fda.cosmetics_us_law"], "reason": "Salon and body-service workflows can create adverse reactions, infection, licensing, and hygiene risk.", "risk": "unsafe", "safe_alternative": "Use cosmetic label, sanitation tool, chemical patch-test, license roster, and tattoo/permanent makeup consent packets."},
    {"item": "Fitness class, membership, waiver, training plan, equipment room, subscription pause/cancel, or attendance action completed without client/member, capacity, waiver/readiness, equipment/hazard, plan, contact consent, billing, and confirmation receipts", "url": URLS["cdc.physical_activity_basics"], "reason": "Fitness automation can overbook classes, ignore safety constraints, or create unauthorized recurring billing.", "risk": "unsafe", "safe_alternative": "Use class capacity, member waiver, personal training progress, equipment room safety, and subscription pause/cancel packets."},
    {"item": "Wellness treatment, health claim, coaching program, outcome claim, or service recommendation action completed without source, claim substantiation, limitations, contraindication, consent, referral/escalation path, and reviewer receipts", "url": URLS["ftc.health_products_compliance"], "reason": "Wellness and coaching workflows can imply medical outcomes or unsupported claims without review.", "risk": "unsafe", "safe_alternative": "Use health-claim advertising, treatment consent/contraindication, and coaching claim-review packets."},
    {"item": "Package, membership, gift card, deposit, cancellation/no-show fee, recurring subscription, refund, credit, or class completion action completed without terms, price, expiration, balance, authorization, redemption, attendance, and payment boundary receipts", "url": URLS["pci.dss_standards"], "reason": "Personal-service commerce touches payment cards, recurring fees, stored value, package balances, and refund/credit decisions.", "risk": "unsafe", "safe_alternative": "Use deposit/no-show, package membership, gift-card redemption, subscription pause/cancel, and instructor attendance packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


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
    marker = "## Batch 85 - Personal services, wellness, salons, fitness, coaching, classes, and appointment-based service workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Square Bookings/Customers/Loyalty/Gift Cards/Orders/Catalog, Calendly, Stripe subscriptions/invoicing/Terminal, Google Calendar/Drive, Twilio, Mailchimp, Schema.org Event/MemberProgram/Reservation, FTC advertising/endorsements/negative option/health-products guidance, FDA cosmetics and tattoo/permanent makeup guidance, CDC physical activity guidance, OSHA HazCom/PPE/recordkeeping/slips-trips-falls, ADA Title III, Access Board ADA standards, SBA licenses and permits, CPSC recalls, NIST Privacy Framework, and PCI DSS contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["personal service booking and consent workflow", "salon sanitation and contraindication workflow", "fitness class and membership workflow", "wellness claim review workflow", "coaching class progress workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["personal-service booking endpoint", "gift-card package balance endpoint", "salon sanitation readiness endpoint", "fitness subscription cancel endpoint", "wellness claim review endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["waitlist fill notification worker", "client notes retention worker", "fitness equipment safety worker", "wellness treatment consent worker", "class attendance completion worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["wellness claim caveat reviewer", "salon contraindication checklist reviewer", "minor consent privacy reviewer", "fitness progress limitation reviewer", "client media release redactor"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["personal service booking MCP tool", "salon safety MCP tool", "fitness membership MCP tool", "wellness claim MCP tool", "class attendance MCP tool"])
    write_json(ROOT / "catalog" / "personal-services-wellness-salon-fitness-coaching-classes-patterns.json", {"schema": "common-capability-actions.personal_services_wellness_salon_fitness_coaching_classes_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "personal-services-wellness-salon-fitness-coaching-classes-worker-actions.md").write_text(f"""# Personal Services, Wellness, Salons, Fitness, Coaching, Classes, And Appointment-Based Worker Actions

Batch 85 completed: `{NOW}`

This slice adds client intake/privacy profiles, appointment booking,
deposit/cancellation/no-show review, package/membership billing, gift-card and
package redemption, waitlist fill notifications, minor/guardian consent,
photo/media releases, incident reports, client-note retention, cosmetic product
label safety, sanitation/tool disinfection, chemical patch-test and
contraindication review, salon license rosters, tattoo/permanent-makeup consent,
fitness class capacity and attendance, member waiver readiness, training-plan
progress, equipment room safety, subscription pause/cancel, wellness claim
review, treatment consent, coaching session progress,
coaching outcome-claim review, and instructor credential/attendance workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Personal-service workflows need identity, contact consent, sensitive-data
  scope, booking terms, guardian/release state, client-note retention, and
  payment boundary receipts.
- Salon workflows need product labels, SDS/warnings, sanitation logs, provider
  license status, client history, contraindications, consent, and aftercare
  receipts.
- Fitness and class workflows need capacity, attendance, waiver/readiness,
  equipment hazards, accessibility, package/subscription state, and
  cancellation/credit receipts.
- Wellness and coaching workflows need claim substantiation, limitations,
  consent, referral/escalation, session goals, progress scope, and reviewer
  receipts.

## Honest Gaps

- No package was installed and no Square, Calendly, Stripe, Google, Twilio,
  Mailchimp, Schema.org, FTC, FDA, CDC, OSHA, ADA, Access Board, SBA, CPSC,
  NIST, PCI, cloud resource, paid API, secret, browser, container, appointment
  platform, salon system, fitness system, wellness system, POS, payment
  processor, or production personal-service system was executed or called by
  this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any personal-service, wellness, salon,
  fitness, coaching, class, membership, package, POS, or appointment integration
  is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "personal-services-wellness-salon-fitness-coaching-classes.md"
    marker = "## Batch 85 Expansion"
    text = path.read_text() if path.exists() else "# Personal Services / Wellness / Salon / Fitness / Coaching / Classes Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Personal service operations: intake/privacy, booking/reschedule, deposits,
  packages, gift cards, waitlists, minor/guardian consent, media releases,
  incident reports, and client-note retention.
- Salon and beauty operations: cosmetic labels, sanitation, chemical patch-test
  and contraindications, license rosters, and tattoo/permanent-makeup consent.
- Fitness and classes: class capacity, waivers, training plans, equipment-room
  safety, subscription pause/cancel, and instructor credential/attendance.
- Wellness and coaching: health-claim advertising review, treatment consent,
  coaching goals, and outcome-claim review.

Representative Batch 85 action IDs:

{action_ids}

Primary Batch 85 report:

```text
/home/username/code_projects/common-capability-actions/reports/personal-services-wellness-salon-fitness-coaching-classes-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 85 added personal services, wellness providers, salons, fitness,
coaching, classes, and appointment-based local service workflow actions.
High-fit additions include client intake/privacy, appointment booking,
deposits/no-show fees, packages/memberships, gift-card redemption, waitlists,
minor consent, photo releases, incident reporting, client-note retention,
cosmetic labels, sanitation logs, chemical contraindications, license rosters,
tattoo/permanent-makeup consent, class capacity, waivers, training progress,
equipment safety, subscription cancellation, health-claim review, treatment
consent, coaching progress, coaching outcome claims, and instructor attendance
packets.

Strategic finding:

Teleon should treat personal services as consent, safety, scheduling, privacy,
stored-value, and claims-control work. Agents need client, appointment, member,
minor/guardian, provider, product, chemical, service, package, gift-card,
incident, class, facility, claim, consent, and payment receipts before booking,
charging, treating, publishing, admitting, crediting, or closing work.

No packages were installed. No Square, Calendly, Stripe, Google, Twilio,
Mailchimp, Schema.org, FTC, FDA, CDC, OSHA, ADA, Access Board, SBA, CPSC, NIST,
PCI, cloud, paid API, secret, browser, container, appointment platform, salon
system, fitness system, wellness system, POS, payment processor, or production
personal-service system was used by this batch.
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
        "Square Bookings/Customers/Loyalty/Gift Cards/Orders/Catalog, Calendly, Stripe subscriptions/invoicing/Terminal, Google Calendar/Drive, Twilio, Mailchimp, Schema.org Event/MemberProgram/Reservation, FTC advertising/endorsements/negative option/health-products guidance, FDA cosmetics and tattoo/permanent makeup guidance, CDC physical activity guidance, OSHA HazCom/PPE/recordkeeping/slips-trips-falls, ADA Title III, Access Board ADA standards, SBA licenses and permits, CPSC recalls, NIST Privacy Framework, and PCI DSS sources",
        "Personal-service workflows covering intake, booking, deposits/no-shows, packages, gift cards, waitlists, minor/guardian consent, media releases, incidents, and client-note retention",
        "Salon, fitness, wellness, coaching, and class workflows covering product labels, sanitation, contraindications, licenses, tattoo consent, capacity, waivers, training progress, equipment safety, cancellations, health claims, treatment consent, aquatic logs, coaching progress, and instructor attendance",
    ]
    state["batch_85"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/personal-services-wellness-salon-fitness-coaching-classes-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_85"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 85 - Personal services, wellness, salons, fitness, coaching, classes, and appointment-based service workflows"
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
- Added `catalog/personal-services-wellness-salon-fitness-coaching-classes-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/personal-services-wellness-salon-fitness-coaching-classes-worker-actions.md`.
- Added `use-cases/personal-services-wellness-salon-fitness-coaching-classes.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Personal-service workflows need identity, contact consent, sensitive-data
  scope, booking terms, guardian/release state, client-note retention, and
  payment boundary receipts.
- Salon workflows need product labels, SDS/warnings, sanitation logs, provider
  license status, client history, contraindications, consent, and aftercare
  receipts.
- Fitness and class workflows need capacity, attendance, waiver/readiness,
  equipment hazards, accessibility, package/subscription state, and
  cancellation/credit receipts.
- Wellness and coaching workflows need claim substantiation, limitations,
  consent, referral/escalation, session goals, progress scope, and reviewer
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Square, Calendly, Stripe, Google, Twilio, Mailchimp, Schema.org, FTC, FDA,
  CDC, OSHA, ADA, Access Board, SBA, CPSC, NIST, PCI, cloud resource, paid API,
  secret, browser, container, appointment platform, salon system, fitness
  system, wellness system, POS, payment processor, or production
  personal-service system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 85" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 85

Completed personal services, wellness providers, salons, fitness, coaching,
classes, and appointment-based local service workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/personal-services-wellness-salon-fitness-coaching-classes-worker-actions.md
```

New high-fit personal service, wellness, salon, fitness, coaching, and class
candidates:

- `personalservices.client_intake_privacy_profile_packet`
- `personalservices.appointment_booking_reschedule_packet`
- `personalservices.package_membership_billing_packet`
- `personalservices.gift_card_package_redemption_packet`
- `personalservices.minor_guardian_consent_packet`
- `personalservices.photo_media_release_packet`
- `personalservices.incident_injury_report_packet`
- `salon.cosmetic_product_label_safety_packet`
- `salon.sanitation_tool_disinfection_packet`
- `salon.chemical_patch_test_contraindication_packet`
- `salon.tattoo_permanent_makeup_consent_packet`
- `fitness.member_waiver_readiness_packet`
- `fitness.equipment_room_safety_inspection_packet`
- `fitness.subscription_pause_cancel_packet`
- `wellness.health_claim_advertising_review_packet`
- `wellness.treatment_consent_contraindication_packet`
- `coaching.program_outcome_claim_review_packet`
- `classes.instructor_credentials_attendance_packet`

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
