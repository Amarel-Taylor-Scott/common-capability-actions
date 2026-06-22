#!/usr/bin/env python3
"""Append Batch 95 live events, ticketing, venues, fan meetups, concessions, and event operations actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 95
SLICE = "live events, ticketing, venues, fan meetups, concessions, and event operations workflows"
NEXT_SLICE = "fitness studios, gyms, memberships, classes, personal training, and wellness events workflows"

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
    ("ada.ticket_sales", "ADA Ticket Sales", "https://www.ada.gov/resources/ticket-sales/", "U.S. Department of Justice", "Official ADA.gov context for accessible seating and ticket sales."),
    ("ada.service_animals", "ADA Service Animals", "https://www.ada.gov/resources/service-animals-2010-requirements/", "U.S. Department of Justice", "Official ADA.gov context for service animal requirements."),
    ("fema.is_15_special_events", "FEMA IS-15.b Special Events Contingency Planning", "https://training.fema.gov/is/courseoverview.aspx?code=IS-15.b", "FEMA", "Official FEMA independent study context for special events contingency planning."),
    ("ready.severe_weather", "Ready.gov Severe Weather", "https://www.ready.gov/severe-weather", "Ready.gov", "Official Ready.gov context for severe weather preparedness."),
    ("ftc.coppa_rule", "FTC COPPA Rule", "https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa", "U.S. Federal Trade Commission", "Official FTC legal-library context for child privacy rules."),
    ("copyright.copyright_basics", "U.S. Copyright Office Copyright Basics", "https://www.copyright.gov/circs/circ01.pdf", "U.S. Copyright Office", "Official Copyright Office context for copyright ownership, works, and rights."),
    ("sba.licenses_permits", "SBA Apply for Licenses and Permits", "https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits", "U.S. Small Business Administration", "Official SBA context for business licenses and permits."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations and commercial facilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("nfpa.life_safety_code", "NFPA 101 Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101", "NFPA", "Primary NFPA context for life-safety code requirements and occupancy safety."),
    ("fema.ready_business", "FEMA Ready Business", "https://www.ready.gov/business", "FEMA", "Official Ready Business context for continuity and preparedness planning."),
    ("ready.power_outages", "Ready.gov Power Outages", "https://www.ready.gov/power-outages", "Ready.gov", "Official Ready.gov context for power outage preparedness and response."),
    ("osha.emergency_preparedness", "OSHA Emergency Preparedness and Response", "https://www.osha.gov/emergency-preparedness", "OSHA", "Official OSHA context for emergency preparedness and response planning."),
    ("osha.heat", "OSHA Heat", "https://www.osha.gov/heat", "OSHA", "Official OSHA context for heat hazards relevant to outdoor events."),
    ("osha.workplace_violence", "OSHA Workplace Violence", "https://www.osha.gov/workplace-violence", "OSHA", "Official OSHA context for workplace violence hazards and prevention."),
    ("osha.materials_handling_storage", "OSHA Materials Handling and Storage", "https://www.osha.gov/materials-handling-storage", "OSHA", "Official OSHA context for materials handling, storage, and manual material movement safety."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("ftc.mail_order_rule", "FTC Mail, Internet, or Telephone Order Merchandise Rule", "https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule", "U.S. Federal Trade Commission", "Official FTC rule context for shipping representations and delay handling."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative-option programs."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising and marketing claims."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance for endorsements, influencers, and reviews."),
    ("irs.publication_583", "IRS Publication 583", "https://www.irs.gov/publications/p583", "IRS", "Official IRS context for starting a business and keeping records."),
    ("irs.form_1099_k", "IRS Form 1099-K", "https://www.irs.gov/businesses/understanding-your-form-1099-k", "IRS", "Official IRS context for payment card and third-party network transaction reporting."),
    ("fda.food_code_2022", "FDA Food Code 2022", "https://www.fda.gov/food/fda-food-code/food-code-2022", "FDA", "Official FDA Food Code context for retail food protection."),
    ("fda.retail_food_protection", "FDA Retail Food Protection", "https://www.fda.gov/food/retail-food-protection", "FDA", "Official FDA context for retail food protection programs."),
    ("fda.food_allergens", "FDA Food Allergies", "https://www.fda.gov/food/food-labeling-nutrition/food-allergies", "FDA", "Official FDA context for food allergens."),
    ("cdc.food_safety", "CDC Food Safety", "https://www.cdc.gov/food-safety/index.html", "CDC", "Official CDC context for food-safety caveats."),
    ("stripe.checkout", "Stripe Checkout", "https://docs.stripe.com/payments/checkout", "Stripe", "Official Stripe context for hosted checkout flows."),
    ("stripe.payment_intents", "Stripe Payment Intents API", "https://docs.stripe.com/api/payment_intents", "Stripe", "Official Stripe context for payment intent lifecycle."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("stripe.disputes", "Stripe Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for payment disputes."),
    ("stripe.connect", "Stripe Connect", "https://docs.stripe.com/connect", "Stripe", "Official Stripe context for multi-party marketplace payments and payouts."),
    ("stripe.tax", "Stripe Tax", "https://docs.stripe.com/tax", "Stripe", "Official Stripe context for sales tax calculation and reporting support."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for item catalogs and product data."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/reference/square/inventory-api", "Square", "Official Square API context for inventory counts, changes, and inventory state."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for disputes and dispute evidence workflows."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and stop planning."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("gs1.epcis", "GS1 EPCIS and CBV", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 context for event-based visibility, chain-of-custody, and item lifecycle data."),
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
        "deterministic_first_path": str(spec.get("det", "collect_live_event_ticketing_venue_concession_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_live_event_ticketing_venue_fan_meetup_concession_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "event_ticket_venue_fan_vendor_order_or_incident_scope_recorded",
            "permit_accessibility_safety_food_payment_privacy_or_refund_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + event_ticket_venue_fan_vendor_order_or_incident_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_live_event_ticketing_venue_concession_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_live_event_ticketing_venue_fan_meetup_concession_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_live_event_ticketing_venue_fan_meetup_or_concession_action_without_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_ticket_payment_location_health_minor_fan_or_incident_data_without_authorized_recipient_review",
                "treat_unreviewed_live_event_ticketing_venue_fan_meetup_or_concession_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "event_ticket_venue_fan_vendor_order_or_incident_ref",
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
    {"id": "liveevents.permit_site_plan_packet", "name": "Live Event Permit Site Plan Packet", "cat": "legal_ops", "score": 49, "sources": ["sba.licenses_permits", "fema.is_15_special_events", "nfpa.life_safety_code"], "one": "Prepare live-event permit and site-plan packets with venue, layout, public-safety caveat, permit source, and approval receipt.", "problem": "Agents need permit and site-plan receipts before scheduling, promoting, or opening live events.", "receipts": ["event_ref", "venue_ref", "permit_status", "site_plan_status", "decision"]},
    {"id": "liveevents.crowd_capacity_egress_packet", "name": "Live Event Crowd Capacity Egress Packet", "cat": "security_compliance", "score": 50, "sources": ["nfpa.life_safety_code", "fema.is_15_special_events", "ada.title_iii"], "one": "Review live-event capacity with occupancy, egress, crowd-flow, ADA caveat, hold/release decision, and receipt.", "problem": "Agents need capacity and egress receipts before opening ticket inventory or admitting attendees.", "receipts": ["event_ref", "venue_ref", "capacity_status", "egress_status", "decision"]},
    {"id": "liveevents.weather_power_emergency_packet", "name": "Live Event Weather Power Emergency Packet", "cat": "security_compliance", "score": 50, "sources": ["ready.severe_weather", "ready.power_outages", "osha.emergency_preparedness"], "one": "Create weather, power, and emergency packets with forecast/power caveat, evacuation/communication path, threshold, and receipt.", "problem": "Agents need emergency receipts before delaying, pausing, evacuating, or resuming outdoor or temporary events.", "receipts": ["event_ref", "weather_status", "power_status", "emergency_plan_status", "decision"]},
    {"id": "liveevents.run_of_show_staffing_packet", "name": "Live Event Run Of Show Staffing Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fema.is_15_special_events", "osha.workplace_violence", "twilio.messaging_compliance"], "one": "Build run-of-show staffing packets with schedule, role coverage, communication channel, escalation caveat, and receipt.", "problem": "Agents need staffing and communication receipts before coordinating event crews and changes.", "receipts": ["event_ref", "shift_ref", "role_coverage_status", "communication_status", "decision"]},
    {"id": "liveevents.accessibility_accommodation_service_animal_packet", "name": "Live Event Accessibility Accommodation Service Animal Packet", "cat": "human_approval_review", "score": 50, "sources": ["ada.title_iii", "ada.service_animals", "access_board.ada_standards"], "one": "Review event accommodations with accessible route/seating, service-animal caveat, patron privacy scope, and approval receipt.", "problem": "Agents need accessibility and accommodation receipts before changing seating, entry, queue, or fan-experience plans.", "receipts": ["event_ref", "patron_ref", "accommodation_status", "service_animal_caveat", "decision"]},
    {"id": "ticketing.event_listing_price_fee_disclosure_packet", "name": "Ticketing Event Listing Price Fee Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.junk_fees_rule", "stripe.checkout", "square.catalog"], "one": "Review ticket listings with face value, fees, taxes, seating/standing caveat, delivery method, and display receipt.", "problem": "Agents need price and fee receipts before publishing ticket offers or changing checkout copy.", "receipts": ["event_ref", "ticket_type_ref", "fee_disclosure_status", "checkout_display_status", "decision"]},
    {"id": "ticketing.seat_inventory_hold_release_packet", "name": "Ticketing Seat Inventory Hold Release Packet", "cat": "data_validation", "score": 49, "sources": ["ada.ticket_sales", "square.inventory", "stripe.checkout"], "one": "Manage ticket inventory holds with seat/section, accessible-seat caveat, hold expiration, release rule, and receipt.", "problem": "Agents need seat and hold receipts before reserving, releasing, or oversell-checking event inventory.", "receipts": ["event_ref", "seat_or_ticket_ref", "hold_status", "accessible_seat_caveat", "decision"]},
    {"id": "ticketing.refund_cancellation_exchange_packet", "name": "Ticketing Refund Cancellation Exchange Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.refunds", "ftc.mail_order_rule", "twilio.messaging_compliance"], "one": "Handle ticket refunds, cancellations, and exchanges with event status, policy, notice, refund path, and receipt.", "problem": "Agents need policy and customer-notice receipts before refunding, exchanging, or canceling tickets.", "receipts": ["ticket_order_ref", "event_status", "refund_or_exchange_status", "notice_status", "decision"]},
    {"id": "ticketing.presale_code_waitlist_packet", "name": "Ticketing Presale Code Waitlist Packet", "cat": "notification_alerting", "score": 48, "sources": ["ftc.advertising_marketing_internet", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Issue presale and waitlist codes with eligibility rule, scarcity claim, messaging consent, privacy scope, and receipt.", "problem": "Agents need eligibility, claim, and consent receipts before sending presale codes or waitlist alerts.", "receipts": ["event_ref", "fan_ref", "presale_code_status", "message_consent_status", "decision"]},
    {"id": "ticketing.chargeback_fraud_dispute_packet", "name": "Ticketing Chargeback Fraud Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.disputes", "square.disputes_api", "pci.dss_standards"], "one": "Resolve ticketing disputes with order, scan/entry evidence, refund state, chargeback evidence, card-data boundary, and receipt.", "problem": "Agents need payment and evidence receipts before contesting disputes or canceling potentially fraudulent tickets.", "receipts": ["ticket_order_ref", "payment_ref", "entry_evidence_status", "dispute_status", "decision"]},
    {"id": "venue.seating_map_accessible_seat_packet", "name": "Venue Seating Map Accessible Seat Packet", "cat": "legal_ops", "score": 50, "sources": ["ada.ticket_sales", "access_board.ada_standards", "nfpa.life_safety_code"], "one": "Validate venue seating maps with accessible seats, companion seats, sightline/egress caveat, and publication receipt.", "problem": "Agents need accessible seating and egress receipts before publishing maps or assigning seats.", "receipts": ["venue_ref", "seat_map_ref", "accessible_seat_status", "egress_caveat", "decision"]},
    {"id": "venue.entry_scan_id_bag_policy_packet", "name": "Venue Entry Scan ID Bag Policy Packet", "cat": "security_compliance", "score": 49, "sources": ["fema.is_15_special_events", "osha.workplace_violence", "nist.privacy_framework"], "one": "Review entry policies with scan flow, ID/bag policy, patron privacy scope, security escalation, and receipt.", "problem": "Agents need entry-policy receipts before activating ticket scan, ID check, or bag check workflows.", "receipts": ["venue_ref", "event_ref", "entry_policy_status", "privacy_scope", "decision"]},
    {"id": "venue.incident_medical_security_report_packet", "name": "Venue Incident Medical Security Report Packet", "cat": "human_approval_review", "score": 50, "sources": ["fema.is_15_special_events", "osha.emergency_preparedness", "nist.privacy_framework"], "one": "Capture venue incidents with event, location, incident type, medical/security caveat, privacy scope, reviewer, and receipt.", "problem": "Agents need incident and privacy receipts before escalating, summarizing, or closing safety reports.", "receipts": ["incident_ref", "event_ref", "location_ref", "privacy_scope", "decision"]},
    {"id": "venue.lost_found_privacy_chain_packet", "name": "Venue Lost Found Privacy Chain Packet", "cat": "context_verification", "score": 48, "sources": ["nist.privacy_framework", "gs1.epcis", "twilio.messaging_compliance"], "one": "Manage lost-and-found items with item class, custody events, owner contact consent, release proof, and receipt.", "problem": "Agents need custody and privacy receipts before messaging patrons or releasing lost property.", "receipts": ["item_ref", "event_ref", "custody_status", "owner_contact_status", "decision"]},
    {"id": "venue.vendor_credential_backstage_access_packet", "name": "Venue Vendor Credential Backstage Access Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.privacy_framework", "twilio.messaging_compliance", "fema.is_15_special_events"], "one": "Issue venue vendor credentials with role, zone, time window, communication channel, privacy scope, and access receipt.", "problem": "Agents need credential and access-zone receipts before granting backstage, loading dock, or staff-only access.", "receipts": ["event_ref", "person_ref", "credential_status", "zone_access_status", "decision"]},
    {"id": "fanmeetup.vip_checkin_photo_release_packet", "name": "Fan Meetup VIP Check-In Photo Release Packet", "cat": "legal_ops", "score": 49, "sources": ["copyright.copyright_basics", "ftc.endorsements", "nist.privacy_framework"], "one": "Run VIP check-in with attendee identity, photo/video release caveat, endorsement/content use caveat, and privacy receipt.", "problem": "Agents need identity and release receipts before capturing or publishing fan meetup media.", "receipts": ["fan_ref", "meetup_ref", "checkin_status", "photo_release_status", "decision"]},
    {"id": "fanmeetup.meet_greet_queue_timing_packet", "name": "Fan Meetup Meet Greet Queue Timing Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fema.is_15_special_events", "google.maps_routes", "twilio.messaging_compliance"], "one": "Coordinate meet-and-greet queues with route/location, time slots, communication consent, cutoff threshold, and receipt.", "problem": "Agents need queue and notice receipts before changing fan meetup timing or routing attendees.", "receipts": ["meetup_ref", "queue_ref", "time_slot_status", "notification_status", "decision"]},
    {"id": "fanmeetup.minor_guardian_consent_packet", "name": "Fan Meetup Minor Guardian Consent Packet", "cat": "human_approval_review", "score": 50, "sources": ["ftc.coppa_rule", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Review minor fan participation with guardian contact, data collection scope, messaging consent, release caveat, and reviewer receipt.", "problem": "Agents need guardian and privacy receipts before processing minor fan meetup data or communications.", "receipts": ["fan_ref", "guardian_ref", "consent_status", "data_scope", "decision"]},
    {"id": "fanmeetup.harassment_safety_escalation_packet", "name": "Fan Meetup Harassment Safety Escalation Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.workplace_violence", "fema.is_15_special_events", "twilio.messaging_compliance"], "one": "Escalate fan safety reports with behavior category, staff contact, communication path, response status, and receipt.", "problem": "Agents need safety and escalation receipts before taking action on harassment, threats, or boundary violations.", "receipts": ["meetup_ref", "report_ref", "escalation_status", "communication_status", "decision"]},
    {"id": "concessions.menu_allergen_label_packet", "name": "Concessions Menu Allergen Label Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.food_allergens", "fda.food_code_2022", "cdc.food_safety"], "one": "Review concession menus with ingredients, allergen caveat, food-safety note, display status, and approval receipt.", "problem": "Agents need allergen and menu receipts before publishing concession menus or changing item labels.", "receipts": ["event_ref", "menu_item_ref", "allergen_status", "display_status", "decision"]},
    {"id": "concessions.inventory_prep_temperature_packet", "name": "Concessions Inventory Prep Temperature Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.food_code_2022", "fda.retail_food_protection", "square.inventory"], "one": "Track concessions inventory and prep with temperature controls, hold-time caveat, SKU counts, exception, and receipt.", "problem": "Agents need food inventory and temperature receipts before opening service lines or restocking concessions.", "receipts": ["event_ref", "concession_ref", "inventory_status", "temperature_status", "decision"]},
    {"id": "concessions.pos_cashless_refund_packet", "name": "Concessions POS Cashless Refund Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.refunds", "square.orders", "pci.dss_standards"], "one": "Resolve concession payment issues with order, payment method, fulfillment status, refund path, card-data boundary, and receipt.", "problem": "Agents need payment and fulfillment receipts before refunding failed concession purchases.", "receipts": ["event_ref", "order_ref", "payment_status", "refund_status", "decision"]},
    {"id": "eventops.vendor_load_in_out_route_packet", "name": "Event Ops Vendor Load-In Out Route Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "osha.materials_handling_storage", "fema.is_15_special_events"], "one": "Schedule vendor load-in/load-out with route, dock/staging zone, time window, handling caveat, and receipt.", "problem": "Agents need route and safety receipts before dispatching vendors, crews, or equipment into event sites.", "receipts": ["event_ref", "vendor_ref", "route_ref", "staging_status", "decision"]},
    {"id": "eventops.settlement_revenue_share_packet", "name": "Event Ops Settlement Revenue Share Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.connect", "square.orders", "irs.form_1099_k"], "one": "Settle event revenue with ticket, concession, vendor, fee, payout, tax-reporting caveat, and receipt.", "problem": "Agents need settlement and payout receipts before paying vendors, creators, venues, or promoters.", "receipts": ["event_ref", "vendor_or_partner_ref", "gross_sales_status", "payout_status", "decision"]},
    {"id": "eventops.post_event_reconciliation_report_packet", "name": "Event Ops Post-Event Reconciliation Report Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["irs.publication_583", "stripe.tax", "square.orders"], "one": "Produce post-event reconciliation with attendance, tickets, concessions, refunds, tax caveat, exceptions, and receipt.", "problem": "Agents need reconciliation receipts before reporting event performance or closing event books.", "receipts": ["event_ref", "reconciliation_ref", "sales_status", "exception_status", "decision"]},
]

QUARANTINE = [
    {"item": "Live event permit, site plan, capacity, egress, weather, power, emergency, staffing, or accessibility action completed without permit/source, occupancy, egress, emergency plan, communication, accommodation, and reviewer receipts", "url": URLS["fema.is_15_special_events"], "reason": "Live events concentrate public-safety, access, weather, power, crowd, and accommodation risk.", "risk": "unsafe", "safe_alternative": "Use permit/site plan, crowd capacity/egress, weather/power emergency, staffing, and accessibility accommodation packets."},
    {"item": "Ticket listing, price/fee display, seat hold, accessible seat, refund, cancellation, exchange, presale, waitlist, fraud, or dispute action completed without event, seat/ticket, fee, policy, notice, payment, and evidence receipts", "url": URLS["ftc.junk_fees_rule"], "reason": "Ticketing workflows can misstate prices, accessibility, inventory, refund policies, presale eligibility, or dispute evidence.", "risk": "privacy", "safe_alternative": "Use event listing price/fee, seat inventory hold/release, refund/cancellation/exchange, presale/waitlist, and chargeback/fraud/dispute packets."},
    {"item": "Venue seating, entry, ID, bag policy, incident, medical, security, lost-found, credential, or backstage access action completed without venue/event, privacy, safety, custody, access-zone, and reviewer receipts", "url": URLS["nist.privacy_framework"], "reason": "Venue operations expose patron identity, payment, location, incident, medical, lost-property, and restricted-area data.", "risk": "privacy", "safe_alternative": "Use seating map, entry scan/ID/bag policy, incident report, lost-found chain, and vendor credential packets."},
    {"item": "Fan meetup VIP check-in, photo release, queue, minor consent, guardian contact, harassment, or safety escalation action completed without fan identity, release, consent, data scope, staff escalation, and communication receipts", "url": URLS["ftc.coppa_rule"], "reason": "Fan meetups expose minors, identity, media release, location, harassment, and safety escalation boundaries.", "risk": "privacy", "safe_alternative": "Use VIP check-in/photo release, meet-and-greet queue timing, minor guardian consent, and harassment safety escalation packets."},
    {"item": "Concession menu, allergen, temperature, POS refund, vendor route, event settlement, revenue share, or post-event reconciliation action completed without food-safety, allergen, inventory, payment, route, tax, payout, and exception receipts", "url": URLS["fda.food_code_2022"], "reason": "Concessions and event operations combine food safety, payment, vendor logistics, settlement, and tax reporting risks.", "risk": "unsafe", "safe_alternative": "Use menu/allergen, inventory/prep temperature, POS refund, vendor load-in/out, settlement, and post-event reconciliation packets."},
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
    marker = "## Batch 95 - Live events, ticketing, venues, fan meetups, concessions, and event operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for ADA ticket sales, service animals, Title III, Access Board standards, FEMA special events contingency planning, Ready.gov severe weather and power outages, OSHA emergency preparedness/heat/workplace violence/materials handling, NFPA life safety, SBA permits, FTC fee, mail-order, negative-option, advertising, and endorsement guidance, IRS records and 1099-K, FDA Food Code/retail food/allergens, CDC food safety, Stripe, Square, Google Routes, Twilio, NIST, GS1, and PCI contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["live event permit capacity and emergency workflow", "ticketing price seat refund and dispute workflow", "venue entry incident credential and lost-found workflow", "fan meetup consent queue and safety workflow", "concessions food safety POS and event settlement workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["event capacity egress endpoint", "ticket refund exchange endpoint", "venue incident report endpoint", "fan meetup guardian consent endpoint", "concession refund endpoint", "event settlement endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["ticket inventory hold release worker", "venue entry scan reconciliation worker", "lost-found custody worker", "concession temperature exception worker", "post-event reconciliation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["event permit and egress reviewer", "ticket price fee policy reviewer", "venue incident privacy reviewer", "fan meetup consent reviewer", "concession allergen and temperature reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["live event permit MCP tool", "ticketing refund MCP tool", "venue incident MCP tool", "fan meetup consent MCP tool", "event settlement MCP tool"])
    write_json(ROOT / "catalog" / "live-events-ticketing-venues-fan-meetups-concessions-event-operations-patterns.json", {"schema": "common-capability-actions.live_events_ticketing_venues_fan_meetups_concessions_event_operations_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "live-events-ticketing-venues-fan-meetups-concessions-event-operations-worker-actions.md").write_text(f"""# Live Events, Ticketing, Venues, Fan Meetups, Concessions, And Event Operations Worker Actions

