# Automotive Services, Repair Shops, Dealerships, Fleet Maintenance, Inspection, And Roadside Worker Actions

Batch 88 completed: `2026-06-10T06:55:14Z`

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

- NHTSA vPIC API: https://vpic.nhtsa.dot.gov/api/
- NHTSA Datasets and APIs: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- NHTSA Recalls: https://www.nhtsa.gov/recalls
- NHTSA Tires: https://www.nhtsa.gov/equipment/tires
- NHTSA Odometer Fraud: https://www.nhtsa.gov/equipment/odometer-fraud
- NHTSA Electric and Hybrid Vehicles: https://www.nhtsa.gov/vehicle-safety/electric-and-hybrid-vehicles
- FMCSA Electronic Logging Devices: https://www.fmcsa.dot.gov/hours-service/elds/electronic-logging-devices
- 49 CFR 396.3 Inspection, Repair, and Maintenance: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.3
- 49 CFR 396.11 Driver Vehicle Inspection Reports: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.11
- 49 CFR 396.17 Periodic Inspection: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.17
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- EPA Section 608 Technician Certification: https://www.epa.gov/section608
- EPA SmartWay: https://www.epa.gov/smartway
- NREL Alternative Fuel Stations API: https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/
- OSHA Control of Hazardous Energy: https://www.osha.gov/control-hazardous-energy
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FTC Dealers Guide to the Used Car Rule: https://www.ftc.gov/business-guidance/resources/dealers-guide-used-car-rule
- FTC Used Car Rule: https://www.ftc.gov/legal-library/browse/rules/used-car-rule
- FTC Businessperson's Guide to Federal Warranty Law: https://www.ftc.gov/business-guidance/resources/businesspersons-guide-federal-warranty-law
- Magnuson-Moss Warranty Act: https://www.ftc.gov/legal-library/browse/statutes/magnuson-moss-warranty-federal-trade-commission-improvements-act
- FTC Nixing the Fix Report: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- CFPB Auto Loans: https://www.consumerfinance.gov/consumer-tools/auto-loans/
- CFPB Regulation B ECOA: https://www.consumerfinance.gov/rules-policy/regulations/1002/
- CFPB Regulation Z TILA: https://www.consumerfinance.gov/rules-policy/regulations/1026/
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Ready.gov Power Outages: https://www.ready.gov/power-outages

## New Actions

