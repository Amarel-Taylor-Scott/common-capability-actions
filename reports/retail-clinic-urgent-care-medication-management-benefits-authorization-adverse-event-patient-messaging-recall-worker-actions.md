# Retail Clinic And Urgent Care Medication Management, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 152 completed: `2026-06-10T15:43:08Z`

This slice adds retail-clinic intake, point-of-care test order/result,
medication history reconciliation, vaccine screening/VIS consent, antibiotic
stewardship, respiratory protocols, minor-injury medication packets,
urgent-care red-flag triage, sepsis warning escalation, medication
allergy/interaction review, short-course prescription review, discharge
medication instructions, referral handoff, pediatric dosing,
pregnancy/lactation medication caution, pharmacist/prescriber collaboration,
urgent-care coverage, FQHC/retail clinic coverage, point-of-care medication
prior authorization, referral/imaging/lab authorization, medication reaction
reports, vaccine adverse-event packets, after-visit messages, test-result
follow-up messages, and clinic-dispensed medication recall notices.

## Sources

- Medicare Urgently Needed Care: https://www.medicare.gov/coverage/urgently-needed-care
- Medicare Federally Qualified Health Center Services: https://www.medicare.gov/coverage/federally-qualified-health-center-services
- CMS Place Of Service Code Sets: https://www.cms.gov/medicare/coding-billing/place-of-service-codes/code-sets
- CDC Outpatient Antibiotic Prescribing And Use: https://www.cdc.gov/antibiotic-use/hcp/clinical-care/index.html
- CDC Sepsis: https://www.cdc.gov/sepsis/
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `retailclinic.visit_intake_scope_packet` (50/50): Prepare retail-clinic intake packets with visit type, place-of-service, patient consent, privacy boundary, and receipt.
- `retailclinic.point_of_care_test_order_result_packet` (49/50): Validate retail-clinic point-of-care test orders and results with test/source scope, patient message boundary, and receipt.
- `retailclinic.medication_history_reconciliation_packet` (50/50): Reconcile medication history in retail clinics with label, vocabulary, patient-reported changes, and reviewer receipt.
- `retailclinic.vaccine_screening_vis_consent_packet` (49/50): Prepare retail-clinic vaccine screening with contraindication caveat, VIS delivery, consent, adverse-event context, and receipt.
- `retailclinic.antibiotic_stewardship_packet` (50/50): Route retail-clinic antibiotic stewardship packets with diagnosis, symptom duration, drug label, watchful-waiting caveat, and reviewer receipt.
- `retailclinic.strep_flu_covid_respiratory_protocol_packet` (49/50): Route respiratory protocol packets with symptom/test source, medication context, red-flag caveat, and review receipt.
- `retailclinic.minor_injury_medication_packet` (48/50): Prepare minor-injury medication packets with injury scope, OTC/Rx label context, contraindication caveat, and receipt.
- `urgentcare.triage_acuity_red_flag_packet` (50/50): Route urgent-care red-flag triage with acuity, symptoms, escalation caveat, privacy boundary, and receipt.
- `urgentcare.sepsis_warning_escalation_packet` (50/50): Route possible sepsis warning escalation with symptom/vital source, medication exposure, severity, and clinician receipt.
- `urgentcare.medication_allergy_interaction_packet` (50/50): Route urgent-care medication/allergy/interaction packets with drug label, allergy history, reaction severity, and reviewer receipt.
- `urgentcare.short_course_prescription_review_packet` (49/50): Review urgent-care short-course prescriptions with indication, dose/duration, label, stewardship, medication-error caveat, and receipt.
- `urgentcare.discharge_medication_instruction_packet` (48/50): Prepare urgent-care discharge medication instructions with education source, authorized recipient, no-sensitive-content boundary, and receipt.
- `urgentcare.followup_referral_handoff_packet` (49/50): Route urgent-care follow-up referral handoffs with diagnosis, medication, provider, patient-message boundary, and receipt.
- `walkinclinic.pediatric_medication_dosing_packet` (50/50): Route pediatric medication dosing packets with age/weight, label source, caregiver consent, and clinician review receipt.
- `walkinclinic.pregnancy_lactation_medication_caution_packet` (50/50): Route pregnancy/lactation medication caution packets with patient-stated status, drug label, counseling boundary, and reviewer receipt.
- `retailpharmacyclinic.pharmacist_prescriber_collaboration_packet` (49/50): Coordinate pharmacist/prescriber collaboration with medication vocabulary, recommendation, handoff, privacy boundary, and receipt.
- `urgentcarebenefits.urgent_care_coverage_packet` (49/50): Prepare urgent-care coverage packets with service/place-of-service scope, payer status, prior-authorization caveat, and receipt.
- `urgentcarebenefits.fqhc_retail_clinic_coverage_packet` (48/50): Prepare FQHC/retail-clinic coverage packets with service source, setting caveat, payer decision, appeal boundary, and receipt.
- `urgentcareauth.point_of_care_medication_prior_authorization_packet` (49/50): Prepare point-of-care medication prior-authorization packets with drug, diagnosis, urgent-care visit evidence, payer status, and receipt.
- `urgentcareauth.referral_imaging_lab_authorization_packet` (48/50): Prepare urgent-care referral/imaging/lab authorization packets with service, medical necessity, payer, appeal caveat, and receipt.
- `urgentcareadverseevent.medication_reaction_report_packet` (50/50): Route urgent-care medication reaction reports with exposure, reaction, severity, FDA reporting context, and reviewer receipt.
- `urgentcareadverseevent.vaccine_adverse_event_packet` (50/50): Route urgent-care vaccine adverse-event packets with vaccine, VIS status, severity, VAERS context, and clinician review receipt.
- `urgentcaremessaging.after_visit_summary_message_packet` (48/50): Prepare urgent-care after-visit messages with education source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `urgentcaremessaging.test_result_followup_message_packet` (48/50): Prepare urgent-care test-result follow-up messages with result source, authorized recipient, privacy boundary, opt-out, and receipt.
- `urgentcarerecall.clinic_dispensed_medication_recall_packet` (50/50): Prepare clinic-dispensed medication recall notices with FDA source, product/fill match, authorized recipient, pharmacist review, and receipt.

