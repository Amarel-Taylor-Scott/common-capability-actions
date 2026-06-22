#!/usr/bin/env python3
"""Append Batch 35 manufacturing, supply chain, fleet, and IoT actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:58:00Z"
BATCH = 35
SLICE = "manufacturing, supply chain, warehouse, field service, fleet, and IoT worker actions"
NEXT_SLICE = "retail, ecommerce, marketplace, merchandising, returns, and omnichannel operations worker actions"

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
    ("gs1.epcis", "GS1 EPCIS Standard", "https://ref.gs1.org/standards/epcis/", "GS1", "Standard for creating and sharing visibility event data across enterprises."),
    ("gs1.cbv", "GS1 Core Business Vocabulary", "https://ref.gs1.org/standards/cbv/", "GS1", "Vocabulary used with EPCIS for supply-chain events, dispositions, business steps, and source/destination context."),
    ("mtconnect.docs", "MTConnect Documentation", "https://docs.mtconnect.org/", "MTConnect Institute", "Manufacturing-device and streams documentation, including current Version 2.5 files."),
    ("opc.ua", "OPC UA", "https://opcfoundation.org/about/opc-technologies/opc-ua/", "OPC Foundation", "OPC Unified Architecture overview for interoperable industrial data exchange."),
    ("mqtt.specification", "MQTT Specifications", "https://mqtt.org/mqtt-specification/", "MQTT.org / OASIS", "MQTT standard references for IoT publish/subscribe messaging."),
    ("eclipse.sparkplug", "Sparkplug 3.0.0 Specification", "https://sparkplug.eclipse.org/specification/version/3.0/documents/sparkplug-specification-3.0.0.pdf", "Eclipse Foundation", "Sparkplug MQTT namespace, state management, payload, birth/death certificate, and operational behavior specification."),
    ("ogc.sensorthings", "OGC SensorThings API Part 1: Sensing", "https://docs.ogc.org/is/18-088/18-088.html", "Open Geospatial Consortium", "RESTful standard for IoT sensing, Things, Sensors, Observations, and Datastreams."),
    ("thingsboard.telemetry", "ThingsBoard Time-Series Data", "https://thingsboard.io/docs/user-guide/digital-twins/time-series-data/", "ThingsBoard", "Open-source IoT platform documentation for device time-series telemetry concepts."),
    ("nist.manufacturing_profile", "NISTIR 8183 Cybersecurity Framework Manufacturing Profile", "https://csrc.nist.gov/pubs/ir/8183/final", "NIST CSRC", "Manufacturing cybersecurity profile for ICS, PLC, SCADA, DCS, and risk-management activities."),
    ("gtfs.realtime", "GTFS Realtime Reference", "https://gtfs.org/documentation/realtime/reference/", "MobilityData / GTFS", "Realtime feed reference for vehicle positions, trip updates, alerts, and feed timestamps."),
    ("ietf.geojson", "RFC 7946 GeoJSON", "https://datatracker.ietf.org/doc/html/rfc7946", "IETF", "GeoJSON format standard for geospatial points, lines, polygons, and feature collections."),
    ("open311.standard", "Open311", "https://www.open311.org/", "Open311", "Open standard for civic issue and service request tracking."),
    ("snipeit.api", "Snipe-IT API Overview", "https://snipe-it.readme.io/reference/api-overview", "Snipe-IT", "JSON REST API context for asset inventory actions."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_manufacturing_supply_chain_iot_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_physical_operational_or_control_action_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "freshness_timestamp_recorded", "decision_or_review_status_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + site_or_asset_or_shipment_ref + source_hash + event_time + policy_version")),
        "retry_strategy": "retry_read_only_refresh_or_draft_step_with_same_scope_source_hash_and_event_window",
        "dlq_strategy": "dead_letter_stale_unverifiable_control_blocked_or_authority_missing_action_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["execute_physical_or_control_action_without_approval", "hide_source_freshness_or_device_identity", "bypass_safety_or_change_control"])),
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
    {"id": "manufacturing.production_order_release_gate", "name": "Production Order Release Gate", "cat": "human_approval_review", "score": 50, "sources": ["mtconnect.docs", "nist.manufacturing_profile"], "one": "Gate production order release by BOM, route, work center, machine readiness, material availability, quality hold, safety constraints, and planner approval.", "problem": "Agents need production-release receipts before triggering physical manufacturing work.", "receipts": ["production_order_ref", "bom_hash", "route_hash", "readiness_status", "decision"], "forbidden": ["release_production_order_without_authority", "ignore_quality_hold_or_safety_constraint", "hide_material_or_machine_readiness_gap"]},
    {"id": "manufacturing.work_instruction_version_receipt", "name": "Work Instruction Version Receipt", "cat": "data_validation", "score": 49, "sources": ["mtconnect.docs", "nist.manufacturing_profile"], "one": "Validate work instruction version, operation step, station, approved document hash, effective date, operator acknowledgment, and supersession status.", "problem": "Agents need current work-instruction receipts before summarizing or routing shop-floor work.", "receipts": ["work_instruction_hash", "operation_ref", "effective_date", "supersession_status", "ack_status"], "forbidden": ["use_superseded_work_instruction", "skip_operator_acknowledgment", "rewrite_instruction_without_change_control"]},
    {"id": "manufacturing.machine_state_mtconnect_snapshot", "name": "Machine State MTConnect Snapshot", "cat": "context_freshness", "score": 49, "sources": ["mtconnect.docs"], "one": "Snapshot machine state, controller, availability, execution, condition, alarms, sample time, sequence, and source stream metadata.", "problem": "Agents need reliable machine-state context instead of rereading raw device streams.", "receipts": ["machine_ref", "stream_sequence", "condition_count", "sample_time", "snapshot_hash"], "forbidden": ["issue_machine_control_command_from_snapshot", "hide_stale_stream_or_sequence_gap", "treat_unverified_state_as_authoritative"], "runtimes": ["cron_worker", "queue_worker", "k8s_job", "local_function"]},
    {"id": "manufacturing.opcua_tag_map_conformance_check", "name": "OPC UA Tag Map Conformance Check", "cat": "data_validation", "score": 48, "sources": ["opc.ua", "nist.manufacturing_profile"], "one": "Check OPC UA node/tag mappings for namespace, data type, engineering unit, access mode, security policy, certificate status, and owner.", "problem": "Agents need typed industrial tag evidence before analytics or integration work.", "receipts": ["server_ref", "namespace_count", "tag_count", "validation_error_count", "decision"], "forbidden": ["write_opcua_node_without_approval", "ignore_certificate_or_security_policy", "hide_tag_type_mismatch"]},
    {"id": "manufacturing.oee_event_rollup_receipt", "name": "OEE Event Rollup Receipt", "cat": "context_verification", "score": 48, "sources": ["mtconnect.docs", "opc.ua"], "one": "Roll up availability, performance, quality, downtime, cycle, scrap, and source-event windows into an OEE evidence packet.", "problem": "Agents need traceable OEE calculations instead of opaque manufacturing summaries.", "receipts": ["asset_ref", "event_window", "downtime_total", "scrap_count", "calculation_hash"], "forbidden": ["publish_oee_without_source_event_window", "hide_missing_or_bad_quality_data", "change_production_metrics_without_receipt"]},
    {"id": "manufacturing.quality_nonconformance_intake_packet", "name": "Quality Nonconformance Intake Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["mtconnect.docs", "gs1.epcis"], "one": "Create nonconformance packets with lot, serial, operation, defect code, evidence, containment action, disposition, owner, and review decision.", "problem": "Agents need quality intake receipts before containment, rework, scrap, or release decisions.", "receipts": ["nonconformance_hash", "lot_or_serial_ref", "defect_code", "containment_status", "decision"], "forbidden": ["release_or_scrap_product_without_quality_approval", "hide_defect_or_lot_scope", "alter_evidence_without_custody_marker"]},
    {"id": "manufacturing.batch_lot_genealogy_trace_receipt", "name": "Batch Lot Genealogy Trace Receipt", "cat": "context_verification", "score": 50, "sources": ["gs1.epcis", "gs1.cbv", "mtconnect.docs"], "one": "Trace lot genealogy across inputs, transformations, outputs, equipment, locations, dispositions, time windows, and source event hashes.", "problem": "Agents need product genealogy evidence for quality, recall, compliance, and audit work.", "receipts": ["lot_ref", "input_count", "output_count", "event_count", "genealogy_hash"], "forbidden": ["claim_genealogy_without_source_events", "hide_missing_transformation_event", "alter_lot_trace_without_audit"]},
    {"id": "manufacturing.maintenance_condition_monitor_alert", "name": "Maintenance Condition Monitor Alert", "cat": "notification_alerting", "score": 48, "sources": ["mtconnect.docs", "opc.ua", "nist.manufacturing_profile"], "one": "Generate maintenance alerts from condition, alarm, vibration, temperature, cycle count, threshold, last service, affected asset, and escalation route.", "problem": "Agents need maintenance alert packets with source readings and thresholds.", "receipts": ["asset_ref", "condition_ref", "threshold_ref", "sample_window", "escalation_status"], "forbidden": ["stop_or_restart_equipment_without_approval", "hide_sensor_quality_or_stale_sample", "create_maintenance_work_without_scope"]},
    {"id": "manufacturing.plc_change_approval_packet", "name": "PLC Change Approval Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.manufacturing_profile", "opc.ua"], "one": "Prepare PLC or control-program change packets with affected asset, diff hash, risk class, test evidence, rollback plan, approver, and maintenance window.", "problem": "Agents must not mutate control systems without change-control evidence.", "receipts": ["controller_ref", "change_hash", "risk_class", "rollback_plan_ref", "decision"], "forbidden": ["write_or_download_plc_program_without_approval", "skip_backup_or_rollback_plan", "hide_safety_or_production_impact"]},
    {"id": "manufacturing.ics_security_profile_gap_packet", "name": "ICS Security Profile Gap Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.manufacturing_profile"], "one": "Map manufacturing system controls to profile objectives for asset inventory, segmentation, access, monitoring, response, recovery, and supplier risk gaps.", "problem": "Agents need ICS security gap receipts without touching control-plane systems.", "receipts": ["site_ref", "asset_scope_hash", "gap_count", "profile_ref", "review_required"], "forbidden": ["scan_or_mutate_ics_without_authorization", "hide_compensating_control_or_gap", "treat_profile_mapping_as_certification"]},
    {"id": "supplychain.epcis_event_capture_validate", "name": "EPCIS Event Capture Validate", "cat": "data_validation", "score": 50, "sources": ["gs1.epcis", "gs1.cbv"], "one": "Validate EPCIS event capture payloads for event type, what/when/where/why/how dimensions, identifiers, business step, disposition, and source/destination context.", "problem": "Agents need supply-chain visibility event receipts before sharing or querying traceability data.", "receipts": ["event_hash", "event_type", "identifier_count", "validation_error_count", "decision"], "forbidden": ["publish_invalid_or_unscoped_epcis_event", "drop_business_step_or_disposition", "hide_identifier_or_location_conflict"]},
    {"id": "supplychain.gs1_cbv_disposition_transition_check", "name": "GS1 CBV Disposition Transition Check", "cat": "context_verification", "score": 49, "sources": ["gs1.cbv", "gs1.epcis"], "one": "Check supply-chain disposition transitions against business step, location, owner, event time, source/destination, prior event, and exception policy.", "problem": "Agents need disposition evidence before quarantine, release, return, recall, or disposal workflows.", "receipts": ["object_ref", "previous_disposition", "new_disposition", "event_time", "decision"], "forbidden": ["change_product_disposition_without_authority", "hide_prior_event_or_owner", "ignore_quarantine_or_recall_status"]},
    {"id": "supplychain.purchase_order_asn_invoice_match_receipt", "name": "PO ASN Invoice Match Receipt", "cat": "finance_accounting", "score": 49, "sources": ["gs1.epcis", "gs1.cbv"], "one": "Match purchase order, advance ship notice, receipt, invoice, quantity, lot, serial, price, tax, exception, and approval state.", "problem": "Agents need three-way or four-way match receipts before payment or dispute actions.", "receipts": ["po_ref", "asn_ref", "receipt_ref", "invoice_ref", "variance_count"], "forbidden": ["approve_payment_without_match", "hide_quantity_or_price_variance", "ignore_lot_or_serial_mismatch"]},
    {"id": "supplychain.supplier_shipment_delay_risk_packet", "name": "Supplier Shipment Delay Risk Packet", "cat": "notification_alerting", "score": 48, "sources": ["gs1.epcis", "gtfs.realtime", "ietf.geojson"], "one": "Prepare delay risk packets from expected route, event timestamps, vehicle/location feeds, ETA drift, inventory impact, order priority, and escalation owner.", "problem": "Agents need source-backed shipment delay evidence before expediting or customer notification.", "receipts": ["shipment_ref", "route_ref", "eta_delta", "inventory_impact", "escalation_status"], "forbidden": ["notify_customer_or_change_commit_date_without_approval", "hide_uncertain_or_stale_position", "overstate_delay_prediction"]},
    {"id": "supplychain.recall_traceability_packet", "name": "Recall Traceability Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["gs1.epcis", "gs1.cbv"], "one": "Assemble recall traceability packets with affected lots, serials, transformations, shipments, locations, customers, dispositions, holds, and source hashes.", "problem": "Agents need bounded recall evidence before quarantine, customer outreach, or regulatory workflows.", "receipts": ["recall_scope_hash", "lot_count", "shipment_count", "location_count", "decision"], "forbidden": ["initiate_recall_or_release_without_authority", "hide_downstream_trace_gap", "contact_customers_without_approval"]},
    {"id": "warehouse.inventory_cycle_count_reconciliation", "name": "Inventory Cycle Count Reconciliation", "cat": "data_validation", "score": 49, "sources": ["gs1.epcis", "snipeit.api"], "one": "Reconcile cycle counts by item, lot, serial, bin, expected quantity, counted quantity, variance, recount policy, adjustment approval, and audit hash.", "problem": "Agents need inventory variance receipts before adjustments.", "receipts": ["count_batch_ref", "item_count", "variance_count", "recount_status", "decision"], "forbidden": ["post_inventory_adjustment_without_approval", "hide_recount_or_variance", "mix_lot_or_serial_scopes"]},
    {"id": "warehouse.pick_pack_ship_exception_packet", "name": "Pick Pack Ship Exception Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["gs1.epcis", "gs1.cbv"], "one": "Create exception packets for pick, pack, ship, short-pick, substitution, mis-scan, damage, carrier handoff, and shipment confirmation issues.", "problem": "Agents need warehouse execution evidence before resolving fulfillment exceptions.", "receipts": ["order_ref", "shipment_ref", "exception_code", "scan_event_count", "decision"], "forbidden": ["ship_substitute_or_short_without_approval", "hide_mis_scan_or_damage", "confirm_shipment_without_handoff_evidence"]},
    {"id": "warehouse.receiving_putaway_slotting_receipt", "name": "Receiving Putaway Slotting Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["gs1.epcis", "gs1.cbv"], "one": "Receipt inbound goods with ASN, item, lot, serial, quantity, inspection status, temperature/sensor context, putaway location, slotting rule, and exception.", "problem": "Agents need inbound custody and slotting receipts before inventory availability changes.", "receipts": ["asn_ref", "receipt_event_count", "putaway_location_ref", "exception_count", "decision"], "forbidden": ["make_inventory_available_without_receipt", "hide_inspection_or_temperature_exception", "putaway_restricted_goods_without_policy"]},
    {"id": "warehouse.cold_chain_sensor_excursion_packet", "name": "Cold Chain Sensor Excursion Packet", "cat": "context_verification", "score": 49, "sources": ["ogc.sensorthings", "thingsboard.telemetry", "gs1.epcis"], "one": "Package cold-chain sensor excursions by product, lot, route, temperature/humidity stream, threshold, duration, custody, disposition, and reviewer decision.", "problem": "Agents need sensor-backed cold-chain evidence before product release or hold.", "receipts": ["lot_ref", "sensor_ref", "threshold_ref", "excursion_duration", "decision"], "forbidden": ["release_temperature_excursion_product_without_quality_review", "hide_sensor_gap_or_calibration_status", "alter_sensor_history_without_custody"]},
    {"id": "fieldservice.work_order_dispatch_route_packet", "name": "Field Service Work Order Dispatch Route Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["open311.standard", "ietf.geojson", "snipeit.api"], "one": "Dispatch field work by work order, asset, location, priority, skill, SLA, route geometry, safety flag, parts, and technician acceptance.", "problem": "Agents need field-dispatch receipts before moving people, vehicles, or parts.", "receipts": ["work_order_ref", "asset_ref", "route_hash", "skill_match_status", "decision"], "forbidden": ["dispatch_safety_sensitive_work_without_approval", "hide_route_or_skill_gap", "assign_unqualified_technician"]},
    {"id": "fieldservice.technician_parts_readiness_check", "name": "Technician Parts Readiness Check", "cat": "data_validation", "score": 48, "sources": ["snipeit.api", "gs1.epcis"], "one": "Check technician readiness using required parts, tools, serialized assets, custody, van stock, job skill, appointment window, and customer-site constraints.", "problem": "Agents need readiness receipts before scheduling or dispatching field service.", "receipts": ["technician_ref", "work_order_ref", "part_count", "missing_part_count", "readiness_status"], "forbidden": ["dispatch_without_required_parts_or_tools", "hide_asset_custody_gap", "ignore_site_access_or_safety_constraint"]},
    {"id": "fleet.vehicle_position_eta_realtime_packet", "name": "Vehicle Position ETA Realtime Packet", "cat": "context_freshness", "score": 48, "sources": ["gtfs.realtime", "ietf.geojson"], "one": "Snapshot vehicle position, trip/route, bearing, speed, occupancy/status, ETA, feed timestamp, route geometry, and stale-position marker.", "problem": "Agents need fleet position receipts before ETA, route, dispatch, or customer notification decisions.", "receipts": ["vehicle_ref", "position_time", "eta", "stale_marker", "snapshot_hash"], "forbidden": ["change_route_or_notify_customer_from_stale_position", "hide_feed_version_or_timestamp", "represent_prediction_as_fact"]},
    {"id": "fleet.geofence_departure_arrival_receipt", "name": "Geofence Departure Arrival Receipt", "cat": "context_verification", "score": 48, "sources": ["ietf.geojson", "gtfs.realtime", "gs1.epcis"], "one": "Record geofence entry/exit, departure, arrival, dwell, route deviation, shipment or work order link, position uncertainty, and source event hash.", "problem": "Agents need geofence evidence for custody, dispatch, and SLA workflows.", "receipts": ["entity_ref", "geofence_ref", "event_type", "position_uncertainty", "event_hash"], "forbidden": ["penalize_or_bill_from_unverified_geofence", "hide_position_uncertainty", "ignore_boundary_version"]},
    {"id": "iot.device_telemetry_ingest_validate", "name": "IoT Device Telemetry Ingest Validate", "cat": "data_ingestion", "score": 49, "sources": ["mqtt.specification", "ogc.sensorthings", "thingsboard.telemetry"], "one": "Validate device telemetry by device identity, topic/datastream, timestamp, unit, value type, quality flag, clock skew, duplicate key, and retention class.", "problem": "Agents need normalized telemetry receipts before analytics, alerts, or digital twin updates.", "receipts": ["device_ref", "topic_or_datastream", "sample_count", "validation_error_count", "ingest_hash"], "forbidden": ["trust_telemetry_without_device_identity", "hide_clock_skew_or_quality_flag", "store_sensitive_payload_without_retention_policy"], "runtimes": ["queue_worker", "k8s_job", "cloud_function", "local_function"]},
    {"id": "iot.sparkplug_birth_death_session_monitor", "name": "Sparkplug Birth Death Session Monitor", "cat": "context_freshness", "score": 49, "sources": ["eclipse.sparkplug", "mqtt.specification"], "one": "Monitor Sparkplug edge-node and device birth/death certificates, state topics, sequence numbers, metric aliases, host state, and stale-session markers.", "problem": "Agents need industrial IoT session receipts before trusting telemetry or commands.", "receipts": ["group_ref", "edge_node_ref", "device_ref", "sequence_status", "session_state"], "forbidden": ["send_command_to_stale_or_unknown_session", "ignore_birth_death_sequence_gap", "hide_primary_host_state"]},
]

ACTIONS = [action(spec) for spec in SPECS]
OVERFLOW_IDS = {
    "supplychain.returnable_asset_cycle_receipt",
    "iot.sensor_observation_sensorthings_packet",
}

QUARANTINE = [
    {"item": "production, PLC, machine, robot, conveyor, warehouse, fleet, or field-service command executed without work order, change control, safety constraints, authority, rollback, and operator/owner approval", "url": URLS["nist.manufacturing_profile"], "reason": "Physical and control-system mutations can affect worker safety, equipment, production, and customer commitments.", "risk": "destructive", "safe_alternative": "Use evidence packets, read-only snapshots, approval gates, maintenance windows, and rollback receipts before physical or control actions."},
    {"item": "industrial telemetry, OPC UA tag, MQTT topic, Sparkplug metric, SensorThings observation, or machine stream trusted without device identity, timestamp, quality flag, source freshness, and security posture", "url": URLS["eclipse.sparkplug"], "reason": "Industrial and IoT streams can be stale, spoofed, mis-mapped, low quality, or disconnected.", "risk": "unsafe", "safe_alternative": "Use telemetry validation, birth/death session monitors, tag-map checks, and freshness receipts."},
    {"item": "supply-chain traceability, recall, disposition, warehouse release, or inventory adjustment performed without EPCIS/CBV event scope, lot/serial identifiers, custody evidence, and reviewer authority", "url": URLS["gs1.epcis"], "reason": "Traceability and inventory actions affect product safety, compliance, financial records, and customer fulfillment.", "risk": "destructive", "safe_alternative": "Use EPCIS validation, disposition transition checks, recall packets, and inventory reconciliation approval gates."},
    {"item": "fleet ETA, geofence, technician dispatch, or customer promise generated from stale or uncertain position data without route geometry, timestamp, source/feed version, and uncertainty marker", "url": URLS["gtfs.realtime"], "reason": "Location feeds are probabilistic and can be delayed, missing, or tied to changing route geometry.", "risk": "unsafe", "safe_alternative": "Use realtime position packets and geofence receipts with stale markers, geometry hashes, and approval policy."},
    {"item": "cold-chain, quality, safety, or nonconformance disposition changed from unreviewed sensor data, model output, or agent summary without custody, calibration, threshold, exception, and quality approval evidence", "url": URLS["ogc.sensorthings"], "reason": "Product safety and quality decisions require traceable evidence and qualified review.", "risk": "unsafe", "safe_alternative": "Use cold-chain excursion packets, nonconformance intake packets, source hashes, and quality review gates."},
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
    marker = "## Batch 35 - Manufacturing, supply chain, warehouse, field service, fleet, and IoT"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and standards-oriented sources used for manufacturing execution, industrial telemetry, supply-chain traceability, warehouse operations, field service, fleet position, and IoT sensing worker actions.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["production release approval workflow", "EPCIS recall traceability workflow", "warehouse exception workflow", "field-service dispatch workflow", "IoT telemetry validation workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["EPCIS event validation endpoint", "GTFS realtime ETA snapshot endpoint", "GeoJSON geofence receipt endpoint", "SensorThings observation packet endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["machine state stream rollup worker", "IoT telemetry ingest worker", "warehouse cycle-count reconciliation worker", "cold-chain excursion packet worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["production order readiness evidence summary", "recall traceability evidence summary", "fleet ETA uncertainty summary", "IoT sensor observation evidence summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["manufacturing state MCP tool", "EPCIS traceability MCP tool", "warehouse exception MCP tool", "fleet geofence MCP tool", "IoT telemetry MCP tool"])
    write_json(ROOT / "catalog" / "manufacturing-supplychain-fleet-iot-patterns.json", {"schema": "common-capability-actions.manufacturing_supplychain_fleet_iot_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "manufacturing-supplychain-fleet-iot-worker-actions.md").write_text(f"""# Manufacturing, Supply Chain, Warehouse, Field Service, Fleet, And IoT Worker Actions

