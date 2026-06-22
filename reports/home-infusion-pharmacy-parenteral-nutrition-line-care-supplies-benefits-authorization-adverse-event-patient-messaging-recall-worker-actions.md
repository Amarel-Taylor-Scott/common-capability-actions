# Home Infusion Pharmacy, Parenteral Nutrition, Line Care Supplies, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 146 completed: `2026-06-10T14:54:03Z`

This slice adds home infusion start-of-care, home safety/storage, teach-back
competency, after-hours triage, delivery chain of custody, missed-visit
rescheduling, total parenteral nutrition order review, electrolyte lab
monitoring, central-line lipid/filter support, TPN compounding BUD tracking,
parenteral nutrition pump-rate programming, formula-change authorization,
catheter dressing schedules, flush/lock supplies, central-line complication
escalation, home line infection triage, home pump alarm triage, pump cleaning
and maintenance, pump failure replacement, home infusion benefit verification,
DME supplier assignment, home infusion prior authorization, delivery/visit
reminder messaging, medication-error reporting, and home infusion
drug/device/supply recall notices.

## Sources

- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- CMS Medicare Coverage Database: https://www.cms.gov/medicare-coverage-database/
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `homeinfusion.start_of_care_plan_receipt_packet` (50/50): Prepare home infusion start-of-care packets with therapy source scope, prescriber order, nursing/pharmacy handoff, patient consent, and receipt.
- `homeinfusion.home_safety_storage_assessment_packet` (49/50): Assess home infusion storage and safety with medication/device source scope, home environment caveat, privacy boundary, and receipt.
- `homeinfusion.nursing_teach_back_competency_packet` (50/50): Route home infusion teach-back competency packets with therapy/source scope, patient/caregiver role, training completion, and nurse/pharmacist receipt.
- `homeinfusion.after_hours_triage_packet` (50/50): Route after-hours home infusion triage with symptom/source scope, urgency boundary, on-call owner, authorized message, and receipt.
- `homeinfusion.delivery_chain_of_custody_packet` (48/50): Track home infusion delivery chain of custody with shipment/source scope, authorized recipient, temperature or handling caveat, and receipt.
- `homeinfusion.missed_visit_reschedule_packet` (48/50): Coordinate missed home infusion visits with visit/source scope, therapy risk caveat, authorized reminder, opt-out, and receipt.
- `parenteralnutrition.tpn_order_review_packet` (50/50): Prepare total parenteral nutrition order review packets with formula/source scope, medication reconciliation, prescriber order, and pharmacist review receipt.
- `parenteralnutrition.electrolyte_lab_monitor_packet` (50/50): Validate parenteral nutrition electrolyte lab monitoring with formula/source scope, lab timing caveat, abnormal-result escalation, and receipt.
- `parenteralnutrition.central_line_lipid_filter_packet` (49/50): Prepare central-line lipid/filter packets with line/device/source scope, product instructions caveat, and review receipt.
- `parenteralnutrition.tpn_compounding_bud_packet` (50/50): Prepare TPN compounding records with sterile-prep/source scope, lot, beyond-use date, storage condition, and pharmacist verification receipt.
- `parenteralnutrition.pump_rate_programming_packet` (50/50): Validate parenteral nutrition pump rate programming with formula/source scope, rate, taper, device profile, and review receipt.
- `parenteralnutrition.formula_change_authorization_packet` (49/50): Prepare parenteral nutrition formula-change authorization packets with formula/source scope, lab or tolerance evidence, payer caveat, and receipt.
- `linecare.catheter_dressing_change_schedule_packet` (49/50): Coordinate catheter dressing-change schedules with line/source scope, visit timing, infection caveat, authorized reminder, and receipt.
- `linecare.flush_lock_supply_packet` (49/50): Prepare flush and lock supply packets with line/device/source scope, medication or saline/heparin caveat, quantity, and receipt.
- `linecare.central_line_complication_escalation_packet` (50/50): Escalate central-line complications with line/source scope, symptom severity, stop-use caveat, on-call owner, and receipt.
- `linecare.home_line_infection_triage_packet` (50/50): Route home line infection triage with line/source scope, symptom severity, escalation boundary, privacy caveat, and receipt.
- `homeinfusionpump.pump_alarm_triage_packet` (49/50): Route home infusion pump alarm triage with pump/source scope, alarm type, therapy-interruption caveat, authorized message, and receipt.
- `homeinfusionpump.pump_cleaning_maintenance_packet` (48/50): Prepare pump cleaning and maintenance packets with device/source scope, manufacturer-instruction caveat, schedule, and receipt.
- `homeinfusionpump.pump_failure_replacement_packet` (49/50): Coordinate pump failure replacement with device/source scope, therapy interruption, DME supplier caveat, replacement status, and receipt.
- `homeinfusionbenefits.home_infusion_benefit_verification_packet` (49/50): Prepare home infusion benefit verification packets with therapy/source scope, site-of-care, payer caveat, patient responsibility, and receipt.
- `homeinfusionbenefits.dme_supplier_assignment_packet` (48/50): Prepare DME supplier assignment packets with pump/supply source scope, supplier enrollment/assignment caveat, rental or purchase status, and receipt.
- `homeinfusionauth.home_infusion_prior_authorization_packet` (49/50): Prepare home infusion prior-authorization packets with therapy/source scope, clinical evidence, site-of-care caveat, payer status, and receipt.
- `homeinfusionmessaging.delivery_visit_reminder_packet` (48/50): Prepare delivery and visit reminder messages with therapy/source scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `homeinfusionadverseevent.medication_error_reporting_packet` (50/50): Route home infusion medication-error packets with product/source scope, error type, patient-harm caveat, reporting context, and reviewer receipt.
- `homeinfusionrecall.drug_device_supply_patient_notice_packet` (50/50): Prepare home infusion drug/device/supply recall notices with FDA source scope, treatment exposure match, authorized recipient, opt-out, and receipt.

