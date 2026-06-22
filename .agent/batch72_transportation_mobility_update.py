#!/usr/bin/env python3
"""Append Batch 72 transportation, mobility, transit, fleet, parking, tolling, route, and micromobility actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:19:31Z"
BATCH = 72
SLICE = "transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows"
NEXT_SLICE = "banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows"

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
    ("gtfs.schedule_reference", "GTFS Schedule Reference", "https://gtfs.org/schedule/reference/", "MobilityData / GTFS", "Official GTFS schedule reference for transit agencies, routes, stops, trips, stop times, fares, pathways, transfers, and service calendars."),
    ("gtfs.realtime_reference", "GTFS Realtime Reference", "https://gtfs.org/documentation/realtime/reference/", "MobilityData / GTFS", "Official GTFS Realtime reference for trip updates, vehicle positions, service alerts, freshness, occupancy, and feed entities."),
    ("gtfs.flex_reference", "GTFS Flex / Booking Rules Fields", "https://gtfs.org/schedule/reference/#booking_rulestxt", "MobilityData / GTFS", "Official GTFS context for booking rules, demand-responsive service, flex stops, and rider-facing reservation fields."),
    ("mobilitydata.gbfs", "General Bikeshare Feed Specification", "https://github.com/MobilityData/gbfs/blob/master/gbfs.md", "MobilityData", "Official GBFS repository context for shared micromobility station, vehicle, pricing, geofencing, and system status data."),
    ("omf.mds", "Mobility Data Specification", "https://github.com/openmobilityfoundation/mobility-data-specification", "Open Mobility Foundation", "Official MDS repository context for provider, agency, vehicle, trip, event, and policy data exchange."),
    ("omf.cds", "Curb Data Specification", "https://github.com/openmobilityfoundation/curb-data-specification", "Open Mobility Foundation", "Official CDS repository context for curb zones, events, rates, rules, and curb management workflows."),
    ("usdot.wzdx", "Work Zone Data Exchange", "https://github.com/usdot-jpo-ode/wzdx", "U.S. DOT", "Official WZDx repository context for work zones, road events, lane closures, restrictions, and traveler information."),
    ("datex2.standard", "DATEX II", "https://datex2.eu/", "DATEX II", "Official DATEX II context for traffic, travel, roadworks, parking, and road-network data exchange in Europe."),
    ("google.maps_routes", "Google Maps Routes API", "https://developers.google.com/maps/documentation/routes", "Google Maps Platform", "Official Routes API context for routes, route matrices, travel modes, traffic-aware ETAs, toll info, and route modifiers."),
    ("osrm.api", "OSRM API Documentation", "https://project-osrm.org/docs/v5.24.0/api/", "Project OSRM", "Official OSRM API context for open-source routing, nearest, route, table, match, trip, and tile services."),
    ("osm.overpass_api", "OpenStreetMap Overpass API", "https://wiki.openstreetmap.org/wiki/Overpass_API", "OpenStreetMap Wiki", "Official OSM wiki context for Overpass API queries against OpenStreetMap data."),
    ("fta.ntd", "National Transit Database", "https://www.transit.dot.gov/ntd", "Federal Transit Administration", "Official FTA context for National Transit Database reporting, transit service data, safety, assets, and performance."),
    ("nhtsa.vpic_api", "NHTSA vPIC API", "https://vpic.nhtsa.dot.gov/api/", "NHTSA", "Official NHTSA vPIC API context for vehicle product information, VIN decoding, makes, models, and manufacturers."),
    ("nhtsa.datasets_apis", "NHTSA Datasets and APIs", "https://www.nhtsa.gov/nhtsa-datasets-and-apis", "NHTSA", "Official NHTSA context for recall, complaints, ratings, vehicle safety, and transportation datasets/APIs."),
    ("fmcsa.eld", "FMCSA Electronic Logging Devices", "https://www.fmcsa.dot.gov/hours-service/elds/electronic-logging-devices", "FMCSA", "Official FMCSA context for ELDs, hours of service, driver logs, supporting documents, and compliance boundaries."),
    ("nrel.alt_fuel_stations", "NREL Alternative Fuel Stations API", "https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/", "NREL", "Official NREL context for alternative-fuel and EV charging station data, filters, and location search."),
    ("openchargealliance.ocpp", "Open Charge Point Protocol", "https://openchargealliance.org/protocols/open-charge-point-protocol/", "Open Charge Alliance", "Official OCA context for OCPP charging-station communication, device management, status, transactions, and security profiles."),
    ("evroaming.ocpi", "Open Charge Point Interface", "https://evroaming.org/ocpi/", "EVRoaming Foundation", "Official EVRoaming context for OCPI e-roaming, locations, tariffs, sessions, CDRs, credentials, and tokens."),
    ("ada.transportation", "ADA Transportation", "https://www.ada.gov/topics/transportation/", "ADA.gov", "Official ADA.gov context for transportation accessibility, public transit, paratransit, and nondiscrimination obligations."),
    ("fhwa.operations", "FHWA Operations", "https://ops.fhwa.dot.gov/", "Federal Highway Administration", "Official FHWA operations context for traffic management, traveler information, work zones, and roadway operations."),
    ("epa.smartway", "EPA SmartWay", "https://www.epa.gov/smartway", "EPA", "Official EPA SmartWay context for freight sustainability, carrier performance, emissions, logistics partners, and reporting."),
    ("openlr.standard", "OpenLR", "https://www.openlr-association.com/", "OpenLR Association", "Official OpenLR context for dynamic location referencing and transport-network location exchange."),
    ("apds.parking", "Alliance for Parking Data Standards", "https://www.allianceforparkingdatastandards.org/", "Alliance for Parking Data Standards", "Official APDS context for parking, curb, occupancy, session, rate, and transaction data standards."),
    ("ietf.geojson", "RFC 7946 GeoJSON", "https://www.rfc-editor.org/rfc/rfc7946", "IETF", "Official GeoJSON standard context for geographic coordinates, geometries, feature collections, and spatial data exchange."),
    ("tomp.api", "TOMP-API", "https://github.com/TOMP-WG/TOMP-API", "TOMP Working Group", "Official TOMP-API repository context for transport operator to MaaS provider APIs, bookings, planning, legs, trips, and assets."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "cron_worker", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_transportation_mobility_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_transportation_mobility_safety_financial_or_physical_world_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "transportation_scope_recorded", "freshness_or_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "agency_operator_vehicle_route_trip_or_asset_ref + source_hash + event_time + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_transportation_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_transportation_mobility_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", [
                "publish_route_fare_alert_toll_trip_or_vehicle_decision_without_source_freshness_policy_and_approval_receipts",
                "act_on_physical_mobility_or_safety_state_without_operator_authority_and_public_safety_review",
                "expose_precise_trip_driver_vehicle_or_location_data_without_privacy_scope_and_authorized_recipient_review",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "agency_operator_or_asset_ref", "event_time", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "transit.gtfs_feed_validation_packet", "name": "GTFS Feed Validation Packet", "cat": "data_validation", "score": 50, "sources": ["gtfs.schedule_reference", "gtfs.realtime_reference"], "one": "Validate transit feeds with agency, routes, stops, trips, stop times, calendars, transfers, pathways, fares, feed version, errors, and publish decision.", "problem": "Agents need GTFS receipts before publishing schedules, planning trips, or telling riders that transit data is current.", "receipts": ["feed_ref", "agency_ref", "route_count", "error_count", "decision"], "forbidden": ["publish_gtfs_without_feed_version_and_validation_receipt", "hide_blocking_schedule_errors", "claim_service_coverage_from_stale_feed"]},
    {"id": "transit.gtfs_realtime_trip_update_freshness_packet", "name": "GTFS Realtime Trip Update Freshness Packet", "cat": "context_freshness", "score": 50, "sources": ["gtfs.realtime_reference", "gtfs.schedule_reference"], "one": "Check realtime trip updates against schedule with feed timestamp, entity freshness, delay, skipped stops, cancellations, vehicle linkage, and stale markers.", "problem": "Agents need realtime freshness receipts before ETA, delay, or rider-notification decisions.", "receipts": ["feed_ref", "trip_ref", "feed_timestamp", "stale_entity_count", "decision"], "forbidden": ["notify_riders_from_stale_trip_update", "represent_prediction_as_schedule_fact", "drop_cancellation_or_skipped_stop"]},
    {"id": "transit.service_alert_impact_publish_packet", "name": "Service Alert Impact Publish Packet", "cat": "notification_alerting", "score": 49, "sources": ["gtfs.realtime_reference", "ada.transportation"], "one": "Publish service-alert evidence with affected agency, route, stop, trip, cause, effect, active period, accessibility impact, translations, and approval.", "problem": "Agents need public-alert receipts before pushing service-disruption notifications.", "receipts": ["alert_ref", "affected_entity_count", "active_period", "accessibility_impact", "decision"], "forbidden": ["publish_service_alert_without_affected_entities_and_active_period", "omit_accessibility_or_translation_impact", "send_unapproved_emergency_or_safety_alert"]},
    {"id": "transit.fare_product_capping_packet", "name": "Fare Product Capping Packet", "cat": "finance_accounting", "score": 48, "sources": ["gtfs.schedule_reference"], "one": "Normalize fare products, rider categories, transfers, caps, passes, time windows, zones, payment caveats, and audit evidence.", "problem": "Agents need fare receipts before estimating charges, caps, or eligibility-sensitive payment behavior.", "receipts": ["fare_product_ref", "rider_category", "cap_window", "transfer_rule_count", "decision"], "forbidden": ["quote_fare_or_cap_without_source_and_effective_date", "apply_discount_without_eligibility_rule", "hide_payment_or_transfer_caveat"]},
    {"id": "transit.accessibility_pathways_paratransit_packet", "name": "Accessibility Pathways Paratransit Packet", "cat": "human_approval_review", "score": 50, "sources": ["gtfs.schedule_reference", "gtfs.flex_reference", "ada.transportation"], "one": "Review station pathways, wheelchair boarding, flex booking, paratransit notes, service alternatives, rider communication, and human approval.", "problem": "Agents need accessibility receipts before answering riders or changing trip options for disability-related transport needs.", "receipts": ["station_or_trip_ref", "pathway_ref", "accessibility_status", "booking_rule_ref", "decision"], "forbidden": ["deny_or_change_accessibility_or_paratransit_guidance_without_review", "omit_elevator_pathway_or_boarding_status", "request_excess_sensitive_disability_information"]},
    {"id": "transit.ntd_service_reporting_packet", "name": "NTD Service Reporting Packet", "cat": "data_validation", "score": 48, "sources": ["fta.ntd", "gtfs.schedule_reference"], "one": "Prepare transit reporting evidence with service supplied, service consumed, vehicles, assets, safety, mode, route, period, source tables, and variance checks.", "problem": "Agents need NTD reporting receipts before assembling public-transit performance, funding, or compliance submissions.", "receipts": ["agency_ref", "reporting_period", "mode_ref", "variance_count", "decision"], "forbidden": ["submit_or_report_ntd_metrics_without_source_and_period_receipts", "mix_scheduled_and_actual_service_without_caveat", "hide_asset_or_safety_variance"]},
    {"id": "micromobility.gbfs_station_status_packet", "name": "GBFS Station Status Packet", "cat": "data_ingestion", "score": 49, "sources": ["mobilitydata.gbfs", "ietf.geojson"], "one": "Snapshot shared-mobility station status with bikes/scooters available, docks, disabled state, last reported time, pricing, geometry, and freshness.", "problem": "Agents need GBFS receipts before suggesting vehicles, stations, or availability-dependent trips.", "receipts": ["system_ref", "station_ref", "available_vehicle_count", "last_reported", "decision"], "forbidden": ["recommend_station_from_stale_or_disabled_gbfs_status", "hide_pricing_or_vehicle_type", "expose_user_trip_identity"]},
    {"id": "micromobility.vehicle_availability_rebalance_packet", "name": "Vehicle Availability Rebalance Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["mobilitydata.gbfs", "omf.mds"], "one": "Plan vehicle rebalance with availability, battery/fuel, disabled state, demand zone, operations window, vehicle constraints, and operator approval.", "problem": "Agents need rebalance receipts before moving or dispatching micromobility assets.", "receipts": ["operator_ref", "zone_ref", "vehicle_count", "battery_status", "decision"], "forbidden": ["move_or_dispatch_vehicle_without_operator_policy_and_safety_receipts", "ignore_disabled_low_battery_or_no_parking_zone", "expose_precise_vehicle_history_without_privacy_scope"]},
    {"id": "micromobility.mds_policy_geofence_packet", "name": "MDS Policy Geofence Packet", "cat": "security_compliance", "score": 49, "sources": ["omf.mds", "ietf.geojson"], "one": "Validate agency policies, geofences, caps, parking rules, speed limits, fees, effective dates, operator scope, and compliance decision.", "problem": "Agents need MDS policy receipts before enforcing, explaining, or auditing micromobility geofence rules.", "receipts": ["policy_ref", "geofence_ref", "operator_ref", "effective_date", "decision"], "forbidden": ["enforce_mds_policy_without_effective_date_and_geometry_receipts", "hide_operator_scope_or_fee_rule", "use_policy_to_track_individual_trip_without_privacy_review"]},
    {"id": "micromobility.trip_event_privacy_packet", "name": "Trip Event Privacy Packet", "cat": "security_compliance", "score": 50, "sources": ["omf.mds", "ietf.geojson"], "one": "Gate trip-event use with event type, coarse geography, aggregation threshold, privacy scope, retention, audit purpose, and agency/operator review.", "problem": "Agents need privacy receipts before using detailed micromobility trip or vehicle events.", "receipts": ["event_ref", "aggregation_level", "privacy_threshold", "retention_policy", "decision"], "forbidden": ["publish_or_analyze_identifiable_trip_trace_without_privacy_scope", "drop_aggregation_threshold_or_retention_policy", "reuse_trip_events_for_unapproved_purpose"]},
    {"id": "parking.curb_zone_inventory_packet", "name": "Curb Zone Inventory Packet", "cat": "data_validation", "score": 48, "sources": ["omf.cds", "apds.parking", "ietf.geojson"], "one": "Validate curb zones with geometry, asset inventory, regulations, rates, permitted uses, time windows, loading restrictions, signs, and source authority.", "problem": "Agents need curb-zone receipts before routing loading, parking, delivery, enforcement, or curb-management decisions.", "receipts": ["curb_zone_ref", "geometry_ref", "regulation_count", "rate_ref", "decision"], "forbidden": ["route_or_enforce_curb_use_without_geometry_regulation_and_rate_receipts", "hide_time_window_or_permitted_use", "ignore_conflicting_sign_or_source_authority"]},
    {"id": "parking.session_occupancy_metrics_packet", "name": "Parking Session Occupancy Metrics Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["apds.parking", "datex2.standard"], "one": "Measure parking occupancy and sessions with facility, space type, entry/exit, duration, pricing, payment state, occupancy denominator, and privacy threshold.", "problem": "Agents need parking-session receipts before making availability, revenue, utilization, or enforcement claims.", "receipts": ["facility_ref", "occupancy_rate", "session_count", "privacy_threshold", "decision"], "forbidden": ["claim_occupancy_without_denominator_and_timestamp", "publish_identifiable_parking_session", "mix_rate_or_facility_scope_without_caveat"]},
    {"id": "tolling.route_toll_estimate_packet", "name": "Route Toll Estimate Packet", "cat": "finance_accounting", "score": 48, "sources": ["google.maps_routes", "datex2.standard", "openlr.standard"], "one": "Estimate route toll exposure with path, road segments, vehicle class, transponder/cash caveat, currency, timestamp, source tariff, and uncertainty.", "problem": "Agents need toll receipts before quoting trip cost or comparing routes.", "receipts": ["route_ref", "vehicle_class", "toll_estimate", "tariff_source", "decision"], "forbidden": ["quote_toll_without_route_timestamp_vehicle_class_and_source_tariff", "hide_cash_transponder_or_currency_caveat", "treat_estimate_as_invoice"]},
    {"id": "roadwork.wzdx_lane_closure_packet", "name": "WZDx Lane Closure Packet", "cat": "notification_alerting", "score": 49, "sources": ["usdot.wzdx", "fhwa.operations", "ietf.geojson"], "one": "Publish lane-closure evidence with work zone, road event, lanes affected, restriction, time window, geometry, source owner, and traveler-safety review.", "problem": "Agents need work-zone receipts before notifying drivers, rerouting, or claiming lane availability.", "receipts": ["work_zone_ref", "lane_ref", "restriction_ref", "time_window", "decision"], "forbidden": ["publish_lane_closure_without_wzdx_source_geometry_and_time_window", "hide_safety_or_restriction_context", "route_travelers_through_unverified_work_zone"]},
    {"id": "traffic.datex_incident_feed_packet", "name": "DATEX Incident Feed Packet", "cat": "data_ingestion", "score": 48, "sources": ["datex2.standard", "fhwa.operations", "openlr.standard"], "one": "Ingest traffic incidents with event type, location reference, affected network, severity, validity window, source confidence, and traveler information status.", "problem": "Agents need traffic-incident receipts before route advisories, operations dashboards, or traveler notifications.", "receipts": ["incident_ref", "location_ref", "severity", "validity_window", "decision"], "forbidden": ["publish_or_route_from_incident_without_validity_location_and_source_receipts", "hide_uncertainty_or_clearance_status", "mix_public_traveler_info_with_internal_ops_only_data"]},
    {"id": "route.matrix_eta_uncertainty_packet", "name": "Route Matrix ETA Uncertainty Packet", "cat": "context_verification", "score": 49, "sources": ["google.maps_routes", "osrm.api", "ietf.geojson"], "one": "Compare route matrices with origin/destination, mode, departure time, traffic model, restrictions, open-source fallback, ETA range, and uncertainty caveats.", "problem": "Agents need ETA receipts before scheduling, dispatching, or promising arrival times.", "receipts": ["matrix_ref", "origin_count", "destination_count", "eta_range", "decision"], "forbidden": ["promise_eta_without_departure_time_mode_and_uncertainty", "hide_traffic_or_route_modifier_caveat", "use_paid_provider_result_without_policy_scope"]},
    {"id": "route.osm_restriction_validation_packet", "name": "OSM Restriction Validation Packet", "cat": "context_verification", "score": 48, "sources": ["osm.overpass_api", "osrm.api", "ietf.geojson"], "one": "Validate routing restrictions with OSM tags, access rules, turn restrictions, height/weight/vehicle limits, geometry, route match, and review status.", "problem": "Agents need restriction receipts before sending vehicles through constrained roads or loading zones.", "receipts": ["route_ref", "restriction_count", "vehicle_profile", "geometry_hash", "decision"], "forbidden": ["route_vehicle_without_restriction_and_vehicle_profile_receipts", "ignore_height_weight_access_or_turn_limit", "treat_osm_snapshot_as_authoritative_without_timestamp"]},
    {"id": "fleet.vin_master_decode_packet", "name": "VIN Master Decode Packet", "cat": "data_validation", "score": 49, "sources": ["nhtsa.vpic_api", "nhtsa.datasets_apis"], "one": "Decode and reconcile VIN master data with make, model, year, body, fuel, manufacturer, equipment, source timestamp, and fleet asset link.", "problem": "Agents need VIN receipts before maintenance, recall, insurance, compliance, or fleet-asset decisions.", "receipts": ["vin_hash", "asset_ref", "make_model_year", "decode_source", "decision"], "forbidden": ["bind_vehicle_asset_without_vin_decode_and_source_timestamp", "store_full_vin_without_privacy_scope", "hide_decode_error_or_ambiguous_model"]},
    {"id": "fleet.recall_safety_hold_packet", "name": "Recall Safety Hold Packet", "cat": "security_compliance", "score": 50, "sources": ["nhtsa.datasets_apis", "nhtsa.vpic_api"], "one": "Check recalls and safety holds with VIN or model scope, campaign, remedy, completion status, severity, affected asset, and dispatch/maintenance decision.", "problem": "Agents need recall receipts before assigning vehicles or approving them for service.", "receipts": ["asset_ref", "vin_hash", "recall_ref", "remedy_status", "decision"], "forbidden": ["dispatch_vehicle_with_open_unreviewed_safety_recall", "hide_remedy_or_completion_status", "reuse_model_level_recall_as_vin_level_fact_without_caveat"]},
    {"id": "fleet.eld_hours_compliance_packet", "name": "ELD Hours Compliance Packet", "cat": "security_compliance", "score": 50, "sources": ["fmcsa.eld"], "one": "Review ELD hours-of-service evidence with driver, vehicle, duty status, edits, supporting documents, violations, exemptions, and compliance review.", "problem": "Agents need HOS receipts before dispatch, route assignment, or compliance reporting.", "receipts": ["driver_ref", "vehicle_ref", "duty_status_window", "violation_count", "decision"], "forbidden": ["dispatch_driver_without_hos_and_eld_review", "alter_or_hide_eld_record", "ignore_exemption_or_supporting_document_gap"]},
    {"id": "fleet.alt_fuel_station_match_packet", "name": "Alternative Fuel Station Match Packet", "cat": "search_retrieval", "score": 48, "sources": ["nrel.alt_fuel_stations", "ietf.geojson"], "one": "Match fleet stops to alternative-fuel stations with fuel type, connector, access, hours, distance, status, payment caveat, and source timestamp.", "problem": "Agents need station receipts before routing EV, CNG, hydrogen, or alternative-fuel vehicles.", "receipts": ["asset_or_route_ref", "station_ref", "fuel_type", "distance", "decision"], "forbidden": ["route_vehicle_to_station_without_fuel_connector_access_and_timestamp_receipts", "hide_station_status_or_payment_caveat", "recommend_incompatible_fuel_or_connector"]},
    {"id": "evcharging.ocpp_station_health_packet", "name": "OCPP Station Health Packet", "cat": "context_freshness", "score": 49, "sources": ["openchargealliance.ocpp", "nrel.alt_fuel_stations"], "one": "Track charging-station health with charger identity, connector status, heartbeat, fault codes, firmware, security profile, availability, and operator decision.", "problem": "Agents need charger-health receipts before sending drivers, scheduling maintenance, or claiming station uptime.", "receipts": ["charge_point_ref", "connector_ref", "heartbeat_time", "fault_status", "decision"], "forbidden": ["claim_charger_available_without_recent_health_and_connector_receipts", "ignore_fault_or_security_profile", "perform_remote_control_action_without_operator_review"]},
    {"id": "evcharging.ocpi_roaming_session_packet", "name": "OCPI Roaming Session Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["evroaming.ocpi", "openchargealliance.ocpp"], "one": "Reconcile EV roaming sessions with location, EVSE, token, tariff, session, CDR, party IDs, timestamps, currency, and dispute route.", "problem": "Agents need OCPI receipts before billing, roaming settlement, support, or session-dispute actions.", "receipts": ["session_ref", "location_ref", "tariff_ref", "cdr_status", "decision"], "forbidden": ["bill_or_settle_session_without_tariff_session_and_cdr_receipts", "expose_driver_token_without_privacy_scope", "hide_roaming_party_or_currency_caveat"]},
    {"id": "fleet.smartway_emissions_reporting_packet", "name": "SmartWay Emissions Reporting Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["epa.smartway", "fmcsa.eld"], "one": "Prepare freight emissions evidence with carrier, fleet class, miles, fuel, load, mode, equipment, reporting period, methodology, and reviewer decision.", "problem": "Agents need emissions receipts before sustainability reporting or logistics-provider comparisons.", "receipts": ["carrier_ref", "reporting_period", "miles_or_fuel_metric", "methodology_ref", "decision"], "forbidden": ["publish_emissions_claim_without_methodology_and_source_period", "hide_load_or_mode_assumption", "use_driver_or vehicle data beyond approved reporting scope"]},
    {"id": "transportation.work_zone_route_advisory_packet", "name": "Work Zone Route Advisory Packet", "cat": "notification_alerting", "score": 49, "sources": ["usdot.wzdx", "google.maps_routes", "fhwa.operations"], "one": "Generate route advisory evidence with work-zone event, detour, route impact, restriction, affected users, public message, expiration, and safety approval.", "problem": "Agents need advisory receipts before broadcasting detours or changing route recommendations around work zones.", "receipts": ["advisory_ref", "work_zone_ref", "route_impact", "expiration_time", "decision"], "forbidden": ["broadcast_route_advisory_without_work_zone_source_route_impact_and_expiration", "hide_truck_or_accessibility_restriction", "override_public_safety_message_without_approval"]},
]

QUARANTINE = [
    {"item": "transit feed, service-alert, fare, accessibility, paratransit, or NTD action completed without feed version, source timestamp, agency approval, accessibility impact, and public notice receipts", "url": URLS["gtfs.schedule_reference"], "reason": "Transit automation affects riders, accessibility, fare/payment expectations, public reporting, and service reliability.", "risk": "unsafe", "safe_alternative": "Use GTFS feed validation, realtime freshness, service alert, fare product, accessibility, paratransit, and NTD service reporting packets."},
    {"item": "micromobility vehicle, rebalance, MDS policy, trip, event, or geofence action completed without policy, geofence, privacy aggregation, availability, safety, and operator-review receipts", "url": URLS["omf.mds"], "reason": "Micromobility workflows can expose location traces, violate city policy, or move physical assets without operator authorization.", "risk": "privacy", "safe_alternative": "Use GBFS status, vehicle rebalance, MDS policy geofence, and trip-event privacy packets."},
    {"item": "parking, curb, toll, or route-estimate action completed without curb rules, tariff/toll source, timestamp, geometry, vehicle class, and uncertainty receipts", "url": URLS["omf.cds"], "reason": "Curb, parking, tolling, and route-cost automation can affect legal use, customer cost, enforcement, and logistics decisions.", "risk": "unsafe", "safe_alternative": "Use curb zone inventory, parking session occupancy, route toll estimate, and route uncertainty packets."},
    {"item": "roadwork, traffic incident, route advisory, or lane-closure action published without WZDx/DATEX source, lane closure, incident, map matching, route impact, expiration, and traveler-safety receipts", "url": URLS["usdot.wzdx"], "reason": "Roadwork and traffic advisories can misroute travelers or create public safety risk when stale or under-specified.", "risk": "unsafe", "safe_alternative": "Use WZDx lane closure, DATEX incident feed, route restriction validation, and work zone route advisory packets."},
    {"item": "fleet VIN, recall, ELD, alternative fuel, EV charging, roaming, or emissions action completed without vehicle identity, recall/safety hold, driver HOS, station health/roaming, method, and compliance evidence", "url": URLS["nhtsa.datasets_apis"], "reason": "Fleet and charging workflows affect vehicle safety, driver compliance, route feasibility, billing, and sustainability claims.", "risk": "unsafe", "safe_alternative": "Use VIN master decode, recall safety hold, ELD hours, alt-fuel station match, OCPP health, OCPI roaming, and SmartWay reporting packets."},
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
    marker = "## Batch 72 - Transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for GTFS/GTFS Realtime/Flex, GBFS, MDS, CDS, WZDx, DATEX II, route planning, VIN/recalls, ELDs, alternative-fuel and EV charging, accessibility, parking, SmartWay, GeoJSON, OpenLR, and MaaS workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["transit feed publication workflow", "micromobility geofence policy workflow", "curb and parking operations workflow", "work zone route advisory workflow", "fleet safety charging compliance workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["gtfs validation endpoint", "service alert publish endpoint", "curb inventory endpoint", "vin recall lookup endpoint", "ocpp charger health endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["gtfs realtime freshness worker", "gbfs station status worker", "wzdx lane closure worker", "route matrix eta worker", "eld compliance worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["transit alert impact reviewer", "micromobility privacy policy reviewer", "route toll caveat explainer", "fleet recall safety reviewer", "charging roaming session explainer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["transit feed MCP tool", "micromobility policy MCP tool", "curb parking MCP tool", "route advisory MCP tool", "fleet charging MCP tool"])
    write_json(ROOT / "catalog" / "transportation-mobility-transit-fleet-parking-tolling-micromobility-patterns.json", {"schema": "common-capability-actions.transportation_mobility_transit_fleet_parking_tolling_micromobility_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md").write_text(f"""# Transportation, Mobility, Transit, Fleet, Parking, Tolling, Route Planning, And Micromobility Worker Actions

