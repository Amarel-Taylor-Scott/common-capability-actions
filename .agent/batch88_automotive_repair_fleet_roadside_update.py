#!/usr/bin/env python3
"""Append Batch 88 automotive services, repair, dealership, fleet, inspection, and roadside actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 88
SLICE = "automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows"
NEXT_SLICE = "parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows"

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
    ("nhtsa.vpic_api", "NHTSA vPIC API", "https://vpic.nhtsa.dot.gov/api/", "NHTSA", "Official NHTSA vehicle product information catalog API context for VIN decoding and vehicle attributes."),
    ("nhtsa.datasets_apis", "NHTSA Datasets and APIs", "https://www.nhtsa.gov/nhtsa-datasets-and-apis", "NHTSA", "Official NHTSA context for vehicle safety datasets and APIs."),
    ("nhtsa.recalls", "NHTSA Recalls", "https://www.nhtsa.gov/recalls", "NHTSA", "Official NHTSA context for vehicle safety recalls."),
    ("nhtsa.tires", "NHTSA Tires", "https://www.nhtsa.gov/equipment/tires", "NHTSA", "Official NHTSA context for tire safety, tire age, tire ratings, and tire equipment guidance."),
    ("nhtsa.odometer_fraud", "NHTSA Odometer Fraud", "https://www.nhtsa.gov/equipment/odometer-fraud", "NHTSA", "Official NHTSA context for odometer disclosure and fraud awareness."),
    ("nhtsa.electric_hybrid_vehicles", "NHTSA Electric and Hybrid Vehicles", "https://www.nhtsa.gov/vehicle-safety/electric-and-hybrid-vehicles", "NHTSA", "Official NHTSA context for electric and hybrid vehicle safety."),
    ("fmcsa.eld", "FMCSA Electronic Logging Devices", "https://www.fmcsa.dot.gov/hours-service/elds/electronic-logging-devices", "FMCSA", "Official FMCSA context for ELDs and hours-of-service recordkeeping."),
    ("ecfr.49_cfr_396_3", "49 CFR 396.3 Inspection, Repair, and Maintenance", "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.3", "eCFR", "Official eCFR context for motor-carrier inspection, repair, and maintenance requirements."),
    ("ecfr.49_cfr_396_11", "49 CFR 396.11 Driver Vehicle Inspection Reports", "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.11", "eCFR", "Official eCFR context for driver vehicle inspection reports and defect reporting."),
    ("ecfr.49_cfr_396_17", "49 CFR 396.17 Periodic Inspection", "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.17", "eCFR", "Official eCFR context for periodic commercial motor vehicle inspections."),
    ("epa.used_oil_management", "EPA Managing, Reusing, and Recycling Used Oil", "https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil", "EPA", "Official EPA context for used oil management, reuse, and recycling."),
    ("epa.section608", "EPA Section 608 Technician Certification", "https://www.epa.gov/section608", "EPA", "Official EPA context for refrigerant handling and Section 608 compliance."),
    ("epa.smartway", "EPA SmartWay", "https://www.epa.gov/smartway", "EPA", "Official EPA context for freight emissions and efficiency reporting."),
    ("nrel.alt_fuel_stations", "NREL Alternative Fuel Stations API", "https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/", "NREL", "Official NREL developer context for alternative fuel and EV charging station data."),
    ("osha.control_hazardous_energy", "OSHA Control of Hazardous Energy", "https://www.osha.gov/control-hazardous-energy", "OSHA", "Official OSHA context for lockout/tagout and hazardous energy controls."),
    ("osha.electrical", "OSHA Electrical", "https://www.osha.gov/electrical", "OSHA", "Official OSHA context for electrical safety hazards."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("ftc.dealers_guide_used_car_rule", "FTC Dealers Guide to the Used Car Rule", "https://www.ftc.gov/business-guidance/resources/dealers-guide-used-car-rule", "U.S. Federal Trade Commission", "Official FTC business guidance for used car dealer Buyers Guide requirements."),
    ("ftc.used_car_rule", "FTC Used Car Rule", "https://www.ftc.gov/legal-library/browse/rules/used-car-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for the Used Car Rule."),
    ("ftc.warranty_law_guide", "FTC Businessperson's Guide to Federal Warranty Law", "https://www.ftc.gov/business-guidance/resources/businesspersons-guide-federal-warranty-law", "U.S. Federal Trade Commission", "Official FTC business guidance for federal warranty law."),
    ("ftc.magnuson_moss_warranty_act", "Magnuson-Moss Warranty Act", "https://www.ftc.gov/legal-library/browse/statutes/magnuson-moss-warranty-federal-trade-commission-improvements-act", "U.S. Federal Trade Commission", "Official FTC legal-library context for the Magnuson-Moss Warranty Act."),
    ("ftc.nixing_the_fix", "FTC Nixing the Fix Report", "https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions", "U.S. Federal Trade Commission", "Official FTC context for repair restrictions and right-to-repair policy discussion."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising, claims, and disclosures."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("cfpb.auto_loans", "CFPB Auto Loans", "https://www.consumerfinance.gov/consumer-tools/auto-loans/", "CFPB", "Official CFPB consumer context for auto loans and financing."),
    ("cfpb.reg_b_ecoa", "CFPB Regulation B ECOA", "https://www.consumerfinance.gov/rules-policy/regulations/1002/", "CFPB", "Official CFPB context for Regulation B and ECOA credit-decision requirements."),
    ("cfpb.reg_z_tila", "CFPB Regulation Z TILA", "https://www.consumerfinance.gov/rules-policy/regulations/1026/", "CFPB", "Official CFPB context for Regulation Z and Truth in Lending disclosures."),
    ("cfpb.consumer_complaints", "CFPB Consumer Complaint Database", "https://www.consumerfinance.gov/data-research/consumer-complaints/", "CFPB", "Official CFPB context for consumer complaint data."),
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointments, service bookings, team members, and availability."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles and contact records."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for repair orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, payment collection, and invoice lifecycle."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("google.calendar.events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google", "Official Google Calendar API context for appointments, test drives, inspections, and dispatch schedules."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("ready.power_outages", "Ready.gov Power Outages", "https://www.ready.gov/power-outages", "Ready.gov", "Official Ready.gov context for power outage preparedness and response."),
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
        "deterministic_first_path": str(spec.get("det", "collect_automotive_repair_fleet_roadside_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_automotive_repair_dealership_fleet_or_roadside_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "customer_vehicle_service_repair_fleet_or_dispatch_scope_recorded",
            "authorization_safety_recall_payment_or_disclosure_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_vehicle_repair_order_vin_fleet_asset_dispatch_or_finance_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_automotive_repair_fleet_roadside_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_automotive_repair_dealership_fleet_or_roadside_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_automotive_repair_dealership_fleet_or_roadside_action_without_customer_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_vehicle_location_finance_payment_or_telematics_data_without_authorized_recipient_review",
                "treat_unreviewed_automotive_repair_dealership_fleet_or_roadside_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "customer_vehicle_repair_order_vin_fleet_asset_dispatch_or_finance_ref",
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
    {"id": "automotive.vehicle_intake_vin_decode_packet", "name": "Vehicle Intake VIN Decode Packet", "cat": "context_verification", "score": 49, "sources": ["nhtsa.vpic_api", "nhtsa.datasets_apis", "square.customers_api", "nist.privacy_framework"], "one": "Create vehicle intake packets with customer, VIN decode, make/model/year, mileage, contact preference, privacy scope, and source receipt.", "problem": "Agents need VIN and owner/customer receipts before opening repair, inspection, or sales workflows.", "receipts": ["customer_ref", "vehicle_ref", "vin_decode_status", "privacy_scope", "decision"]},
    {"id": "automotive.recall_safety_hold_packet", "name": "Automotive Recall Safety Hold Packet", "cat": "security_compliance", "score": 50, "sources": ["nhtsa.recalls", "nhtsa.vpic_api", "twilio.messaging_compliance"], "one": "Screen vehicles for recalls with VIN, recall status, safety hold, customer notification, service eligibility, and closeout receipt.", "problem": "Agents need recall receipts before releasing vehicles, scheduling work, or notifying customers.", "receipts": ["vehicle_ref", "vin_ref", "recall_status", "notification_status", "decision"]},
    {"id": "automotive.service_estimate_authorization_packet", "name": "Automotive Service Estimate Authorization Packet", "cat": "legal_ops", "score": 49, "sources": ["square.orders", "stripe.invoicing", "ftc.warranty_law_guide", "nist.privacy_framework"], "one": "Prepare estimates with complaint, diagnostic scope, labor/parts, taxes/fees, customer authorization, change threshold, and invoice receipt.", "problem": "Agents need estimate and authorization receipts before approving repairs or billing changes.", "receipts": ["repair_order_ref", "customer_ref", "estimate_status", "authorization_status", "decision"]},
    {"id": "automotive.odometer_title_disclosure_packet", "name": "Automotive Odometer Title Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["nhtsa.odometer_fraud", "ftc.dealers_guide_used_car_rule", "nist.privacy_framework"], "one": "Review odometer and title disclosures with VIN, mileage, title status, discrepancy note, buyer/seller acknowledgement, and receipt.", "problem": "Agents need odometer and disclosure receipts before listing, trade-in, or sale workflows.", "receipts": ["vehicle_ref", "vin_ref", "mileage_status", "disclosure_status", "decision"]},
    {"id": "automotive.parts_labor_warranty_packet", "name": "Automotive Parts Labor Warranty Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.warranty_law_guide", "ftc.magnuson_moss_warranty_act", "square.orders"], "one": "Track repair warranty terms with parts, labor, duration, exclusions, customer acknowledgement, claim route, and receipt.", "problem": "Agents need warranty receipts before promising coverage or adjudicating repair claims.", "receipts": ["repair_order_ref", "parts_ref", "warranty_status", "customer_ack_status", "decision"]},
    {"id": "automotive.customer_vehicle_data_privacy_packet", "name": "Customer Vehicle Data Privacy Packet", "cat": "context_verification", "score": 49, "sources": ["nist.privacy_framework", "square.customers_api", "nhtsa.datasets_apis"], "one": "Classify vehicle and customer data with VIN, telematics/location caveat, finance/payment boundary, authorized recipient, retention, and receipt.", "problem": "Agents need privacy receipts before using VIN, location, telematics, payment, or customer contact data.", "receipts": ["customer_ref", "vehicle_ref", "data_scope", "authorized_recipient_status", "decision"]},
    {"id": "repairshop.diagnostic_trouble_code_triage_packet", "name": "Repair Shop Diagnostic Trouble Code Triage Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nhtsa.vpic_api", "square.orders", "ftc.nixing_the_fix"], "one": "Triage diagnostic work with customer complaint, VIN, symptom, scan/code note, diagnostic authorization, source caveat, and next-step receipt.", "problem": "Agents need diagnostic authorization receipts before recommending repair paths.", "receipts": ["repair_order_ref", "vehicle_ref", "diagnostic_scope_status", "next_step_status", "decision"]},
    {"id": "repairshop.lockout_tagout_lift_safety_packet", "name": "Repair Shop Lockout Tagout Lift Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.control_hazardous_energy", "osha.electrical", "osha.ppe"], "one": "Verify lift, electrical, and hazardous-energy controls with vehicle state, lockout/tagout need, PPE, technician, exception, and receipt.", "problem": "Agents need shop safety receipts before assigning high-risk repair work.", "receipts": ["work_bay_ref", "vehicle_ref", "hazardous_energy_status", "ppe_status", "decision"]},
    {"id": "repairshop.hazmat_fluid_disposal_packet", "name": "Repair Shop Hazardous Fluid Disposal Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.used_oil_management", "osha.hazcom", "osha.ppe"], "one": "Track oil/fluids with material, SDS/label, container, storage, recycling/disposal path, staff PPE, and receipt.", "problem": "Agents need hazmat and disposal receipts before closing fluid-service work.", "receipts": ["repair_order_ref", "material_ref", "storage_status", "disposal_status", "decision"]},
    {"id": "repairshop.tire_service_repair_replacement_packet", "name": "Repair Shop Tire Service Repair Replacement Packet", "cat": "security_compliance", "score": 49, "sources": ["nhtsa.tires", "nhtsa.recalls", "square.orders"], "one": "Review tire work with DOT/date/size/load, tread/condition, recall check, repair/replacement decision, customer approval, and receipt.", "problem": "Agents need tire safety receipts before recommending or closing tire work.", "receipts": ["vehicle_ref", "tire_ref", "condition_status", "recall_status", "decision"]},
    {"id": "repairshop.ac_refrigerant_service_packet", "name": "Repair Shop A/C Refrigerant Service Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.section608", "osha.hazcom", "osha.ppe"], "one": "Manage A/C service with refrigerant type, technician/certification caveat, recovery/recharge note, leak/repair path, PPE, and receipt.", "problem": "Agents need refrigerant receipts before assigning or closing A/C service.", "receipts": ["repair_order_ref", "refrigerant_ref", "technician_status", "service_status", "decision"]},
    {"id": "repairshop.ev_high_voltage_service_packet", "name": "Repair Shop EV High Voltage Service Packet", "cat": "security_compliance", "score": 50, "sources": ["nhtsa.electric_hybrid_vehicles", "osha.electrical", "osha.control_hazardous_energy", "osha.ppe"], "one": "Prepare EV service with vehicle type, high-voltage hazard, isolation/de-energize step, technician qualification caveat, PPE, and approval receipt.", "problem": "Agents need EV high-voltage safety receipts before assigning or continuing service.", "receipts": ["vehicle_ref", "repair_order_ref", "hv_safety_status", "technician_status", "decision"]},
    {"id": "repairshop.post_repair_quality_road_test_packet", "name": "Repair Shop Post-Repair Quality Road Test Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["square.orders", "nhtsa.recalls", "nist.privacy_framework"], "one": "Close repairs with completed work, recall caveat, quality checklist, road-test authorization, mileage delta, findings, and release receipt.", "problem": "Agents need quality and road-test receipts before vehicle release.", "receipts": ["repair_order_ref", "vehicle_ref", "quality_status", "release_status", "decision"]},
    {"id": "dealership.used_car_buyers_guide_packet", "name": "Dealership Used Car Buyers Guide Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.dealers_guide_used_car_rule", "ftc.used_car_rule", "nhtsa.vpic_api"], "one": "Prepare used-car listing packets with VIN, vehicle attributes, Buyers Guide status, warranty/as-is disclosure, language caveat, and receipt.", "problem": "Agents need Buyers Guide receipts before publishing or presenting used vehicle offers.", "receipts": ["vehicle_ref", "vin_ref", "buyers_guide_status", "warranty_disclosure_status", "decision"]},
    {"id": "dealership.vehicle_advertising_price_fee_packet", "name": "Dealership Vehicle Advertising Price Fee Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.advertising_marketing_internet", "ftc.junk_fees_rule", "square.orders"], "one": "Review advertised vehicle price with offer terms, required fees, optional add-ons, availability, disclosure, expiration, and approval receipt.", "problem": "Agents need price and fee receipts before publishing dealership ads or offers.", "receipts": ["vehicle_ref", "offer_ref", "fee_disclosure_status", "approval_status", "decision"]},
    {"id": "dealership.finance_credit_adverse_action_packet", "name": "Dealership Finance Credit Adverse Action Packet", "cat": "finance_accounting", "score": 50, "sources": ["cfpb.auto_loans", "cfpb.reg_b_ecoa", "cfpb.reg_z_tila", "nist.privacy_framework"], "one": "Coordinate auto-finance packets with applicant, offer terms, TILA/ECOA caveats, adverse-action trigger, privacy scope, and reviewer receipt.", "problem": "Agents need finance and adverse-action receipts before presenting or declining auto-credit options.", "receipts": ["applicant_ref", "finance_application_ref", "disclosure_status", "adverse_action_review_status", "decision"]},
    {"id": "dealership.trade_in_appraisal_disclosure_packet", "name": "Dealership Trade-In Appraisal Disclosure Packet", "cat": "context_verification", "score": 49, "sources": ["nhtsa.odometer_fraud", "nhtsa.recalls", "ftc.dealers_guide_used_car_rule"], "one": "Review trade-ins with VIN, mileage, title/condition, recall status, appraisal evidence, customer disclosure, and receipt.", "problem": "Agents need trade-in evidence receipts before quoting or applying trade-in value.", "receipts": ["trade_in_ref", "vehicle_ref", "mileage_status", "appraisal_status", "decision"]},
    {"id": "dealership.test_drive_license_insurance_packet", "name": "Dealership Test Drive License Insurance Packet", "cat": "security_compliance", "score": 48, "sources": ["google.calendar.events", "square.customers_api", "nist.privacy_framework"], "one": "Schedule test drives with driver identity/license caveat, insurance/waiver status, route/time, vehicle, salesperson, and release receipt.", "problem": "Agents need identity, schedule, and authorization receipts before releasing vehicles for test drives.", "receipts": ["driver_ref", "vehicle_ref", "test_drive_ref", "authorization_status", "decision"]},
    {"id": "fleetmaintenance.pm_schedule_record_packet", "name": "Fleet Maintenance PM Schedule Record Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ecfr.49_cfr_396_3", "fmcsa.eld", "square.orders"], "one": "Track preventive maintenance with asset, mileage/hours, service interval, work order, out-of-service caveat, evidence, and receipt.", "problem": "Agents need PM receipts before deferring, scheduling, or closing fleet maintenance.", "receipts": ["fleet_asset_ref", "pm_schedule_ref", "work_order_ref", "service_status", "decision"]},
    {"id": "fleetmaintenance.dvir_defect_repair_closeout_packet", "name": "Fleet Maintenance DVIR Defect Repair Closeout Packet", "cat": "security_compliance", "score": 50, "sources": ["ecfr.49_cfr_396_11", "ecfr.49_cfr_396_3", "twilio.messaging_compliance"], "one": "Close DVIR defects with driver report, defect severity, repair action, mechanic certification caveat, driver acknowledgment, and dispatch hold receipt.", "problem": "Agents need defect and certification receipts before returning fleet vehicles to service.", "receipts": ["fleet_asset_ref", "dvir_ref", "defect_status", "repair_closeout_status", "decision"]},
    {"id": "fleetmaintenance.tire_brake_safety_inspection_packet", "name": "Fleet Maintenance Tire Brake Safety Inspection Packet", "cat": "security_compliance", "score": 50, "sources": ["ecfr.49_cfr_396_17", "nhtsa.tires", "ecfr.49_cfr_396_3"], "one": "Inspect fleet tires and brakes with periodic inspection context, tread/pressure/condition, brake findings, defects, repair owner, and receipt.", "problem": "Agents need safety inspection receipts before dispatching or closing fleet PM work.", "receipts": ["fleet_asset_ref", "inspection_ref", "tire_status", "brake_status", "decision"]},
    {"id": "fleetmaintenance.ev_charging_battery_safety_packet", "name": "Fleet Maintenance EV Charging Battery Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["nhtsa.electric_hybrid_vehicles", "nrel.alt_fuel_stations", "osha.electrical"], "one": "Coordinate EV fleet charging and battery safety with asset, charger/site, state-of-charge, fault, isolation caveat, and service receipt.", "problem": "Agents need EV charging and battery safety receipts before dispatch or service decisions.", "receipts": ["fleet_asset_ref", "charger_ref", "battery_status", "fault_status", "decision"]},
    {"id": "fleetmaintenance.fuel_emissions_smartway_packet", "name": "Fleet Maintenance Fuel Emissions SmartWay Packet", "cat": "data_validation", "score": 48, "sources": ["epa.smartway", "nrel.alt_fuel_stations", "ecfr.49_cfr_396_3"], "one": "Prepare fleet fuel and emissions packets with vehicle class, fuel/energy use, route/service context, SmartWay caveat, data quality, and receipt.", "problem": "Agents need fleet emissions receipts before reporting or optimizing fuel programs.", "receipts": ["fleet_asset_ref", "fuel_record_ref", "emissions_data_status", "data_quality_status", "decision"]},
    {"id": "inspection.emissions_safety_inspection_packet", "name": "Emissions Safety Inspection Packet", "cat": "security_compliance", "score": 49, "sources": ["ecfr.49_cfr_396_17", "epa.used_oil_management", "nhtsa.recalls"], "one": "Assemble inspection packets with vehicle, safety items, emissions-related caveat, recall status, defects, pass/fail, and reviewer receipt.", "problem": "Agents need inspection evidence receipts before issuing pass/fail or repair recommendations.", "receipts": ["vehicle_ref", "inspection_ref", "recall_status", "pass_fail_status", "decision"]},
    {"id": "roadside.dispatch_tow_jump_lockout_packet", "name": "Roadside Dispatch Tow Jump Lockout Packet", "cat": "notification_alerting", "score": 49, "sources": ["twilio.messaging_compliance", "nhtsa.electric_hybrid_vehicles", "ready.power_outages", "nist.privacy_framework"], "one": "Dispatch roadside service with customer, vehicle, location, service type, EV/high-voltage caveat, ETA, contact consent, and completion receipt.", "problem": "Agents need dispatch and safety receipts before routing tow, jump-start, tire, fuel, or lockout jobs.", "receipts": ["dispatch_ref", "customer_ref", "vehicle_ref", "location_scope", "decision"]},
]

QUARANTINE = [
    {"item": "Vehicle intake, recall, estimate, repair order, warranty, or road-test action completed without VIN decode, customer authorization, recall status, mileage, scope, price/fee, warranty, and release receipts", "url": URLS["nhtsa.recalls"], "reason": "Automotive service workflows can create safety, billing, warranty, privacy, and release risk without source-backed receipts.", "risk": "unsafe", "safe_alternative": "Use vehicle intake, recall hold, estimate authorization, parts/labor warranty, and post-repair quality road-test packets."},
    {"item": "Repair-shop diagnostic, tire, A/C refrigerant, EV high-voltage, lift, lockout/tagout, hazardous-fluid, or shop-safety action completed without technician, vehicle state, source caveat, SDS/PPE, disposal, recall, or authorization receipts", "url": URLS["osha.control_hazardous_energy"], "reason": "Repair-shop work can involve hazardous energy, electrical systems, fluids, tires, refrigerants, and high-voltage vehicles.", "risk": "unsafe", "safe_alternative": "Use diagnostic triage, lockout/tagout/lift safety, hazmat disposal, tire service, A/C refrigerant, and EV high-voltage packets."},
    {"item": "Dealership listing, used-car guide, advertising, price/fee, finance, trade-in, or test-drive action completed without VIN, disclosure, price, fee, title/mileage, credit terms, privacy scope, and approval receipts", "url": URLS["ftc.dealers_guide_used_car_rule"], "reason": "Dealership workflows touch regulated disclosures, financing, trade-ins, consumer reports, pricing, fees, and vehicle custody.", "risk": "privacy", "safe_alternative": "Use used-car Buyers Guide, advertising price/fee, finance/adverse-action, trade-in appraisal, and test-drive packets."},
    {"item": "Fleet PM, DVIR, periodic inspection, tire/brake, EV charging, emissions, dispatch, or return-to-service action completed without asset ID, inspection/defect evidence, repair certification, out-of-service state, data quality, and dispatch-release receipts", "url": URLS["ecfr.49_cfr_396_3"], "reason": "Fleet maintenance and inspection workflows affect vehicle safety, regulatory records, driver dispatch, and emissions reporting.", "risk": "unsafe", "safe_alternative": "Use PM schedule, DVIR closeout, tire/brake inspection, EV charging safety, and fuel/emissions SmartWay packets."},
    {"item": "Roadside tow, jump-start, lockout, fuel, tire, recovery, or location-sharing action completed without customer consent, vehicle identity, location scope, service type, ETA, safety caveat, and completion receipts", "url": URLS["twilio.messaging_compliance"], "reason": "Roadside workflows combine location, vehicle custody, safety, customer messaging, and third-party dispatch.", "risk": "privacy", "safe_alternative": "Use roadside dispatch tow/jump/lockout packets with explicit location and contact-consent receipts."},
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
    marker = "## Batch 88 - Automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for NHTSA VIN, dataset, recall, tire, odometer, and EV safety contexts; FMCSA/eCFR inspection, repair, maintenance, DVIR, and periodic inspection contexts; EPA used oil, refrigerant, and SmartWay contexts; OSHA lockout/tagout, electrical, HazCom, PPE, and recordkeeping contexts; FTC used-car, warranty, repair restriction, advertising, and fee contexts; CFPB auto-loan, ECOA, TILA, and complaint contexts; and Square, Stripe, Twilio, Google Calendar, NIST, NREL, and Ready.gov operational contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["automotive vehicle intake and recall workflow", "repair-shop estimate and safety workflow", "dealership disclosure and finance workflow", "fleet maintenance DVIR inspection workflow", "roadside dispatch location consent workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["VIN decode intake endpoint", "recall safety hold endpoint", "repair estimate authorization endpoint", "DVIR defect closeout endpoint", "roadside dispatch endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["fleet PM due worker", "recall sweep worker", "repair order release worker", "dealer inventory disclosure worker", "roadside ETA notification worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["vehicle disclosure reviewer", "repair estimate caveat reviewer", "fleet DVIR closeout reviewer", "auto finance adverse-action reviewer", "roadside location privacy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["VIN intake MCP tool", "vehicle recall MCP tool", "repair estimate MCP tool", "fleet inspection MCP tool", "roadside dispatch MCP tool"])
    write_json(ROOT / "catalog" / "automotive-repair-dealership-fleet-inspection-roadside-patterns.json", {"schema": "common-capability-actions.automotive_repair_dealership_fleet_inspection_roadside_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md").write_text(f"""# Automotive Services, Repair Shops, Dealerships, Fleet Maintenance, Inspection, And Roadside Worker Actions

