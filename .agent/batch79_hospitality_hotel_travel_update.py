#!/usr/bin/env python3
"""Append Batch 79 hospitality, hotel, event, spa, wellness, and travel service actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:25:12Z"
BATCH = 79
SLICE = "hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows"
NEXT_SLICE = "consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows"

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
    ("doj.ada_2010_standards", "ADA 2010 Standards for Accessible Design", "https://www.ada.gov/law-and-regs/design-standards/2010-stds/", "U.S. Department of Justice", "Official DOJ ADA context for accessible design requirements relevant to lodging, assembly areas, routes, pools, and public accommodations."),
    ("doj.ada_service_animals", "ADA Service Animals", "https://www.ada.gov/resources/service-animals-2010-requirements/", "U.S. Department of Justice", "Official DOJ ADA context for service animal rules in public accommodations."),
    ("fema.usfa_fire_safe_hotels", "USFA Fire-Safe Hotels and Motels", "https://apps.usfa.fema.gov/hotel/", "U.S. Fire Administration", "Official FEMA/USFA context for fire-safe lodging information for federal travelers."),
    ("fema.ready_business", "Ready.gov Business", "https://www.ready.gov/business", "Ready.gov", "Official emergency preparedness context for business continuity and emergency planning."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC context for unfair or deceptive fees and total-price disclosure concerns."),
    ("ftc.hotel_resort_fees_report", "FTC Economic Analysis of Hotel Resort Fees", "https://www.ftc.gov/reports/economic-analysis-hotel-resort-fees", "U.S. Federal Trade Commission", "Official FTC context for hotel resort fee economics and consumer price-disclosure concerns."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security in hospitality payments."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for slips, trips, falls, walking-working surfaces, and workplace safety hazards."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("epa.bed_bugs", "EPA Bed Bugs", "https://www.epa.gov/bedbugs", "U.S. EPA", "Official EPA context for bed bug identification, prevention, response, and pesticide-safety considerations."),
    ("epa.indoor_air_quality", "EPA Indoor Air Quality", "https://www.epa.gov/indoor-air-quality-iaq", "U.S. EPA", "Official EPA context for indoor air quality in buildings."),
    ("cdc.legionella_building_water_systems", "CDC Legionella Building Water Systems", "https://www.cdc.gov/legionella/php/building-water-system/index.html", "CDC", "Official CDC context for Legionella risk management in building water systems."),
    ("cdc.mahc", "CDC Model Aquatic Health Code", "https://www.cdc.gov/healthy-swimming/php/mahc/index.html", "CDC", "Official CDC context for aquatic venue health and safety through the Model Aquatic Health Code."),
    ("cdc.hot_tub_user_information", "CDC Hot Tub User Information", "https://www.cdc.gov/healthy-swimming/safety/hot-tub-user-information.html", "CDC", "Official CDC context for hot tub health and safety considerations."),
    ("cdc.travelers_health_destinations", "CDC Travelers' Health Destinations", "https://wwwnc.cdc.gov/travel/destinations/list", "CDC", "Official CDC context for destination-specific traveler health information."),
    ("state.travel_advisories", "U.S. State Department Travel Advisories", "https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html/", "U.S. Department of State", "Official State Department context for country travel advisories."),
    ("dot.airconsumer_refunds", "DOT Airline Refunds", "https://www.transportation.gov/airconsumer/refunds", "U.S. Department of Transportation", "Official DOT context for airline refunds and consumer rights."),
    ("dot.airline_customer_service_dashboard", "DOT Airline Customer Service Dashboard", "https://www.transportation.gov/airconsumer/airline-customer-service-dashboard", "U.S. Department of Transportation", "Official DOT context for airline customer-service commitments."),
    ("tsa.travel", "TSA Travel", "https://www.tsa.gov/travel", "TSA", "Official TSA context for traveler screening and travel preparation."),
    ("opentravel.specifications", "OpenTravel Specifications", "https://opentravel.org/", "OpenTravel Alliance", "Primary OpenTravel context for travel industry specifications and message models."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
    ("energystar.portfolio_manager", "ENERGY STAR Portfolio Manager", "https://portfoliomanager.energystar.gov/pm/", "ENERGY STAR", "Official ENERGY STAR context for building energy, water, waste, and emissions benchmarking."),
    ("nfpa.life_safety_code", "NFPA 101 Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101", "NFPA", "Primary NFPA context for life safety code development and egress/fire-safety concepts."),
    ("cdc.vessel_sanitation_program", "CDC Vessel Sanitation Program", "https://www.cdc.gov/vessel-sanitation/index.html", "CDC", "Official CDC context for sanitation inspections and public-health practices in passenger-vessel hospitality."),
    ("cpsc.public_playgrounds", "CPSC Public Playground Safety", "https://www.cpsc.gov/safety-education/safety-guides/playgrounds/public-playground-safety-handbook", "U.S. Consumer Product Safety Commission", "Official CPSC context for public playground safety guidance relevant to guest amenity areas."),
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
        "deterministic_first_path": str(spec.get("det", "collect_hospitality_hotel_guest_event_spa_travel_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_hospitality_hotel_guest_event_spa_wellness_or_travel_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "property_guest_event_or_trip_scope_recorded", "policy_safety_or_service_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + property_room_guest_event_trip_or_asset_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_hospitality_hotel_guest_event_spa_travel_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_hospitality_hotel_guest_event_spa_wellness_or_travel_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "assign_charge_refund_deny_access_or_clear_safety_status_without_policy_source_and_approval_receipts",
                "expose_guest_payment_identity_health_accessibility_or_travel_data_without_privacy_scope_and_authorized_recipient_review",
                "treat_unreviewed_hospitality_hotel_guest_event_spa_or_travel_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "property_room_guest_event_trip_or_asset_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "hotel.accessible_room_inventory_assignment_packet", "name": "Accessible Room Inventory Assignment Packet", "cat": "security_compliance", "score": 49, "sources": ["doj.ada_2010_standards"], "one": "Validate accessible room inventory and assignment with room features, reservation request, route/amenity access, hold status, override reason, and reviewer decision.", "problem": "Agents need accessibility receipts before assigning, moving, or releasing accessible lodging inventory.", "receipts": ["property_ref", "reservation_ref", "room_ref", "accessibility_feature_status", "decision"], "forbidden": ["release_or_reassign_accessible_room_without_feature_request_route_and_review_receipts", "hide_accessibility_feature_or_route_gap", "treat_generic_room_type_as_accessible_inventory"]},
    {"id": "hotel.service_animal_policy_response_packet", "name": "Service Animal Policy Response Packet", "cat": "human_approval_review", "score": 48, "sources": ["doj.ada_service_animals", "doj.ada_2010_standards"], "one": "Prepare service-animal accommodation evidence with guest request, permitted questions, animal role, restricted areas, staff response, fees exclusion, and review.", "problem": "Agents need service-animal receipts before messaging guests or applying pet/cleaning policies.", "receipts": ["guest_ref", "reservation_ref", "request_ref", "policy_response_status", "decision"], "forbidden": ["deny_or_fee_service_animal_without_ada_policy_and_review_receipts", "request_medical_documentation_or_unapproved_proof", "expose_guest_disability_context_without_scope"]},
    {"id": "hotel.fire_safe_lodging_registry_packet", "name": "Fire-Safe Lodging Registry Packet", "cat": "security_compliance", "score": 48, "sources": ["fema.usfa_fire_safe_hotels", "nfpa.life_safety_code"], "one": "Review lodging fire-safety evidence with property, registry/listing status, alarm/sprinkler context, inspection date, life-safety caveat, and booking decision.", "problem": "Agents need fire-safety receipts before routing compliant lodging programs or group-travel bookings.", "receipts": ["property_ref", "registry_status", "inspection_or_listing_date", "life_safety_status", "decision"], "forbidden": ["market_or_route_lodging_as_fire_safe_without_registry_and_life_safety_receipts", "hide_listing_expiration_or_unknown_status", "treat_registry_listing_as_full_code_inspection"]},
    {"id": "hotel.total_price_resort_fee_disclosure_packet", "name": "Total Price Resort Fee Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.junk_fees_rule", "ftc.hotel_resort_fees_report"], "one": "Validate lodging price disclosure with base rate, mandatory fees, taxes, resort/amenity fee, channel, display order, booking step, and approval.", "problem": "Agents need fee-disclosure receipts before publishing rates or booking offers.", "receipts": ["property_ref", "rate_plan_ref", "mandatory_fee_status", "channel_ref", "decision"], "forbidden": ["publish_or_book_lodging_offer_without_total_price_and_mandatory_fee_receipts", "hide_resort_or_cleaning_fee_until_late_step", "mix_optional_and_mandatory_fees_without_label"]},
    {"id": "hotel.payment_card_incidental_authorization_packet", "name": "Payment Card Incidental Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["pci.dss_standards", "ftc.junk_fees_rule"], "one": "Review card and incidental authorization evidence with folio, card-present/card-not-present status, authorization amount, disclosure, PCI scope, refund/release route, and decision.", "problem": "Agents need payment receipts before charging, holding, refunding, or escalating hospitality folios.", "receipts": ["folio_ref", "payment_ref", "authorization_amount", "disclosure_status", "decision"], "forbidden": ["charge_or_hold_card_without_authorization_disclosure_pci_scope_and_decision_receipts", "store_sensitive_card_data_outside_pci_scope", "hide_incidental_hold_or_release_timing"]},
    {"id": "hotel.housekeeping_turnover_quality_safety_packet", "name": "Housekeeping Turnover Quality Safety Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["osha.slips_trips_falls", "cdc.vessel_sanitation_program"], "one": "Track room turnover evidence with room, cleaning checklist, linen/amenity status, safety hazards, supervisor inspection, guest-ready decision, and exception notes.", "problem": "Agents need turnover receipts before marking hotel rooms clean, inspected, and guest-ready.", "receipts": ["property_ref", "room_ref", "turnover_task_ref", "inspection_status", "decision"], "forbidden": ["mark_room_guest_ready_without_cleaning_inspection_safety_and_exception_receipts", "hide_slip_trip_biohazard_or_damage_issue", "reuse_turnover_receipt_across_rooms"]},
    {"id": "hotel.bed_bug_guest_room_response_packet", "name": "Bed Bug Guest Room Response Packet", "cat": "customer_support", "score": 48, "sources": ["epa.bed_bugs", "osha.slips_trips_falls"], "one": "Coordinate suspected bed bug response with room, guest report, evidence/photo, inspection, isolation, remediation vendor, room move, compensation route, and closure.", "problem": "Agents need bed bug receipts before moving guests, reopening rooms, or closing complaints.", "receipts": ["property_ref", "room_ref", "guest_report_ref", "inspection_status", "decision"], "forbidden": ["reopen_or_dismiss_bed_bug_report_without_inspection_remediation_and_guest_response_receipts", "hide_photo_or_vendor_result", "share_guest_identity_beyond_authorized_scope"]},
    {"id": "hotel.legionella_water_management_packet", "name": "Legionella Water Management Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.legionella_building_water_systems", "cdc.mahc"], "one": "Review water management evidence with property, water system, control locations, temperature/disinfectant measures, stagnation event, corrective action, and reviewer decision.", "problem": "Agents need water-system receipts before reopening rooms, pools, spas, or affected buildings after water-risk events.", "receipts": ["property_ref", "water_system_ref", "control_measure_status", "corrective_action_status", "decision"], "forbidden": ["declare_water_system_safe_without_control_measure_monitoring_and_corrective_action_receipts", "hide_stagnation_or_hot_tub_link", "treat_screening_as_lab_clearance_without_review"]},
    {"id": "hotel.pool_spa_mahc_operations_packet", "name": "Pool Spa MAHC Operations Packet", "cat": "data_validation", "score": 49, "sources": ["cdc.mahc", "cdc.hot_tub_user_information"], "one": "Validate aquatic amenity operations with pool/spa, disinfectant, pH, temperature, bather load, safety equipment, closure threshold, and operator approval.", "problem": "Agents need pool/spa receipts before opening aquatic amenities or closing chemical excursions.", "receipts": ["property_ref", "aquatic_venue_ref", "chemical_reading_status", "safety_equipment_status", "decision"], "forbidden": ["open_pool_or_spa_without_disinfectant_ph_temperature_safety_and_operator_receipts", "hide_out_of_range_reading_or_bather_load", "override_closure_threshold_without_review"]},
    {"id": "hotel.energy_water_benchmark_packet", "name": "Hotel Energy Water Benchmark Packet", "cat": "context_freshness", "score": 47, "sources": ["energystar.portfolio_manager", "epa.indoor_air_quality"], "one": "Refresh hotel building benchmark evidence with property, meters, occupancy, floor area, energy/water/waste metrics, indoor-air caveats, period, and source hash.", "problem": "Agents need benchmark receipts before ESG, owner reporting, utility budgeting, or facility improvement recommendations.", "receipts": ["property_ref", "reporting_period", "meter_count", "benchmark_status", "source_hash"], "forbidden": ["publish_hotel_benchmark_without_property_meter_period_occupancy_and_source_receipts", "hide_missing_meter_or_occupancy_caveat", "compare_properties_without_use_type_context"]},
    {"id": "hotel.indoor_air_quality_guest_comfort_packet", "name": "Indoor Air Quality Guest Comfort Packet", "cat": "context_verification", "score": 47, "sources": ["epa.indoor_air_quality", "cdc.legionella_building_water_systems"], "one": "Triage indoor-air and comfort complaints with room/area, odor/humidity/ventilation signal, sensor or inspection source, work order, guest impact, and decision.", "problem": "Agents need IAQ receipts before moving guests, closing complaints, or escalating building investigations.", "receipts": ["property_ref", "room_or_area_ref", "complaint_ref", "inspection_status", "decision"], "forbidden": ["close_iaq_or_comfort_complaint_without_room_source_inspection_and_work_order_receipts", "hide_mold_water_or_ventilation_signal", "treat_sensor_reading_as_health_diagnosis"]},
    {"id": "hotel.lost_found_guest_property_chain_packet", "name": "Lost Found Guest Property Chain Packet", "cat": "data_validation", "score": 47, "sources": ["nist.privacy_framework"], "one": "Track lost-and-found custody with item description, finder, location, guest claim, identity check, storage, release/shipping, privacy scope, and decision.", "problem": "Agents need custody receipts before releasing or shipping guest property.", "receipts": ["property_ref", "item_ref", "claimant_ref", "custody_status", "decision"], "forbidden": ["release_or_ship_guest_property_without_item_custody_claimant_identity_and_privacy_receipts", "expose_guest_stay_or_contact_data_without_scope", "merge_similar_items_without_review"]},
    {"id": "guest.privacy_preference_minimization_packet", "name": "Guest Privacy Preference Minimization Packet", "cat": "context_verification", "score": 49, "sources": ["nist.privacy_framework", "pci.dss_standards"], "one": "Create guest profile evidence with purpose, consent/preference, retention scope, payment separation, loyalty identifiers, data minimization, and reviewer status.", "problem": "Agents need guest-profile receipts before personalization, service messaging, or data sharing.", "receipts": ["guest_profile_ref", "purpose_ref", "preference_status", "retention_scope", "decision"], "forbidden": ["personalize_or_share_guest_profile_without_purpose_preference_minimization_and_review_receipts", "mix_payment_card_data_into_profile_context", "retain_sensitive_guest_notes_without_scope"]},
    {"id": "guest.service_recovery_refund_comp_packet", "name": "Guest Service Recovery Refund Comp Packet", "cat": "customer_support", "score": 48, "sources": ["ftc.junk_fees_rule", "pci.dss_standards"], "one": "Review service recovery with complaint, stay/event, charge, refund/comp authority, guest communication, tax/fee caveat, payment route, and approval.", "problem": "Agents need refund/comp receipts before adjusting folios, issuing credits, or promising compensation.", "receipts": ["guest_ref", "folio_or_order_ref", "complaint_ref", "refund_or_comp_amount", "decision"], "forbidden": ["issue_refund_comp_or_fee_adjustment_without_charge_authority_payment_and_approval_receipts", "hide_nonrefundable_tax_or_fee_caveat", "promise_compensation_outside_policy"]},
    {"id": "guest.injury_incident_report_packet", "name": "Guest Injury Incident Report Packet", "cat": "human_approval_review", "score": 49, "sources": ["osha.recordkeeping", "osha.slips_trips_falls"], "one": "Prepare guest incident evidence with location, timestamp, injury/near-miss report, witness, photos, hazard condition, immediate action, escalation, and privacy scope.", "problem": "Agents need incident receipts before notifying managers, insurers, legal, or safety teams.", "receipts": ["incident_ref", "property_ref", "location_ref", "hazard_status", "decision"], "forbidden": ["close_or_publish_guest_incident_without_time_location_hazard_witness_and_escalation_receipts", "expose_health_or_identity_context_without_authorized_scope", "treat_guest_report_as_liability_admission"]},
    {"id": "eventvenue.capacity_egress_life_safety_packet", "name": "Capacity Egress Life Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["doj.ada_2010_standards", "nfpa.life_safety_code"], "one": "Validate venue capacity and egress evidence with event layout, occupant load, exits, accessible routes, staff plan, fire/life-safety caveat, and approval.", "problem": "Agents need capacity/egress receipts before approving event setups or room turns.", "receipts": ["venue_ref", "event_ref", "layout_ref", "capacity_status", "decision"], "forbidden": ["approve_event_layout_without_capacity_egress_accessible_route_and_life_safety_receipts", "hide_blocked_exit_or_accessible_route_gap", "treat_planner_diagram_as_code_approval"]},
    {"id": "eventvenue.accessible_seating_assistive_listening_packet", "name": "Accessible Seating Assistive Listening Packet", "cat": "security_compliance", "score": 48, "sources": ["doj.ada_2010_standards"], "one": "Review accessible seating and assistive-listening evidence with event, seat map, companion seats, sightlines, device inventory, request status, and decision.", "problem": "Agents need accessible-seating receipts before publishing venue maps or assigning seats.", "receipts": ["venue_ref", "event_ref", "seatmap_ref", "accessible_inventory_status", "decision"], "forbidden": ["publish_or_assign_event_seating_without_accessible_companion_and_assistive_listening_receipts", "hide_obstructed_sightline_or_inventory_gap", "release_accessible_seats_without_policy_review"]},
    {"id": "eventvenue.ticket_fee_disclosure_packet", "name": "Ticket Fee Disclosure Packet", "cat": "legal_ops", "score": 48, "sources": ["ftc.junk_fees_rule"], "one": "Validate event ticket price disclosure with base price, mandatory fees, taxes, delivery charges, channel, timing, refund terms, and approval.", "problem": "Agents need ticket-fee receipts before publishing event offers or checkout flows.", "receipts": ["event_ref", "ticket_offer_ref", "mandatory_fee_status", "channel_ref", "decision"], "forbidden": ["publish_event_ticket_offer_without_total_price_fee_tax_and_refund_term_receipts", "hide_mandatory_fee_until_checkout", "label_required_fee_as_optional"]},
    {"id": "eventvenue.emergency_weather_action_packet", "name": "Event Emergency Weather Action Packet", "cat": "notification_alerting", "score": 49, "sources": ["fema.ready_business", "state.travel_advisories"], "one": "Prepare event emergency evidence with weather/security/travel risk, venue plan, shelter/evacuation route, staff roles, guest communications, trigger, and approval.", "problem": "Agents need emergency-action receipts before postponing, evacuating, or messaging attendees.", "receipts": ["event_ref", "risk_source_ref", "action_plan_ref", "communication_status", "decision"], "forbidden": ["send_event_emergency_instruction_without_risk_source_plan_trigger_and_approval_receipts", "hide_accessibility_or_shelter_gap", "treat_travel_advisory_as_event_cancellation_authority"]},
    {"id": "spa.treatment_consent_contraindication_packet", "name": "Spa Treatment Consent Contraindication Packet", "cat": "human_approval_review", "score": 48, "sources": ["nist.privacy_framework", "cdc.hot_tub_user_information"], "one": "Review spa treatment evidence with service, consent, contraindication screen, practitioner, product/equipment, guest privacy scope, adverse-event route, and decision.", "problem": "Agents need consent and contraindication receipts before booking, changing, or documenting spa/wellness services.", "receipts": ["guest_ref", "appointment_ref", "treatment_ref", "screen_status", "decision"], "forbidden": ["book_or_perform_spa_treatment_without_consent_contraindication_and_practitioner_receipts", "expose_health_or_wellness_context_without_scope", "treat_screening_as_medical_advice"]},
    {"id": "spa.hot_tub_chemical_log_packet", "name": "Hot Tub Chemical Log Packet", "cat": "data_ingestion", "score": 49, "sources": ["cdc.hot_tub_user_information", "cdc.mahc"], "one": "Record hot-tub operations with disinfectant, pH, temperature, bather load, closure threshold, corrective action, reopening check, and operator signoff.", "problem": "Agents need hot-tub receipts before opening or reopening spa amenities.", "receipts": ["property_ref", "spa_or_hot_tub_ref", "chemical_reading_status", "closure_status", "decision"], "forbidden": ["open_or_reopen_hot_tub_without_chemical_temperature_closure_and_operator_receipts", "hide_out_of_range_reading_or_crowding", "reuse_pool_log_for_hot_tub"]},
    {"id": "wellness.fitness_equipment_room_safety_packet", "name": "Fitness Equipment Room Safety Packet", "cat": "security_compliance", "score": 47, "sources": ["cpsc.public_playgrounds", "osha.slips_trips_falls"], "one": "Inspect guest fitness or amenity safety with equipment, floor/clearance, signage, maintenance, incident history, accessibility caveat, and reopen decision.", "problem": "Agents need amenity safety receipts before opening gyms, playgrounds, or guest recreation areas.", "receipts": ["property_ref", "amenity_ref", "equipment_ref", "inspection_status", "decision"], "forbidden": ["open_guest_amenity_without_equipment_floor_signage_maintenance_and_inspection_receipts", "hide_out_of_service_or_trip_hazard", "treat_playground_guidance_as_equipment_certification"]},
    {"id": "travelservice.travel_advisory_health_packet", "name": "Travel Advisory Health Packet", "cat": "context_freshness", "score": 48, "sources": ["state.travel_advisories", "cdc.travelers_health_destinations"], "one": "Refresh destination advisory evidence with destination, travel dates, advisory level, health notices, traveler profile caveats, source timestamp, and communication decision.", "problem": "Agents need travel-advisory receipts before trip alerts, itinerary changes, or guest messaging.", "receipts": ["trip_ref", "destination_ref", "advisory_source", "health_notice_status", "decision"], "forbidden": ["send_travel_advisory_or_change_recommendation_without_destination_date_source_and_caveat_receipts", "hide_source_timestamp_or_profile_limitation", "treat_advisory_as_legal_travel_ban"]},
    {"id": "travelservice.air_disruption_hotel_voucher_packet", "name": "Air Disruption Hotel Voucher Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dot.airconsumer_refunds", "dot.airline_customer_service_dashboard"], "one": "Coordinate disruption support with flight, carrier commitment, cancellation/delay reason, refund/voucher eligibility, hotel/meal transport offer, guest acceptance, and receipt.", "problem": "Agents need disruption receipts before promising hotels, vouchers, refunds, or travel-service compensation.", "receipts": ["trip_ref", "flight_ref", "carrier_ref", "eligibility_status", "decision"], "forbidden": ["promise_air_disruption_hotel_voucher_refund_or_meal_without_carrier_commitment_and_eligibility_receipts", "hide_refund_right_or_acceptance_status", "reuse_policy_for_different_carrier"]},
    {"id": "travelservice.identity_document_preflight_packet", "name": "Identity Document Travel Preflight Packet", "cat": "data_validation", "score": 48, "sources": ["tsa.travel", "state.travel_advisories", "opentravel.specifications"], "one": "Validate trip preflight evidence with itinerary, traveler identity-document status, TSA/security caveats, destination advisory, ticket/reservation reference, and privacy scope.", "problem": "Agents need travel preflight receipts before check-in reminders, document warnings, or itinerary support.", "receipts": ["trip_ref", "traveler_ref", "document_status", "destination_ref", "decision"], "forbidden": ["send_identity_document_or_travel_preflight_instruction_without_itinerary_destination_source_and_privacy_receipts", "store_identity_documents_without_scope", "treat_general_tsa_guidance_as_entry_permission"]},
]

QUARANTINE = [
    {"item": "Hotel accessibility, accessible-room, service-animal, or event accessible-seating action completed without guest request, room/seat features, route/amenity status, ADA source, exception reason, and reviewer receipts", "url": URLS["doj.ada_2010_standards"], "reason": "Accessibility shortcuts can deny accommodations, misrepresent inventory, or expose sensitive guest context.", "risk": "privacy", "safe_alternative": "Use accessible room assignment, service animal response, and accessible seating packets."},
    {"item": "Hotel fire, life-safety, pool/spa, Legionella, IAQ, pest, fitness, guest-injury, or emergency action completed without property/area, inspection or sensor source, hazard status, corrective action, source authority, and reviewer receipts", "url": URLS["fema.usfa_fire_safe_hotels"], "reason": "Hospitality safety decisions affect guests and staff and can be mistaken for regulatory or engineering determinations.", "risk": "unsafe", "safe_alternative": "Use fire-safe lodging, water management, pool/spa, IAQ, bed bug, amenity safety, incident, and emergency packets."},
    {"item": "Hotel pricing, resort fee, ticket fee, incidental authorization, refund, voucher, or service recovery action completed without offer/folio, mandatory fee, payment authorization, refund/comp authority, customer-facing channel, and approval receipts", "url": URLS["ftc.junk_fees_rule"], "reason": "Pricing and compensation shortcuts can mislead customers, mishandle payment data, or promise benefits outside policy.", "risk": "unsafe", "safe_alternative": "Use total-price disclosure, payment authorization, ticket fee, service recovery, and air disruption voucher packets."},
    {"item": "Guest profile, lost-and-found, spa consent, health/wellness, travel document, or advisory action completed without purpose, privacy scope, retention, authorized recipient, guest/trip reference, and reviewer receipts", "url": URLS["nist.privacy_framework"], "reason": "Guest, health, payment, identity, and travel data require minimization, purpose limitation, and careful access control.", "risk": "privacy", "safe_alternative": "Use guest privacy, lost-found custody, spa consent, travel advisory, and identity-document preflight packets."},
    {"item": "Travel advisory, airline refund, disruption, destination health, itinerary, or event emergency instruction completed without source timestamp, destination/date scope, carrier/policy source, eligibility, communication status, and approval receipts", "url": URLS["state.travel_advisories"], "reason": "Travel-service automation can confuse advisories, rights, eligibility, and emergency instructions if not source-backed and scoped.", "risk": "unsafe", "safe_alternative": "Use travel advisory health, air disruption voucher, identity preflight, and event emergency action packets."},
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
    marker = "## Batch 79 - Hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for ADA accessible design/service animals, USFA fire-safe lodging, Ready.gov business preparedness, FTC fee disclosure, PCI DSS, OSHA slips/recordkeeping, EPA bed bugs/IAQ, CDC Legionella/MAHC/hot tub/traveler health/VSP, State Department travel advisories, DOT airline refunds/customer-service dashboard, TSA travel, OpenTravel specifications, NIST privacy, ENERGY STAR Portfolio Manager, NFPA 101, and CPSC public playground safety workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["hotel accessibility service workflow", "hotel life safety and water management workflow", "event venue capacity accessibility workflow", "spa wellness consent workflow", "travel disruption advisory workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["accessible room hold validation endpoint", "hotel total price fee disclosure endpoint", "guest incident intake endpoint", "event ticket fee disclosure endpoint", "travel advisory refresh endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["hotel water management evidence worker", "lost-found custody reconciliation worker", "event life safety layout review worker", "pool spa chemical log review worker", "air disruption voucher eligibility worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["ADA hospitality caveat reviewer", "hotel fee disclosure reviewer", "guest privacy minimization reviewer", "event emergency instruction caveat reviewer", "travel advisory source freshness reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["hotel accessibility MCP tool", "guest service recovery MCP tool", "event venue safety MCP tool", "spa consent MCP tool", "travel advisory MCP tool"])
    write_json(ROOT / "catalog" / "hospitality-hotel-event-spa-travel-patterns.json", {"schema": "common-capability-actions.hospitality_hotel_event_spa_travel_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "hospitality-hotel-event-spa-travel-worker-actions.md").write_text(f"""# Hospitality Operations, Hotel Facilities, Guest Experience, Event Venues, Spa/Wellness, And Travel Service Worker Actions

