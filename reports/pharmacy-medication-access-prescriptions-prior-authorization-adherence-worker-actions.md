# Pharmacy, Medication Access, Prescriptions, Prior Authorization, And Adherence Worker Actions

Batch 102 completed: `2026-06-10T08:56:01Z`

This slice adds prescription intake, e-prescription patient matching, NDC/label
lookup, drug-utilization review handoff, allergy/contraindication handoff,
compounding boundary review, shortage substitution handoff, delivery temperature
chain, medication-guide counseling, reconciliation, medication therapy
management, safe disposal/take-back, MedWatch adverse-event routing, refill and
renewal requests, transfer requests, controlled-substance safety, generic
substitution, prior authorization requirements, documentation submission, denial
appeals, step-therapy exceptions, adherence refill reminders, missed-dose
follow-up, Part D formulary comparison, and medication-access assistance.

## Sources

- FDA Drugs: https://www.fda.gov/drugs
- Drugs@FDA: https://www.accessdata.fda.gov/scripts/cder/daf/
- FDA National Drug Code Directory: https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Disposal of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DEA Take Back Day: https://www.dea.gov/takebackday
- DEA Drug Scheduling: https://www.dea.gov/drug-information/drug-scheduling
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal an Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HRSA 340B Drug Pricing Program: https://www.hrsa.gov/opa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `pharmacy.prescription_intake_validation_packet` (50/50): Validate prescription intake with patient, prescriber, drug label source, quantity/directions scope, privacy boundary, and receipt.
- `pharmacy.e_prescription_patient_match_packet` (49/50): Match e-prescriptions to patients with normalized medication, identity confidence, mismatch caveat, and security receipt.
- `pharmacy.ndc_label_lookup_packet` (49/50): Resolve NDC and label data with product source, RxNorm normalization, label caveat, and lookup receipt.
- `pharmacy.drug_utilization_review_handoff_packet` (50/50): Prepare drug-utilization review handoffs with duplicate therapy, interaction/allergy flags, pharmacist owner, and receipt.
- `pharmacy.allergy_contraindication_handoff_packet` (50/50): Route allergy and contraindication concerns with label/source, patient history caveat, pharmacist review, and receipt.
- `pharmacy.compounding_boundary_packet` (49/50): Review compounding requests with formulation scope, source caveat, patient-specific order, pharmacist review, and receipt.
- `pharmacy.drug_shortage_substitution_handoff_packet` (50/50): Route shortage substitution questions with FDA shortage source, alternative caveat, prescriber/pharmacist owner, and receipt.
- `pharmacy.delivery_temperature_chain_packet` (48/50): Track medication delivery with storage caveat, temperature-sensitive flag, delivery handoff, privacy scope, and receipt.
- `medication.medication_guide_counseling_packet` (50/50): Prepare medication-guide counseling with FDA guide source, patient questions, message consent, pharmacist review, and receipt.
- `medication.reconciliation_source_packet` (50/50): Reconcile medication lists with source handles, patient-reported caveat, label lookup, duplicate flags, and receipt.
- `medication.therapy_management_followup_packet` (49/50): Coordinate medication therapy management follow-ups with eligible-plan caveat, pharmacist owner, action items, and receipt.
- `medication.safe_disposal_takeback_packet` (49/50): Route unused-medication disposal with FDA instructions, take-back location/event source, controlled-risk caveat, and receipt.
- `medication.adverse_event_medwatch_packet` (50/50): Prepare adverse-event reporting packets with event facts, product source, patient privacy scope, reporter role, and receipt.
- `prescription.refill_renewal_request_packet` (49/50): Route refill or renewal requests with medication, remaining supply, prescriber contact, message consent, and receipt.
- `prescription.transfer_request_packet` (49/50): Manage prescription transfers with receiving pharmacy, medication identity, consent, transfer boundary, and receipt.
- `prescription.controlled_substance_safety_packet` (50/50): Escalate controlled-substance prescription concerns with schedule source, overdose-risk caveat, pharmacist review, and receipt.
- `prescription.generic_substitution_review_packet` (49/50): Review generic substitution with FDA approval source, label comparison, payer/formulary caveat, and pharmacist receipt.
- `priorauth.coverage_requirement_packet` (50/50): Prepare prior-authorization requirement packets with payer, drug, coverage rule source, deadline, and receipt.
- `priorauth.documentation_submission_packet` (50/50): Assemble prior-auth submissions with documentation checklist, consent, minimum-necessary scope, submission status, and receipt.
- `priorauth.denial_appeal_packet` (49/50): Prepare denial-appeal packets with denial reason, appeal deadline, supporting documents, privacy scope, and receipt.
- `priorauth.step_therapy_exception_packet` (49/50): Review step-therapy exception requests with prior therapies, medication source, coverage caveat, prescriber owner, and receipt.
- `adherence.refill_reminder_packet` (49/50): Send refill reminders with medication class boundary, remaining supply, consent, no-sensitive-message rule, and receipt.
- `adherence.missed_dose_followup_packet` (49/50): Route missed-dose follow-ups with drug-information source, non-clinical caveat, pharmacist/prescriber escalation, and receipt.
- `formulary.part_d_coverage_compare_packet` (49/50): Compare Part D medication coverage with plan/source caveat, Extra Help context, drug identity, and receipt.
- `drugaccess.extra_help_patient_assistance_packet` (49/50): Route medication-access assistance with Extra Help/Medicaid/340B source, income caveat, document scope, and receipt.