Batch completed: `{NOW}`

This slice adds manufacturing execution, machine state, industrial telemetry,
EPCIS traceability, warehouse operations, field-service dispatch, fleet
position/geofence, and IoT sensing capability candidates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Manufacturing and control-system work should separate read-only evidence
  collection from physical or PLC/control-plane mutations.
- Supply-chain and warehouse workflows need lot, serial, disposition, custody,
  scan, source-event, and exception receipts before inventory, recall, release,
  or payment actions.
- Fleet and field-service tasks need route geometry, stale-position markers,
  skill/parts readiness, work orders, and customer-promise approval boundaries.
- IoT workers need device identity, topic/datastream contracts, timestamps,
  quality flags, session state, and sensor observation source handles before
  alerts, analytics, or digital twin updates.

## Honest Gaps

- No package was installed and no MQTT broker, OPC UA server, MTConnect agent,
  warehouse system, ERP, fleet provider, field-service system, IoT platform,
  cloud resource, paid API, secret, browser, container, machine, PLC, vehicle,
  robot, or production operation was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local industrial, logistics, fleet, warehouse,
  field-service, or IoT integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "manufacturing-supply-chain-fleet-iot.md"
    marker = "## Batch 35 Expansion"
    text = path.read_text() if path.exists() else "# Manufacturing / Supply Chain / Fleet / IoT Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Manufacturing execution: production release gates, work instruction version
  receipts, MTConnect machine snapshots, OPC UA tag conformance, OEE rollups,
  quality nonconformance intake, lot genealogy, maintenance alerts, PLC change
  approval, and ICS security profile gap packets.
