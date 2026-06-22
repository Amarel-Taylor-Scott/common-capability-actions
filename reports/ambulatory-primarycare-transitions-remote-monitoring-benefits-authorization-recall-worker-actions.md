# Ambulatory Clinic Pharmacy, Primary Care Medication Management, Transitions Of Care, Remote Monitoring, Benefits, Authorization, And Recall Worker Actions

Batch 116 completed: `2026-06-10T10:46:54Z`

This slice adds ambulatory clinic medication review, collaborative-practice
protocols, outpatient antibiotic stewardship, lab-follow-up medication review,
immunization medication screening, chronic-care medication management, diabetes
and hypertension medication follow-up, polypharmacy deprescribing, adherence
care planning, post-discharge medication reconciliation, discharge follow-up
calls, ED-to-primary-care medication handoff, referral prescription handoff,
remote BP/glucose medication alerts, remote device-data medication review,
telehealth medication check-in, sample medication logs, clinic-administered
medications, Part B/Part D site-of-care review, CCM consent, outpatient prior
authorization, quantity-limit exceptions, and outpatient recall notices.

## Sources

- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- FDA Digital Health Center Of Excellence: https://www.fda.gov/medical-devices/digital-health-center-excellence
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- Medicare Chronic Care Management Services: https://www.medicare.gov/coverage/chronic-care-management-services
- Medicare Telehealth: https://www.medicare.gov/coverage/telehealth
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `ambulatorypharmacy.clinic_medication_review_packet` (50/50): Prepare ambulatory clinic medication reviews with active list, indication/source scope, pharmacist findings, and receipt.
- `ambulatorypharmacy.collaborative_practice_protocol_packet` (49/50): Route collaborative-practice protocol actions with medication/source scope, protocol boundary, prescriber oversight, and receipt.
- `ambulatorypharmacy.outpatient_antibiotic_stewardship_packet` (50/50): Review outpatient antibiotic decisions with indication/source scope, stewardship caveat, follow-up owner, and receipt.
- `ambulatorypharmacy.lab_followup_medication_packet` (49/50): Route lab-follow-up medication packets with result/source scope, medication caveat, clinician/pharmacist review, and receipt.
- `ambulatorypharmacy.immunization_medication_screening_packet` (49/50): Screen medication and immunization context with schedule/source scope, contraindication caveat, consent, and receipt.
- `primarycarepharmacy.chronic_care_management_medication_packet` (50/50): Coordinate chronic-care medication management with care-plan/source scope, patient consent, pharmacist follow-up, and receipt.
- `primarycarepharmacy.diabetes_medication_followup_packet` (49/50): Prepare diabetes medication follow-up with medication/source scope, monitoring caveat, pharmacist review, and receipt.
- `primarycarepharmacy.hypertension_medication_followup_packet` (49/50): Route hypertension medication follow-up with home/clinic reading source, medication scope, review caveat, and receipt.
- `primarycarepharmacy.polypharmacy_deprescribing_packet` (50/50): Route deprescribing packets with medication list/source scope, risk-benefit caveat, prescriber review, and receipt.
- `primarycarepharmacy.adherence_care_plan_packet` (49/50): Prepare adherence care plans with patient-stated barrier, medication scope, authorized message boundary, and receipt.
- `transitionpharmacy.post_discharge_med_rec_packet` (50/50): Reconcile post-discharge medications with discharge list, home list, pharmacy fill context, discrepancy owner, and receipt.
- `transitionpharmacy.discharge_followup_call_medication_packet` (49/50): Prepare discharge follow-up calls with medication-question scope, authorized recipient, no-sensitive-content boundary, and receipt.
- `transitionpharmacy.ed_to_primarycare_medication_packet` (49/50): Coordinate ED-to-primary-care medication handoffs with active changes, last-dose timing, follow-up owner, and receipt.
- `transitionpharmacy.referral_prescription_handoff_packet` (48/50): Route referral prescription handoffs with medication/source scope, specialist/primary-care owner, and receipt.
- `remotemonitoring.bp_medication_alert_packet` (50/50): Route remote blood-pressure medication alerts with device/source scope, threshold caveat, clinician/pharmacist review, and receipt.
- `remotemonitoring.glucose_medication_alert_packet` (50/50): Route remote glucose medication alerts with device/source scope, threshold caveat, medication context, and receipt.
- `remotemonitoring.device_data_medication_review_packet` (49/50): Validate remote device data for medication review with device/source scope, data-quality caveat, reviewer, and receipt.
- `remotemonitoring.telehealth_medication_checkin_packet` (48/50): Coordinate telehealth medication check-ins with appointment/source scope, authorized message, patient consent, and receipt.
- `ambulatorydispensing.sample_medication_log_packet` (48/50): Track clinic sample medication logs with product/source scope, patient assignment, custody, counseling caveat, and receipt.
- `ambulatorydispensing.clinic_administered_medication_packet` (49/50): Prepare clinic-administered medication packets with order/source scope, administration record, consent, and receipt.
- `ambulatorybenefits.part_b_part_d_site_of_care_packet` (49/50): Review Part B/Part D site-of-care context with medication/source scope, payer caveat, administration setting, and receipt.
- `ambulatorybenefits.chronic_care_management_consent_packet` (48/50): Prepare CCM consent packets with service/source scope, cost-sharing caveat, patient consent, and receipt.
- `ambulatoryauth.outpatient_prior_authorization_packet` (49/50): Prepare outpatient medication prior authorizations with drug/source scope, clinical evidence, payer caveat, and receipt.
- `ambulatoryauth.quantity_limit_exception_packet` (48/50): Prepare quantity-limit exceptions with dose/source scope, clinical rationale, payer caveat, and receipt.
- `ambulatoryrecall.outpatient_medication_recall_notice_packet` (50/50): Prepare outpatient recall notices with product/source scope, affected patient match, authorized message, pharmacist review, and receipt.

