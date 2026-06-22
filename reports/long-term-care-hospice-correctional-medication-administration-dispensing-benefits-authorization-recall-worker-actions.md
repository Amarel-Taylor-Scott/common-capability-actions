# Long-Term Care Pharmacy, Hospice Pharmacy, Correctional Pharmacy, Medication Administration, Dispensing, Benefits, Authorization, And Recall Worker Actions

Batch 114 completed: `2026-06-10T10:32:58Z`

This slice adds LTC medication regimen review, consultant pharmacist monthly
review, psychotropic medication review, controlled-substance shift count,
emergency-kit restock, hospice comfort kits, hospice opioid/bowel monitoring,
hospice deprescribing, after-hours STAT delivery, correctional medication
continuity, keep-on-person medication, directly observed therapy, release
bridge medications, MAR transcription verification, missed-dose exceptions,
high-alert double checks, insulin sliding-scale administration, unit-dose cart
fill, controlled-substance perpetual inventory, expiration/lot/recall sweeps,
DSCSA traceability, SNF Part A pharmacy coverage, hospice medication coverage,
nonformulary exception appeals, and facility resident recall notices.

## Sources

- CMS Nursing Homes: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes
- Medicare Skilled Nursing Facility Care: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- Medicare Hospice Care: https://www.medicare.gov/coverage/hospice-care
- CMS Hospice: https://www.cms.gov/medicare/payment/fee-for-service-providers/hospice
- Medicaid Long-Term Services And Supports: https://www.medicaid.gov/medicaid/long-term-services-supports
- Federal Bureau Of Prisons Health Care: https://www.bop.gov/inmates/custody_and_care/health_care.jsp
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `ltcpharmacy.medication_regimen_review_packet` (50/50): Prepare long-term-care medication regimen reviews with resident profile, drug/source scope, pharmacist findings, and receipt.
- `ltcpharmacy.consultant_pharmacist_monthly_review_packet` (49/50): Coordinate monthly consultant pharmacist review packets with facility/resident scope, findings, follow-up owners, and receipt.
- `ltcpharmacy.antipsychotic_psychotropic_review_packet` (50/50): Route psychotropic medication reviews with indication/source scope, monitoring caveat, prescriber review, and receipt.
- `ltcpharmacy.controlled_substance_shift_count_packet` (50/50): Track controlled-substance shift counts with inventory/source scope, discrepancy routing, witness status, and receipt.
- `ltcpharmacy.emergency_kit_restock_packet` (48/50): Coordinate emergency-kit restock with medication/source scope, controlled-substance boundary, custody, and receipt.
- `hospicepharmacy.comfort_kit_order_packet` (50/50): Prepare hospice comfort-kit order packets with plan-of-care/source scope, symptom intent, caregiver instructions, and receipt.
- `hospicepharmacy.opioid_bowel_regimen_monitor_packet` (49/50): Monitor hospice opioid and bowel-regimen packets with medication/source scope, symptom caveat, clinician review, and receipt.
- `hospicepharmacy.deprescribing_reconciliation_packet` (49/50): Route hospice deprescribing reconciliation with goals-of-care scope, medication list, prescriber review, and receipt.
- `hospicepharmacy.after_hours_stat_delivery_packet` (48/50): Coordinate after-hours hospice STAT delivery with order/source scope, authorized recipient, no-sensitive-content message, and receipt.
- `correctionalpharmacy.intake_medication_continuity_packet` (50/50): Prepare correctional intake medication continuity packets with medication/source scope, custody context, clinician review, and receipt.
- `correctionalpharmacy.keep_on_person_medication_packet` (49/50): Review keep-on-person medication requests with drug/source scope, safety/custody boundary, approval status, and receipt.
- `correctionalpharmacy.directly_observed_therapy_packet` (49/50): Coordinate directly observed therapy with medication/source scope, administration schedule, missed-dose routing, and receipt.
- `correctionalpharmacy.release_bridge_medication_packet` (49/50): Prepare release bridge medication packets with transition date, medication/source scope, coverage caveat, and receipt.
- `medadmin.mar_transcription_verification_packet` (50/50): Verify medication administration record transcription with order/source scope, normalized drug identity, reviewer, and receipt.
- `medadmin.missed_dose_exception_packet` (49/50): Route missed-dose exceptions with medication/source scope, reason, clinical caveat, follow-up owner, and receipt.
- `medadmin.high_alert_medication_double_check_packet` (50/50): Coordinate high-alert medication double checks with drug/source scope, independent check status, and receipt.
- `medadmin.insulin_sliding_scale_admin_packet` (49/50): Prepare insulin sliding-scale administration packets with order/source scope, measured value, caveat, and reviewer receipt.
- `dispensing.unit_dose_cart_fill_packet` (49/50): Coordinate unit-dose cart fills with medication/source scope, bin/resident match, exception routing, and receipt.
- `dispensing.controlled_substance_perpetual_inventory_packet` (50/50): Track controlled-substance perpetual inventory with product/source scope, custody, discrepancy routing, and receipt.
- `dispensing.expiration_lot_recall_sweep_packet` (50/50): Run expiration, lot, and recall sweeps with product/source scope, affected stock, quarantine decision, and receipt.
- `dispensing.dscsa_traceability_packet` (50/50): Prepare DSCSA traceability packets with product/source scope, transaction evidence, suspect-product caveat, and receipt.
- `ltcbenefits.snf_part_a_pharmacy_coverage_packet` (48/50): Summarize SNF pharmacy coverage context with stay/source scope, payer caveat, medication responsibility, and receipt.
- `ltcbenefits.hospice_medication_coverage_packet` (48/50): Prepare hospice medication coverage packets with terminal-condition relatedness, payer/source caveat, and receipt.
- `ltcauth.nonformulary_exception_appeal_packet` (49/50): Prepare LTC nonformulary exception appeals with medication/source scope, clinical evidence, payer caveat, and receipt.
- `ltcrecall.facility_resident_drug_recall_notice_packet` (50/50): Prepare facility resident drug recall notices with product/source scope, affected resident match, pharmacist review, and receipt.