Batch 79 completed: `{NOW}`

This slice adds accessible room assignment, service-animal response, fire-safe
lodging registry checks, total price/resort fee disclosure, payment-card
incidental authorization, room turnover quality, bed bug response, Legionella
water management, pool/spa operations, energy/water benchmarking, indoor-air
complaints, lost-and-found custody, guest privacy minimization, service
recovery/refund/comp review, guest injury incident reporting, event capacity and
egress, accessible seating and assistive listening, event ticket fee disclosure,
event emergency/weather actions, spa consent/contraindication screening, hot-tub
chemical logs, fitness/amenity safety, travel advisory health refresh, air
disruption hotel voucher eligibility, and identity-document travel preflight.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Hotel workflows need property, room, accessibility, safety, fee, payment,
  maintenance, water, IAQ, pest, turnover, and guest-impact receipts.
- Guest workflows need purpose, privacy scope, payment separation, complaint,
  incident, custody, health/wellness, and authorized-recipient receipts.
- Event workflows need capacity, egress, accessible seating, assistive
  listening, ticket-fee, weather/security trigger, communication, and approval
  receipts.
- Spa/wellness and travel-service workflows need consent, contraindication,
  chemical/safety logs, destination/date scope, advisory source timestamp,
  carrier policy, eligibility, and trip-document receipts.

