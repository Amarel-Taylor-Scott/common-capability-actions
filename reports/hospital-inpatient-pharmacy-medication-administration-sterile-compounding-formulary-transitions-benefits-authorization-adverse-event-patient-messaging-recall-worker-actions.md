# Hospital Inpatient Pharmacy, Medication Administration, Sterile Compounding, Formulary, Transitions, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 141 completed: `2026-06-10T14:09:55Z`

This slice adds inpatient admission, transfer, discharge, renal-dose, and
therapeutic-drug-monitoring workflows; medication administration barcode
exceptions, high-alert double checks, missed-dose variances, PRN effectiveness
documentation, smart-pump library guardrails, and infusion rate/dose
exceptions; sterile-compounding USP 797 batch records, beyond-use date
assignment, environmental monitoring excursions, hazardous-drug handling, and
aseptic-technique observations; hospital nonformulary requests, therapeutic
interchanges, drug-shortage substitutions, inpatient drug coverage,
authorization, medication-administration adverse events, discharge medication
messages, bedside drug/device recalls, and DSCSA lot/product verification.

## Sources

- Medicare Inpatient Hospital Care: https://www.medicare.gov/coverage/inpatient-hospital-care
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Care Coordination: https://www.ahrq.gov/ncepcr/care/coordination.html
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- The Joint Commission National Patient Safety Goals: https://www.jointcommission.org/standards/national-patient-safety-goals/
- ISMP High-Alert Medications In Acute Care Settings: https://home.ecri.org/blogs/ismp-resources/high-alert-medications-in-acute-care-settings
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- CDC Core Elements Of Hospital Antibiotic Stewardship Programs: https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA National Drug Code Directory: https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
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

- `inpatientpharmacy.admission_medication_reconciliation_packet` (50/50): Prepare inpatient admission medication reconciliation with source scope, home-medication uncertainty flags, inpatient order handoff, and pharmacist review receipt.
- `inpatientpharmacy.transfer_medication_handoff_packet` (49/50): Route inpatient transfer medication handoffs with unit/source scope, active orders, held medications, receiving-team owner, and receipt.
- `inpatientpharmacy.discharge_medication_reconciliation_packet` (50/50): Prepare inpatient discharge medication reconciliation with continued/stopped/new medication scope, instructions, follow-up owner, and receipt.
- `inpatientpharmacy.renal_dose_review_packet` (50/50): Review inpatient renal dose packets with product/source scope, renal-function evidence, dose-change caveat, prescriber/pharmacist review, and receipt.
- `inpatientpharmacy.therapeutic_drug_monitoring_followup_packet` (50/50): Coordinate therapeutic-drug-monitoring follow-up with product/source scope, level timing, toxicity caveat, lab owner, and receipt.
- `medicationadministration.barcode_admin_exception_packet` (50/50): Route barcode medication administration exceptions with MAR/source scope, patient-medication mismatch caveat, override reason, and review receipt.
- `medicationadministration.high_alert_double_check_packet` (50/50): Prepare high-alert double-check packets with product/source scope, dose/route/patient checks, independent verifier, and receipt.
- `medicationadministration.missed_dose_variance_packet` (49/50): Route missed-dose variance packets with MAR/source scope, reason, clinical-impact caveat, nurse/pharmacist review, and receipt.
- `medicationadministration.prn_indication_effectiveness_packet` (48/50): Validate PRN medication administration with indication/source scope, effectiveness documentation, repeat-dose caveat, and receipt.
- `smartpump.infusion_library_guardrail_packet` (49/50): Validate smart-pump guardrail packets with drug-library/source scope, dose-range caveat, pump profile, reviewer, and receipt.
- `smartpump.infusion_rate_dose_exception_packet` (50/50): Route infusion rate/dose exceptions with product/source scope, pump alert, clinical override reason, independent review, and receipt.
- `sterilecompounding.usp797_batch_record_packet` (50/50): Prepare USP 797 sterile-compounding batch records with preparation/source scope, personnel, lot, environment, and pharmacist verification receipt.
- `sterilecompounding.beyond_use_date_assignment_packet` (49/50): Validate sterile-compounding beyond-use dates with preparation/source scope, storage condition, stability caveat, pharmacist review, and receipt.
- `sterilecompounding.environmental_monitoring_excursion_packet` (49/50): Route sterile-compounding environmental excursions with room/source scope, excursion evidence, quarantine decision, owner, and receipt.
- `sterilecompounding.hazardous_drug_handling_packet` (50/50): Prepare hazardous-drug handling packets with drug/source scope, containment and PPE caveats, exposure boundary, reviewer, and receipt.
- `ivroom.aseptic_technique_observation_packet` (48/50): Route aseptic-technique observations with personnel/source scope, observation finding, retraining owner, and receipt.
- `hospitalformulary.nonformulary_request_packet` (49/50): Prepare hospital nonformulary requests with medication/source scope, indication, formulary alternatives, payer caveat, and receipt.
- `hospitalformulary.therapeutic_interchange_packet` (49/50): Route hospital therapeutic interchange packets with product/source scope, equivalence caveat, contraindication screen, and pharmacist review receipt.
- `hospitalformulary.drug_shortage_substitution_packet` (50/50): Coordinate inpatient drug-shortage substitutions with shortage/source scope, alternative, affected patients, communication owner, and receipt.
- `inpatientbenefits.inpatient_drug_coverage_packet` (48/50): Prepare inpatient drug coverage packets with benefit/source scope, inpatient versus outpatient caveat, cost/appeal boundary, and receipt.
- `inpatientauth.specialty_inpatient_medication_authorization_packet` (48/50): Prepare specialty inpatient medication authorization packets with drug/source scope, indication evidence, payer caveat, pharmacist review, and receipt.
- `inpatientadverseevent.medication_administration_event_packet` (50/50): Route inpatient medication administration events with MAR/source scope, product, severity, disclosure boundary, FDA context, and review receipt.
- `inpatientmessaging.discharge_medication_instruction_packet` (49/50): Prepare discharge medication instruction messages with medication-change/source scope, authorized recipient, no-sensitive-content rule, opt-out, and receipt.
- `inpatientrecall.bedside_medication_device_recall_notice_packet` (50/50): Prepare bedside medication/device recall notices with product/device source scope, inpatient exposure match, authorized message, opt-out, and receipt.
- `inpatienttrace.dscsa_lot_product_verification_packet` (49/50): Validate inpatient product traceability with DSCSA/source scope, NDC and lot evidence, quarantine decision, and receipt.