Batch 95 completed: `{NOW}`

This slice adds live-event permit/site plans, capacity/egress, weather/power
emergency, run-of-show staffing, accessibility/accommodation/service-animal
review, ticket price/fee disclosure, seat inventory holds, refunds/cancellations
and exchanges, presale codes, disputes, venue seating maps, entry scan/ID/bag
policy, incidents, lost-and-found, vendor credentials, VIP check-in/photo
release, meet-and-greet queues, minor/guardian consent, harassment safety
escalation, concessions menu/allergen review, inventory/temperature control,
cashless concession refunds, vendor load-in/out routes,
event settlement, and post-event reconciliation.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Live event workflows need permit, site plan, capacity, egress, weather,
  power, emergency, staffing, accessibility, accommodation, and communication
  receipts.
- Ticketing workflows need price/fee, seat inventory, accessible-seat,
  refund/exchange, presale/waitlist, payment, fraud, and dispute receipts.
- Venue and fan meetup workflows need entry policy, incident, lost-found,
  credential, VIP check-in, photo release, guardian consent, harassment, and
  safety-escalation receipts.
- Concessions and event operations need allergen, temperature, POS refund,
  load-in/out, settlement, tax, payout, and reconciliation receipts.

## Honest Gaps

- No package was installed and no ADA, Access Board, FEMA, Ready.gov, OSHA,
  NFPA, SBA, FTC, IRS, FDA, CDC, Stripe, Square, Google Routes, Twilio, NIST,
  GS1, PCI, cloud resource, paid API, secret, browser, container, ticketing
  platform, venue system, access-control system, concession system, payment
  processor, route system, messaging system, or production event-operations
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any permit, ticketing, venue, access,
  food-safety, payment, incident, messaging, settlement, or event-operations
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "live-events-ticketing-venues-fan-meetups-concessions-event-operations.md"
    marker = "## Batch 95 Expansion"
    text = path.read_text() if path.exists() else "# Live Events / Ticketing / Venues / Fan Meetups / Concessions / Event Operations Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Live events: permits, site plans, capacity, egress, weather, power,
  emergencies, run-of-show staffing, accessibility, and accommodations.
