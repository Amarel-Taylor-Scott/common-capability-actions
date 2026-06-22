#!/usr/bin/env python3
"""Append Batch 37 travel, hospitality, ticketing, and guest-ops actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T06:08:00Z"
BATCH = 37
SLICE = "travel, hospitality, reservations, ticketing, events, and guest operations worker actions"
NEXT_SLICE = "education, campus operations, student services, grants, research administration, and academic workflows"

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

SOURCES = [
    ("iata.ndc", "IATA Distribution with Offers and Orders (NDC)", "https://www.iata.org/en/programs/airline-distribution/retailing/ndc/", "IATA", "NDC context for airline offer and order management and passenger retailing standards."),
    ("iata.one_record", "IATA ONE Record Specification", "https://iata-cargo.github.io/ONE-Record/stable/", "IATA Cargo", "ONE Record specification context for linked logistics records and air-cargo data exchange."),
    ("amadeus.flight_apis", "Amadeus Flight APIs Tutorial", "https://developers.amadeus.com/self-service/apis-docs/guides/developer-guides/resources/flights/", "Amadeus for Developers", "Flight search, pricing, booking, order management, seatmap, baggage, and flight-status API context."),
    ("google.hotel_ari", "Google Hotel Prices ARI Overview", "https://developers.google.com/hotels/hotel-prices/dev-guide/ari-overview", "Google for Developers", "Availability, rates, and inventory overview for hotel prices and lodging distribution."),
    ("mews.connector_api", "Mews Connector API", "https://docs.mews.com/connector-api/", "Mews", "General-purpose hospitality API for Mews Operations data, services, operations, events, and OpenAPI definition."),
    ("oracle.hospitality_integration", "Oracle Hospitality Integration Platform", "https://docs.oracle.com/en/industries/hospitality/integration-platform/", "Oracle", "Hospitality Integration Platform documentation context for OPERA Cloud integrations."),
    ("opentravel.home", "OpenTravel", "https://opentravel.org/", "OpenTravel", "OpenTravel standards and travel-retail interoperability context across air, hospitality, car rental, GDS, and channel workflows."),
    ("ticketmaster.discovery_api", "Ticketmaster Discovery API", "https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/", "Ticketmaster", "Event, attraction, venue, classification, market, locale, and availability discovery API context."),
    ("ticketmaster.partner_api", "Ticketmaster Partner API", "https://developer.ticketmaster.com/products-and-docs/apis/partner/", "Ticketmaster", "Restricted ticket reserve, cart, payment, commit, order, refund, transfer, polling, and availability context."),
    ("google.calendar_events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google Workspace", "Calendar event resource fields, attendee, conference, attachment, status, recurrence, and update context."),
    ("schema.event", "Schema.org Event", "https://schema.org/Event", "Schema.org", "Structured vocabulary for events, locations, organizers, offers, performers, and dates."),
    ("schema.ticket", "Schema.org Ticket", "https://schema.org/Ticket", "Schema.org", "Structured vocabulary for tickets and ticket token/seat/issued-by context."),
    ("schema.reservation", "Schema.org Reservation", "https://schema.org/Reservation", "Schema.org", "Structured vocabulary for reservation status, booking time, modified time, broker, provider, and reservation id."),
    ("schema.lodging_reservation", "Schema.org LodgingReservation", "https://schema.org/LodgingReservation", "Schema.org", "Structured vocabulary for lodging reservation fields such as check-in, check-out, lodging unit, and party size."),
    ("schema.flight_reservation", "Schema.org FlightReservation", "https://schema.org/FlightReservation", "Schema.org", "Structured vocabulary for flight reservation, passenger sequence, security screening, boarding group, and flight information."),
    ("schema.food_reservation", "Schema.org FoodEstablishmentReservation", "https://schema.org/FoodEstablishmentReservation", "Schema.org", "Structured vocabulary for food establishment reservation party size, start time, and end time."),
    ("schema.event_reservation", "Schema.org EventReservation", "https://schema.org/EventReservation", "Schema.org", "Structured vocabulary for event reservations and ticket-related reservation context."),
    ("stripe.payment_intents", "Stripe Payment Intents API", "https://docs.stripe.com/api/payment_intents", "Stripe", "Payment Intent API context for payment authorization and capture workflows."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Refund API context for refund creation and status workflows."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["source_hash", "artifact_hash", "decision"]))
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_travel_hospitality_ticketing_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_booking_ticket_payment_refund_guest_or_calendar_action_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "freshness_timestamp_recorded", "decision_or_review_status_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + supplier_or_venue_ref + reservation_or_order_ref + source_hash + policy_version")),
        "retry_strategy": "retry_read_only_refresh_or_draft_step_with_same_scope_source_hash_and_idempotency_key",
        "dlq_strategy": "dead_letter_booking_ticket_payment_refund_guest_or_calendar_action_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["mutate_booking_ticket_payment_refund_guest_message_or_calendar_without_approval", "hide_supplier_rules_or_hold_expiry", "bypass_privacy_or_accessibility_policy"])),
        },
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "travel.flight_offer_search_normalize_receipt", "name": "Flight Offer Search Normalize Receipt", "cat": "data_ingestion", "score": 50, "sources": ["amadeus.flight_apis", "iata.ndc"], "one": "Normalize flight offers by origin, destination, dates, passengers, fare basis, baggage, airline, price, taxes, availability, and source freshness.", "problem": "Agents need comparable flight-offer receipts before ranking or recommending travel options.", "receipts": ["search_ref", "offer_count", "passenger_count", "price_currency", "normalization_hash"], "forbidden": ["quote_fare_without_source_or_timestamp", "hide_baggage_or_restriction", "mix_cached_and_live_prices_without_marker"]},
    {"id": "travel.flight_offer_price_recheck_receipt", "name": "Flight Offer Price Recheck Receipt", "cat": "context_freshness", "score": 50, "sources": ["amadeus.flight_apis", "iata.ndc"], "one": "Recheck flight offer price and availability with fare rules, tax/fee changes, cabin, segments, expiration, and discrepancy markers.", "problem": "Agents need price-recheck evidence before booking or payment.", "receipts": ["offer_ref", "price_before", "price_after", "availability_status", "decision"], "forbidden": ["book_from_stale_or_discrepant_price", "hide_tax_or_fee_change", "ignore_offer_expiration"]},
    {"id": "travel.flight_order_create_approval_gate", "name": "Flight Order Create Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["amadeus.flight_apis", "iata.ndc", "stripe.payment_intents"], "one": "Gate flight order creation by traveler, itinerary, fare, rules, documents, contact, payment authorization, ticketing deadline, and approval policy.", "problem": "Agents must not create bookings or charge travelers without travel and payment receipts.", "receipts": ["traveler_ref", "itinerary_hash", "fare_rule_hash", "payment_ref", "decision"], "forbidden": ["create_booking_without_traveler_approval", "charge_payment_without_order_context", "hide_ticketing_deadline_or_fare_rules"]},
    {"id": "travel.flight_order_cancel_change_gate", "name": "Flight Order Cancel Change Gate", "cat": "human_approval_review", "score": 49, "sources": ["amadeus.flight_apis", "iata.ndc", "stripe.refunds"], "one": "Gate flight cancellation or change by order, segments, penalties, fare difference, refund estimate, traveler consent, deadline, and supplier rules.", "problem": "Agents need change/cancel receipts before mutating travel orders.", "receipts": ["order_ref", "segment_count", "penalty_amount", "refund_estimate", "decision"], "forbidden": ["cancel_or_change_without_consent", "hide_penalty_or_fare_difference", "promise_refund_without_supplier_status"]},
    {"id": "travel.seatmap_seat_selection_hold_packet", "name": "Seatmap Seat Selection Hold Packet", "cat": "context_verification", "score": 48, "sources": ["amadeus.flight_apis", "iata.ndc"], "one": "Prepare seat-selection packets with cabin map, seat, availability, price, passenger, accessibility/preference notes, hold expiry, and source timestamp.", "problem": "Agents need seat evidence before selecting or upselling seats.", "receipts": ["flight_ref", "seat_ref", "passenger_ref", "hold_expires_at", "decision"], "forbidden": ["select_paid_or_accessibility_seat_without_approval", "hide_hold_expiry_or_seat_fee", "misrepresent_seat_availability"]},
    {"id": "travel.baggage_ancillary_offer_packet", "name": "Baggage Ancillary Offer Packet", "cat": "context_verification", "score": 48, "sources": ["amadeus.flight_apis", "iata.ndc"], "one": "Package baggage and ancillary offers by segment, passenger, allowance, dimensions, fee, currency, restrictions, expiration, and approval decision.", "problem": "Agents need ancillary evidence before adding paid services.", "receipts": ["order_or_offer_ref", "passenger_ref", "ancillary_count", "fee_total", "decision"], "forbidden": ["add_paid_ancillary_without_approval", "hide_restriction_or_expiration", "quote_baggage_allowance_without_source"]},
    {"id": "travel.flight_status_disruption_monitor", "name": "Flight Status Disruption Monitor", "cat": "notification_alerting", "score": 49, "sources": ["amadeus.flight_apis", "google.calendar_events"], "one": "Monitor flight status, gate, terminal, delay, cancellation, disruption, check-in link, calendar impact, and traveler notification eligibility.", "problem": "Agents need status-change receipts before notifying travelers or updating itineraries.", "receipts": ["flight_ref", "status", "delay_minutes", "calendar_event_ref", "notification_decision"], "forbidden": ["notify_traveler_from_stale_status", "rewrite_calendar_without_approval", "hide_disruption_uncertainty"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "human_review"]},
    {"id": "travel.trip_itinerary_calendar_sync_packet", "name": "Trip Itinerary Calendar Sync Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["google.calendar_events", "schema.flight_reservation", "schema.reservation"], "one": "Create itinerary calendar packets with reservation, transport/lodging segments, time zones, attendees, attachments, conference fields, privacy flags, and update policy.", "problem": "Agents need itinerary calendar receipts before inserting or changing traveler schedules.", "receipts": ["itinerary_hash", "calendar_event_count", "timezone_count", "privacy_status", "decision"], "forbidden": ["write_calendar_event_without_consent", "expose_private_travel_details", "reuse_conference_or_access_links_unsafely"]},
    {"id": "travel.air_cargo_one_record_linkage_packet", "name": "Air Cargo ONE Record Linkage Packet", "cat": "context_verification", "score": 47, "sources": ["iata.one_record", "opentravel.home"], "one": "Prepare linked air-cargo travel records with shipment, piece, waybill, logistics object, event, participant, source URL, and access-scope evidence.", "problem": "Agents need linked record receipts before cargo/travel logistics summaries.", "receipts": ["shipment_ref", "piece_count", "participant_count", "link_count", "decision"], "forbidden": ["expose_cargo_record_without_scope", "claim_linkage_without_source", "mutate_logistics_record_without_authority"]},
    {"id": "hospitality.hotel_rate_availability_ari_snapshot", "name": "Hotel Rate Availability ARI Snapshot", "cat": "context_freshness", "score": 50, "sources": ["google.hotel_ari", "opentravel.home"], "one": "Snapshot hotel availability, rate, inventory, restrictions, room type, occupancy, date range, channel, currency, tax/fee, and source freshness.", "problem": "Agents need lodging ARI evidence before quoting or booking hotel rooms.", "receipts": ["property_ref", "room_type_ref", "date_range", "rate_plan_ref", "freshness_status"], "forbidden": ["quote_room_rate_without_current_ari", "hide_restriction_or_tax_fee", "overpromise_inventory"]},
    {"id": "hospitality.lodging_reservation_intake_receipt", "name": "Lodging Reservation Intake Receipt", "cat": "data_ingestion", "score": 50, "sources": ["mews.connector_api", "schema.lodging_reservation", "opentravel.home"], "one": "Normalize lodging reservation intake with guest scope, dates, room/unit, party size, rate plan, guarantee, source channel, status, and policy.", "problem": "Agents need reservation receipts before check-in, messaging, payments, or room assignment.", "receipts": ["reservation_ref", "guest_scope_status", "date_range", "room_type_ref", "normalization_hash"], "forbidden": ["expose_guest_data_without_scope", "merge_reservations_without_identity_review", "hide_source_channel_or_policy"]},
    {"id": "hospitality.room_inventory_overbooking_guard", "name": "Room Inventory Overbooking Guard", "cat": "context_verification", "score": 49, "sources": ["google.hotel_ari", "mews.connector_api", "oracle.hospitality_integration"], "one": "Check room inventory, out-of-order rooms, holds, channel allocations, overbooking limits, arrivals/departures, and manager override policy.", "problem": "Agents need room-availability receipts before assigning rooms or accepting bookings.", "receipts": ["property_ref", "date_range", "available_room_count", "hold_count", "decision"], "forbidden": ["accept_booking_against_stale_inventory", "hide_out_of_order_or_hold", "override_overbooking_policy_without_approval"]},
    {"id": "hospitality.guest_profile_minimized_snapshot", "name": "Guest Profile Minimized Snapshot", "cat": "customer_support", "score": 49, "sources": ["mews.connector_api", "oracle.hospitality_integration", "schema.reservation"], "one": "Snapshot guest profile with minimized identity, stay history, preferences, consents, incidents, payment guarantee marker, retention policy, and access scope.", "problem": "Agents need guest context without overexposing personal data.", "receipts": ["guest_ref", "reservation_count", "data_minimization_status", "consent_status", "snapshot_hash"], "forbidden": ["expose_unneeded_guest_pii", "combine_profiles_without_review", "ignore_consent_or_retention_scope"]},
    {"id": "hospitality.checkin_identity_payment_preflight", "name": "Check-In Identity Payment Preflight", "cat": "human_approval_review", "score": 49, "sources": ["mews.connector_api", "stripe.payment_intents", "schema.lodging_reservation"], "one": "Preflight guest check-in by reservation, identity status, deposit, payment authorization, room readiness, policy exceptions, and staff approval.", "problem": "Agents need check-in receipts before issuing keys or capturing guarantees.", "receipts": ["reservation_ref", "identity_status", "payment_ref", "room_readiness", "decision"], "forbidden": ["check_in_without_identity_or_payment_policy", "capture_deposit_without_authority", "issue_access_without_room_readiness"]},
    {"id": "hospitality.housekeeping_turnover_task_packet", "name": "Housekeeping Turnover Task Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["mews.connector_api", "oracle.hospitality_integration"], "one": "Create housekeeping turnover packets with room, departure/arrival times, status, priority, tasks, inspections, lost/found markers, and completion evidence.", "problem": "Agents need room-turnover receipts before marking rooms ready.", "receipts": ["room_ref", "task_count", "inspection_status", "arrival_deadline", "completion_status"], "forbidden": ["mark_room_ready_without_inspection", "hide_lost_found_or_maintenance_issue", "assign_safety_sensitive_task_without_policy"]},
    {"id": "hospitality.maintenance_guest_issue_route", "name": "Maintenance Guest Issue Route", "cat": "workflow_orchestration", "score": 48, "sources": ["mews.connector_api", "oracle.hospitality_integration"], "one": "Route guest maintenance issues by room, severity, safety flag, guest impact, SLA, technician skill, parts, out-of-order decision, and closure evidence.", "problem": "Agents need hotel maintenance routing receipts before room or guest-impact actions.", "receipts": ["issue_ref", "room_ref", "severity", "sla_due_at", "decision"], "forbidden": ["ignore_safety_or_guest_impact", "mark_issue_closed_without_evidence", "take_room_out_of_order_without_authority"]},
    {"id": "hospitality.hotel_charge_refund_adjustment_gate", "name": "Hotel Charge Refund Adjustment Gate", "cat": "finance_accounting", "score": 50, "sources": ["mews.connector_api", "stripe.refunds", "schema.lodging_reservation"], "one": "Gate lodging folio charges, adjustments, deposits, refunds, no-show fees, taxes, service recovery credits, and approval authority.", "problem": "Agents must not mutate guest folios or refunds without financial receipts.", "receipts": ["reservation_ref", "folio_ref", "charge_or_refund_amount", "reason_code", "decision"], "forbidden": ["post_charge_or_refund_without_approval", "hide_tax_or_fee_basis", "promise_service_credit_without_policy"]},
    {"id": "reservations.restaurant_table_reservation_packet", "name": "Restaurant Table Reservation Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["schema.food_reservation", "schema.reservation", "opentravel.home"], "one": "Prepare restaurant reservation packets with party size, start/end time, table/area, contact scope, notes, dietary/accessibility needs, deposit, and policy.", "problem": "Agents need table reservation receipts before booking or changing dining plans.", "receipts": ["reservation_ref", "party_size", "start_time", "table_scope", "decision"], "forbidden": ["book_or_change_table_without_guest_consent", "expose_dietary_or_accessibility_notes_without_scope", "hide_deposit_or_cancellation_policy"]},
    {"id": "reservations.no_show_cancellation_policy_gate", "name": "No-Show Cancellation Policy Gate", "cat": "human_approval_review", "score": 49, "sources": ["schema.reservation", "schema.lodging_reservation", "schema.food_reservation", "stripe.refunds"], "one": "Gate no-show and cancellation actions by reservation, deadline, supplier policy, deposit/penalty, guest communication, refund estimate, and approval.", "problem": "Agents need policy receipts before charging, refunding, canceling, or marking no-shows.", "receipts": ["reservation_ref", "policy_ref", "deadline", "penalty_amount", "decision"], "forbidden": ["charge_no_show_without_policy_and_approval", "cancel_without_consent_or_authority", "hide_refund_or_penalty_estimate"]},
    {"id": "events.event_listing_structured_data_validate", "name": "Event Listing Structured Data Validate", "cat": "data_validation", "score": 49, "sources": ["ticketmaster.discovery_api", "schema.event", "schema.ticket"], "one": "Validate event listings with name, venue, timezone, dates, status, performer, offers, images, accessibility, source, locale, and structured-data parity.", "problem": "Agents need event listing receipts before publishing or recommending events.", "receipts": ["event_ref", "venue_ref", "timezone", "validation_error_count", "decision"], "forbidden": ["publish_event_with_wrong_date_or_venue", "invent_offer_or_performer", "hide_accessibility_or_status_marker"]},
    {"id": "events.ticket_inventory_availability_snapshot", "name": "Ticket Inventory Availability Snapshot", "cat": "context_freshness", "score": 49, "sources": ["ticketmaster.discovery_api", "ticketmaster.partner_api", "schema.ticket"], "one": "Snapshot ticket availability by event, venue, section, row, price level, inventory type, sale window, fees, accessibility, and source freshness.", "problem": "Agents need ticket availability receipts before reserve or purchase flows.", "receipts": ["event_ref", "venue_ref", "ticket_scope", "availability_status", "freshness_status"], "forbidden": ["quote_ticket_availability_from_stale_source", "hide_fee_or_inventory_type", "misrepresent_accessible_seating"]},
    {"id": "ticketing.ticket_reserve_cart_hold_gate", "name": "Ticket Reserve Cart Hold Gate", "cat": "human_approval_review", "score": 50, "sources": ["ticketmaster.partner_api", "schema.ticket", "schema.event_reservation"], "one": "Gate ticket cart holds by event, seat/area, quantity, best-available fallback, price, fees, captcha/partner requirements, hold expiry, and user approval.", "problem": "Agents must not reserve scarce ticket inventory without user and policy receipts.", "receipts": ["event_ref", "cart_ref", "ticket_count", "hold_expires_at", "decision"], "forbidden": ["reserve_ticket_without_user_approval", "hide_hold_expiry_or_best_available_fallback", "hold_scarce_inventory_without_cleanup"]},
    {"id": "ticketing.ticket_order_commit_approval_gate", "name": "Ticket Order Commit Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["ticketmaster.partner_api", "stripe.payment_intents", "schema.event_reservation"], "one": "Gate ticket order commits by cart, payment, delivery, fees/taxes, transfer restrictions, accessibility, fulfillment, hold expiry, and final approval.", "problem": "Agents must not commit ticket orders or payments without final receipts.", "receipts": ["cart_ref", "payment_ref", "grand_total", "delivery_method", "decision"], "forbidden": ["commit_ticket_order_without_final_approval", "charge_payment_after_hold_expiry", "hide_transfer_or_delivery_restriction"]},
    {"id": "ticketing.ticket_refund_transfer_policy_packet", "name": "Ticket Refund Transfer Policy Packet", "cat": "finance_accounting", "score": 48, "sources": ["ticketmaster.partner_api", "schema.ticket", "stripe.refunds"], "one": "Prepare ticket refund/transfer policy packets with order, event status, transfer eligibility, refund rules, fees, deadline, payout path, and reviewer decision.", "problem": "Agents need ticket policy evidence before refunds, transfers, or support replies.", "receipts": ["order_ref", "event_ref", "transfer_status", "refund_estimate", "decision"], "forbidden": ["promise_ticket_refund_or_transfer_without_policy", "hide_event_status_or_fee", "submit_refund_without_review"]},
    {"id": "events.attendee_calendar_guest_sync_receipt", "name": "Attendee Calendar Guest Sync Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["google.calendar_events", "schema.event", "schema.event_reservation"], "one": "Sync attendee/guest event calendars with event, ticket/reservation, timezone, venue, attachments, attendee visibility, response status, and privacy policy.", "problem": "Agents need calendar sync receipts before creating or updating attendee schedules.", "receipts": ["event_ref", "calendar_event_ref", "attendee_count", "timezone", "decision"], "forbidden": ["write_calendar_without_consent", "expose_guest_list_or_private_link", "reuse_meeting_or_access_details_unsafely"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "flight, hotel, restaurant, ticket, or event reservation created, changed, canceled, held, committed, or refunded without traveler/guest approval, supplier policy, price/penalty, hold expiry, and idempotency receipt", "url": URLS["iata.ndc"], "reason": "Travel and ticketing mutations can create charges, scarce inventory holds, cancellation penalties, and traveler commitments.", "risk": "destructive", "safe_alternative": "Use booking, cancel/change, reserve, commit, refund, and policy approval gates with source receipts."},
    {"item": "guest, traveler, attendee, passenger, or reservation profile over-collected, merged, shared, or synchronized without data minimization, consent/scope, retention policy, and access review", "url": URLS["schema.reservation"], "reason": "Travel and hospitality profiles include sensitive location, identity, payment, preference, accessibility, and itinerary data.", "risk": "privacy", "safe_alternative": "Use data-minimized guest/traveler snapshots and scoped calendar/reservation receipts."},
    {"item": "flight status, hotel availability, ticket availability, event time, room readiness, or table availability presented as current without source freshness, timezone, inventory scope, status, and stale marker", "url": URLS["google.hotel_ari"], "reason": "Travel inventory and event timing are highly time-sensitive and often change quickly.", "risk": "unsafe", "safe_alternative": "Use availability snapshots, status monitors, and calendar packets with freshness and timezone receipts."},
    {"item": "payment capture, lodging folio charge, no-show fee, ticket commit, deposit, refund, or service recovery credit executed from model output without financial source, authority, prior-action history, and audit receipt", "url": URLS["stripe.payment_intents"], "reason": "Financial travel actions are externally visible and can be difficult to unwind.", "risk": "destructive", "safe_alternative": "Use payment, charge, refund, no-show, and service-credit approval gates with audit receipts."},
    {"item": "accessibility, dietary, identity, security-screening, room issue, attendee visibility, or special-assistance details exposed or ignored without scope and policy review", "url": URLS["schema.event_reservation"], "reason": "Guest and attendee support details can be sensitive and operationally important.", "risk": "privacy", "safe_alternative": "Use scoped reservation packets, event calendar sync receipts, and support review gates that preserve privacy and accessibility markers."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({
                "action_id": a["action_id"],
                "display_name": a["display_name"],
                "category": a["category"],
                "teleon_fit_score": a["teleon_fit_score"],
                "primary_runtime": (a.get("runtime_classes") or [""])[0],
                "source_count": len(a.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 37 - Travel, hospitality, reservations, ticketing, events, and guest operations"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and standards-oriented sources used for flight offer/order, lodging ARI/reservation, hotel operations, restaurant reservations, event discovery, ticket reserve/commit, guest profile, calendar sync, and payment/refund worker actions.\n\n{rows}\n")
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
    patterns = [str(a["display_name"]) for a in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["flight order approval workflow", "hotel reservation intake workflow", "ticket reserve commit workflow", "guest issue routing workflow", "calendar itinerary sync workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["flight status monitor endpoint", "hotel ARI freshness endpoint", "ticket hold cleanup endpoint", "reservation policy preflight endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["travel offer normalization worker", "hotel room inventory guard worker", "event availability snapshot worker", "guest profile minimization worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["travel itinerary evidence summary", "hotel policy evidence summary", "ticket availability evidence summary", "guest issue evidence summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["flight offer MCP tool", "lodging reservation MCP tool", "ticket hold MCP tool", "event discovery MCP tool", "guest profile MCP tool"])
    write_json(ROOT / "catalog" / "travel-hospitality-ticketing-guestops-patterns.json", {"schema": "common-capability-actions.travel_hospitality_ticketing_guestops_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "travel-hospitality-ticketing-guestops-worker-actions.md").write_text(f"""# Travel, Hospitality, Reservations, Ticketing, Events, And Guest-Ops Worker Actions

