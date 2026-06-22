# Hospital Pharmacy, Emergency Department Pharmacy, Perioperative Pharmacy, Medication Reconciliation, Dispensing, Benefits, Authorization, And Recall Worker Actions

Batch 115 completed: `2026-06-10T10:39:49Z`

This slice adds hospital admission medication histories, antimicrobial
stewardship review, renal-dose adjustment, therapeutic drug monitoring,
high-alert order verification, inpatient drug-shortage substitution, ED
emergency medication orders, sepsis antibiotic timing, overdose reversal
medication, EMTALA transfer medication handoff, preoperative anticoagulant
holds, surgical antibiotic prophylaxis, anesthesia medication reconciliation,
postoperative pain transition, admission/transfer/discharge medication
reconciliation, best possible medication history, inpatient unit-dose profile
dispensing, ADC override review, inpatient IV batch preparation, inpatient Part
A drug coverage, outpatient Part B drug coverage, inpatient nonformulary
exception, and inpatient medication recall sweeps.

## Sources

- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Core Elements Of Hospital Antibiotic Stewardship Programs: https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html
- CDC Sepsis Clinical Care: https://www.cdc.gov/sepsis/hcp/clinical-care/index.html
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CMS Emergency Medical Treatment And Labor Act: https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act
- Medicare Inpatient Hospital Care: https://www.medicare.gov/coverage/inpatient-hospital-care
- Medicare Outpatient Hospital Services: https://www.medicare.gov/coverage/outpatient-hospital-services
- Medicare Surgery Coverage: https://www.medicare.gov/coverage/surgery
- Medicare Ambulatory Surgical Centers: https://www.medicare.gov/coverage/ambulatory-surgical-centers
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `hospitalpharmacy.admission_medication_history_packet` (50/50): Prepare hospital admission medication histories with source confidence, patient/caregiver inputs, normalized drug identity, and receipt.
- `hospitalpharmacy.antimicrobial_stewardship_review_packet` (50/50): Route antimicrobial stewardship reviews with indication/source scope, culture context, de-escalation caveat, and receipt.
- `hospitalpharmacy.renal_dose_adjustment_packet` (49/50): Prepare renal-dose adjustment packets with medication/source scope, renal-function caveat, pharmacist review, and receipt.
- `hospitalpharmacy.therapeutic_drug_monitoring_packet` (49/50): Track therapeutic drug monitoring with level/source scope, timing caveat, pharmacist review, and receipt.
- `hospitalpharmacy.high_alert_order_verification_packet` (50/50): Verify high-alert inpatient orders with medication/source scope, independent check status, escalation path, and receipt.
- `hospitalpharmacy.inpatient_drug_shortage_substitution_packet` (49/50): Route inpatient shortage substitutions with product/source scope, alternative caveat, prescriber/pharmacist review, and receipt.
- `edpharmacy.emergency_medication_order_packet` (50/50): Route emergency medication orders with encounter/source scope, time-critical caveat, pharmacist review, and receipt.
- `edpharmacy.sepsis_antibiotic_time_critical_packet` (50/50): Coordinate sepsis antibiotic timing with source scope, antimicrobial choice caveat, stewardship follow-up, and receipt.
- `edpharmacy.overdose_reversal_medication_packet` (50/50): Route overdose reversal medication packets with substance/source context, urgent caveat, administration record, and receipt.
- `edpharmacy.emtala_transfer_medication_packet` (49/50): Prepare transfer medication packets with ED transfer source, active meds, last-dose timing, receiving-facility handoff, and receipt.
- `perioperativepharmacy.preop_anticoagulant_hold_packet` (50/50): Route preop anticoagulant hold packets with procedure/source scope, medication caveat, prescriber/surgeon review, and receipt.
- `perioperativepharmacy.surgical_antibiotic_prophylaxis_packet` (49/50): Prepare surgical antibiotic prophylaxis packets with procedure/source scope, timing caveat, stewardship review, and receipt.
- `perioperativepharmacy.anesthesia_medication_reconciliation_packet` (49/50): Reconcile anesthesia medication context with home meds, perioperative meds, allergy/source scope, and receipt.
- `perioperativepharmacy.postop_pain_transition_packet` (49/50): Prepare postop pain transition packets with discharge medication scope, controlled-substance caveat, taper/follow-up owner, and receipt.
- `medreconciliation.admission_med_rec_packet` (50/50): Reconcile admission medications with external history, current orders, normalized identity, discrepancy owner, and receipt.
- `medreconciliation.transfer_med_rec_packet` (49/50): Reconcile transfer medications with sending/receiving unit scopes, active orders, last-dose timing, and receipt.
- `medreconciliation.discharge_med_rec_packet` (50/50): Prepare discharge med-rec packets with stop/start/change list, counseling caveat, benefit follow-up, and receipt.
- `medreconciliation.best_possible_medication_history_packet` (49/50): Assemble best possible medication histories with source confidence, patient/caregiver/pharmacy inputs, and receipt.
- `inpatientdispensing.unit_dose_profile_dispense_packet` (49/50): Coordinate inpatient unit-dose profile dispensing with order/source scope, patient-bin match, exception routing, and receipt.
- `inpatientdispensing.adc_override_review_packet` (50/50): Review automated dispensing cabinet overrides with medication/source scope, override reason, pharmacist review, and receipt.
- `inpatientdispensing.iv_batch_preparation_packet` (49/50): Track inpatient IV batch preparation with order/source scope, preparation/release boundary, and receipt.
- `hospitalbenefits.inpatient_part_a_drug_coverage_packet` (48/50): Summarize inpatient Part A drug coverage context with admission/source scope, payer caveat, and receipt.
- `hospitalbenefits.outpatient_part_b_drug_coverage_packet` (48/50): Prepare outpatient hospital drug coverage packets with site-of-care/source scope, Part B/Part D caveat, and receipt.
- `hospitalauth.nonformulary_inpatient_exception_packet` (49/50): Prepare inpatient nonformulary exception packets with medication/source scope, clinical evidence, formulary caveat, and receipt.
- `hospitalrecall.inpatient_medication_recall_sweep_packet` (50/50): Run inpatient medication recall sweeps with product/source scope, affected patient/inventory match, pharmacist review, and receipt.

