#!/usr/bin/env python3
"""Append Batch 65 manufacturing, maintenance, quality, field service, and asset operations actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:13:19Z"
BATCH = 65
SLICE = "manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows"
NEXT_SLICE = "facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows"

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
    ("odoo.manufacturing", "Odoo Manufacturing Documentation", "https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/manufacturing.html", "Odoo", "Official Odoo context for manufacturing orders, bills of materials, work orders, work centers, production, and manufacturing flows."),
    ("odoo.quality", "Odoo Quality Documentation", "https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/quality.html", "Odoo", "Official Odoo context for quality control, quality checks, quality points, alerts, and inspections."),
    ("odoo.maintenance", "Odoo Maintenance Documentation", "https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/maintenance.html", "Odoo", "Official Odoo context for maintenance requests, equipment, preventive maintenance, teams, and maintenance scheduling."),
    ("netsuite.work_order", "NetSuite Work Order Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workorder.html", "Oracle NetSuite", "Official NetSuite context for work orders, assemblies, components, quantities, locations, scheduling, and manufacturing status."),
    ("netsuite.work_order_completion", "NetSuite Work Order Completion Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workordercompletion.html", "Oracle NetSuite", "Official NetSuite context for completing work orders, finished quantity, inventory impact, and completion lifecycle fields."),
    ("netsuite.assembly_build", "NetSuite Assembly Build Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/assemblybuild.html", "Oracle NetSuite", "Official NetSuite context for assembly builds, components, quantities, locations, inventory effects, and build transactions."),
    ("netsuite.manufacturing_routing", "NetSuite Manufacturing Routing Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/manufacturingrouting.html", "Oracle NetSuite", "Official NetSuite context for manufacturing routings, operations, work centers, setup/run times, and routing steps."),
    ("salesforce.work_order", "Salesforce WorkOrder Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_workorder.htm", "Salesforce", "Official Salesforce context for work orders, accounts, assets, status, priority, service appointments, and field service work."),
    ("salesforce.service_appointment", "Salesforce ServiceAppointment Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_serviceappointment.htm", "Salesforce", "Official Salesforce context for service appointments, scheduling, assigned resources, status, and field-service visits."),
    ("salesforce.asset", "Salesforce Asset Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_asset.htm", "Salesforce", "Official Salesforce context for customer assets, products, accounts, serial numbers, install dates, and service history linkage."),
    ("salesforce.field_service_object_model", "Salesforce Field Service Developer Guide Object Model", "https://developer.salesforce.com/docs/atlas.en-us.field_service_dev.meta/field_service_dev/fsl_dev_object_model.htm", "Salesforce", "Official Salesforce Field Service context for object relationships across work orders, service appointments, resources, assets, and scheduling."),
    ("dynamics.asset_management_work_orders", "Dynamics 365 Asset Management Work Orders", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-orders/work-orders", "Microsoft", "Official Microsoft context for asset-management work orders, jobs, lifecycle states, maintenance workers, and maintenance execution."),
    ("dynamics.maintenance_requests", "Dynamics 365 Asset Management Maintenance Requests", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/manage-maintenance-requests/maintenance-request-overview", "Microsoft", "Official Microsoft context for maintenance requests, assets, symptoms, lifecycle states, and conversion to work orders."),
    ("dynamics.preventive_maintenance", "Dynamics 365 Asset Management Preventive Maintenance", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/preventive-and-reactive-maintenance/preventive-maintenance-overview", "Microsoft", "Official Microsoft context for preventive maintenance plans, schedules, counters, time intervals, and maintenance forecasting."),
    ("dynamics.quality_management", "Dynamics 365 Quality Management Overview", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-management-processes", "Microsoft", "Official Microsoft context for quality management, tests, quality orders, nonconformance, corrections, and inspection processes."),
    ("dynamics.field_service_work_orders", "Dynamics 365 Field Service Work Orders", "https://learn.microsoft.com/en-us/dynamics365/field-service/work-order-architecture", "Microsoft", "Official Microsoft Field Service context for work order architecture, incidents, service tasks, products, services, and resources."),
    ("dynamics.field_service_scheduling", "Dynamics 365 Field Service Schedule Board", "https://learn.microsoft.com/en-us/dynamics365/field-service/schedule-board", "Microsoft", "Official Microsoft Field Service context for dispatch scheduling, bookings, resources, time windows, and route-like planning."),
    ("servicenow.field_service_management", "ServiceNow Field Service Management", "https://www.servicenow.com/docs/bundle/yokohama-field-service-management/page/product/field-service-management/concept/c_FieldServiceManagement.html", "ServiceNow", "Official ServiceNow context for field service management, work orders, tasks, dispatch, agents, and service operations."),
    ("ibm.maximo_work_order_tracking", "IBM Maximo Work Order Tracking", "https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=applications-work-order-tracking", "IBM", "Official IBM Maximo context for work order tracking, work management, job plans, assets, locations, and maintenance execution."),
    ("ibm.maximo_inspections", "IBM Maximo Inspections", "https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=inspections-overview", "IBM", "Official IBM Maximo context for inspections, inspection forms, results, assets, work orders, and quality/safety observations."),
    ("ibm.maximo_asset_management", "IBM Maximo Assets Overview", "https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=records-assets-overview", "IBM", "Official IBM Maximo context for asset records, locations, meters, parent/child assets, and lifecycle maintenance data."),
    ("fiix.api_overview", "Fiix API Overview", "https://helpdesk.fiixsoftware.com/hc/en-us/articles/211914026-API-Overview", "Fiix", "Official Fiix context for CMMS API access, maintenance data integration, work order-like resources, and asset management integration boundaries."),
    ("maintainx.api_docs", "MaintainX API Documentation", "https://api.getmaintainx.com/v1/docs", "MaintainX", "Official MaintainX context for maintenance API resources, work orders, assets, procedures, users, and operational maintenance workflows."),
    ("upkeep.api_docs", "UpKeep Developer Documentation", "https://developers.onupkeep.com/", "UpKeep", "Official UpKeep context for CMMS API resources, work orders, assets, maintenance records, and field maintenance workflows."),
    ("iso.quality_management", "ISO 9001 Quality Management", "https://www.iso.org/iso-9001-quality-management.html", "ISO", "Official ISO context for quality management principles, process approach, continual improvement, customer focus, and quality-system governance."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_manufacturing_asset_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_manufacturing_quality_maintenance_or_field_service_action_to_human_review_before_physical_or_customer_state_mutation")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "manufacturing_asset_or_service_scope_recorded", "safety_quality_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + asset_work_order_or_operation_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_manufacturing_asset_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_manufacturing_asset_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "release_complete_or_close_work_without_material_safety_quality_and_owner_receipts",
                "move_consume_scrap_or_receive_inventory_without_traceability_and_approval",
                "dispatch_or_close_field_service_without_asset_customer_technician_and_safety_receipts",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "asset_work_order_or_operation_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "manufacturing.bom_version_control_packet", "name": "BOM Version Control Packet", "cat": "data_validation", "score": 50, "sources": ["odoo.manufacturing", "netsuite.work_order", "netsuite.assembly_build"], "one": "Govern bills of materials with assembly, component list, quantities, units, effective dates, revision, substitutions, owner, and approval.", "problem": "Agents need BOM receipts before releasing work orders or building assemblies.", "receipts": ["bom_ref", "assembly_ref", "revision", "component_count", "decision"], "forbidden": ["release_work_order_without_approved_bom_version", "hide_substitution_or_effective_date", "consume_components_from_wrong_revision"]},
    {"id": "manufacturing.routing_work_center_packet", "name": "Routing Work Center Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["odoo.manufacturing", "netsuite.manufacturing_routing"], "one": "Define routings with operation steps, work centers, setup/run times, queue times, labor/asset needs, quality gates, and owner approval.", "problem": "Agents need routing receipts before scheduling or tracking manufacturing operations.", "receipts": ["routing_ref", "operation_count", "work_center_count", "cycle_time_ref", "decision"], "forbidden": ["schedule_operation_without_routing_and_work_center", "hide_capacity_or_quality_gate", "change_operation_sequence_without_review"]},
    {"id": "manufacturing.work_order_release_packet", "name": "Manufacturing Work Order Release Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["netsuite.work_order", "odoo.manufacturing", "dynamics.asset_management_work_orders"], "one": "Release manufacturing work orders with approved BOM/routing, material availability, capacity, due date, priority, quality plan, and safety review.", "problem": "Agents need release receipts before production starts.", "receipts": ["work_order_ref", "bom_ref", "routing_ref", "material_status", "decision"], "forbidden": ["release_work_without_bom_routing_material_and_quality_receipts", "ignore_capacity_or_due_date_conflict", "start_production_under_safety_hold"]},
    {"id": "manufacturing.material_availability_packet", "name": "Material Availability Packet", "cat": "context_verification", "score": 49, "sources": ["netsuite.work_order", "netsuite.assembly_build", "odoo.manufacturing"], "one": "Check material availability by work order, component, location, lot/serial, reserved quantity, shortage, substitution, and pick/issue plan.", "problem": "Agents need material receipts before releasing or starting production.", "receipts": ["work_order_ref", "component_count", "shortage_count", "reservation_status", "decision"], "forbidden": ["start_work_with_unresolved_component_shortage", "ignore_lot_serial_or_substitution_policy", "overreserve_components_needed_by_higher_priority_work"]},
    {"id": "manufacturing.production_schedule_capacity_packet", "name": "Production Schedule Capacity Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["odoo.manufacturing", "netsuite.manufacturing_routing"], "one": "Schedule production with work-center capacity, operation duration, labor/shift calendars, priority, due date, maintenance downtime, and bottleneck notes.", "problem": "Agents need capacity receipts before resequencing production work.", "receipts": ["schedule_ref", "work_center_ref", "capacity_load", "bottleneck_count", "decision"], "forbidden": ["reschedule_work_without_capacity_and_due_date_review", "hide_maintenance_downtime_or_labor_gap", "starve_high_priority_or_late_orders"]},
    {"id": "manufacturing.component_issue_consumption_packet", "name": "Component Issue Consumption Packet", "cat": "finance_accounting", "score": 49, "sources": ["netsuite.assembly_build", "netsuite.work_order_completion", "odoo.manufacturing"], "one": "Record component issue and consumption with work order, component lots/serials, quantities, scrap, backflush status, variance, and posting approval.", "problem": "Agents need consumption receipts before reducing inventory or costing production.", "receipts": ["work_order_ref", "component_ref", "quantity", "variance", "decision"], "forbidden": ["consume_material_without_work_order_and_lot_receipt", "hide_overconsumption_or_scrap_variance", "post_to_wrong_location_or_period"]},
    {"id": "manufacturing.operation_start_complete_packet", "name": "Operation Start Complete Packet", "cat": "data_validation", "score": 48, "sources": ["odoo.manufacturing", "netsuite.work_order_completion"], "one": "Track operation start/complete events with operator, work center, timestamps, produced quantity, rejects, downtime, checks, and next operation.", "problem": "Agents need operation receipts before updating WIP and production progress.", "receipts": ["operation_ref", "operator_ref", "good_quantity", "reject_quantity", "decision"], "forbidden": ["complete_operation_without_operator_time_and_quantity", "skip_required_quality_check", "hide_downtime_or_rejects"]},
    {"id": "manufacturing.scrap_rework_packet", "name": "Scrap Rework Packet", "cat": "human_approval_review", "score": 49, "sources": ["odoo.quality", "netsuite.work_order_completion", "dynamics.quality_management"], "one": "Review scrap/rework with nonconforming quantity, reason, operation, material/lot, disposition, cost impact, owner, and approval.", "problem": "Agents need scrap/rework receipts before posting loss or rework orders.", "receipts": ["scrap_or_rework_ref", "work_order_ref", "quantity", "reason", "decision"], "forbidden": ["scrap_or_rework_without_nonconformance_and_approval", "hide_cost_or_lot_impact", "move_bad_units_to_good_stock"]},
    {"id": "manufacturing.finished_goods_receipt_packet", "name": "Finished Goods Receipt Packet", "cat": "finance_accounting", "score": 49, "sources": ["netsuite.work_order_completion", "netsuite.assembly_build", "odoo.manufacturing"], "one": "Receive finished goods with work order completion, good/reject quantity, lot/serial, quality release, location, costing, and inventory posting receipt.", "problem": "Agents need receipt evidence before increasing sellable inventory.", "receipts": ["finished_good_ref", "work_order_ref", "quantity", "quality_status", "decision"], "forbidden": ["receive_finished_goods_without_completion_and_quality_receipt", "hide_reject_or_hold_quantity", "post_to_wrong_lot_location_or_cost_period"]},
    {"id": "manufacturing.lot_serial_genealogy_packet", "name": "Lot Serial Genealogy Packet", "cat": "security_compliance", "score": 50, "sources": ["netsuite.assembly_build", "netsuite.work_order_completion", "odoo.quality"], "one": "Trace genealogy from components to finished lots/serials with work order, operations, quality results, rework/scrap, shipments, and recall readiness.", "problem": "Agents need genealogy receipts before recalls, investigations, or regulated shipments.", "receipts": ["genealogy_ref", "finished_lot_ref", "component_lot_count", "trace_status", "decision"], "forbidden": ["ship_or_release_lot_without_genealogy_receipt", "hide_component_quality_or_rework_history", "break_traceability_across_operations"]},
    {"id": "quality.inspection_plan_packet", "name": "Inspection Plan Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["odoo.quality", "dynamics.quality_management", "iso.quality_management"], "one": "Define inspection plans with product/process, checkpoints, sampling, measurement methods, tolerances, equipment, disposition rules, and owner.", "problem": "Agents need inspection-plan receipts before evaluating product or process quality.", "receipts": ["inspection_plan_ref", "checkpoint_count", "sampling_rule", "tolerance_ref", "decision"], "forbidden": ["inspect_or_release_without_plan_and_tolerances", "hide_sampling_or_equipment_requirement", "change_disposition_rule_without_quality_owner"]},
    {"id": "quality.in_process_inspection_result_packet", "name": "In-Process Inspection Result Packet", "cat": "data_validation", "score": 49, "sources": ["odoo.quality", "dynamics.quality_management", "ibm.maximo_inspections"], "one": "Record inspection results with measured values, pass/fail, inspector, equipment, sample size, operation, nonconformance link, and release decision.", "problem": "Agents need inspection-result receipts before releasing WIP or finished goods.", "receipts": ["inspection_result_ref", "work_order_ref", "pass_fail", "measurement_count", "decision"], "forbidden": ["release_material_without_required_inspection_result", "hide_failed_measurement_or_sample_gap", "accept_result_from_uncalibrated_equipment"]},
    {"id": "quality.nonconformance_capa_packet", "name": "Nonconformance CAPA Packet", "cat": "human_approval_review", "score": 50, "sources": ["dynamics.quality_management", "odoo.quality", "iso.quality_management"], "one": "Manage nonconformance and CAPA with defect, affected lots/assets, containment, root cause, corrective action, owner, due dates, and verification.", "problem": "Agents need CAPA receipts before closing quality issues or releasing held material.", "receipts": ["nonconformance_ref", "containment_status", "root_cause_ref", "capa_status", "decision"], "forbidden": ["close_nonconformance_without_containment_root_cause_and_verification", "release_held_material_before_capa_decision", "hide_affected_lot_or_customer_scope"]},
    {"id": "quality.calibration_compliance_packet", "name": "Calibration Compliance Packet", "cat": "security_compliance", "score": 49, "sources": ["ibm.maximo_asset_management", "ibm.maximo_inspections", "iso.quality_management"], "one": "Verify calibration status for gauges/tools with asset ID, due date, tolerance, certificate, last result, usage lockout, and quality approval.", "problem": "Agents need calibration receipts before accepting measurements or releasing quality results.", "receipts": ["calibration_ref", "asset_ref", "due_status", "certificate_ref", "decision"], "forbidden": ["use_uncalibrated_or_overdue_tool_for_acceptance", "hide_out_of_tolerance_result", "release_measurement_without_certificate_receipt"]},
    {"id": "maintenance.asset_master_packet", "name": "Asset Master Packet", "cat": "data_validation", "score": 49, "sources": ["salesforce.asset", "ibm.maximo_asset_management", "odoo.maintenance"], "one": "Maintain asset master data with serial, location, parent/child hierarchy, install date, meter, warranty, owner, criticality, and service links.", "problem": "Agents need asset-master receipts before planning maintenance or dispatching service.", "receipts": ["asset_ref", "serial_number", "location_ref", "criticality", "decision"], "forbidden": ["create_or_route_work_against_unverified_asset", "hide_warranty_or_hierarchy_conflict", "merge_distinct_assets_without_evidence"]},
    {"id": "maintenance.preventive_maintenance_schedule_packet", "name": "Preventive Maintenance Schedule Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["dynamics.preventive_maintenance", "odoo.maintenance", "ibm.maximo_work_order_tracking"], "one": "Schedule preventive maintenance with asset, meter/time interval, job plan, due window, priority, parts, labor, safety steps, and owner.", "problem": "Agents need PM schedule receipts before generating or deferring maintenance work.", "receipts": ["pm_schedule_ref", "asset_ref", "due_window", "job_plan_ref", "decision"], "forbidden": ["skip_or_defer_pm_without_asset_criticality_and_owner", "generate_pm_without_job_plan_parts_and_safety", "hide_overdue_or_meter_trigger"]},
    {"id": "maintenance.work_order_triage_packet", "name": "Maintenance Work Order Triage Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dynamics.maintenance_requests", "ibm.maximo_work_order_tracking", "maintainx.api_docs"], "one": "Triage maintenance requests with asset, symptom, priority, safety impact, downtime risk, required skills, parts, SLA, and assignment route.", "problem": "Agents need triage receipts before creating or assigning maintenance work orders.", "receipts": ["maintenance_request_ref", "asset_ref", "priority", "safety_status", "decision"], "forbidden": ["assign_work_without_asset_priority_and_safety_review", "hide_downtime_or_production_impact", "route_to_unqualified_or_unavailable_team"]},
    {"id": "maintenance.spare_parts_reservation_packet", "name": "Spare Parts Reservation Packet", "cat": "context_verification", "score": 48, "sources": ["dynamics.asset_management_work_orders", "ibm.maximo_work_order_tracking", "upkeep.api_docs"], "one": "Reserve spare parts with work order, asset, part number, quantity, location, substitution, criticality, lead time, and release policy.", "problem": "Agents need parts receipts before dispatching maintenance or promising repair windows.", "receipts": ["work_order_ref", "part_ref", "quantity", "reservation_status", "decision"], "forbidden": ["dispatch_repair_without_required_parts_or_substitution_review", "overreserve_critical_spare", "hide_backorder_or_lead_time"]},
    {"id": "maintenance.downtime_root_cause_packet", "name": "Downtime Root Cause Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["ibm.maximo_work_order_tracking", "dynamics.asset_management_work_orders", "odoo.maintenance"], "one": "Analyze downtime with asset, outage start/end, failure mode, production impact, corrective work, cause codes, parts, and prevention actions.", "problem": "Agents need downtime receipts before reliability reviews or PM changes.", "receipts": ["downtime_ref", "asset_ref", "duration", "failure_mode", "decision"], "forbidden": ["change_pm_or_reliability_plan_without_root_cause_receipt", "hide_production_or_safety_impact", "close_outage_without_end_time_and_cause"]},
    {"id": "maintenance.safety_lockout_packet", "name": "Safety Lockout Packet", "cat": "security_compliance", "score": 50, "sources": ["dynamics.asset_management_work_orders", "ibm.maximo_work_order_tracking", "odoo.maintenance"], "one": "Gate maintenance with lockout/tagout or safety controls, energy sources, permits, hazards, authorized worker, verification, and release approval.", "problem": "Agents need safety receipts before starting, assigning, or closing hazardous maintenance.", "receipts": ["safety_ref", "asset_ref", "hazard_count", "verification_status", "decision"], "forbidden": ["start_hazardous_work_without_loto_or_permit_receipt", "close_work_before_safety_release", "hide_energy_source_or_required_authorization"]},
    {"id": "fieldservice.work_order_dispatch_packet", "name": "Field Service Work Order Dispatch Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["salesforce.work_order", "dynamics.field_service_work_orders", "servicenow.field_service_management"], "one": "Dispatch field work with customer, asset, issue, SLA, skills, parts, appointment, route window, contact, safety notes, and owner review.", "problem": "Agents need dispatch receipts before scheduling customer-facing service.", "receipts": ["work_order_ref", "customer_ref", "asset_ref", "appointment_ref", "decision"], "forbidden": ["dispatch_without_customer_asset_sla_and_skill_review", "ignore_parts_or_safety_requirement", "assign_to_wrong_region_or_unqualified_resource"]},
    {"id": "fieldservice.technician_route_schedule_packet", "name": "Technician Route Schedule Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["salesforce.service_appointment", "dynamics.field_service_scheduling", "salesforce.field_service_object_model"], "one": "Schedule technician routes with appointments, skills, travel time, service windows, parts, priority, customer constraints, and exception handling.", "problem": "Agents need routing receipts before committing field-service schedules.", "receipts": ["route_ref", "technician_ref", "appointment_count", "travel_time", "decision"], "forbidden": ["commit_route_without_skill_window_and_travel_review", "hide_missing_parts_or_customer_constraint", "overbook_or_route_unavailable_technician"]},
    {"id": "fieldservice.service_visit_completion_packet", "name": "Service Visit Completion Packet", "cat": "customer_support", "score": 49, "sources": ["salesforce.service_appointment", "dynamics.field_service_work_orders", "servicenow.field_service_management"], "one": "Close service visits with work performed, parts used, time, photos/signature, customer notes, follow-up, asset update, invoice/warranty status, and approval.", "problem": "Agents need completion receipts before closing work orders or billing customers.", "receipts": ["service_appointment_ref", "work_order_ref", "completion_status", "customer_ack_status", "decision"], "forbidden": ["close_visit_without_work_evidence_customer_ack_and_asset_update", "hide_followup_or_unresolved_issue", "bill_or_claim_warranty_from_unapproved_completion"]},
    {"id": "fieldservice.customer_asset_service_history_packet", "name": "Customer Asset Service History Packet", "cat": "context_verification", "score": 48, "sources": ["salesforce.asset", "salesforce.work_order", "dynamics.field_service_work_orders"], "one": "Assemble customer asset service history with installs, work orders, failures, parts, warranty, visits, inspections, and open issues.", "problem": "Agents need service-history receipts before troubleshooting, dispatching, or recommending replacement.", "receipts": ["asset_ref", "work_order_count", "failure_count", "warranty_status", "decision"], "forbidden": ["recommend_repair_or_replacement_without_service_history", "hide_open_issue_or_warranty_context", "merge_history_across_wrong_asset_or_customer"]},
    {"id": "asset.asset_lifecycle_cost_packet", "name": "Asset Lifecycle Cost Packet", "cat": "finance_accounting", "score": 48, "sources": ["ibm.maximo_asset_management", "salesforce.asset", "dynamics.asset_management_work_orders"], "one": "Summarize asset lifecycle cost with purchase/install data, maintenance labor/parts, downtime, warranty, depreciation-like caveats, and replacement triggers.", "problem": "Agents need lifecycle-cost receipts before replacement, capex, or maintenance strategy recommendations.", "receipts": ["asset_ref", "cost_period", "maintenance_cost", "downtime_cost", "decision"], "forbidden": ["recommend_replacement_without_cost_history_and_downtime_receipt", "hide_warranty_or_capex_caveat", "mix_costs_across_assets_or_periods"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "manufacturing work order released, started, completed, or rescheduled without approved BOM, routing, material availability, capacity, safety, quality plan, and owner receipts", "url": URLS["netsuite.work_order"], "reason": "Production mutations affect physical inventory, labor, costs, due dates, and product quality.", "risk": "destructive", "safe_alternative": "Use BOM version, routing/work center, work order release, material availability, capacity, and operation completion packets."},
    {"item": "components consumed, finished goods received, scrap posted, rework started, or lot/serial genealogy altered without work-order, quantity, traceability, quality, cost, and approval receipts", "url": URLS["netsuite.work_order_completion"], "reason": "Manufacturing inventory and traceability errors can corrupt costing and recall readiness.", "risk": "unsafe", "safe_alternative": "Use component consumption, scrap/rework, finished goods receipt, and lot/serial genealogy packets."},
    {"item": "inspection, calibration, nonconformance, CAPA, or quality release closed without test plan, measurement, inspector, calibrated equipment, containment, root cause, and verification receipts", "url": URLS["dynamics.quality_management"], "reason": "Quality shortcuts can release nonconforming material or hide systemic failures.", "risk": "unsafe", "safe_alternative": "Use inspection plan, inspection result, nonconformance CAPA, and calibration compliance packets."},
    {"item": "maintenance work started, deferred, closed, or assigned without asset, priority, safety controls, lockout/permit, required skills, spare parts, downtime, and owner receipts", "url": URLS["ibm.maximo_work_order_tracking"], "reason": "Maintenance mistakes can create safety hazards, downtime, and asset damage.", "risk": "unsafe", "safe_alternative": "Use asset master, preventive schedule, work-order triage, spare-parts reservation, downtime root cause, and safety lockout packets."},
    {"item": "field-service visit dispatched, routed, closed, billed, or warranty-claimed without customer, asset, appointment, technician skill, parts, visit evidence, customer acknowledgement, and follow-up receipts", "url": URLS["salesforce.work_order"], "reason": "Field-service automation is customer-visible and can create missed appointments, unsafe work, or incorrect billing.", "risk": "privacy", "safe_alternative": "Use dispatch, route schedule, service visit completion, customer asset history, and asset lifecycle cost packets."},
]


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
    marker = "## Batch 65 - Manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Odoo manufacturing/quality/maintenance, NetSuite work order/completion/assembly/routing records, Salesforce Field Service objects, Microsoft Dynamics Asset Management/Quality/Field Service, ServiceNow Field Service, IBM Maximo work orders/inspections/assets, Fiix, MaintainX, UpKeep, and ISO 9001 quality-management context.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["manufacturing work order release workflow", "quality nonconformance CAPA workflow", "preventive maintenance workflow", "field service dispatch workflow", "asset lifecycle review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["BOM version validation endpoint", "work order release preflight endpoint", "inspection result validator endpoint", "maintenance work order triage endpoint", "field service completion endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["production schedule capacity worker", "lot genealogy trace worker", "preventive maintenance scheduler worker", "asset lifecycle cost worker", "field service route planning worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["manufacturing variance explainer", "quality CAPA reviewer", "maintenance downtime root cause reviewer", "field visit completion reviewer", "asset replacement rationale writer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["work order release MCP tool", "inspection result MCP tool", "maintenance triage MCP tool", "field dispatch MCP tool", "asset lifecycle MCP tool"])
    write_json(ROOT / "catalog" / "manufacturing-assets-patterns.json", {"schema": "common-capability-actions.manufacturing_assets_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "manufacturing-assets-worker-actions.md").write_text(f"""# Manufacturing, Work Orders, Maintenance, Quality Control, Field Service, And Asset Operations Worker Actions

