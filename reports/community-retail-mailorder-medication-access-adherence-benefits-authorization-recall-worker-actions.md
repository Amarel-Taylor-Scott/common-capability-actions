# Community Pharmacy, Retail Pharmacy, Mail-Order Pharmacy, Medication Access, Adherence, Benefits, Authorization, And Recall Worker Actions

Batch 117 completed: `2026-06-10T10:53:25Z`

This slice adds community prescription intake triage, new-prescription
counseling, refill request resolution, drug-interaction/allergy review,
controlled-substance due diligence, outpatient antibiotic counseling, retail
vaccine walk-in screening, point-of-sale reject triage, inventory substitution
for shortages, medication disposal/take-back, adverse-event routing, OTC drug
interaction screening, mail-order enrollment/address verification, shipment
temperature exception review, lost/delayed package resolution, 90-day supply
alignment, patient assistance screening, copay savings eligibility, prior-fill
bridges, refill-gap outreach, synchronization follow-up, pickup reminders, Part
D formulary cost review, prior-authorization follow-up, and patient lot-recall
notices.

## Sources

- FDA National Drug Code Directory: https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Disposal Of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- DEA Take Back Day: https://www.dea.gov/takebackday
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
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

- `communitypharmacy.prescription_intake_triage_packet` (50/50): Triage new prescriptions with patient/source match, normalized drug identity, clinical caveats, and pharmacist receipt.
- `communitypharmacy.new_prescription_counseling_packet` (49/50): Prepare new-prescription counseling with medication guide/source scope, patient questions, pharmacist review, and receipt.
- `communitypharmacy.refill_request_resolution_packet` (49/50): Resolve refill requests with prescription/source scope, remaining refill status, prescriber outreach, and receipt.
- `communitypharmacy.drug_interaction_allergy_review_packet` (50/50): Route drug-interaction and allergy reviews with medication/source scope, allergy caveat, pharmacist review, and receipt.
- `communitypharmacy.controlled_substance_due_diligence_packet` (50/50): Track controlled-substance due diligence with prescription/source scope, pharmacist review, documentation boundary, and receipt.
- `communitypharmacy.outpatient_antibiotic_counseling_packet` (49/50): Prepare outpatient antibiotic counseling with indication/source scope, stewardship caveat, follow-up owner, and receipt.
- `retailpharmacy.vaccine_walkin_screening_packet` (49/50): Screen retail vaccine walk-ins with schedule/source scope, VIS status, consent, contraindication caveat, and receipt.
- `retailpharmacy.point_of_sale_reject_triage_packet` (49/50): Triage pharmacy point-of-sale rejects with payer/source scope, reject reason, patient cost caveat, and receipt.
- `retailpharmacy.inventory_substitution_shortage_packet` (49/50): Route shortage substitutions with product/source scope, inventory caveat, prescriber/pharmacist review, and receipt.
- `retailpharmacy.medication_disposal_takeback_packet` (48/50): Coordinate medication disposal guidance with product/source scope, take-back option, privacy caveat, and receipt.
- `retailpharmacy.adverse_event_report_routing_packet` (50/50): Route adverse-event reports with medication/source scope, severity caveat, FDA reporting context, and pharmacist receipt.
- `retailpharmacy.otc_drug_interaction_screening_packet` (48/50): Screen OTC interactions with medication/source scope, condition caveat, pharmacist review, and receipt.
- `mailorderpharmacy.enrollment_address_verification_packet` (49/50): Verify mail-order enrollment and address changes with identity, authorized recipient, privacy boundary, and receipt.
- `mailorderpharmacy.shipment_temperature_exception_packet` (49/50): Review mail-order temperature exceptions with product/source scope, exposure evidence, pharmacist release decision, and receipt.
- `mailorderpharmacy.lost_delayed_package_resolution_packet` (48/50): Resolve lost or delayed packages with shipment/source scope, medication urgency, authorized message, and receipt.
- `mailorderpharmacy.ninety_day_supply_alignment_packet` (48/50): Align 90-day supplies with medication/source scope, benefit caveat, patient consent, and receipt.
- `medaccess.patient_assistance_screening_packet` (49/50): Screen patient assistance options with medication/source scope, eligibility caveat, consent, and receipt.
- `medaccess.copay_savings_eligibility_packet` (48/50): Prepare copay savings eligibility packets with payer/source scope, assistance caveat, patient consent, and receipt.
- `medaccess.prior_fill_bridge_packet` (48/50): Prepare prior-fill bridge packets with medication/source scope, coverage delay caveat, days-supply plan, and receipt.
- `retailadherence.refill_gap_outreach_packet` (49/50): Prepare refill-gap outreach with medication/source scope, authorized recipient, no-sensitive-content message, and receipt.
- `retailadherence.synchronization_followup_packet` (48/50): Coordinate retail med-sync follow-up with aligned refill scope, patient consent, benefit caveat, and receipt.
- `retailadherence.medication_pickup_reminder_packet` (48/50): Send pickup reminders with prescription scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `retailbenefits.part_d_formulary_cost_review_packet` (49/50): Review Part D formulary and cost context with drug/source scope, Extra Help caveat, patient consent, and receipt.
- `retailauth.prior_authorization_followup_packet` (49/50): Track retail prior-authorization follow-up with medication/source scope, payer status, appeal caveat, and receipt.
- `retailrecall.patient_lot_recall_notice_packet` (50/50): Prepare patient lot-recall notices with product/source scope, affected fill match, authorized message, and pharmacist receipt.

