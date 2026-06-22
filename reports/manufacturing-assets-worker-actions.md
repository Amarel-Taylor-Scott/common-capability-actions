# Manufacturing, Work Orders, Maintenance, Quality Control, Field Service, And Asset Operations Worker Actions

Batch completed: `2026-06-10T03:13:19Z`

This slice adds BOM version control, routing/work centers, manufacturing work
order release, material availability, production scheduling, component
consumption, operation start/complete tracking, scrap/rework, finished goods
receipt, lot/serial genealogy, inspection plans, in-process inspection results,
nonconformance/CAPA, calibration compliance, asset master data, preventive
maintenance schedules, work-order triage, spare-parts reservation, downtime
root cause, safety lockout, field-service dispatch, technician routing, service
visit completion, customer asset history, and asset lifecycle cost packets.

## Sources

- Odoo Manufacturing Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/manufacturing.html
- Odoo Quality Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/quality.html
- Odoo Maintenance Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/maintenance.html
- NetSuite Work Order Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workorder.html
- NetSuite Work Order Completion Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workordercompletion.html
- NetSuite Assembly Build Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/assemblybuild.html
- NetSuite Manufacturing Routing Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/manufacturingrouting.html
- Salesforce WorkOrder Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_workorder.htm
- Salesforce ServiceAppointment Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_serviceappointment.htm
- Salesforce Asset Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_asset.htm
- Salesforce Field Service Developer Guide Object Model: https://developer.salesforce.com/docs/atlas.en-us.field_service_dev.meta/field_service_dev/fsl_dev_object_model.htm
- Dynamics 365 Asset Management Work Orders: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-orders/work-orders
- Dynamics 365 Asset Management Maintenance Requests: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/manage-maintenance-requests/maintenance-request-overview
- Dynamics 365 Asset Management Preventive Maintenance: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/preventive-and-reactive-maintenance/preventive-maintenance-overview
- Dynamics 365 Quality Management Overview: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-management-processes
- Dynamics 365 Field Service Work Orders: https://learn.microsoft.com/en-us/dynamics365/field-service/work-order-architecture
- Dynamics 365 Field Service Schedule Board: https://learn.microsoft.com/en-us/dynamics365/field-service/schedule-board
- ServiceNow Field Service Management: https://www.servicenow.com/docs/bundle/yokohama-field-service-management/page/product/field-service-management/concept/c_FieldServiceManagement.html
- IBM Maximo Work Order Tracking: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=applications-work-order-tracking
- IBM Maximo Inspections: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=inspections-overview
- IBM Maximo Assets Overview: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=records-assets-overview
- Fiix API Overview: https://helpdesk.fiixsoftware.com/hc/en-us/articles/211914026-API-Overview
- MaintainX API Documentation: https://api.getmaintainx.com/v1/docs
- UpKeep Developer Documentation: https://developers.onupkeep.com/
- ISO 9001 Quality Management: https://www.iso.org/iso-9001-quality-management.html

## New Actions