- Ticketing: price/fee disclosure, seat inventory, accessible seat holds,
  refunds/cancellations/exchanges, presales, waitlists, fraud, and disputes.
- Venues and fan meetups: seating maps, entry scan/ID/bag policies, incidents,
  lost-and-found, vendor credentials, VIP check-in, photo releases, minor
  guardian consent, and harassment escalation.
- Concessions and event operations: allergen labels, temperature control,
  cashless refunds, vendor load-in/out, settlement, revenue share, tax caveats,
  and post-event reconciliation.

Representative Batch 95 action IDs:

{action_ids}

Primary Batch 95 report:

```text
/home/username/code_projects/common-capability-actions/reports/live-events-ticketing-venues-fan-meetups-concessions-event-operations-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 95 added live events, ticketing, venues, fan meetups, concessions, and
event operations workflow actions. High-fit additions include event permit/site
plans, capacity/egress, weather/power emergency decisions, staffing,
accessibility/accommodation/service-animal review, ticket price/fee disclosure,
seat inventory holds, refunds/cancellations/exchanges, presale/waitlist codes,
disputes, venue seating maps, entry scan/ID/bag policy, incidents,
lost-and-found, vendor credentials, VIP check-in/photo releases, meet-and-greet
queues, guardian consent, harassment escalation, concession allergen labels,
inventory/temperature control, cashless refunds, vendor load-in/out, event
settlement, and post-event reconciliation.

Strategic finding:

Teleon should treat event operations as permit, crowd, accessibility, payment,
food-safety, incident, identity, fan-data, route, settlement, and reconciliation
boundary work. Agents need event, venue, ticket, patron, fan, vendor, order,
payment, concession, incident, credential, consent, safety, and source receipts
before publishing listings, admitting people, changing access, refunding,
serving food, dispatching vendors, escalating incidents, or closing books.

No packages were installed. No ADA, Access Board, FEMA, Ready.gov, OSHA, NFPA,
SBA, FTC, IRS, FDA, CDC, Stripe, Square, Google Routes, Twilio, NIST, GS1, PCI,
cloud, paid API, secret, browser, container, ticketing platform, venue system,
access-control system, concession system, payment processor, route system,
messaging system, or production event-operations system was used by this batch.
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
        "ADA ticket sales/service animals/Title III, Access Board, FEMA special events, Ready.gov severe weather/power outages, OSHA emergency preparedness/heat/workplace violence/materials handling, NFPA, SBA permits, FTC fee/mail-order/negative-option/advertising/endorsement, IRS records/1099-K, FDA Food Code/retail food/allergens, CDC food safety, Stripe, Square, Google Routes, Twilio, NIST, GS1, and PCI sources",
        "Live event and ticketing workflows covering permits, site plans, capacity, egress, weather, power, emergency, staffing, accessibility, accommodations, ticket prices/fees, seat holds, refunds, cancellations, presales, waitlists, fraud, and disputes",
        "Venue, fan meetup, concessions, and event operations workflows covering seating maps, entry policies, incidents, lost-found, credentials, VIP check-in, photo releases, guardian consent, harassment escalation, allergen labels, temperature control, POS refunds, vendor routes, settlement, and reconciliation",
    ]
    state["batch_95"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/live-events-ticketing-venues-fan-meetups-concessions-event-operations-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_95"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 95 - Live events, ticketing, venues, fan meetups, concessions, and event operations workflows"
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
- Added `catalog/live-events-ticketing-venues-fan-meetups-concessions-event-operations-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/live-events-ticketing-venues-fan-meetups-concessions-event-operations-worker-actions.md`.
- Added `use-cases/live-events-ticketing-venues-fan-meetups-concessions-event-operations.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Live event workflows need permit, site plan, capacity, egress, weather, power,
  emergency, staffing, accessibility, accommodation, and communication receipts.
