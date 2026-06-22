#!/usr/bin/env python3
"""Append Batch 89 parking, mobility hub, car wash, fueling, EV charging, tolling, and curbside actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 89
SLICE = "parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows"
NEXT_SLICE = "laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows"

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
    ("apds.parking", "Alliance for Parking Data Standards", "https://www.allianceforparkingdatastandards.org/", "Alliance for Parking Data Standards", "Primary parking data standards context for facilities, sessions, rates, occupancy, permits, and parking operations."),
    ("omf.cds", "Open Mobility Foundation Curb Data Specification", "https://www.openmobilityfoundation.org/about-cds/", "Open Mobility Foundation", "Primary OMF context for curb data specification and digital curb management."),
    ("omf.mds", "Open Mobility Foundation Mobility Data Specification", "https://www.openmobilityfoundation.org/about-mds/", "Open Mobility Foundation", "Primary OMF context for mobility data specification, shared mobility, policy, provider, and agency APIs."),
    ("mobilitydata.gbfs", "General Bikeshare Feed Specification", "https://gbfs.org/", "MobilityData", "Primary GBFS context for shared mobility availability, stations, vehicles, and public mobility data feeds."),
    ("tomp.api", "TOMP API", "https://github.com/TOMP-WG/TOMP-API", "TOMP Working Group", "Primary TOMP API context for transport operator to MaaS provider trip, booking, and asset integrations."),
    ("openchargealliance.ocpp", "Open Charge Point Protocol", "https://openchargealliance.org/protocols/open-charge-point-protocol/", "Open Charge Alliance", "Primary Open Charge Alliance context for OCPP charging-station and central-system communication."),
    ("evroaming.ocpi", "Open Charge Point Interface", "https://evroaming.org/ocpi/", "EVRoaming Foundation", "Primary EVRoaming context for OCPI roaming, tariffs, locations, availability, sessions, CDRs, authorization, and billing."),
    ("access_board.ev_charging", "Accessible Electric Vehicle Charging Stations", "https://www.access-board.gov/tad/ev/", "U.S. Access Board", "Official Access Board technical assistance context for accessible EV charging station design."),
    ("fhwa.tolling_pricing", "FHWA Tolling and Pricing", "https://ops.fhwa.dot.gov/tolling_pricing/", "FHWA", "Official FHWA operations context for tolling, pricing, managed lanes, and congestion pricing programs."),
    ("nrel.alt_fuel_stations", "NREL Alternative Fuel Stations API", "https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/", "NREL", "Official NREL developer context for alternative fuel and EV charging station data."),
    ("epa.ust", "EPA Underground Storage Tanks", "https://www.epa.gov/ust", "EPA", "Official EPA context for underground storage tanks, petroleum releases, release prevention, and cleanup."),
    ("epa.spcc", "EPA Spill Prevention, Control, and Countermeasure", "https://www.epa.gov/oil-spills-prevention-and-preparedness-regulations/spill-prevention-control-and-countermeasure-spcc", "EPA", "Official EPA context for spill prevention, control, countermeasure, and oil storage planning."),
    ("epa.npdes_industrial_stormwater", "EPA Stormwater Discharges from Industrial Activities", "https://www.epa.gov/npdes/stormwater-discharges-industrial-activities", "EPA", "Official EPA NPDES context for industrial stormwater discharges and permit-related concepts."),
    ("epa.used_oil_management", "EPA Managing, Reusing, and Recycling Used Oil", "https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil", "EPA", "Official EPA context for used oil management, reuse, recycling, and disposal pathways."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.electrical", "OSHA Electrical", "https://www.osha.gov/electrical", "OSHA", "Official OSHA context for electrical safety hazards."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative option programs."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for advertising, pricing, claims, and disclosures."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("stripe.terminal", "Stripe Terminal", "https://docs.stripe.com/terminal", "Stripe", "Official Stripe context for in-person point-of-sale payments, readers, and Terminal integrations."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, payment collection, and invoice lifecycle."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing and subscription memberships."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for service orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for service catalogs, products, packages, add-ons, and pricing records."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles, contact data, and merchant customer records."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for payment disputes and evidence records."),
    ("square.loyalty_api", "Square Loyalty API", "https://developer.squareup.com/reference/square/loyalty-api", "Square", "Official Square API context for loyalty accounts, programs, points, and rewards."),
    ("google.maps_places_api", "Google Maps Places API", "https://developers.google.com/maps/documentation/places/web-service", "Google", "Official Google Maps Places API context for place, facility, and point-of-interest data."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and route-adjacent workflows."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations, commercial facilities, and Title III responsibilities."),
    ("ada.transportation", "ADA Transportation", "https://www.ada.gov/topics/transportation/", "U.S. Department of Justice", "Official ADA.gov context for transportation accessibility responsibilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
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
        "deterministic_first_path": str(spec.get("det", "collect_parking_mobility_fueling_ev_tolling_curbside_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_parking_mobility_fueling_ev_tolling_or_curbside_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "customer_vehicle_facility_session_asset_zone_or_transaction_scope_recorded",
            "authorization_safety_payment_accessibility_privacy_or_environmental_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_vehicle_facility_session_zone_asset_transaction_or_incident_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_parking_mobility_fueling_ev_tolling_curbside_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_parking_mobility_fueling_ev_tolling_or_curbside_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_parking_mobility_fueling_ev_tolling_or_curbside_action_without_customer_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_vehicle_location_payment_access_or_mobility_data_without_authorized_recipient_review",
                "treat_unreviewed_parking_mobility_fueling_ev_tolling_or_curbside_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "customer_vehicle_facility_session_zone_asset_transaction_or_incident_ref",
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
    {"id": "parking.permit_session_authorization_packet", "name": "Parking Permit Session Authorization Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["apds.parking", "square.customers_api", "stripe.terminal", "nist.privacy_framework"], "one": "Authorize parking permits and sessions with customer, plate/vehicle, facility, zone, rate, access credential, payment state, and privacy receipt.", "problem": "Agents need permit and session receipts before granting parking access or charging customers.", "receipts": ["customer_ref", "vehicle_or_plate_ref", "facility_ref", "session_status", "decision"]},
    {"id": "parking.rate_fee_disclosure_packet", "name": "Parking Rate Fee Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["apds.parking", "ftc.junk_fees_rule", "stripe.invoicing"], "one": "Review parking rates and fees with facility, time window, taxes, surcharges, grace period, validation, disclosure, and receipt.", "problem": "Agents need fee-disclosure receipts before publishing rates or issuing parking invoices.", "receipts": ["facility_ref", "rate_plan_ref", "fee_disclosure_status", "invoice_status", "decision"]},
    {"id": "parking.accessible_space_inventory_packet", "name": "Parking Accessible Space Inventory Packet", "cat": "security_compliance", "score": 49, "sources": ["ada.title_iii", "access_board.ada_standards", "apds.parking"], "one": "Inventory accessible spaces with facility, route, signage, access aisle, van-space caveat, obstruction status, and remediation receipt.", "problem": "Agents need accessibility receipts before opening facilities or closing parking inspections.", "receipts": ["facility_ref", "space_ref", "accessibility_status", "remediation_status", "decision"]},
    {"id": "parking.violation_citation_appeal_packet", "name": "Parking Violation Citation Appeal Packet", "cat": "human_approval_review", "score": 48, "sources": ["apds.parking", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Process parking violations and appeals with citation, plate/session, evidence, notice, appeal window, reviewer, and decision receipt.", "problem": "Agents need appeal and evidence receipts before collecting, waiving, or escalating parking violations.", "receipts": ["citation_ref", "vehicle_or_plate_ref", "evidence_status", "appeal_status", "decision"]},
    {"id": "parking.garage_safety_incident_packet", "name": "Parking Garage Safety Incident Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.slips_trips_falls", "osha.recordkeeping", "nist.privacy_framework"], "one": "Record garage incidents with location, hazard, person/vehicle, injury/damage, camera/evidence caveat, notification, and follow-up receipt.", "problem": "Agents need incident and privacy receipts before closing garage safety or damage reports.", "receipts": ["incident_ref", "facility_ref", "hazard_status", "follow_up_status", "decision"]},
    {"id": "parking.monthly_permit_subscription_packet", "name": "Monthly Parking Permit Subscription Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.subscriptions", "ftc.negative_option_rule", "square.customers_api"], "one": "Manage monthly parking permits with customer, vehicle/plate, renewal terms, cancellation path, access credential, payment state, and receipt.", "problem": "Agents need recurring-billing and access receipts before activating or renewing parking permits.", "receipts": ["customer_ref", "permit_ref", "subscription_status", "access_status", "decision"]},
    {"id": "mobilityhub.station_asset_inventory_packet", "name": "Mobility Hub Station Asset Inventory Packet", "cat": "data_validation", "score": 48, "sources": ["tomp.api", "mobilitydata.gbfs", "apds.parking"], "one": "Catalog mobility hub assets with station, docks/spaces, modes, services, availability feed, operator, and source receipt.", "problem": "Agents need asset inventory receipts before routing riders or exposing hub availability.", "receipts": ["hub_ref", "asset_ref", "feed_status", "operator_status", "decision"]},
    {"id": "mobilityhub.shared_mobility_availability_packet", "name": "Shared Mobility Availability Packet", "cat": "data_validation", "score": 49, "sources": ["mobilitydata.gbfs", "omf.mds", "nist.privacy_framework"], "one": "Normalize shared mobility availability with station/vehicle status, service area, policy caveat, stale-feed check, privacy boundary, and receipt.", "problem": "Agents need availability and privacy receipts before routing users to shared mobility assets.", "receipts": ["operator_ref", "vehicle_or_station_ref", "availability_status", "privacy_status", "decision"]},
    {"id": "mobilityhub.transfer_accessibility_wayfinding_packet", "name": "Mobility Hub Transfer Accessibility Wayfinding Packet", "cat": "context_verification", "score": 48, "sources": ["ada.transportation", "access_board.ada_standards", "google.maps_places_api"], "one": "Review transfer and wayfinding information with hub, mode, path, accessible route, signage, service disruption caveat, and receipt.", "problem": "Agents need accessibility and route receipts before publishing mobility-hub directions.", "receipts": ["hub_ref", "route_ref", "accessibility_status", "wayfinding_status", "decision"]},
    {"id": "mobilityhub.lost_found_safety_incident_packet", "name": "Mobility Hub Lost Found Safety Incident Packet", "cat": "notification_alerting", "score": 48, "sources": ["tomp.api", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Coordinate lost-and-found or safety incidents with hub, item/person, operator, notification channel, privacy scope, and closeout receipt.", "problem": "Agents need incident and authorized-recipient receipts before notifying riders or operators.", "receipts": ["incident_ref", "hub_ref", "operator_ref", "notification_status", "decision"]},
    {"id": "carwash.package_subscription_cancel_packet", "name": "Car Wash Package Subscription Cancel Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.subscriptions", "ftc.negative_option_rule", "square.orders"], "one": "Manage unlimited wash packages with vehicle, customer, terms, renewal, cancellation path, access tag, invoice, and receipt.", "problem": "Agents need recurring-billing and access receipts before activating, renewing, or cancelling wash packages.", "receipts": ["customer_ref", "vehicle_ref", "subscription_ref", "access_tag_status", "decision"]},
    {"id": "carwash.vehicle_damage_claim_packet", "name": "Car Wash Vehicle Damage Claim Packet", "cat": "human_approval_review", "score": 49, "sources": ["square.orders", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Review vehicle damage claims with vehicle, wash session, pre/post evidence, incident time, customer notice, reviewer, and resolution receipt.", "problem": "Agents need evidence receipts before accepting, denying, refunding, or escalating wash damage claims.", "receipts": ["claim_ref", "vehicle_ref", "wash_session_ref", "evidence_status", "decision"]},
    {"id": "carwash.chemical_sds_ppe_packet", "name": "Car Wash Chemical SDS PPE Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.hazcom", "osha.ppe", "epa.npdes_industrial_stormwater"], "one": "Track car-wash chemicals with SDS/label, dilution, storage, PPE, runoff caveat, staff acknowledgement, and receipt.", "problem": "Agents need chemical and PPE receipts before marking wash bays or chemical tasks ready.", "receipts": ["chemical_ref", "facility_ref", "sds_status", "ppe_status", "decision"]},
    {"id": "carwash.wastewater_stormwater_discharge_packet", "name": "Car Wash Wastewater Stormwater Discharge Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.npdes_industrial_stormwater", "epa.used_oil_management", "osha.hazcom"], "one": "Review wastewater and stormwater controls with facility, drain/discharge path, oil/grit handling, permit caveat, exception, and receipt.", "problem": "Agents need environmental receipts before closing wash-water, drainage, or spill tasks.", "receipts": ["facility_ref", "discharge_ref", "oil_grit_status", "permit_caveat_status", "decision"]},
    {"id": "carwash.equipment_maintenance_safety_packet", "name": "Car Wash Equipment Maintenance Safety Packet", "cat": "security_compliance", "score": 48, "sources": ["osha.electrical", "osha.slips_trips_falls", "square.orders"], "one": "Coordinate car-wash equipment maintenance with asset, electrical/mechanical hazard, wet-floor caveat, lockout step, work order, and reopen receipt.", "problem": "Agents need equipment safety receipts before reopening wash lanes or closing maintenance work.", "receipts": ["asset_ref", "work_order_ref", "hazard_status", "reopen_status", "decision"]},
    {"id": "fueling.ust_spill_release_response_packet", "name": "Fueling UST Spill Release Response Packet", "cat": "security_compliance", "score": 50, "sources": ["epa.ust", "epa.spcc", "twilio.messaging_compliance"], "one": "Respond to fuel spills or UST release signals with tank/site, release indicator, containment step, notification owner, cleanup status, and receipt.", "problem": "Agents need spill and release receipts before closing fuel-site incidents.", "receipts": ["site_ref", "tank_ref", "release_status", "notification_status", "decision"]},
    {"id": "fueling.fuel_price_grade_inventory_packet", "name": "Fuel Price Grade Inventory Packet", "cat": "data_validation", "score": 48, "sources": ["ftc.advertising_marketing_internet", "square.catalog", "nrel.alt_fuel_stations"], "one": "Validate fueling prices and grades with station, product, posted price, taxes/fees, inventory status, signage, and source receipt.", "problem": "Agents need price and inventory receipts before publishing fuel offers or station data.", "receipts": ["station_ref", "fuel_product_ref", "price_status", "inventory_status", "decision"]},
    {"id": "fueling.pump_payment_dispute_packet", "name": "Fueling Pump Payment Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["pci.dss_standards", "stripe.terminal", "square.disputes_api"], "one": "Handle pump payment disputes with transaction, pump/session, authorization, receipt, refund/adjustment evidence, PCI caveat, and decision receipt.", "problem": "Agents need transaction and evidence receipts before refunding or escalating pump disputes.", "receipts": ["transaction_ref", "pump_ref", "dispute_status", "pci_scope_status", "decision"]},
    {"id": "fueling.fuel_delivery_safety_packet", "name": "Fuel Delivery Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.ust", "epa.spcc", "osha.hazcom", "osha.ppe"], "one": "Coordinate fuel deliveries with tank, product, volume, overfill/spill prevention, SDS/PPE, delivery ticket, exception, and receipt.", "problem": "Agents need delivery safety receipts before accepting fuel deliveries or closing inventory tasks.", "receipts": ["delivery_ref", "tank_ref", "spill_prevention_status", "delivery_ticket_status", "decision"]},
    {"id": "fueling.fleet_card_loyalty_packet", "name": "Fueling Fleet Card Loyalty Packet", "cat": "finance_accounting", "score": 48, "sources": ["square.loyalty_api", "pci.dss_standards", "nist.privacy_framework"], "one": "Manage fleet card or loyalty fueling with account, driver/vehicle, spend limit, rewards, transaction scope, privacy boundary, and receipt.", "problem": "Agents need account and spend-limit receipts before approving fleet or loyalty fueling activity.", "receipts": ["account_ref", "vehicle_or_driver_ref", "spend_limit_status", "loyalty_status", "decision"]},
    {"id": "evcharging.accessibility_site_readiness_packet", "name": "EV Charging Accessibility Site Readiness Packet", "cat": "security_compliance", "score": 50, "sources": ["access_board.ev_charging", "ada.title_iii", "nrel.alt_fuel_stations"], "one": "Review EV charging sites with accessible route, charger height/reach, parking/aisle, connector status, station listing, and remediation receipt.", "problem": "Agents need accessibility and site-readiness receipts before listing or opening charging locations.", "receipts": ["site_ref", "charger_ref", "accessibility_status", "remediation_status", "decision"]},
    {"id": "evcharging.payment_receipt_dispute_packet", "name": "EV Charging Payment Receipt Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["evroaming.ocpi", "stripe.terminal", "pci.dss_standards", "square.disputes_api"], "one": "Handle EV charging payment disputes with session/CDR, tariff, payment terminal, receipt, roaming party, refund evidence, and PCI caveat.", "problem": "Agents need session and tariff receipts before adjusting EV charging payments.", "receipts": ["charging_session_ref", "cdr_ref", "payment_ref", "dispute_status", "decision"]},
    {"id": "evcharging.energy_tariff_idle_fee_packet", "name": "EV Charging Energy Tariff Idle Fee Packet", "cat": "legal_ops", "score": 49, "sources": ["evroaming.ocpi", "openchargealliance.ocpp", "ftc.junk_fees_rule"], "one": "Review EV tariffs and idle fees with station, connector, session, tariff components, idle threshold, notice, and approval receipt.", "problem": "Agents need tariff and fee disclosure receipts before charging or publishing EV fees.", "receipts": ["charger_ref", "tariff_ref", "session_ref", "fee_disclosure_status", "decision"]},
    {"id": "tolling.transponder_violation_appeal_packet", "name": "Tolling Transponder Violation Appeal Packet", "cat": "human_approval_review", "score": 49, "sources": ["fhwa.tolling_pricing", "stripe.invoicing", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Process toll transactions and violations with transponder/plate, plaza/route, toll rate, invoice, notice, appeal evidence, and decision receipt.", "problem": "Agents need toll and appeal receipts before collecting, waiving, or escalating toll violations.", "receipts": ["toll_transaction_ref", "vehicle_or_plate_ref", "invoice_status", "appeal_status", "decision"]},
    {"id": "curbside.loading_zone_permit_enforcement_packet", "name": "Curbside Loading Zone Permit Enforcement Packet", "cat": "security_compliance", "score": 49, "sources": ["omf.cds", "apds.parking", "google.maps_routes", "nist.privacy_framework"], "one": "Manage curbside loading zones with curb regulation, permit, vehicle/use, time window, route impact, enforcement evidence, and privacy receipt.", "problem": "Agents need curb regulation and evidence receipts before enforcing or granting curbside loading use.", "receipts": ["curb_zone_ref", "permit_ref", "vehicle_ref", "enforcement_status", "decision"]},
]

QUARANTINE = [
    {"item": "Parking session, permit, rate, fee, citation, appeal, subscription, accessible-space, or garage incident action completed without facility, vehicle/plate, customer, authorization, pricing, evidence, access, privacy, and reviewer receipts", "url": URLS["apds.parking"], "reason": "Parking workflows combine vehicle identity, customer/payment data, access credentials, citations, fees, appeals, and physical access obligations.", "risk": "privacy", "safe_alternative": "Use parking permit/session, rate/fee disclosure, accessible-space, violation/appeal, garage incident, and monthly permit packets."},
    {"item": "Mobility hub, shared mobility, curb, loading zone, transfer, wayfinding, lost-found, or public-realm action completed without operator, asset, station, policy, accessibility, location, privacy, and source receipts", "url": URLS["omf.mds"], "reason": "Mobility and curb workflows depend on public right-of-way policies, operator feeds, real-time status, and sensitive location data.", "risk": "privacy", "safe_alternative": "Use mobility hub inventory, shared mobility availability, transfer accessibility, lost-found incident, and curbside loading-zone packets."},
    {"item": "Car wash subscription, damage claim, chemical, wastewater, stormwater, or equipment action completed without customer/vehicle, session, evidence, SDS/PPE, discharge path, permit caveat, maintenance, and approval receipts", "url": URLS["epa.npdes_industrial_stormwater"], "reason": "Car wash workflows can create recurring-billing, vehicle-damage, chemical, worker-safety, and wastewater/stormwater risk.", "risk": "unsafe", "safe_alternative": "Use car wash package subscription, damage claim, chemical SDS/PPE, wastewater/stormwater, and equipment safety packets."},
    {"item": "Fueling, UST, spill, fuel delivery, fuel price, pump dispute, fleet card, loyalty, or payment action completed without tank/site, product, volume, price, transaction, spill prevention, payment scope, and notification receipts", "url": URLS["epa.ust"], "reason": "Fueling workflows touch petroleum storage, spill response, delivery, payment-card scope, pricing, inventory, and fleet authorization.", "risk": "unsafe", "safe_alternative": "Use UST spill/release, fuel price/inventory, pump payment dispute, fuel delivery safety, and fleet card/loyalty packets."},
    {"item": "EV charging, tolling, tariff, idle fee, payment dispute, transponder, violation, or appeal action completed without station/session/CDR, tariff, fee notice, accessibility, payment evidence, invoice, plate/transponder, and review receipts", "url": URLS["evroaming.ocpi"], "reason": "EV charging and tolling workflows combine session records, tariffs, fees, roaming, payment disputes, vehicle plates, and appeals.", "risk": "privacy", "safe_alternative": "Use EV charging accessibility, payment dispute, tariff/idle fee, and tolling transponder violation appeal packets."},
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
    marker = "## Batch 89 - Parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for APDS parking, OMF CDS/MDS, GBFS, TOMP, OCPP, OCPI, Access Board EV charging accessibility, FHWA tolling/pricing, NREL alternative fuel stations, EPA UST/SPCC/NPDES/used-oil contexts, OSHA HazCom/PPE/electrical/slips/recordkeeping contexts, FTC fee/negative-option/advertising contexts, PCI, Stripe, Square, Google Maps, Twilio, ADA, Access Board, and NIST privacy contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["parking permit session and fee workflow", "mobility hub shared asset workflow", "car wash subscription damage and wastewater workflow", "fueling UST spill payment workflow", "EV charging tolling curbside workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["parking permit authorization endpoint", "GBFS availability normalize endpoint", "car wash damage claim endpoint", "fueling pump payment dispute endpoint", "EV tariff idle fee endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["parking rate disclosure worker", "mobility hub stale-feed worker", "car wash wastewater review worker", "fueling spill response worker", "tolling violation appeal worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["parking fee disclosure reviewer", "curbside policy caveat reviewer", "car wash damage evidence reviewer", "fueling spill escalation reviewer", "EV charging tariff reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["parking permit MCP tool", "mobility hub availability MCP tool", "car wash claim MCP tool", "fueling UST incident MCP tool", "EV charging tariff MCP tool"])
    write_json(ROOT / "catalog" / "parking-mobility-carwash-fueling-evcharging-tolling-curbside-patterns.json", {"schema": "common-capability-actions.parking_mobility_carwash_fueling_evcharging_tolling_curbside_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md").write_text(f"""# Parking, Mobility Hubs, Car Wash, Fueling, EV Charging, Tolling, And Curbside Worker Actions