Batch 88 completed: `{NOW}`

This slice adds vehicle intake/VIN decode, recall safety holds, service estimate
authorization, odometer/title disclosure, parts/labor warranty, customer vehicle
data privacy, diagnostic triage, shop lockout/tagout/lift safety, hazardous
fluid disposal, tire service, A/C refrigerant service, EV high-voltage service,
post-repair quality/road test, used-car Buyers Guide, vehicle advertising price
and fee review, finance/adverse action, trade-in appraisal, test-drive
authorization, fleet PM schedules, DVIR defect repair closeout, tire/brake
safety inspection, EV charging/battery safety, fuel/emissions SmartWay packets,
emissions/safety inspection, and roadside dispatch workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Automotive service workflows need VIN, mileage, recall, estimate, work-order,
  authorization, fee, warranty, privacy, and release receipts.
- Repair-shop workflows need technician, vehicle state, high-voltage,
  lockout/tagout, lift, tire, refrigerant, SDS/PPE, disposal, and road-test
  receipts.
- Dealership workflows need Buyers Guide, odometer/title, advertised price,
  fees, trade-in, finance, adverse-action, test-drive, and privacy receipts.
- Fleet and roadside workflows need PM, DVIR, periodic inspection, defect
  repair, tire/brake, EV charging, emissions, location, ETA, dispatch, and
  completion receipts.