## Highest-Fit Candidates

- `homeinfusion.after_hours_triage_packet` - Home Infusion After-Hours Triage Packet
- `homeinfusion.nursing_teach_back_competency_packet` - Home Infusion Teach-Back Competency Packet
- `homeinfusion.start_of_care_plan_receipt_packet` - Home Infusion Start Of Care Plan Packet
- `homeinfusionadverseevent.medication_error_reporting_packet` - Home Infusion Medication Error Reporting Packet
- `homeinfusionrecall.drug_device_supply_patient_notice_packet` - Home Infusion Drug Device Supply Patient Notice Packet
- `linecare.central_line_complication_escalation_packet` - Central Line Complication Escalation Packet
- `linecare.home_line_infection_triage_packet` - Home Line Infection Triage Packet
- `parenteralnutrition.electrolyte_lab_monitor_packet` - Parenteral Nutrition Electrolyte Lab Monitor Packet
- `parenteralnutrition.pump_rate_programming_packet` - Parenteral Nutrition Pump Rate Programming Packet
- `parenteralnutrition.tpn_compounding_bud_packet` - TPN Compounding BUD Packet
- `parenteralnutrition.tpn_order_review_packet` - TPN Order Review Packet
- `homeinfusion.home_safety_storage_assessment_packet` - Home Infusion Safety Storage Assessment Packet

## Teleon Takeaways

- Home infusion workflows need therapy, prescriber order, nursing/pharmacy
  handoff, caregiver training, delivery, visit, on-call, authorized-recipient,
  and patient-consent receipts.
- Parenteral nutrition workflows need formula, lab, medication reconciliation,
  sterile compounding, BUD, storage, pump-rate, taper, line, filter, payer, and
  pharmacist review receipts.
- Line-care and pump workflows need catheter, dressing, flush/lock, infection,
  symptom severity, pump alarm, maintenance, DME supplier, replacement, and
  reviewer receipts.
- Benefit, authorization, messaging, adverse-event, medication-error, and
  recall workflows need therapy, device, supply, payer, evidence,
  site-of-care, FDA source, treatment-exposure, authorized-recipient, opt-out,
  and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, USP, FDA, DailyMed, RxNorm,
  MedlinePlus, CDC, NIOSH, AHRQ, HealthCare.gov, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, home infusion pharmacy system, EHR,
  pump platform, DME supplier, nursing agency, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home infusion pharmacy, parenteral
  nutrition, line-care, benefit, authorization, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