Batch 89 completed: `{NOW}`

This slice adds parking permit/session authorization, parking rate/fee
disclosure, accessible-space inventory, violation/citation appeals, garage
safety incidents, monthly permits, mobility hub station inventory, shared
mobility availability, transfer accessibility/wayfinding, mobility-hub incidents,
car wash package cancellation, vehicle damage claims, chemical SDS/PPE,
wastewater/stormwater controls, equipment maintenance safety, fueling UST
spill/release response, fuel price/grade inventory, pump payment disputes, fuel
delivery safety, fleet card/loyalty, EV charging accessibility, EV payment
disputes, EV tariff/idle fees, tolling violation appeals, and curbside
loading-zone permit/enforcement workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Parking workflows need facility, vehicle/plate, permit/session, rate, fee,
  access, citation, appeal, accessibility, incident, subscription, and privacy
  receipts.
- Mobility hub and curbside workflows need operator, asset, station, policy,
  route, accessibility, feed freshness, location, right-of-way, and privacy
  receipts.
- Car wash and fueling workflows need vehicle/customer, subscription, claim,
  chemical, SDS/PPE, wastewater/stormwater, tank, spill, delivery, inventory,
  payment, and dispute receipts.
- EV charging and tolling workflows need station/session/CDR, tariff, idle fee,
  accessibility, payment, roaming, invoice, transponder/plate, appeal, and
  notice receipts.