## Highest-Fit Candidates

- `edpharmacy.emergency_medication_order_packet` - Emergency Medication Order Packet
- `edpharmacy.overdose_reversal_medication_packet` - Overdose Reversal Medication Packet
- `edpharmacy.sepsis_antibiotic_time_critical_packet` - Sepsis Antibiotic Time-Critical Packet
- `hospitalpharmacy.admission_medication_history_packet` - Hospital Admission Medication History Packet
- `hospitalpharmacy.antimicrobial_stewardship_review_packet` - Hospital Antimicrobial Stewardship Review Packet
- `hospitalpharmacy.high_alert_order_verification_packet` - Hospital High-Alert Order Verification Packet
- `hospitalrecall.inpatient_medication_recall_sweep_packet` - Inpatient Medication Recall Sweep Packet
- `inpatientdispensing.adc_override_review_packet` - Automated Dispensing Cabinet Override Review Packet
- `medreconciliation.admission_med_rec_packet` - Admission Medication Reconciliation Packet
- `medreconciliation.discharge_med_rec_packet` - Discharge Medication Reconciliation Packet
- `perioperativepharmacy.preop_anticoagulant_hold_packet` - Preoperative Anticoagulant Hold Packet
- `edpharmacy.emtala_transfer_medication_packet` - EMTALA Transfer Medication Packet

## Teleon Takeaways

- Hospital pharmacy workflows need admission history, stewardship, renal dose,
  therapeutic monitoring, high-alert, shortage, pharmacist, and prescriber
  review receipts.
- ED pharmacy workflows need emergency, time-critical, overdose, EMTALA,
  transfer, last-dose, and handoff receipts.
- Perioperative workflows need procedure, anticoagulant, prophylaxis,
  anesthesia med-rec, pain transition, controlled-substance, surgeon/prescriber,
  and timing receipts.
- Medication reconciliation and dispensing workflows need source-confidence,
  normalized drug identity, discrepancy-owner, order, bin, ADC override, IV
  batch, custody, and reviewer receipts.
- Hospital benefits, authorization, and recall workflows need admission status,
  site of care, payer/source, drug/product, evidence, appeal, affected
  patient/inventory, authorized-recipient, opt-out, and message receipts.

## Honest Gaps

- No package was installed and no AHRQ, CDC, CMS, Medicare, Medicaid,
  HealthCare.gov, FDA, DailyMed, RxNorm, DEA, HHS, NIST, Twilio, cloud
  resource, paid API, secret, browser, container, hospital pharmacy system, ED
  system, surgery system, anesthesia system, eMAR, EHR, e-prescribing network,
  payer portal, authorization platform, dispensing cabinet, IV workflow system,
  inventory system, messaging platform, or production pharmacy system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any hospital, ED, perioperative,
  medication-reconciliation, dispensing, benefit, authorization, messaging,
  recall, or production care integration is configured or healthy.