## Highest-Fit Candidates

- `hospitalformulary.drug_shortage_substitution_packet` - Hospital Drug Shortage Substitution Packet
- `inpatientadverseevent.medication_administration_event_packet` - Medication Administration Event Packet
- `inpatientpharmacy.admission_medication_reconciliation_packet` - Admission Medication Reconciliation Packet
- `inpatientpharmacy.discharge_medication_reconciliation_packet` - Inpatient Discharge Medication Reconciliation Packet
- `inpatientpharmacy.renal_dose_review_packet` - Inpatient Renal Dose Review Packet
- `inpatientpharmacy.therapeutic_drug_monitoring_followup_packet` - Therapeutic Drug Monitoring Follow-Up Packet
- `inpatientrecall.bedside_medication_device_recall_notice_packet` - Bedside Medication Device Recall Notice Packet
- `medicationadministration.barcode_admin_exception_packet` - Barcode Medication Administration Exception Packet
- `medicationadministration.high_alert_double_check_packet` - High-Alert Double Check Packet
- `smartpump.infusion_rate_dose_exception_packet` - Smart Pump Infusion Rate Dose Exception Packet
- `sterilecompounding.hazardous_drug_handling_packet` - Hazardous Drug Handling Packet
- `sterilecompounding.usp797_batch_record_packet` - USP 797 Batch Record Packet

## Teleon Takeaways

- Inpatient pharmacy workflows need admission, transfer, discharge, active
  order, home medication, renal/lab, TDM, prescriber, pharmacist, and transition
  receipts.
- Medication administration workflows need MAR, barcode, high-alert,
  dose/route/time, independent verification, missed-dose, PRN effectiveness,
  pump-library, device, override, and reviewer receipts.
- Sterile compounding workflows need USP, preparation, lot, beyond-use date,
  environmental, quarantine, hazardous-drug, containment, PPE, personnel, and
  pharmacist-verification receipts.
- Formulary, benefit, authorization, adverse-event, message, recall, and DSCSA
  workflows need product, alternative, shortage, payer, evidence, FDA source,
  lot, exposure-match, authorized-recipient, opt-out, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, AHRQ, Joint Commission, ISMP/ECRI,
  USP, FDA, CDC/NIOSH, DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS,
  Twilio, cloud resource, paid API, secret, browser, container, inpatient EHR,
  hospital pharmacy system, MAR/eMAR system, smart pump, IV room system,
  compounding platform, dispensing cabinet, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any hospital inpatient pharmacy,
  medication administration, sterile compounding, formulary, transition,
  benefit, authorization, adverse-event, patient messaging, recall, or
  production care integration is configured or healthy.