## Honest Gaps

- No package was installed and no NHTSA, FMCSA, eCFR, EPA, OSHA, FTC, CFPB,
  Square, Stripe, Twilio, Google Calendar, NIST, NREL, Ready.gov, cloud
  resource, paid API, secret, browser, container, automotive service system,
  repair shop system, dealership system, fleet system, inspection platform,
  roadside dispatch system, POS, payment processor, or production vehicle system
  was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any automotive, repair, dealership,
  fleet, inspection, roadside, payment, finance, or notification integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "automotive-repair-dealership-fleet-inspection-roadside.md"
    marker = "## Batch 88 Expansion"
    text = path.read_text() if path.exists() else "# Automotive / Repair / Dealership / Fleet / Inspection / Roadside Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Automotive services: VIN intake, recall holds, estimates, odometer/title
  disclosures, warranty packets, customer/vehicle data privacy, diagnostics,
  road tests, and vehicle release.
- Repair shops: lockout/tagout, lift safety, hazardous fluids, tire service,
  A/C refrigerant, EV high-voltage, post-repair quality, and parts/labor
  warranty workflows.
- Dealerships: Buyers Guide, used-car disclosures, advertising price/fees,
  finance/adverse action, trade-in appraisals, and test-drive authorization.
- Fleet and roadside: PM schedules, DVIR closeout, periodic inspections,
  tire/brake safety, EV charging, fuel/emissions, inspection packets, roadside
  location consent, ETA, dispatch, and completion.