## Highest-Fit Candidates

- `retailclinic.antibiotic_stewardship_packet` - Retail Clinic Antibiotic Stewardship Packet
- `retailclinic.medication_history_reconciliation_packet` - Retail Clinic Medication History Reconciliation Packet
- `retailclinic.visit_intake_scope_packet` - Retail Clinic Visit Intake Scope Packet
- `urgentcare.medication_allergy_interaction_packet` - Urgent Care Medication Allergy Interaction Packet
- `urgentcare.sepsis_warning_escalation_packet` - Urgent Care Sepsis Warning Escalation Packet
- `urgentcare.triage_acuity_red_flag_packet` - Urgent Care Triage Acuity Red Flag Packet
- `urgentcareadverseevent.medication_reaction_report_packet` - Urgent Care Medication Reaction Report Packet
- `urgentcareadverseevent.vaccine_adverse_event_packet` - Urgent Care Vaccine Adverse Event Packet
- `urgentcarerecall.clinic_dispensed_medication_recall_packet` - Clinic Dispensed Medication Recall Packet
- `walkinclinic.pediatric_medication_dosing_packet` - Walk-In Clinic Pediatric Medication Dosing Packet
- `walkinclinic.pregnancy_lactation_medication_caution_packet` - Walk-In Clinic Pregnancy Lactation Medication Caution Packet
- `retailclinic.point_of_care_test_order_result_packet` - Retail Clinic Point Of Care Test Order Result Packet

## Teleon Takeaways

- Retail-clinic workflows need visit, place-of-service, test, medication,
  vaccine, VIS, consent, stewardship, and reviewer receipts.
- Urgent-care workflows need acuity, red-flag, sepsis-warning, allergy,
  interaction, prescription, discharge, referral, and escalation receipts.
- Walk-in clinic medication workflows need pediatric, pregnancy/lactation,
  label, vocabulary, caregiver, pharmacist, prescriber, and handoff receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, service, evidence, appeal, FDA/VAERS source, authorized-recipient,
  opt-out, product match, and reviewer receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, CDC, VAERS, FDA, DailyMed,
  RxNorm, MedLinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, retail clinic, urgent-care clinic, EHR,
  e-prescribing network, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any retail-clinic, urgent-care,
  benefit, authorization, adverse-event, messaging, recall, or production care
  integration is configured or healthy.