## Honest Gaps

- No package was installed and no ADA/DOJ, FEMA/USFA, FTC, PCI, OSHA, EPA, CDC,
  State Department, DOT, TSA, OpenTravel, NIST, ENERGY STAR, NFPA, CPSC, cloud
  resource, paid API, secret, browser, container, hotel PMS, payment system,
  event ticketing system, spa system, travel system, or production hospitality
  system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local hospitality, hotel, guest,
  event, spa/wellness, travel, payment, accessibility, or facility integration
  is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "hospitality-hotel-event-spa-travel.md"
    marker = "## Batch 79 Expansion"
    text = path.read_text() if path.exists() else "# Hospitality / Hotel / Event / Spa / Travel Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Hotel operations: accessible room assignment, service animals, fire-safe
  lodging, fee disclosure, payment authorization, housekeeping, bed bug response,
  water management, pool/spa operations, benchmarking, IAQ, and lost-and-found.
- Guest experience: privacy minimization, service recovery, refunds/comps,
  incident reporting, property safety, and authorized guest communications.
- Events and venues: capacity/egress, accessible seating, assistive listening,
  ticket fee disclosure, emergency/weather action, and attendee communication.
- Spa/wellness and travel service: treatment consent, hot tub logs, fitness
  amenity safety, travel advisories, airline disruption vouchers, and identity
  document preflight.