## Honest Gaps

- No package was installed and no APDS, OMF, GBFS, TOMP, OCPP, OCPI, Access
  Board, FHWA, NREL, EPA, OSHA, FTC, PCI, Stripe, Square, Google Maps, Twilio,
  ADA, NIST, cloud resource, paid API, secret, browser, container, parking
  system, mobility platform, car wash system, fueling system, EV charging
  network, tolling system, curbside platform, POS, payment processor, or
  production mobility system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any parking, mobility, car wash, fueling,
  EV charging, tolling, curbside, payment, or notification integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "parking-mobility-carwash-fueling-evcharging-tolling-curbside.md"
    marker = "## Batch 89 Expansion"
    text = path.read_text() if path.exists() else "# Parking / Mobility / Car Wash / Fueling / EV Charging / Tolling / Curbside Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Parking: permits, sessions, rates, fees, accessibility inventory, citations,
  appeals, garage incidents, and monthly subscriptions.
- Mobility hubs and curbside: station assets, GBFS/MDS/TOMP feeds, shared
  mobility availability, transfer accessibility, lost-and-found, safety
  incidents, loading zones, permits, and enforcement.
- Car wash and fueling: package cancellation, damage claims, SDS/PPE,
  wastewater, stormwater, equipment maintenance, UST spill response, fuel
  delivery, price/grade inventory, pump disputes, and fleet cards.