Batch completed: `{NOW}`

This slice adds BOM version control, routing/work centers, manufacturing work
order release, material availability, production scheduling, component
consumption, operation start/complete tracking, scrap/rework, finished goods
receipt, lot/serial genealogy, inspection plans, in-process inspection results,
nonconformance/CAPA, calibration compliance, asset master data, preventive
maintenance schedules, work-order triage, spare-parts reservation, downtime
root cause, safety lockout, field-service dispatch, technician routing, service
visit completion, customer asset history, and asset lifecycle cost packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Manufacturing actions should be gated by approved BOM, routing, material,
  capacity, safety, quality, traceability, and cost receipts.
- Quality workflows need inspection plans, calibrated equipment, measured
  results, nonconformance containment, root cause, CAPA, and verification.
- Maintenance and field-service work are physical/customer-facing operations
  that need asset, safety, parts, skills, schedule, visit evidence, and owner
  receipts before mutation or closure.
- Asset lifecycle decisions should tie work history, downtime, warranty, cost,
  and replacement evidence together rather than relying on isolated tickets.

## Honest Gaps

- No package was installed and no Odoo, NetSuite, Salesforce, Microsoft
  Dynamics, ServiceNow, IBM Maximo, Fiix, MaintainX, UpKeep, ISO, cloud
  resource, paid API, secret, browser, container, or production
  manufacturing/asset system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local manufacturing integration is configured
  or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "manufacturing-assets.md"
    marker = "## Batch 65 Expansion"
    text = path.read_text() if path.exists() else "# Manufacturing / Maintenance / Quality / Field Service / Asset Operations Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Manufacturing execution: BOMs, routings, work-order release, material
  availability, capacity scheduling, component consumption, operation
  completion, scrap/rework, finished-goods receipt, and lot genealogy.