Representative Batch 88 action IDs:

{action_ids}

Primary Batch 88 report:

```text
/home/username/code_projects/common-capability-actions/reports/automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 88 added automotive services, repair shops, dealerships, fleet
maintenance, inspection, and roadside workflow actions. High-fit additions
include VIN decode intake, recall safety holds, estimate authorization,
odometer/title disclosure, warranty packets, vehicle data privacy, diagnostic
triage, repair-shop LOTO/lift safety, hazardous fluid disposal, tire service,
A/C refrigerant, EV high-voltage service, road-test quality, Buyers Guide
packets, advertising price/fee review, finance/adverse-action, trade-in
appraisal, test-drive authorization, fleet PM, DVIR defect closeout, tire/brake
inspection, EV charging safety, fuel/emissions SmartWay, inspection, and
roadside dispatch packets.

Strategic finding:

Teleon should treat automotive workflows as vehicle-safety, customer
authorization, recall, hazardous-energy, finance/disclosure, fleet-compliance,
location, and payment-boundary work. Agents need customer, vehicle, VIN,
mileage, repair-order, part, technician, fleet asset, defect, inspection,
finance, disclosure, dispatch, and source receipts before quoting, repairing,
advertising, financing, releasing, dispatching, or returning vehicles to
service.

No packages were installed. No NHTSA, FMCSA, eCFR, EPA, OSHA, FTC, CFPB,
Square, Stripe, Twilio, Google Calendar, NIST, NREL, Ready.gov, cloud, paid
API, secret, browser, container, automotive service system, repair shop system,
dealership system, fleet system, inspection platform, roadside dispatch system,
POS, payment processor, or production vehicle system was used by this batch.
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
        "NHTSA VIN/datasets/recalls/tires/odometer/EV safety, FMCSA/eCFR inspection and maintenance, EPA used oil/refrigerant/SmartWay, OSHA LOTO/electrical/HazCom/PPE/recordkeeping, FTC used-car/warranty/repair-restriction/advertising/fee, CFPB auto-loan/ECOA/TILA/complaint, Square, Stripe, Twilio, Google Calendar, NIST, NREL, and Ready.gov sources",
        "Automotive and repair workflows covering VIN intake, recalls, estimates, odometer/title, warranty, privacy, diagnostics, LOTO/lift safety, hazmat fluids, tires, refrigerant, EV high-voltage, quality checks, and road tests",
        "Dealership, fleet, inspection, and roadside workflows covering Buyers Guide, advertising price/fees, finance/adverse-action, trade-ins, test drives, PM schedules, DVIR closeout, tire/brake inspections, EV charging, SmartWay emissions, inspections, and roadside dispatch",
    ]
    state["batch_88"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_88"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 88 - Automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows"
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
- Added `catalog/automotive-repair-dealership-fleet-inspection-roadside-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md`.
- Added `use-cases/automotive-repair-dealership-fleet-inspection-roadside.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Automotive service workflows need VIN, mileage, recall, estimate,
  authorization, fee, warranty, privacy, and release receipts.