- EV charging and tolling: accessibility readiness, payment disputes, tariffs,
  idle fees, OCPP/OCPI context, toll transactions, transponders, invoices,
  notices, and appeals.

Representative Batch 89 action IDs:

{action_ids}

Primary Batch 89 report:

```text
/home/username/code_projects/common-capability-actions/reports/parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 89 added parking, mobility hubs, car wash, fueling, EV charging, tolling,
and curbside workflow actions. High-fit additions include parking permits,
parking fees, accessible-space inventories, citation appeals, garage incidents,
monthly permits, mobility hub inventory, shared mobility availability, transfer
accessibility, hub incidents, car wash subscriptions, vehicle damage claims,
chemical SDS/PPE, wastewater/stormwater controls, equipment safety, UST
spill/release response, fuel price and inventory, pump payment disputes, fuel
delivery safety, fleet cards, EV charging accessibility, EV payment disputes,
tariff/idle fee review, tolling appeals, and curbside loading-zone enforcement.

Strategic finding:

Teleon should treat parking and mobility operations as access, payment, pricing,
location, accessibility, environmental, right-of-way, and dispute-boundary work.
Agents need customer, vehicle, plate, permit, facility, zone, asset, station,
session, tariff, tank, pump, charger, toll, curb, evidence, and source receipts
before granting access, charging fees, enforcing rules, notifying customers,
dispatching staff, publishing availability, or closing disputes.

No packages were installed. No APDS, OMF, GBFS, TOMP, OCPP, OCPI, Access Board,
FHWA, NREL, EPA, OSHA, FTC, PCI, Stripe, Square, Google Maps, Twilio, ADA, NIST,
cloud, paid API, secret, browser, container, parking system, mobility platform,
car wash system, fueling system, EV charging network, tolling system, curbside
platform, POS, payment processor, or production mobility system was used by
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
        "APDS parking, OMF CDS/MDS, GBFS, TOMP, OCPP, OCPI, Access Board EV charging accessibility, FHWA tolling/pricing, NREL alternative fuel stations, EPA UST/SPCC/NPDES/used-oil contexts, OSHA HazCom/PPE/electrical/slips/recordkeeping, FTC fee/negative-option/advertising, PCI, Stripe, Square, Google Maps, Twilio, ADA, Access Board, and NIST sources",
        "Parking and mobility workflows covering permits, sessions, rates, fees, accessibility inventory, citations, appeals, garage incidents, monthly subscriptions, station assets, shared mobility availability, wayfinding, lost-and-found, safety incidents, and loading zones",
        "Car wash, fueling, EV charging, and tolling workflows covering subscriptions, damage claims, SDS/PPE, wastewater, stormwater, UST releases, fuel delivery, pump disputes, fleet cards, charging accessibility, charging tariffs, payment disputes, tolling invoices, transponders, and appeals",
    ]
    state["batch_89"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_89"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 89 - Parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows"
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
- Added `catalog/parking-mobility-carwash-fueling-evcharging-tolling-curbside-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md`.
- Added `use-cases/parking-mobility-carwash-fueling-evcharging-tolling-curbside.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Parking workflows need facility, vehicle/plate, permit/session, rate, fee,
  access, citation, appeal, accessibility, incident, and subscription receipts.