- Quality control: inspection plans, inspection results, nonconformance,
  corrective actions, calibration status, containment, release, and verification.
- Maintenance and EAM: asset master data, preventive schedules, triage,
  spare-parts reservation, downtime root cause, safety lockout, and lifecycle
  cost.
- Field service: dispatch, technician routing, service visit completion,
  customer asset history, warranty/billing context, and customer evidence.

Representative Batch 65 action IDs:

{action_ids}

Primary Batch 65 report:

```text
/home/username/code_projects/common-capability-actions/reports/manufacturing-assets-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 65 added manufacturing, work orders, maintenance, quality control, field
service, and asset operations workflow actions. High-fit additions include BOM
version control, routing/work centers, work-order release, material
availability, production schedule/capacity, component consumption, operation
start/complete tracking, scrap/rework, finished goods receipt, lot/serial
genealogy, inspection plans, inspection results, nonconformance/CAPA,
calibration compliance, asset master data, preventive maintenance schedules,
maintenance triage, spare parts reservation, downtime root cause, safety
lockout, field service dispatch, technician routing, service visit completion,
customer asset history, and asset lifecycle cost.

Strategic finding:

Teleon should treat manufacturing and asset operations as governed physical,
safety, quality, customer, and financial-impact work. Agents need BOM, routing,
material, capacity, safety, inspection, traceability, maintenance, asset,
technician, visit, and lifecycle-cost receipts before changing work,
inventory, asset, or customer-facing state.

No packages were installed. No Odoo, NetSuite, Salesforce, Microsoft Dynamics,
ServiceNow, IBM Maximo, Fiix, MaintainX, UpKeep, ISO, cloud resource, paid API,
secret, browser, container, or production manufacturing/asset system was used
by this batch.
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
        "Odoo, NetSuite, Microsoft Dynamics, Salesforce, ServiceNow, IBM Maximo, Fiix, MaintainX, UpKeep, and ISO official docs for manufacturing, quality, maintenance, field service, and asset operations",
        "Manufacturing workflows covering BOMs, routings, work order release, material availability, capacity, component issue, operations, scrap/rework, finished goods, and lot genealogy",
        "Quality, maintenance, and field-service workflows covering inspections, CAPA, calibration, asset master data, PM schedules, triage, safety lockout, dispatch, route scheduling, service completion, and lifecycle cost",
    ]
    state["batch_65"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/manufacturing-assets-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_65"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 65 - Manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows"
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
- Added `catalog/manufacturing-assets-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/manufacturing-assets-worker-actions.md`.
- Added `use-cases/manufacturing-assets.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Manufacturing release/completion needs BOM, routing, material, capacity,
  quality, safety, and traceability receipts.
- Quality closure needs inspection plans, measurement data, calibrated tools,
  containment, root cause, CAPA, and verification.
- Maintenance and field-service execution need asset, priority, lockout/safety,
  parts, technician skill, customer evidence, and closure receipts.
- Asset lifecycle decisions need maintenance history, downtime, cost, warranty,
  and replacement evidence.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No manufacturing, CMMS/EAM, field-service, quality, cloud resource, paid API,
  secret, browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 65" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 65

Completed manufacturing, work orders, maintenance, quality control, field
service, and asset operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/manufacturing-assets-worker-actions.md
```

New high-fit manufacturing/asset candidates:

- `manufacturing.bom_version_control_packet`
- `manufacturing.work_order_release_packet`
- `manufacturing.material_availability_packet`
- `manufacturing.lot_serial_genealogy_packet`
- `quality.nonconformance_capa_packet`
- `quality.calibration_compliance_packet`
- `maintenance.preventive_maintenance_schedule_packet`
- `maintenance.safety_lockout_packet`
- `fieldservice.work_order_dispatch_packet`
- `asset.asset_lifecycle_cost_packet`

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

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