Batch 72 completed: `{NOW}`

This slice adds transit-feed validation, GTFS Realtime freshness, service-alert
publishing, fare product capping, accessibility and paratransit review, NTD
reporting, GBFS station and vehicle availability, MDS policy/geofence/privacy
packets, curb-zone and parking metrics, toll estimates, WZDx lane closures,
DATEX incidents, route matrices and OSM restrictions, VIN decoding, recalls,
ELD hours compliance, alternative-fuel station matching, OCPP charger health,
OCPI roaming sessions, SmartWay reporting, and work-zone route advisories.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Transit workflows need feed version, realtime timestamp, service-impact,
  accessibility, fare, public notice, and agency approval receipts.
- Micromobility workflows need policy, geofence, vehicle availability,
  aggregation, retention, privacy, operator, and safety receipts.
- Curb, parking, toll, roadwork, and routing workflows need geometry,
  tariff/rule source, validity window, vehicle class, uncertainty, and
  traveler-safety receipts.
- Fleet and EV charging workflows need vehicle identity, recall status, HOS,
  station health, roaming/tariff, emissions method, and compliance receipts.

## Honest Gaps

- No package was installed and no GTFS, GBFS, MDS, CDS, WZDx, DATEX II,
  Google Routes, OSRM, Overpass, NTD, NHTSA, FMCSA, NREL, OCPP, OCPI, ADA,
  FHWA, EPA, OpenLR, APDS, TOMP, cloud resource, paid API, secret, browser,
  container, vehicle, charging station, transit agency, or production mobility
  system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local transportation integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "transportation-mobility-transit-fleet-parking-tolling-micromobility.md"
    marker = "## Batch 72 Expansion"
    text = path.read_text() if path.exists() else "# Transportation / Mobility / Transit / Fleet / Parking / Tolling / Micromobility Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Transit operations: GTFS validation, GTFS Realtime freshness, service alerts,
  fares, accessibility, paratransit, and NTD reporting.