- Repair-shop workflows need technician, vehicle state, high-voltage,
  lockout/tagout, tire, refrigerant, SDS/PPE, disposal, and road-test receipts.
- Dealership workflows need Buyers Guide, odometer/title, price, fee, trade-in,
  finance, adverse-action, test-drive, and privacy receipts.
- Fleet and roadside workflows need PM, DVIR, periodic inspection, defect
  repair, EV charging, emissions, location, ETA, dispatch, and completion
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NHTSA, FMCSA, eCFR, EPA, OSHA, FTC, CFPB, Square, Stripe, Twilio, Google
  Calendar, NIST, NREL, Ready.gov, cloud resource, paid API, secret, browser,
  container, automotive service system, repair shop system, dealership system,
  fleet system, inspection platform, roadside dispatch system, POS, payment
  processor, or production vehicle system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 88" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 88

Completed automotive services, repair shops, dealerships, fleet maintenance,
inspection, and roadside workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md
```

New high-fit automotive, repair, dealership, fleet, inspection, and roadside
candidates:

- `automotive.vehicle_intake_vin_decode_packet`
- `automotive.recall_safety_hold_packet`
- `automotive.service_estimate_authorization_packet`
- `automotive.odometer_title_disclosure_packet`
- `automotive.parts_labor_warranty_packet`
- `repairshop.lockout_tagout_lift_safety_packet`
- `repairshop.hazmat_fluid_disposal_packet`
- `repairshop.tire_service_repair_replacement_packet`
- `repairshop.ac_refrigerant_service_packet`
- `repairshop.ev_high_voltage_service_packet`
- `dealership.used_car_buyers_guide_packet`
- `dealership.finance_credit_adverse_action_packet`
- `fleetmaintenance.pm_schedule_record_packet`
- `fleetmaintenance.dvir_defect_repair_closeout_packet`
- `fleetmaintenance.tire_brake_safety_inspection_packet`
- `fleetmaintenance.ev_charging_battery_safety_packet`
- `inspection.emissions_safety_inspection_packet`
- `roadside.dispatch_tow_jump_lockout_packet`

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
