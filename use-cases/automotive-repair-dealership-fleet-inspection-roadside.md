# Automotive / Repair / Dealership / Fleet / Inspection / Roadside Use Cases

## Batch 88 Expansion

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

- `automotive.vehicle_intake_vin_decode_packet`
- `automotive.recall_safety_hold_packet`
- `automotive.service_estimate_authorization_packet`
- `automotive.odometer_title_disclosure_packet`
- `automotive.parts_labor_warranty_packet`
- `automotive.customer_vehicle_data_privacy_packet`
- `repairshop.diagnostic_trouble_code_triage_packet`
- `repairshop.lockout_tagout_lift_safety_packet`
- `repairshop.hazmat_fluid_disposal_packet`
- `repairshop.tire_service_repair_replacement_packet`
- `repairshop.ac_refrigerant_service_packet`
- `repairshop.ev_high_voltage_service_packet`
- `repairshop.post_repair_quality_road_test_packet`
- `dealership.used_car_buyers_guide_packet`
- `dealership.vehicle_advertising_price_fee_packet`
- `dealership.finance_credit_adverse_action_packet`
- `dealership.trade_in_appraisal_disclosure_packet`
- `dealership.test_drive_license_insurance_packet`
- `fleetmaintenance.pm_schedule_record_packet`
- `fleetmaintenance.dvir_defect_repair_closeout_packet`
- `fleetmaintenance.tire_brake_safety_inspection_packet`
- `fleetmaintenance.ev_charging_battery_safety_packet`
- `fleetmaintenance.fuel_emissions_smartway_packet`
- `inspection.emissions_safety_inspection_packet`
- `roadside.dispatch_tow_jump_lockout_packet`

Primary Batch 88 report:

```text
/home/username/code_projects/common-capability-actions/reports/automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md
```
