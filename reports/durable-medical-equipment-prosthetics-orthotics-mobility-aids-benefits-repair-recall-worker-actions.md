# Durable Medical Equipment, Prosthetics, Orthotics, Mobility Aids, Benefits, Repair, And Recall Worker Actions

Batch 107 completed: `2026-06-10T09:37:02Z`

This slice adds DME intake, prior authorization, wheelchair mobility
assessment, walker/cane fitting, hospital bed orders, oxygen equipment orders,
CPAP orders, enteral nutrition supply packets, home delivery/setup,
repair/maintenance tickets, rental tracking, recall/safety notices, limb
prosthesis evaluation, prosthetic fitting/delivery follow-up, prosthetic
repair/replacement, orthotic brace medical necessity, spinal orthosis fitting,
diabetic therapeutic shoes, power mobility devices, seating/positioning,
scooter benefits, Medicare/Medicaid/Marketplace DME benefits, and DME supply
reorder packets.

## Sources

- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicare Wheelchairs And Scooters: https://www.medicare.gov/coverage/wheelchairs-scooters
- Medicare Walkers: https://www.medicare.gov/coverage/walkers
- Medicare Canes: https://www.medicare.gov/coverage/canes
- Medicare Hospital Beds: https://www.medicare.gov/coverage/hospital-beds
- Medicare CPAP Coverage: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Medicare Prosthetic Devices: https://www.medicare.gov/coverage/prosthetic-devices
- Medicare Therapeutic Shoes And Inserts: https://www.medicare.gov/coverage/therapeutic-shoes-inserts
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Medical Devices: https://www.fda.gov/medical-devices
- MedlinePlus Mobility Aids: https://medlineplus.gov/mobilityaids.html
- MedlinePlus Assistive Devices: https://medlineplus.gov/assistivedevices.html
- MedlinePlus Artificial Limbs: https://medlineplus.gov/artificiallimbs.html
- MedlinePlus Sleep Apnea: https://medlineplus.gov/sleepapnea.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `dme.intake_medical_necessity_packet` (50/50): Prepare DME intake with diagnosis/order scope, medical-necessity source, patient consent, privacy boundary, and receipt.
- `dme.priorauth_order_packet` (49/50): Assemble DME prior-auth packets with provider order, payer source, documentation checklist, consent, and receipt.
- `dme.wheelchair_mobility_assessment_packet` (50/50): Route wheelchair mobility assessments with functional limitation, home-use scope, clinician review, and receipt.
- `dme.walker_cane_fit_packet` (48/50): Prepare walker/cane fit packets with device type, functional goal, safety caveat, delivery/fitting state, and receipt.
- `dme.hospital_bed_order_packet` (49/50): Prepare hospital-bed orders with medical-necessity source, home setup scope, supplier delivery, and receipt.
- `dme.oxygen_equipment_order_packet` (49/50): Route oxygen-equipment orders with prescription/order scope, device source, safety caveat, delivery state, and receipt.
- `dme.cpap_device_order_packet` (49/50): Prepare CPAP order packets with sleep-therapy source, device setup scope, adherence/follow-up caveat, and receipt.
- `dme.enteral_nutrition_supplies_packet` (48/50): Prepare enteral nutrition supply packets with order scope, supply schedule, device safety caveat, and receipt.
- `dme.home_delivery_setup_packet` (48/50): Coordinate DME delivery/setup with authorized address, caregiver contact, setup instructions, privacy boundary, and receipt.
- `dme.repair_maintenance_ticket_packet` (49/50): Open DME repair/maintenance tickets with device identity, safety issue scope, warranty/benefit caveat, and receipt.
- `dme.rental_capped_monthly_packet` (48/50): Track DME rental periods with payer source, capped-rental caveat, continued-use status, and receipt.
- `dme.recall_safety_notice_packet` (50/50): Send DME recall/safety notices with device match, FDA source, authorized recipient, opt-out boundary, and receipt.
- `prosthetics.limb_prosthesis_eval_packet` (50/50): Prepare limb-prosthesis evaluations with functional goal, limb/socket context, clinician review, and receipt.
- `prosthetics.fit_delivery_followup_packet` (49/50): Track prosthetic fitting/delivery follow-up with fit issue scope, appointment/message boundary, and receipt.
- `prosthetics.repair_replacement_packet` (49/50): Coordinate prosthetic repair/replacement with device identity, functional impact, benefit caveat, privacy scope, and receipt.
- `orthotics.brace_medical_necessity_packet` (49/50): Prepare orthotic brace orders with diagnosis/function scope, medical-necessity source, fitting caveat, and receipt.
- `orthotics.spinal_orthosis_fit_packet` (49/50): Route spinal orthosis fitting with device type, clinical goal, safety/caregiver instructions, and receipt.
- `orthotics.diabetic_shoes_packet` (49/50): Prepare therapeutic-shoe packets with diabetes/foot-risk source, prescriber/certifier scope, coverage caveat, and receipt.
- `mobility.power_mobility_device_packet` (50/50): Route power-mobility device requests with functional limitation, home-use scope, clinician evaluation, and receipt.
- `mobility.seating_positioning_packet` (48/50): Prepare seating/positioning packets with pressure-risk or posture goals, device scope, fitting status, and receipt.
- `mobility.scooter_benefits_packet` (48/50): Prepare scooter benefit packets with mobility assessment scope, payer source, coverage caveat, and receipt.
- `dmebenefits.medicare_coverage_packet` (49/50): Summarize Medicare DME/prosthetic coverage with device/service scope, supplier caveat, and receipt.
- `dmebenefits.medicaid_coverage_packet` (48/50): Summarize Medicaid DME context with EPSDT/source caveat, device/service scope, eligibility status, and receipt.
- `dmebenefits.marketplace_coverage_packet` (48/50): Prepare Marketplace DME coverage packets with essential-benefit source, plan/device caveat, service scope, and receipt.
- `dmerecall.supply_reorder_packet` (48/50): Send DME supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.

