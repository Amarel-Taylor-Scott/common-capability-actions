# Dialysis Center Pharmacy, Renal Medications, Vascular Access Supplies, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 144 completed: `2026-06-10T14:34:14Z`

This slice adds dialysis treatment medication reconciliation, hemodialysis
medication timing, missed-treatment medication risk, intradialytic heparin
review, hypotension medication review, dialysate potassium/calcium order
validation, dialyzer handling, AV fistula/graft infection routing, catheter
lock solution validation, central-line catheter care, peritoneal dialysis
solution orders, peritonitis antibiotics, PD exit-site medication, ESA
hemoglobin monitoring, iron protocols, phosphate-binder meal timing,
cinacalcet calcium monitoring, hyperkalemia action packets, renal dose
adjustments, ESRD coverage, home dialysis supply authorization, missed-treatment
outreach, access infection warnings, dialysis medication events, and dialysis
drug/device/supply recall notices.

## Sources

- Medicare Dialysis Services And Supplies: https://www.medicare.gov/coverage/dialysis-services-supplies
- Medicare End-Stage Renal Disease: https://www.medicare.gov/basics/end-stage-renal-disease
- CMS ESRD Conditions For Coverage: https://www.cms.gov/medicare/provider-enrollment-and-certification/certificationandcomplianc/esrd
- CDC Dialysis Safety: https://www.cdc.gov/dialysis-safety/
- NIDDK Hemodialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis
- NIDDK Peritoneal Dialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis
- NIDDK Anemia In Chronic Kidney Disease: https://www.niddk.nih.gov/health-information/kidney-disease/anemia
- NIDDK Mineral And Bone Disorder In Chronic Kidney Disease: https://www.niddk.nih.gov/health-information/kidney-disease/mineral-bone-disorder
- NIDDK Kidney Failure: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- MedlinePlus Dialysis: https://medlineplus.gov/dialysis.html
- MedlinePlus Kidney Failure: https://medlineplus.gov/kidneyfailure.html
- MedlinePlus Lab Tests: https://medlineplus.gov/lab-tests/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `dialysiscenter.treatment_medication_reconciliation_packet` (50/50): Prepare dialysis treatment medication reconciliation with treatment/source scope, home and dialysis-administered medications, timing caveat, and pharmacist review receipt.
- `dialysiscenter.hemodialysis_schedule_medication_timing_packet` (49/50): Coordinate medication timing around hemodialysis with medication/source scope, treatment-day caveat, dialyzability note, and receipt.
- `dialysiscenter.missed_treatment_medication_risk_packet` (49/50): Route missed dialysis treatment medication-risk packets with source scope, fluid/electrolyte medication caveat, outreach owner, and receipt.
- `hemodialysis.intradialytic_heparin_review_packet` (50/50): Review intradialytic heparin with treatment/source scope, access bleeding and clotting caveats, protocol owner, and receipt.
- `hemodialysis.hypotension_medication_adjustment_packet` (49/50): Route intradialytic hypotension medication reviews with treatment/source scope, blood-pressure medication caveat, clinician/pharmacist review, and receipt.
- `dialysate.potassium_calcium_order_packet` (50/50): Validate dialysate potassium/calcium orders with lab/source scope, prescription change caveat, nephrology review, and receipt.
- `hemodialysis.dialyzer_reuse_or_single_use_packet` (48/50): Track dialyzer reuse or single-use decisions with device/source scope, facility policy, patient match, and receipt.
- `vascularaccess.av_fistula_graft_infection_packet` (50/50): Route AV fistula/graft infection packets with access/source scope, symptom severity, antibiotic handoff, and clinician review receipt.
- `vascularaccess.catheter_lock_solution_packet` (49/50): Validate dialysis catheter lock solution packets with product/source scope, concentration, dwell time, access type, and receipt.
- `dialysisaccess.central_line_catheter_care_packet` (49/50): Track dialysis central-line catheter care with access/source scope, dressing/supply lot, infection caveat, and receipt.
- `peritonealdialysis.solution_order_packet` (49/50): Coordinate peritoneal dialysis solution orders with solution/source scope, concentration, dwell schedule, supply owner, and receipt.
- `peritonealdialysis.peritonitis_antibiotic_packet` (50/50): Route PD peritonitis antibiotic packets with symptom/source scope, culture or effluent caveat, medication route, and review receipt.
- `peritonealdialysis.exit_site_medication_packet` (49/50): Prepare PD exit-site medication packets with access/source scope, infection signs, topical/systemic medication caveat, and receipt.
- `renalmedication.esa_hemoglobin_monitoring_packet` (50/50): Coordinate ESA hemoglobin monitoring with medication/source scope, lab timing, hold/escalation caveat, and pharmacist/nephrology receipt.
- `renalmedication.iron_supplement_protocol_packet` (49/50): Coordinate dialysis iron protocol packets with product/source scope, iron-lab evidence, infusion or oral route, and receipt.
- `phosphatebinder.sevelamer_meal_timing_packet` (48/50): Prepare phosphate-binder meal-timing messages with medication/source scope, meal schedule caveat, authorized recipient, opt-out, and receipt.
- `renalmedication.cinacalcet_calcium_monitoring_packet` (49/50): Coordinate cinacalcet calcium monitoring with product/source scope, calcium lab timing, symptom caveat, and receipt.
- `renalmedication.hyperkalemia_action_packet` (50/50): Route dialysis hyperkalemia action packets with potassium/source scope, medication and dialysate caveats, urgency boundary, and receipt.
- `renalmedication.renal_dose_adjustment_packet` (50/50): Review renal dose adjustments with medication/source scope, residual kidney function caveat, dialysis modality, and pharmacist receipt.
- `dialysisbenefits.esrd_dialysis_service_coverage_packet` (48/50): Prepare ESRD dialysis coverage packets with service/source scope, medication benefit caveat, payer status, and receipt.
- `dialysisauth.home_dialysis_supply_authorization_packet` (48/50): Prepare home dialysis supply authorization packets with supply/source scope, modality, medical-necessity evidence, payer caveat, and receipt.
- `dialysismessaging.missed_treatment_outreach_packet` (48/50): Prepare missed dialysis treatment outreach with treatment/source scope, urgency caveat, authorized recipient, opt-out, and receipt.
- `dialysismessaging.access_infection_warning_packet` (49/50): Prepare dialysis access infection warning messages with access/source scope, symptom caveat, return/escalation boundary, recipient, and receipt.
- `dialysisadverseevent.dialysis_medication_event_packet` (50/50): Route dialysis medication adverse events with product/source scope, treatment context, severity, FDA context, and review receipt.
- `dialysisrecall.dialysis_drug_device_supply_recall_notice_packet` (50/50): Prepare dialysis drug/device/supply recall notices with product or device source scope, treatment exposure match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `dialysate.potassium_calcium_order_packet` - Dialysate Potassium Calcium Order Packet
- `dialysisadverseevent.dialysis_medication_event_packet` - Dialysis Medication Event Packet
- `dialysiscenter.treatment_medication_reconciliation_packet` - Dialysis Treatment Medication Reconciliation Packet
- `dialysisrecall.dialysis_drug_device_supply_recall_notice_packet` - Dialysis Drug Device Supply Recall Notice Packet
- `hemodialysis.intradialytic_heparin_review_packet` - Intradialytic Heparin Review Packet
- `peritonealdialysis.peritonitis_antibiotic_packet` - Peritoneal Dialysis Peritonitis Antibiotic Packet
- `renalmedication.esa_hemoglobin_monitoring_packet` - ESA Hemoglobin Monitoring Packet
- `renalmedication.hyperkalemia_action_packet` - Dialysis Hyperkalemia Action Packet
- `renalmedication.renal_dose_adjustment_packet` - Dialysis Renal Dose Adjustment Packet
- `vascularaccess.av_fistula_graft_infection_packet` - AV Fistula Graft Infection Packet
- `dialysisaccess.central_line_catheter_care_packet` - Dialysis Central Line Catheter Care Packet
- `dialysiscenter.hemodialysis_schedule_medication_timing_packet` - Hemodialysis Schedule Medication Timing Packet

## Teleon Takeaways

- Dialysis medication workflows need treatment, modality, schedule,
  dialyzability, lab, dialysate, heparin, hypotension, and clinician/pharmacist
  review receipts.
- Access and PD workflows need access type, catheter, fistula/graft, infection,
  lock solution, solution concentration, dwell schedule, product, lot, and
  antibiotic receipts.
- Renal medication workflows need ESA, iron, phosphate binder, cinacalcet,
  potassium, renal dosing, dialysis modality, lab timing, urgency, and review
  receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  ESRD service, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, CDC, NIDDK, MedlinePlus,
  DailyMed, RxNorm, FDA, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, dialysis EHR, dialysis machine, water system,
  vascular access system, pharmacy system, payer portal, authorization platform,
  messaging platform, or production care system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any dialysis center pharmacy, renal
  medication, vascular access supply, benefit, authorization, adverse-event,
  patient messaging, recall, or production care integration is configured or
  healthy.