- Micromobility and curb management: GBFS status, MDS policy/geofences,
  trip-event privacy, curb inventory, parking occupancy, and curb rates.
- Road and route operations: toll estimates, WZDx lane closures, DATEX
  incidents, route matrices, OSM restrictions, OpenLR/GeoJSON location
  references, and work-zone advisories.
- Fleet and EV charging: VIN decoding, recall holds, ELD hours, alternative
  fuel station matching, OCPP health, OCPI roaming, and SmartWay reporting.

Representative Batch 72 action IDs:

{action_ids}

Primary Batch 72 report:

```text
/home/username/code_projects/common-capability-actions/reports/transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 72 added transportation, mobility, transit operations, fleet services,
parking, tolling, route planning, EV charging, and micromobility workflow
actions. High-fit additions include GTFS feed validation, GTFS Realtime
freshness, service-alert publishing, accessibility and paratransit review, GBFS
station status, MDS geofence policy, trip-event privacy, curb-zone inventory,
parking occupancy, toll estimates, WZDx lane closures, DATEX incidents, route
matrix uncertainty, OSM restrictions, VIN decoding, recall holds, ELD hours,
alternative-fuel matching, OCPP station health, OCPI roaming sessions,
SmartWay emissions reporting, and work-zone route advisories.

Strategic finding:

Teleon should treat mobility automation as public-safety, accessibility,
financial, physical-asset, privacy, and compliance workflow. Agents need feed
versions, timestamps, geometry, tariffs, source authority, accessibility
review, HOS and recall evidence, charger/session/tariff reconciliation, and
traveler-safety approvals before publishing alerts, routing people or vehicles,
moving assets, billing sessions, or reporting emissions.

No packages were installed. No transportation provider, agency, vehicle,
charging station, cloud, paid API, secret, browser, container, or production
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
        "GTFS, GTFS Realtime, GTFS Flex, GBFS, MDS, CDS, WZDx, DATEX II, Google Routes, OSRM, Overpass, NTD, NHTSA, FMCSA, NREL, OCPP, OCPI, ADA, FHWA, SmartWay, OpenLR, APDS, GeoJSON, and TOMP official sources",
        "Transit workflows covering feed validation, realtime freshness, service alerts, fares, accessibility, paratransit/flex booking, and NTD reporting",
        "Mobility workflows covering micromobility availability, MDS policy/geofence/privacy, curb inventory, parking sessions, toll estimates, roadwork/traffic incidents, routing restrictions, fleet safety/compliance, EV charging, roaming, and emissions",
    ]
    state["batch_72"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_72"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 72 - Transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows"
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
- Added `catalog/transportation-mobility-transit-fleet-parking-tolling-micromobility-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md`.
- Added `use-cases/transportation-mobility-transit-fleet-parking-tolling-micromobility.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Transit operations need feed version, realtime timestamp, service-impact,
  accessibility, fare, public-notice, and agency approval receipts.