## Highest-Fit Candidates

- `communitypharmacy.controlled_substance_due_diligence_packet` - Controlled Substance Due Diligence Packet
- `communitypharmacy.drug_interaction_allergy_review_packet` - Drug Interaction Allergy Review Packet
- `communitypharmacy.prescription_intake_triage_packet` - Community Prescription Intake Triage Packet
- `retailpharmacy.adverse_event_report_routing_packet` - Retail Adverse Event Report Routing Packet
- `retailrecall.patient_lot_recall_notice_packet` - Patient Lot Recall Notice Packet
- `communitypharmacy.new_prescription_counseling_packet` - New Prescription Counseling Packet
- `communitypharmacy.outpatient_antibiotic_counseling_packet` - Outpatient Antibiotic Counseling Packet
- `communitypharmacy.refill_request_resolution_packet` - Refill Request Resolution Packet
- `mailorderpharmacy.enrollment_address_verification_packet` - Mail-Order Enrollment Address Verification Packet
- `mailorderpharmacy.shipment_temperature_exception_packet` - Mail-Order Shipment Temperature Exception Packet
- `medaccess.patient_assistance_screening_packet` - Patient Assistance Screening Packet
- `retailadherence.refill_gap_outreach_packet` - Retail Refill Gap Outreach Packet

## Teleon Takeaways

- Community pharmacy workflows need prescription, patient match, counseling,
  allergy/interaction, controlled-substance, antibiotic, vaccine, OTC,
  adverse-event, and pharmacist receipts.
- Retail workflows need payer reject, product/NDC, shortage, substitution,
  disposal/take-back, inventory, and pharmacist-review receipts.
- Mail-order workflows need identity, address, shipment, product, temperature,
  delivery exception, consent, authorized-recipient, and release receipts.
- Medication access and adherence workflows need eligibility, payer, copay,
  bridge supply, refill gap, synchronization, pickup, consent, and message
  receipts.
- Retail benefits, authorization, and recall workflows need payer/source,
  formulary, appeal, drug/product, lot/fill match, authorized-recipient,
  opt-out, and pharmacist-review receipts.

## Honest Gaps

- No package was installed and no FDA, DailyMed, RxNorm, MedlinePlus, DEA, CDC,
  Medicare, Medicaid, HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid
  API, secret, browser, container, community pharmacy system, retail pharmacy
  system, mail-order pharmacy system, payer portal, authorization platform,
  dispensing system, inventory system, shipping system, messaging platform, or
  production pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any community, retail, mail-order,
  medication-access, adherence, benefit, authorization, messaging, recall, or
  production care integration is configured or healthy.