- `automotive.vehicle_intake_vin_decode_packet` (49/50): Create vehicle intake packets with customer, VIN decode, make/model/year, mileage, contact preference, privacy scope, and source receipt.
- `automotive.recall_safety_hold_packet` (50/50): Screen vehicles for recalls with VIN, recall status, safety hold, customer notification, service eligibility, and closeout receipt.
- `automotive.service_estimate_authorization_packet` (49/50): Prepare estimates with complaint, diagnostic scope, labor/parts, taxes/fees, customer authorization, change threshold, and invoice receipt.
- `automotive.odometer_title_disclosure_packet` (49/50): Review odometer and title disclosures with VIN, mileage, title status, discrepancy note, buyer/seller acknowledgement, and receipt.
- `automotive.parts_labor_warranty_packet` (49/50): Track repair warranty terms with parts, labor, duration, exclusions, customer acknowledgement, claim route, and receipt.
- `automotive.customer_vehicle_data_privacy_packet` (49/50): Classify vehicle and customer data with VIN, telematics/location caveat, finance/payment boundary, authorized recipient, retention, and receipt.
- `repairshop.diagnostic_trouble_code_triage_packet` (48/50): Triage diagnostic work with customer complaint, VIN, symptom, scan/code note, diagnostic authorization, source caveat, and next-step receipt.
- `repairshop.lockout_tagout_lift_safety_packet` (50/50): Verify lift, electrical, and hazardous-energy controls with vehicle state, lockout/tagout need, PPE, technician, exception, and receipt.
- `repairshop.hazmat_fluid_disposal_packet` (49/50): Track oil/fluids with material, SDS/label, container, storage, recycling/disposal path, staff PPE, and receipt.
- `repairshop.tire_service_repair_replacement_packet` (49/50): Review tire work with DOT/date/size/load, tread/condition, recall check, repair/replacement decision, customer approval, and receipt.
- `repairshop.ac_refrigerant_service_packet` (49/50): Manage A/C service with refrigerant type, technician/certification caveat, recovery/recharge note, leak/repair path, PPE, and receipt.
- `repairshop.ev_high_voltage_service_packet` (50/50): Prepare EV service with vehicle type, high-voltage hazard, isolation/de-energize step, technician qualification caveat, PPE, and approval receipt.
- `repairshop.post_repair_quality_road_test_packet` (48/50): Close repairs with completed work, recall caveat, quality checklist, road-test authorization, mileage delta, findings, and release receipt.
- `dealership.used_car_buyers_guide_packet` (50/50): Prepare used-car listing packets with VIN, vehicle attributes, Buyers Guide status, warranty/as-is disclosure, language caveat, and receipt.
- `dealership.vehicle_advertising_price_fee_packet` (49/50): Review advertised vehicle price with offer terms, required fees, optional add-ons, availability, disclosure, expiration, and approval receipt.
- `dealership.finance_credit_adverse_action_packet` (50/50): Coordinate auto-finance packets with applicant, offer terms, TILA/ECOA caveats, adverse-action trigger, privacy scope, and reviewer receipt.
- `dealership.trade_in_appraisal_disclosure_packet` (49/50): Review trade-ins with VIN, mileage, title/condition, recall status, appraisal evidence, customer disclosure, and receipt.
- `dealership.test_drive_license_insurance_packet` (48/50): Schedule test drives with driver identity/license caveat, insurance/waiver status, route/time, vehicle, salesperson, and release receipt.
- `fleetmaintenance.pm_schedule_record_packet` (49/50): Track preventive maintenance with asset, mileage/hours, service interval, work order, out-of-service caveat, evidence, and receipt.
- `fleetmaintenance.dvir_defect_repair_closeout_packet` (50/50): Close DVIR defects with driver report, defect severity, repair action, mechanic certification caveat, driver acknowledgment, and dispatch hold receipt.
- `fleetmaintenance.tire_brake_safety_inspection_packet` (50/50): Inspect fleet tires and brakes with periodic inspection context, tread/pressure/condition, brake findings, defects, repair owner, and receipt.
- `fleetmaintenance.ev_charging_battery_safety_packet` (49/50): Coordinate EV fleet charging and battery safety with asset, charger/site, state-of-charge, fault, isolation caveat, and service receipt.
- `fleetmaintenance.fuel_emissions_smartway_packet` (48/50): Prepare fleet fuel and emissions packets with vehicle class, fuel/energy use, route/service context, SmartWay caveat, data quality, and receipt.
- `inspection.emissions_safety_inspection_packet` (49/50): Assemble inspection packets with vehicle, safety items, emissions-related caveat, recall status, defects, pass/fail, and reviewer receipt.
- `roadside.dispatch_tow_jump_lockout_packet` (49/50): Dispatch roadside service with customer, vehicle, location, service type, EV/high-voltage caveat, ETA, contact consent, and completion receipt.

## Highest-Fit Candidates

- `automotive.recall_safety_hold_packet` - Automotive Recall Safety Hold Packet
- `dealership.finance_credit_adverse_action_packet` - Dealership Finance Credit Adverse Action Packet
- `dealership.used_car_buyers_guide_packet` - Dealership Used Car Buyers Guide Packet
- `fleetmaintenance.dvir_defect_repair_closeout_packet` - Fleet Maintenance DVIR Defect Repair Closeout Packet
- `fleetmaintenance.tire_brake_safety_inspection_packet` - Fleet Maintenance Tire Brake Safety Inspection Packet
- `repairshop.ev_high_voltage_service_packet` - Repair Shop EV High Voltage Service Packet
- `repairshop.lockout_tagout_lift_safety_packet` - Repair Shop Lockout Tagout Lift Safety Packet
- `automotive.customer_vehicle_data_privacy_packet` - Customer Vehicle Data Privacy Packet
- `automotive.odometer_title_disclosure_packet` - Automotive Odometer Title Disclosure Packet
- `automotive.parts_labor_warranty_packet` - Automotive Parts Labor Warranty Packet
- `automotive.service_estimate_authorization_packet` - Automotive Service Estimate Authorization Packet
- `automotive.vehicle_intake_vin_decode_packet` - Vehicle Intake VIN Decode Packet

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