Representative Batch 79 action IDs:

{action_ids}

Primary Batch 79 report:

```text
/home/username/code_projects/common-capability-actions/reports/hospitality-hotel-event-spa-travel-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 79 added hospitality operations, hotel facilities, guest experience, event
venues, spa/wellness, and travel service workflow actions. High-fit additions
include accessible room assignment, service-animal response, fire-safe lodging,
price/fee disclosure, payment-card authorization, room turnover, bed bug
response, Legionella/water management, pool/spa operations, energy/water
benchmarking, IAQ complaint triage, lost-and-found custody, guest privacy,
service recovery, injury incident reporting, event capacity/egress, accessible
seating/assistive listening, ticket fee disclosure, emergency/weather action,
spa consent, hot-tub chemical logs, fitness/amenity safety, travel advisory
health refresh, air disruption voucher eligibility, and identity-document
travel preflight.

Strategic finding:

Teleon should treat hospitality automation as policy, safety, accessibility,
payment, privacy, and guest-trust evidence work. Agents need property, room,
guest, event, trip, payment, fee, safety, accessibility, source authority,
review, and communication receipts before assigning rooms, charging/refunding,
moving guests, clearing amenities, messaging advisories, or promising
compensation.

No packages were installed. No ADA/DOJ, FEMA/USFA, FTC, PCI, OSHA, EPA, CDC,
State Department, DOT, TSA, OpenTravel, NIST, ENERGY STAR, NFPA, CPSC, cloud,
paid API, secret, browser, container, hotel PMS, payment system, event ticketing
system, spa system, travel system, or production hospitality system was used by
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
        "ADA/DOJ accessible design and service-animal sources, FEMA/USFA fire-safe lodging, Ready.gov preparedness, FTC fee disclosure, PCI DSS, OSHA slips/recordkeeping, EPA bed bugs/IAQ, CDC Legionella/MAHC/hot tub/travel/VSP, State Department advisories, DOT refunds/dashboard, TSA travel, OpenTravel, NIST privacy, ENERGY STAR, NFPA 101, and CPSC public playground safety sources",
        "Hotel workflows covering accessible room assignment, service animals, fire-safe lodging, price/fee disclosure, card authorization, housekeeping, bed bugs, water management, pool/spa logs, benchmarking, IAQ, and lost-and-found",
        "Guest, event, spa, wellness, and travel workflows covering guest privacy, service recovery, incident reporting, capacity/egress, accessible seating, ticket fees, emergency action, consent, hot tub logs, amenity safety, advisories, disruption vouchers, and identity preflight",
    ]
    state["batch_79"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/hospitality-hotel-event-spa-travel-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_79"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 79 - Hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows"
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
- Added `catalog/hospitality-hotel-event-spa-travel-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hospitality-hotel-event-spa-travel-worker-actions.md`.
- Added `use-cases/hospitality-hotel-event-spa-travel.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Hotel workflows need property, room, accessibility, safety, fee, payment,
  maintenance, water, IAQ, pest, turnover, and guest-impact receipts.
