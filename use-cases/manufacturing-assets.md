# Manufacturing / Maintenance / Quality / Field Service / Asset Operations Use Cases

## Batch 65 Expansion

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

- `manufacturing.bom_version_control_packet`
- `manufacturing.routing_work_center_packet`
- `manufacturing.work_order_release_packet`
- `manufacturing.material_availability_packet`
- `manufacturing.production_schedule_capacity_packet`
- `manufacturing.component_issue_consumption_packet`
- `manufacturing.operation_start_complete_packet`
- `manufacturing.scrap_rework_packet`
- `manufacturing.finished_goods_receipt_packet`
- `manufacturing.lot_serial_genealogy_packet`
- `quality.inspection_plan_packet`
- `quality.in_process_inspection_result_packet`
- `quality.nonconformance_capa_packet`
- `quality.calibration_compliance_packet`
- `maintenance.asset_master_packet`
- `maintenance.preventive_maintenance_schedule_packet`
- `maintenance.work_order_triage_packet`
- `maintenance.spare_parts_reservation_packet`
- `maintenance.downtime_root_cause_packet`
- `maintenance.safety_lockout_packet`
- `fieldservice.work_order_dispatch_packet`
- `fieldservice.technician_route_schedule_packet`
- `fieldservice.service_visit_completion_packet`
- `fieldservice.customer_asset_service_history_packet`
- `asset.asset_lifecycle_cost_packet`

Primary Batch 65 report:

```text
/home/username/code_projects/common-capability-actions/reports/manufacturing-assets-worker-actions.md
```