- `manufacturing.bom_version_control_packet` (50/50): Govern bills of materials with assembly, component list, quantities, units, effective dates, revision, substitutions, owner, and approval.
- `manufacturing.routing_work_center_packet` (49/50): Define routings with operation steps, work centers, setup/run times, queue times, labor/asset needs, quality gates, and owner approval.
- `manufacturing.work_order_release_packet` (50/50): Release manufacturing work orders with approved BOM/routing, material availability, capacity, due date, priority, quality plan, and safety review.
- `manufacturing.material_availability_packet` (49/50): Check material availability by work order, component, location, lot/serial, reserved quantity, shortage, substitution, and pick/issue plan.
- `manufacturing.production_schedule_capacity_packet` (48/50): Schedule production with work-center capacity, operation duration, labor/shift calendars, priority, due date, maintenance downtime, and bottleneck notes.
- `manufacturing.component_issue_consumption_packet` (49/50): Record component issue and consumption with work order, component lots/serials, quantities, scrap, backflush status, variance, and posting approval.
- `manufacturing.operation_start_complete_packet` (48/50): Track operation start/complete events with operator, work center, timestamps, produced quantity, rejects, downtime, checks, and next operation.
- `manufacturing.scrap_rework_packet` (49/50): Review scrap/rework with nonconforming quantity, reason, operation, material/lot, disposition, cost impact, owner, and approval.
- `manufacturing.finished_goods_receipt_packet` (49/50): Receive finished goods with work order completion, good/reject quantity, lot/serial, quality release, location, costing, and inventory posting receipt.
- `manufacturing.lot_serial_genealogy_packet` (50/50): Trace genealogy from components to finished lots/serials with work order, operations, quality results, rework/scrap, shipments, and recall readiness.
- `quality.inspection_plan_packet` (49/50): Define inspection plans with product/process, checkpoints, sampling, measurement methods, tolerances, equipment, disposition rules, and owner.
- `quality.in_process_inspection_result_packet` (49/50): Record inspection results with measured values, pass/fail, inspector, equipment, sample size, operation, nonconformance link, and release decision.
- `quality.nonconformance_capa_packet` (50/50): Manage nonconformance and CAPA with defect, affected lots/assets, containment, root cause, corrective action, owner, due dates, and verification.
- `quality.calibration_compliance_packet` (49/50): Verify calibration status for gauges/tools with asset ID, due date, tolerance, certificate, last result, usage lockout, and quality approval.
- `maintenance.asset_master_packet` (49/50): Maintain asset master data with serial, location, parent/child hierarchy, install date, meter, warranty, owner, criticality, and service links.
- `maintenance.preventive_maintenance_schedule_packet` (50/50): Schedule preventive maintenance with asset, meter/time interval, job plan, due window, priority, parts, labor, safety steps, and owner.
- `maintenance.work_order_triage_packet` (49/50): Triage maintenance requests with asset, symptom, priority, safety impact, downtime risk, required skills, parts, SLA, and assignment route.
- `maintenance.spare_parts_reservation_packet` (48/50): Reserve spare parts with work order, asset, part number, quantity, location, substitution, criticality, lead time, and release policy.
- `maintenance.downtime_root_cause_packet` (48/50): Analyze downtime with asset, outage start/end, failure mode, production impact, corrective work, cause codes, parts, and prevention actions.
- `maintenance.safety_lockout_packet` (50/50): Gate maintenance with lockout/tagout or safety controls, energy sources, permits, hazards, authorized worker, verification, and release approval.
- `fieldservice.work_order_dispatch_packet` (49/50): Dispatch field work with customer, asset, issue, SLA, skills, parts, appointment, route window, contact, safety notes, and owner review.
- `fieldservice.technician_route_schedule_packet` (48/50): Schedule technician routes with appointments, skills, travel time, service windows, parts, priority, customer constraints, and exception handling.
- `fieldservice.service_visit_completion_packet` (49/50): Close service visits with work performed, parts used, time, photos/signature, customer notes, follow-up, asset update, invoice/warranty status, and approval.
- `fieldservice.customer_asset_service_history_packet` (48/50): Assemble customer asset service history with installs, work orders, failures, parts, warranty, visits, inspections, and open issues.
- `asset.asset_lifecycle_cost_packet` (48/50): Summarize asset lifecycle cost with purchase/install data, maintenance labor/parts, downtime, warranty, depreciation-like caveats, and replacement triggers.

## Highest-Fit Candidates

- `maintenance.preventive_maintenance_schedule_packet` - Preventive Maintenance Schedule Packet
- `maintenance.safety_lockout_packet` - Safety Lockout Packet
- `manufacturing.bom_version_control_packet` - BOM Version Control Packet
- `manufacturing.lot_serial_genealogy_packet` - Lot Serial Genealogy Packet
- `manufacturing.work_order_release_packet` - Manufacturing Work Order Release Packet
- `quality.nonconformance_capa_packet` - Nonconformance CAPA Packet
- `fieldservice.service_visit_completion_packet` - Service Visit Completion Packet
- `fieldservice.work_order_dispatch_packet` - Field Service Work Order Dispatch Packet
- `maintenance.asset_master_packet` - Asset Master Packet
- `maintenance.work_order_triage_packet` - Maintenance Work Order Triage Packet
- `manufacturing.component_issue_consumption_packet` - Component Issue Consumption Packet
- `manufacturing.finished_goods_receipt_packet` - Finished Goods Receipt Packet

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