- Mobility and curbside workflows need operator, asset, station, policy, route,
  accessibility, feed freshness, right-of-way, location, and privacy receipts.
- Car wash and fueling workflows need vehicle/customer, claim, SDS/PPE,
  wastewater/stormwater, tank, spill, delivery, payment, and dispute receipts.
- EV charging and tolling workflows need station/session/CDR, tariff, idle fee,
  accessibility, payment, roaming, invoice, transponder/plate, appeal, and
  notice receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No APDS, OMF, GBFS, TOMP, OCPP, OCPI, Access Board, FHWA, NREL, EPA, OSHA,
  FTC, PCI, Stripe, Square, Google Maps, Twilio, ADA, NIST, cloud resource,
  paid API, secret, browser, container, parking system, mobility platform, car
  wash system, fueling system, EV charging network, tolling system, curbside
  platform, POS, payment processor, or production mobility system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 89" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 89

Completed parking, mobility hubs, car wash, fueling, EV charging, tolling, and
curbside service workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md
```

New high-fit parking, mobility, car wash, fueling, EV charging, tolling, and
curbside candidates:

- `parking.permit_session_authorization_packet`
- `parking.rate_fee_disclosure_packet`
- `parking.accessible_space_inventory_packet`
- `parking.violation_citation_appeal_packet`
- `parking.monthly_permit_subscription_packet`
- `mobilityhub.station_asset_inventory_packet`
- `mobilityhub.shared_mobility_availability_packet`
- `mobilityhub.transfer_accessibility_wayfinding_packet`
- `carwash.vehicle_damage_claim_packet`
- `carwash.chemical_sds_ppe_packet`
- `carwash.wastewater_stormwater_discharge_packet`
- `fueling.ust_spill_release_response_packet`
- `fueling.fuel_price_grade_inventory_packet`
- `fueling.pump_payment_dispute_packet`
- `fueling.fuel_delivery_safety_packet`
- `evcharging.accessibility_site_readiness_packet`
- `evcharging.energy_tariff_idle_fee_packet`
- `tolling.transponder_violation_appeal_packet`
- `curbside.loading_zone_permit_enforcement_packet`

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
