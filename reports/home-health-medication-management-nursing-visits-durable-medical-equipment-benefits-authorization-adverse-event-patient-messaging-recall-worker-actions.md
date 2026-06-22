# Home Health Medication Management, Nursing Visits, Durable Medical Equipment, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 149 completed: `2026-06-10T15:15:32Z`

This slice adds home health start-of-care medication reconciliation,
plan-of-care medication orders, skilled nursing medication teach-back, PRN use
monitoring, high-risk medication fall review, insulin/glucose monitoring,
anticoagulant monitoring, wound medication supply coordination, injection
training, adherence-barrier review, nursing-visit medication observations,
missed-visit medication risk, vital-sign medication escalations, oxygen
equipment medication safety, nebulizer supplies, mobility-device fall review,
home health eligibility planning, DME coverage coordination, service
authorization, DME prior authorization, medication-error follow-up, device/drug
adverse events, visit medication reminders, caregiver medication instructions,
and drug/device/supply recall notices.

## Sources

- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- CMS Home Health Agencies: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/home-health-agencies
- CMS Home Health Quality Reporting Program: https://www.cms.gov/medicare/quality/home-health
- CMS Home Health PPS: https://www.cms.gov/medicare/payment/prospective-payment-systems/home-health
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- CMS Medicare Coverage Database: https://www.cms.gov/medicare-coverage-database/
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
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
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `homehealth.start_of_care_medication_reconciliation_packet` (50/50): Prepare home health start-of-care medication reconciliation with referral/source scope, active medication list, discrepancies, and nurse/pharmacist review receipt.
- `homehealth.plan_of_care_medication_order_packet` (50/50): Route plan-of-care medication order packets with order/source scope, prescriber signature status, nursing frequency, and receipt.
- `homehealth.skilled_nursing_medication_teachback_packet` (49/50): Prepare skilled nursing medication teach-back packets with medication/source scope, patient or caregiver role, comprehension status, and receipt.
- `homehealth.prn_medication_use_monitor_packet` (49/50): Monitor PRN medication use with symptom/source scope, frequency, maximum-dose caveat, and nurse/pharmacist review receipt.
- `homehealth.high_risk_medication_fall_packet` (49/50): Route high-risk medication fall packets with medication/source scope, fall event or risk, home-safety caveat, and review receipt.
- `homehealth.insulin_glucose_monitor_packet` (50/50): Route home health insulin/glucose monitor packets with insulin/source scope, glucose trend caveat, hypoglycemia boundary, and receipt.
- `homehealth.anticoagulant_home_monitor_packet` (50/50): Route home anticoagulant monitoring packets with medication/source scope, lab or bleeding symptom caveat, dose, and review receipt.
- `homehealth.wound_care_medication_supply_packet` (49/50): Coordinate wound-care medication and supply packets with wound/source scope, dressing or topical medication, device/supply caveat, and receipt.
- `homehealth.injection_training_packet` (50/50): Prepare home injection training packets with medication/source scope, injection technique, sharps safety, caregiver role, and receipt.
- `homehealth.medication_adherence_barrier_packet` (49/50): Route medication adherence-barrier packets with patient-stated barrier, medication/source scope, message boundary, and review receipt.
- `nursingvisit.medication_admin_observation_packet` (49/50): Record nursing-visit medication administration observations with medication/source scope, observed technique, discrepancy, and receipt.
- `nursingvisit.missed_visit_medication_risk_packet` (48/50): Coordinate missed nursing visits with medication-risk/source scope, reschedule urgency, authorized recipient, opt-out, and receipt.
- `nursingvisit.vital_sign_medication_escalation_packet` (49/50): Route vital-sign medication escalations with medication/source scope, abnormal vital context, symptom caveat, and on-call receipt.
- `homehealthdme.oxygen_equipment_medication_safety_packet` (49/50): Prepare oxygen equipment medication-safety packets with device/source scope, respiratory medication context, home-safety caveat, and receipt.
- `homehealthdme.nebulizer_supply_medication_packet` (49/50): Coordinate nebulizer supplies with medication/source scope, device status, supply quantity, cleaning caveat, and receipt.
- `homehealthdme.mobility_device_fall_medication_packet` (48/50): Route mobility-device fall medication packets with device/source scope, fall-risk medications, home-safety caveat, and receipt.
- `homehealthbenefits.home_health_eligibility_plan_packet` (49/50): Prepare home health eligibility and plan packets with episode/source scope, skilled need, homebound caveat, payer status, and receipt.
- `homehealthbenefits.dme_coverage_coordination_packet` (49/50): Prepare home health DME coverage packets with device/source scope, medical necessity evidence, supplier caveat, and payer receipt.
- `homehealthauth.home_health_service_authorization_packet` (49/50): Prepare home health service authorization packets with service/source scope, skilled need evidence, visit frequency, payer caveat, and receipt.
- `homehealthauth.dme_prior_authorization_packet` (49/50): Prepare DME prior-authorization packets with device/source scope, medical necessity evidence, supplier status, and receipt.
- `homehealthadverseevent.medication_error_home_visit_packet` (50/50): Route home-visit medication-error packets with product/source scope, error type, harm status, home context, and review receipt.
- `homehealthadverseevent.device_drug_adverse_event_packet` (50/50): Route home health device/drug adverse events with product or device source scope, severity, exposure context, and reviewer receipt.
- `homehealthmessaging.visit_medication_reminder_packet` (48/50): Prepare home health visit medication reminders with visit/source scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `homehealthmessaging.caregiver_medication_instruction_packet` (48/50): Prepare caregiver medication instructions with medication/source scope, authorized caregiver, no-sensitive-content boundary, opt-out, and receipt.
- `homehealthrecall.drug_device_supply_recall_packet` (50/50): Prepare home health drug/device/supply recall packets with FDA source scope, exposure match, home inventory match, authorized recipient, and receipt.