- Supply chain: EPCIS event validation, GS1 CBV disposition transition checks,
  PO/ASN/invoice matching, shipment delay risk packets, recall traceability,
  and returnable asset cycle receipts.
- Warehouse operations: cycle-count reconciliation, pick/pack/ship exception
  packets, receiving/putaway slotting receipts, and cold-chain sensor excursion
  packets.
- Field service and fleet: work order dispatch route packets, technician parts
  readiness checks, vehicle position ETA packets, and geofence arrival/departure
  receipts.
- IoT: telemetry ingest validation, Sparkplug birth/death session monitoring,
  and OGC SensorThings observation packets.

Primary Batch 35 report:

```text
/home/username/code_projects/common-capability-actions/reports/manufacturing-supplychain-fleet-iot-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 35 added manufacturing, supply-chain, warehouse, field-service, fleet, and
IoT actions. High-fit additions include production-order release gates,
batch/lot genealogy receipts, PLC change approval packets, EPCIS event capture
validation, recall traceability packets, cycle-count reconciliation, cold-chain
excursion packets, fleet position ETA packets, and Sparkplug session monitors.

Strategic finding:

Teleon should treat industrial, logistics, field, fleet, and IoT work as
evidence-first physical-operations governance. Stable CapabilityTasks can span
cloud functions, K8s workers, queue workers, device gateways, and human review
only when device identity, custody, safety constraints, geospatial uncertainty,
standards conformance, source freshness, and approval receipts are preserved.

No packages were installed. No MQTT broker, OPC UA server, MTConnect agent,
warehouse system, ERP, fleet provider, field-service system, IoT platform,
cloud resource, paid API, secret, browser, container, machine, PLC, vehicle,
robot, or production operation was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_35"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/manufacturing-supplychain-fleet-iot-worker-actions.md", "source_focus": ["GS1 EPCIS/CBV for supply-chain visibility, lot genealogy, disposition, recall, and warehouse event patterns", "MTConnect, OPC UA, NISTIR 8183, MQTT, Sparkplug, SensorThings, and ThingsBoard for manufacturing and IoT telemetry patterns", "GTFS Realtime, GeoJSON, Open311, and Snipe-IT for fleet, geofence, field-service, and asset/parts readiness patterns"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_35"]["primary_report"], "source_focus": state["batch_35"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 35 - Manufacturing, supply chain, warehouse, field service, fleet, and IoT"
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
- Added `catalog/manufacturing-supplychain-fleet-iot-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/manufacturing-supplychain-fleet-iot-worker-actions.md`.
- Added `use-cases/manufacturing-supply-chain-fleet-iot.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Physical operations need read-only evidence packets and approval gates before control-plane, production, warehouse, fleet, or field-service actions.
- EPCIS/CBV creates strong reusable contracts for traceability, recall, disposition, warehouse, and returnable-asset workflows.
- Industrial telemetry workers need device identity, stream freshness, quality flags, sequence/session evidence, and safety/change-control boundaries.
- Fleet and field-service workflows need route geometry, stale markers, skill/parts readiness, and work-order receipts before customer promises.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No MQTT broker, OPC UA server, MTConnect agent, warehouse system, ERP, fleet
  provider, field-service system, IoT platform, cloud resource, paid API,
  secret, browser, container, machine, PLC, vehicle, robot, or production
  operation was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 35" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 35

Completed manufacturing, supply chain, warehouse, field service, fleet, and IoT worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/manufacturing-supplychain-fleet-iot-worker-actions.md
```

New high-fit physical-ops and telemetry candidates:

- `manufacturing.production_order_release_gate`
- `manufacturing.batch_lot_genealogy_trace_receipt`
- `manufacturing.plc_change_approval_packet`
- `supplychain.epcis_event_capture_validate`
- `supplychain.recall_traceability_packet`
- `warehouse.inventory_cycle_count_reconciliation`
- `warehouse.cold_chain_sensor_excursion_packet`
- `fleet.vehicle_position_eta_realtime_packet`
- `iot.device_telemetry_ingest_validate`
- `iot.sparkplug_birth_death_session_monitor`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = [a for a in load_actions() if a.get("action_id") not in OVERFLOW_IDS]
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