## Highest-Fit Candidates

- `dme.intake_medical_necessity_packet` - DME Intake Medical Necessity Packet
- `dme.recall_safety_notice_packet` - DME Recall Safety Notice Packet
- `dme.wheelchair_mobility_assessment_packet` - Wheelchair Mobility Assessment Packet
- `mobility.power_mobility_device_packet` - Power Mobility Device Packet
- `prosthetics.limb_prosthesis_eval_packet` - Limb Prosthesis Evaluation Packet
- `dme.cpap_device_order_packet` - CPAP Device Order Packet
- `dme.hospital_bed_order_packet` - Hospital Bed Order Packet
- `dme.oxygen_equipment_order_packet` - Oxygen Equipment Order Packet
- `dme.priorauth_order_packet` - DME Prior Authorization Order Packet
- `dme.repair_maintenance_ticket_packet` - DME Repair Maintenance Ticket Packet
- `dmebenefits.medicare_coverage_packet` - Medicare DME Coverage Packet
- `orthotics.brace_medical_necessity_packet` - Orthotic Brace Medical Necessity Packet

## Teleon Takeaways

- DME workflows need order, medical necessity, documentation, supplier,
  delivery, setup, safety, rental, repair, recall, and patient privacy receipts.
- Prosthetic workflows need functional goals, prosthetist review, fit/delivery,
  repair/replacement, device identity, and benefit receipts.
- Orthotic and mobility workflows need diagnosis/function scope, fitting,
  prescriber/certifier scope, home-use, safety, and clinician review receipts.
- Benefits and recall workflows need payer/source, device/service scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no Medicare, Medicaid, HealthCare.gov, FDA,
  MedlinePlus, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, DME supplier system, EHR, prosthetics lab, orthotics lab, payer
  portal, benefits platform, device recall feed, logistics system, messaging
  system, or production DME/prosthetics/orthotics/mobility system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any DME, prosthetics, orthotics,
  mobility, benefits, recall, messaging, payer, supplier, or production care
  integration is configured or healthy.