## Highest-Fit Candidates

- `ambulatorypharmacy.clinic_medication_review_packet` - Ambulatory Clinic Medication Review Packet
- `ambulatorypharmacy.outpatient_antibiotic_stewardship_packet` - Outpatient Antibiotic Stewardship Packet
- `ambulatoryrecall.outpatient_medication_recall_notice_packet` - Outpatient Medication Recall Notice Packet
- `primarycarepharmacy.chronic_care_management_medication_packet` - Chronic Care Management Medication Packet
- `primarycarepharmacy.polypharmacy_deprescribing_packet` - Primary Care Polypharmacy Deprescribing Packet
- `remotemonitoring.bp_medication_alert_packet` - Blood Pressure Medication Alert Packet
- `remotemonitoring.glucose_medication_alert_packet` - Glucose Medication Alert Packet
- `transitionpharmacy.post_discharge_med_rec_packet` - Post-Discharge Medication Reconciliation Packet
- `ambulatoryauth.outpatient_prior_authorization_packet` - Outpatient Medication Prior Authorization Packet
- `ambulatorybenefits.part_b_part_d_site_of_care_packet` - Part B Part D Site Of Care Packet
- `ambulatorydispensing.clinic_administered_medication_packet` - Clinic Administered Medication Packet
- `ambulatorypharmacy.collaborative_practice_protocol_packet` - Collaborative Practice Protocol Packet

## Teleon Takeaways

- Ambulatory pharmacy workflows need medication-list, protocol, stewardship,
  lab, immunization, consent, pharmacist, and prescriber receipts.
- Primary-care medication workflows need chronic-care plan, condition,
  monitoring, deprescribing, adherence, barrier, consent, and message receipts.
- Transition workflows need discharge, ED, referral, medication discrepancy,
  last-dose, owner, authorized-recipient, and handoff receipts.
- Remote monitoring workflows need device/source, data-quality, threshold,
  reading, telehealth, privacy/security, and reviewer receipts.
- Ambulatory benefits, authorization, and recall workflows need payer/source,
  site of care, quantity, evidence, affected patient/product, financial consent,
  authorized-recipient, opt-out, and pharmacist-review receipts.

## Honest Gaps

- No package was installed and no AHRQ, CDC, FDA, DailyMed, RxNorm, Medicare,
  Medicaid, HealthCare.gov, DEA, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, ambulatory pharmacy system, primary-care EHR,
  remote-monitoring platform, device cloud, payer portal, authorization
  platform, dispensing system, messaging platform, or production pharmacy system
  was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any ambulatory, primary-care,
  transition, remote-monitoring, benefit, authorization, messaging, recall, or
  production care integration is configured or healthy.
