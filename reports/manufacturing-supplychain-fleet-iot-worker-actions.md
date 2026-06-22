# Manufacturing, Supply Chain, Warehouse, Field Service, Fleet, And IoT Worker Actions

Batch completed: `2026-06-10T04:58:00Z`

This slice adds manufacturing execution, machine state, industrial telemetry,
EPCIS traceability, warehouse operations, field-service dispatch, fleet
position/geofence, and IoT sensing capability candidates.

## Sources

- GS1 EPCIS Standard: https://ref.gs1.org/standards/epcis/
- GS1 Core Business Vocabulary: https://ref.gs1.org/standards/cbv/
- MTConnect Documentation: https://docs.mtconnect.org/
- OPC UA: https://opcfoundation.org/about/opc-technologies/opc-ua/
- MQTT Specifications: https://mqtt.org/mqtt-specification/
- Sparkplug 3.0.0 Specification: https://sparkplug.eclipse.org/specification/version/3.0/documents/sparkplug-specification-3.0.0.pdf
- OGC SensorThings API Part 1: Sensing: https://docs.ogc.org/is/18-088/18-088.html
- ThingsBoard Time-Series Data: https://thingsboard.io/docs/user-guide/digital-twins/time-series-data/
- NISTIR 8183 Cybersecurity Framework Manufacturing Profile: https://csrc.nist.gov/pubs/ir/8183/final
- GTFS Realtime Reference: https://gtfs.org/documentation/realtime/reference/
- RFC 7946 GeoJSON: https://datatracker.ietf.org/doc/html/rfc7946
- Open311: https://www.open311.org/
- Snipe-IT API Overview: https://snipe-it.readme.io/reference/api-overview

## New Actions

- `manufacturing.production_order_release_gate` (50/50): Gate production order release by BOM, route, work center, machine readiness, material availability, quality hold, safety constraints, and planner approval.
- `manufacturing.work_instruction_version_receipt` (49/50): Validate work instruction version, operation step, station, approved document hash, effective date, operator acknowledgment, and supersession status.
- `manufacturing.machine_state_mtconnect_snapshot` (49/50): Snapshot machine state, controller, availability, execution, condition, alarms, sample time, sequence, and source stream metadata.
- `manufacturing.opcua_tag_map_conformance_check` (48/50): Check OPC UA node/tag mappings for namespace, data type, engineering unit, access mode, security policy, certificate status, and owner.
- `manufacturing.oee_event_rollup_receipt` (48/50): Roll up availability, performance, quality, downtime, cycle, scrap, and source-event windows into an OEE evidence packet.
- `manufacturing.quality_nonconformance_intake_packet` (49/50): Create nonconformance packets with lot, serial, operation, defect code, evidence, containment action, disposition, owner, and review decision.
- `manufacturing.batch_lot_genealogy_trace_receipt` (50/50): Trace lot genealogy across inputs, transformations, outputs, equipment, locations, dispositions, time windows, and source event hashes.
- `manufacturing.maintenance_condition_monitor_alert` (48/50): Generate maintenance alerts from condition, alarm, vibration, temperature, cycle count, threshold, last service, affected asset, and escalation route.
- `manufacturing.plc_change_approval_packet` (50/50): Prepare PLC or control-program change packets with affected asset, diff hash, risk class, test evidence, rollback plan, approver, and maintenance window.
- `manufacturing.ics_security_profile_gap_packet` (49/50): Map manufacturing system controls to profile objectives for asset inventory, segmentation, access, monitoring, response, recovery, and supplier risk gaps.
- `supplychain.epcis_event_capture_validate` (50/50): Validate EPCIS event capture payloads for event type, what/when/where/why/how dimensions, identifiers, business step, disposition, and source/destination context.
- `supplychain.gs1_cbv_disposition_transition_check` (49/50): Check supply-chain disposition transitions against business step, location, owner, event time, source/destination, prior event, and exception policy.
- `supplychain.purchase_order_asn_invoice_match_receipt` (49/50): Match purchase order, advance ship notice, receipt, invoice, quantity, lot, serial, price, tax, exception, and approval state.
- `supplychain.supplier_shipment_delay_risk_packet` (48/50): Prepare delay risk packets from expected route, event timestamps, vehicle/location feeds, ETA drift, inventory impact, order priority, and escalation owner.
- `supplychain.recall_traceability_packet` (50/50): Assemble recall traceability packets with affected lots, serials, transformations, shipments, locations, customers, dispositions, holds, and source hashes.
- `warehouse.inventory_cycle_count_reconciliation` (49/50): Reconcile cycle counts by item, lot, serial, bin, expected quantity, counted quantity, variance, recount policy, adjustment approval, and audit hash.
- `warehouse.pick_pack_ship_exception_packet` (48/50): Create exception packets for pick, pack, ship, short-pick, substitution, mis-scan, damage, carrier handoff, and shipment confirmation issues.
- `warehouse.receiving_putaway_slotting_receipt` (48/50): Receipt inbound goods with ASN, item, lot, serial, quantity, inspection status, temperature/sensor context, putaway location, slotting rule, and exception.
- `warehouse.cold_chain_sensor_excursion_packet` (49/50): Package cold-chain sensor excursions by product, lot, route, temperature/humidity stream, threshold, duration, custody, disposition, and reviewer decision.
- `fieldservice.work_order_dispatch_route_packet` (49/50): Dispatch field work by work order, asset, location, priority, skill, SLA, route geometry, safety flag, parts, and technician acceptance.
- `fieldservice.technician_parts_readiness_check` (48/50): Check technician readiness using required parts, tools, serialized assets, custody, van stock, job skill, appointment window, and customer-site constraints.
- `fleet.vehicle_position_eta_realtime_packet` (48/50): Snapshot vehicle position, trip/route, bearing, speed, occupancy/status, ETA, feed timestamp, route geometry, and stale-position marker.
- `fleet.geofence_departure_arrival_receipt` (48/50): Record geofence entry/exit, departure, arrival, dwell, route deviation, shipment or work order link, position uncertainty, and source event hash.
- `iot.device_telemetry_ingest_validate` (49/50): Validate device telemetry by device identity, topic/datastream, timestamp, unit, value type, quality flag, clock skew, duplicate key, and retention class.
- `iot.sparkplug_birth_death_session_monitor` (49/50): Monitor Sparkplug edge-node and device birth/death certificates, state topics, sequence numbers, metric aliases, host state, and stale-session markers.

## Highest-Fit Candidates

- `manufacturing.batch_lot_genealogy_trace_receipt` - Batch Lot Genealogy Trace Receipt
- `manufacturing.plc_change_approval_packet` - PLC Change Approval Packet
- `manufacturing.production_order_release_gate` - Production Order Release Gate
- `supplychain.epcis_event_capture_validate` - EPCIS Event Capture Validate
- `supplychain.recall_traceability_packet` - Recall Traceability Packet
- `fieldservice.work_order_dispatch_route_packet` - Field Service Work Order Dispatch Route Packet
- `iot.device_telemetry_ingest_validate` - IoT Device Telemetry Ingest Validate
- `iot.sparkplug_birth_death_session_monitor` - Sparkplug Birth Death Session Monitor
- `manufacturing.ics_security_profile_gap_packet` - ICS Security Profile Gap Packet
- `manufacturing.machine_state_mtconnect_snapshot` - Machine State MTConnect Snapshot
- `manufacturing.quality_nonconformance_intake_packet` - Quality Nonconformance Intake Packet
- `manufacturing.work_instruction_version_receipt` - Work Instruction Version Receipt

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