- Micromobility and curb operations need policy, geofence, availability,
  aggregation, retention, privacy, operator, and safety receipts.
- Parking, tolling, traffic, roadwork, and route operations need geometry,
  tariff/rule source, validity window, vehicle class, uncertainty, and
  traveler-safety receipts.
- Fleet and EV charging operations need vehicle identity, recall/safety hold,
  driver HOS, station health, roaming/tariff, emissions method, and compliance
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No transportation provider, transit agency, vehicle, charging station, cloud
  resource, paid API, secret, browser, container, or production system was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 72" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 72

Completed transportation, mobility, transit operations, fleet services,
parking, tolling, route planning, and micromobility workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md
```

New high-fit mobility candidates:

- `transit.gtfs_feed_validation_packet`
- `transit.gtfs_realtime_trip_update_freshness_packet`
- `transit.service_alert_impact_publish_packet`
- `transit.accessibility_pathways_paratransit_packet`
- `micromobility.mds_policy_geofence_packet`
- `micromobility.trip_event_privacy_packet`
- `parking.curb_zone_inventory_packet`
- `roadwork.wzdx_lane_closure_packet`
- `route.matrix_eta_uncertainty_packet`
- `fleet.recall_safety_hold_packet`
- `fleet.eld_hours_compliance_packet`
- `evcharging.ocpp_station_health_packet`
- `evcharging.ocpi_roaming_session_packet`
- `transportation.work_zone_route_advisory_packet`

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