- Guest workflows need purpose, privacy scope, payment separation, complaint,
  incident, custody, health/wellness, and authorized-recipient receipts.
- Event workflows need capacity, egress, accessible seating, assistive
  listening, ticket-fee, weather/security trigger, communication, and approval
  receipts.
- Travel workflows need destination/date scope, source timestamp, carrier policy,
  eligibility, communication status, and privacy receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ADA/DOJ, FEMA/USFA, FTC, PCI, OSHA, EPA, CDC, State Department, DOT, TSA,
  OpenTravel, NIST, ENERGY STAR, NFPA, CPSC, cloud resource, paid API, secret,
  browser, container, hotel PMS, payment system, event ticketing system, spa
  system, travel system, or production hospitality system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 79" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 79

Completed hospitality operations, hotel facilities, guest experience, event
venues, spa/wellness, and travel service workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/hospitality-hotel-event-spa-travel-worker-actions.md
```

New high-fit hospitality, hotel, event, spa, wellness, and travel candidates:

- `hotel.accessible_room_inventory_assignment_packet`
- `hotel.service_animal_policy_response_packet`
- `hotel.fire_safe_lodging_registry_packet`
- `hotel.total_price_resort_fee_disclosure_packet`
- `hotel.payment_card_incidental_authorization_packet`
- `hotel.legionella_water_management_packet`
- `hotel.pool_spa_mahc_operations_packet`
- `guest.privacy_preference_minimization_packet`
- `guest.service_recovery_refund_comp_packet`
- `guest.injury_incident_report_packet`
- `eventvenue.capacity_egress_life_safety_packet`
- `eventvenue.accessible_seating_assistive_listening_packet`
- `spa.treatment_consent_contraindication_packet`
- `travelservice.travel_advisory_health_packet`
- `travelservice.air_disruption_hotel_voucher_packet`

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