Batch completed: `{NOW}`

This slice adds flight offer/order, fare recheck, seat/baggage ancillary,
flight-status, itinerary calendar, hotel ARI, lodging reservation, room
inventory, guest profile, check-in, housekeeping, maintenance, folio/refund,
restaurant reservation, event listing, ticket availability, ticket reserve,
ticket commit, and attendee calendar capability candidates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Travel and ticketing automation needs sharp separation between evidence
  packets and irreversible mutations such as bookings, cancellations, ticket
  holds, order commits, payments, refunds, and calendar updates.
- Flight and hotel workflows are freshness-sensitive: live price, availability,
  ARI, fare/rate rules, supplier policy, time zones, and hold/booking deadlines
  must be receipts.
- Hospitality and guest operations need data minimization, consent/scope,
  room-readiness, payment guarantee, service recovery, and staff approval
  boundaries.
- Events and ticketing workers need event source, venue, timezone, seat/area,
  accessibility, fee, hold expiry, delivery, transfer, and refund policy
  receipts.

## Honest Gaps

- No package was installed and no IATA, Amadeus, Mews, Oracle Hospitality,
  Google Hotel, Ticketmaster, Google Calendar, Stripe, hotel PMS, booking
  engine, airline, restaurant, venue, ticketing, payment, refund, cloud
  resource, paid API, secret, browser, container, traveler, guest, attendee, or
  reservation account was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local travel, hospitality, ticketing, event,
  payment, calendar, or guest-operations integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "travel-hospitality-ticketing-guestops.md"
    marker = "## Batch 37 Expansion"
    text = path.read_text() if path.exists() else "# Travel / Hospitality / Ticketing / Guest-Ops Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Air travel: flight offer normalization, price recheck, flight order creation,
  order cancel/change gates, seat selection, baggage ancillary packets,
  disruption monitoring, itinerary calendar sync, and air cargo record linkage.