## Highest-Fit Candidates

- `homehealth.anticoagulant_home_monitor_packet` - Home Health Anticoagulant Monitor Packet
- `homehealth.injection_training_packet` - Home Health Injection Training Packet
- `homehealth.insulin_glucose_monitor_packet` - Home Health Insulin Glucose Monitor Packet
- `homehealth.plan_of_care_medication_order_packet` - Home Health Plan-Of-Care Medication Order Packet
- `homehealth.start_of_care_medication_reconciliation_packet` - Home Health Start-Of-Care Medication Reconciliation Packet
- `homehealthadverseevent.device_drug_adverse_event_packet` - Home Health Device Drug Adverse Event Packet
- `homehealthadverseevent.medication_error_home_visit_packet` - Home Visit Medication Error Packet
- `homehealthrecall.drug_device_supply_recall_packet` - Home Health Drug Device Supply Recall Packet
- `homehealth.high_risk_medication_fall_packet` - Home Health High-Risk Medication Fall Packet
- `homehealth.medication_adherence_barrier_packet` - Home Health Medication Adherence Barrier Packet
- `homehealth.prn_medication_use_monitor_packet` - PRN Medication Use Monitor Packet
- `homehealth.skilled_nursing_medication_teachback_packet` - Skilled Nursing Medication Teach-Back Packet

## Teleon Takeaways

- Home health medication workflows need episode, referral, plan-of-care,
  medication-list, discrepancy, education, symptom, dose, lab, wound,
  injection, and nurse/pharmacist review receipts.
- Nursing visit workflows need visit, observation, missed-visit, medication
  risk, vital-sign, symptom, reschedule, recipient, and escalation receipts.
- DME workflows need device, supplier, medical necessity, home-safety,
  respiratory medication, supply, cleaning, payer, and reviewer receipts.
- Authorization, messaging, adverse-event, medication-error, and recall
  workflows need service, payer, evidence, authorized-recipient, opt-out, FDA
  source, exposure, severity, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, AHRQ, CDC, FDA, DailyMed,
  RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, home health agency system, EHR, nursing visit
  platform, DME supplier, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home health medication, nursing
  visit, DME, benefit, authorization, adverse-event, messaging, recall, or
  production care integration is configured or healthy.