- Ticketing workflows need price/fee, seat inventory, accessible-seat,
  refund/exchange, presale/waitlist, payment, fraud, and dispute receipts.
- Venue and fan meetup workflows need entry policy, incident, lost-found,
  credential, VIP check-in, photo release, guardian consent, harassment, and
  safety-escalation receipts.
- Concessions and event operations need allergen, temperature, POS refund,
  load-in/out, settlement, tax, payout, and reconciliation receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ADA, Access Board, FEMA, Ready.gov, OSHA, NFPA, SBA, FTC, IRS, FDA, CDC,
  Stripe, Square, Google Routes, Twilio, NIST, GS1, PCI, cloud resource, paid
  API, secret, browser, container, ticketing platform, venue system,
  access-control system, concession system, payment processor, route system,
  messaging system, or production event-operations system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 95" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 95

Completed live events, ticketing, venues, fan meetups, concessions, and event
operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/live-events-ticketing-venues-fan-meetups-concessions-event-operations-worker-actions.md
```

New high-fit live event, ticketing, venue, fan meetup, concessions, and event
operations candidates:

- `liveevents.permit_site_plan_packet`
- `liveevents.crowd_capacity_egress_packet`
- `liveevents.weather_power_emergency_packet`
- `liveevents.accessibility_accommodation_service_animal_packet`
- `ticketing.event_listing_price_fee_disclosure_packet`
- `ticketing.seat_inventory_hold_release_packet`
- `ticketing.refund_cancellation_exchange_packet`
- `ticketing.chargeback_fraud_dispute_packet`
- `venue.seating_map_accessible_seat_packet`
- `venue.incident_medical_security_report_packet`
- `fanmeetup.vip_checkin_photo_release_packet`
- `fanmeetup.minor_guardian_consent_packet`
- `concessions.menu_allergen_label_packet`
- `concessions.inventory_prep_temperature_packet`
- `eventops.settlement_revenue_share_packet`
- `eventops.post_event_reconciliation_report_packet`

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