- Hospitality: hotel ARI snapshots, lodging reservation intake, room inventory
  overbooking guards, guest profile minimization, check-in preflight,
  housekeeping turnover, maintenance routing, and folio/refund adjustments.
- Reservations: restaurant table reservation packets and no-show/cancellation
  policy gates.
- Events and ticketing: event structured-data validation, ticket availability,
  ticket reserve/cart hold gates, ticket order commit gates, refund/transfer
  policy packets, and attendee calendar sync.

Primary Batch 37 report:

```text
/home/username/code_projects/common-capability-actions/reports/travel-hospitality-ticketing-guestops-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 37 added travel, hospitality, reservations, ticketing, events, and guest
operations actions. High-fit additions include flight offer normalization,
flight price recheck, flight order creation gates, hotel ARI snapshots, lodging
reservation intake, room inventory guards, check-in preflight, folio/refund
adjustment gates, ticket reserve/cart hold gates, and ticket order commit
approval gates.

Strategic finding:

Teleon should treat travel and hospitality operations as time-sensitive,
policy-heavy, externally visible action governance. Stable CapabilityTasks can
span airlines, hotel PMS systems, ARI feeds, ticketing partners, calendars,
payment providers, cloud functions, K8s workers, and human review only when
source freshness, supplier rules, hold expiry, timezone, accessibility,
privacy, payment, refund, and approval receipts are preserved.

No packages were installed. No IATA, Amadeus, Mews, Oracle Hospitality, Google
Hotel, Ticketmaster, Google Calendar, Stripe, hotel PMS, booking engine,
airline, restaurant, venue, ticketing, payment, refund, cloud resource, paid
API, secret, browser, container, traveler, guest, attendee, or reservation
account was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_37"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/travel-hospitality-ticketing-guestops-worker-actions.md", "source_focus": ["IATA NDC/ONE Record and Amadeus for flight offer, price, booking, seat, baggage, status, order management, and cargo linkage patterns", "Google Hotel ARI, Mews Connector, Oracle Hospitality, OpenTravel, and Schema.org reservations for lodging, room inventory, guest, check-in, restaurant, and hotel operations patterns", "Ticketmaster Discovery/Partner APIs, Google Calendar Events, Schema.org Event/Ticket/Reservation, and Stripe payment/refund docs for event/ticket/calendar/payment patterns"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_37"]["primary_report"], "source_focus": state["batch_37"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 37 - Travel, hospitality, reservations, ticketing, events, and guest operations"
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
- Added `catalog/travel-hospitality-ticketing-guestops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/travel-hospitality-ticketing-guestops-worker-actions.md`.
- Added `use-cases/travel-hospitality-ticketing-guestops.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Travel bookings, ticket holds, ticket commits, payment captures, refunds, room inventory changes, and calendar updates need approval gates.
- Flight and hotel availability are freshness-sensitive and must carry source timestamp, rules, time zone, and expiration/hold markers.
- Guest/traveler/attendee context requires data minimization, consent/scope, retention, and accessibility/privacy markers.
- Ticketing workflows need scarce-inventory cleanup, polling, hold expiry, fees, delivery, transfer, and refund policy receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No IATA, Amadeus, Mews, Oracle Hospitality, Google Hotel, Ticketmaster,
  Google Calendar, Stripe, hotel PMS, booking engine, airline, restaurant,
  venue, ticketing, payment, refund, cloud resource, paid API, secret, browser,
  container, traveler, guest, attendee, or reservation account was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 37" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 37

Completed travel, hospitality, reservations, ticketing, events, and guest operations worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/travel-hospitality-ticketing-guestops-worker-actions.md
```

New high-fit travel and guest-ops candidates:

- `travel.flight_offer_search_normalize_receipt`
- `travel.flight_offer_price_recheck_receipt`
- `travel.flight_order_create_approval_gate`
- `hospitality.hotel_rate_availability_ari_snapshot`
- `hospitality.lodging_reservation_intake_receipt`
- `hospitality.room_inventory_overbooking_guard`
- `hospitality.checkin_identity_payment_preflight`
- `hospitality.hotel_charge_refund_adjustment_gate`
- `ticketing.ticket_reserve_cart_hold_gate`
- `ticketing.ticket_order_commit_approval_gate`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