## Highest-Fit Candidates

- `medication.adverse_event_medwatch_packet` - Medication Adverse Event MedWatch Packet
- `medication.medication_guide_counseling_packet` - Medication Guide Counseling Packet
- `medication.reconciliation_source_packet` - Medication Reconciliation Source Packet
- `pharmacy.allergy_contraindication_handoff_packet` - Pharmacy Allergy Contraindication Handoff Packet
- `pharmacy.drug_shortage_substitution_handoff_packet` - Drug Shortage Substitution Handoff Packet
- `pharmacy.drug_utilization_review_handoff_packet` - Pharmacy Drug Utilization Review Handoff Packet
- `pharmacy.prescription_intake_validation_packet` - Pharmacy Prescription Intake Validation Packet
- `prescription.controlled_substance_safety_packet` - Controlled Substance Prescription Safety Packet
- `priorauth.coverage_requirement_packet` - Prior Authorization Coverage Requirement Packet
- `priorauth.documentation_submission_packet` - Prior Authorization Documentation Submission Packet
- `adherence.missed_dose_followup_packet` - Medication Adherence Missed Dose Follow-Up Packet
- `adherence.refill_reminder_packet` - Medication Adherence Refill Reminder Packet

## Teleon Takeaways

- Pharmacy workflows need prescription, patient identity, NDC, label, RxNorm,
  pharmacist-review, privacy, and safety receipts.
- Medication-access workflows need coverage, prior-auth, appeal, Part D,
  Medicaid, 340B, Extra Help, document-scope, and payer-source receipts.
- Prescription workflows need refill, renewal, transfer, controlled-substance,
  generic substitution, prescriber/pharmacist owner, and authorization receipts.
- Adherence workflows need opt-in messaging, no-sensitive-content boundaries,
  missed-dose caveats, escalation owner, and source-backed follow-up receipts.

## Honest Gaps

- No package was installed and no FDA, DailyMed, NLM, MedlinePlus, DEA, CDC,
  Medicare, Medicaid, HealthCare.gov, HRSA, HHS, NIST, Twilio, cloud resource,
  paid API, secret, browser, container, pharmacy management system,
  e-prescribing network, claims switch, payer portal, EHR, drug inventory
  system, messaging system, or production medication-access system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any pharmacy, prescription, prior-auth,
  payer, formulary, adherence, drug-label, shortage, inventory, messaging, or
  production medication-access integration is configured or healthy.