## Highest-Fit Candidates

- `correctionalpharmacy.intake_medication_continuity_packet` - Correctional Intake Medication Continuity Packet
- `dispensing.controlled_substance_perpetual_inventory_packet` - Controlled Substance Perpetual Inventory Packet
- `dispensing.dscsa_traceability_packet` - DSCSA Traceability Packet
- `dispensing.expiration_lot_recall_sweep_packet` - Expiration Lot Recall Sweep Packet
- `hospicepharmacy.comfort_kit_order_packet` - Hospice Comfort Kit Order Packet
- `ltcpharmacy.antipsychotic_psychotropic_review_packet` - Antipsychotic Psychotropic Review Packet
- `ltcpharmacy.controlled_substance_shift_count_packet` - Controlled Substance Shift Count Packet
- `ltcpharmacy.medication_regimen_review_packet` - LTC Medication Regimen Review Packet
- `ltcrecall.facility_resident_drug_recall_notice_packet` - Facility Resident Drug Recall Notice Packet
- `medadmin.high_alert_medication_double_check_packet` - High-Alert Medication Double-Check Packet
- `medadmin.mar_transcription_verification_packet` - MAR Transcription Verification Packet
- `correctionalpharmacy.directly_observed_therapy_packet` - Correctional Directly Observed Therapy Packet

## Teleon Takeaways

- LTC pharmacy workflows need resident, facility, regimen, consultant review,
  psychotropic, controlled-substance, emergency-kit, and pharmacist receipts.
- Hospice pharmacy workflows need plan-of-care, symptom, opioid, bowel regimen,
  deprescribing, caregiver, after-hours delivery, and clinician receipts.
- Correctional pharmacy workflows need custody-context, medication continuity,
  keep-on-person, directly observed therapy, release transition, and clinician
  review receipts.
- Medication administration and dispensing workflows need order, MAR, dose,
  double-check, unit-dose, controlled-substance, lot, recall, DSCSA, custody,
  and reviewer receipts.
- Benefits, authorization, and recall workflows need payer/source, stay,
  hospice relatedness, formulary, appeal evidence, affected resident,
  authorized-recipient, opt-out, and message receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, Medicaid, BOP, DEA, FDA,
  DailyMed, RxNorm, CDC, HealthCare.gov, HHS, NIST, Twilio, cloud resource,
  paid API, secret, browser, container, LTC pharmacy system, hospice pharmacy
  system, correctional health system, eMAR, EHR, e-prescribing network, payer
  portal, authorization platform, dispensing system, inventory system, messaging
  platform, or production pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any LTC, hospice, correctional,
  medication-administration, dispensing, benefit, authorization, messaging,
  recall, or production care integration is configured or healthy.
