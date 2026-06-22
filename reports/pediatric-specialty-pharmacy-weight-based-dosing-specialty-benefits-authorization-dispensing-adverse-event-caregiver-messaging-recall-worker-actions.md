# Pediatric Specialty Pharmacy, Weight-Based Dosing, Benefits, Authorization, Dispensing, Adverse-Event, Caregiver Messaging, And Recall Worker Actions

Batch 136 completed: `2026-06-10T13:26:15Z`

This slice adds pediatric specialty medication histories, current weight
validation, BSA dose review, pediatric renal/hepatic adjustment, liquid
concentration checks, compounded suspension beyond-use checks, measuring-device
education, caregiver consent, school medication handoffs, vaccine VIS caregiver
packets, inhaler/spacer education, asthma rescue-plan routing, CFTR modulator
eligibility, pancreatic enzyme dose review, insulin pump and CGM benefits,
growth hormone authorization and training, pediatric oral oncology BSA dosing,
oncology fever escalation, specialty drug benefits, weight-based prior
authorization, pediatric adverse events, pediatric recall notices, and vaccine
cold-chain release.

## Sources

- MedlinePlus Medicines And Children: https://medlineplus.gov/medicinesandchildren.html
- FDA Pediatric And Maternal Health Product Development: https://www.fda.gov/drugs/development-resources/pediatric-and-maternal-health-product-development
- CDC Child And Adolescent Immunization Schedule: https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccine Storage And Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf
- CDC Vaccines For Children Program: https://www.cdc.gov/vaccines-for-children/
- NHLBI Asthma: https://www.nhlbi.nih.gov/health/asthma
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- NHLBI Cystic Fibrosis: https://www.nhlbi.nih.gov/health/cystic-fibrosis
- MedlinePlus Cystic Fibrosis: https://medlineplus.gov/cysticfibrosis.html
- CDC Type 1 Diabetes: https://www.cdc.gov/diabetes/about/about-type-1-diabetes.html
- CDC Diabetes: https://www.cdc.gov/diabetes/
- MedlinePlus Growth Disorders: https://medlineplus.gov/growthdisorders.html
- NCI Childhood Cancers: https://www.cancer.gov/types/childhood-cancers
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `pediatricpharmacy.pediatric_specialty_medication_history_packet` (50/50): Prepare pediatric specialty medication histories with age/weight/source scope, caregiver consent, pediatric pharmacist review, and receipt.
- `weightbaseddosing.current_weight_capture_validation_packet` (50/50): Validate current pediatric weight with source scope, unit/date caveat, dose-review owner, and receipt.
- `weightbaseddosing.body_surface_area_dose_review_packet` (49/50): Review pediatric BSA dosing packets with height/weight/source scope, oncology or specialty caveat, reviewer, and receipt.
- `weightbaseddosing.renal_hepatic_adjustment_packet` (48/50): Review pediatric renal/hepatic dose adjustments with lab/source scope, age/weight caveat, pharmacist review, and receipt.
- `pediatricdispensing.liquid_concentration_check_packet` (50/50): Check pediatric liquid concentration with product/source scope, mL-versus-mg caveat, caregiver education, and receipt.
- `pediatricdispensing.compounded_suspension_beyond_use_packet` (49/50): Track compounded pediatric suspension beyond-use dates with product/source scope, storage caveat, owner, and receipt.
- `pediatricdispensing.measuring_device_education_packet` (49/50): Prepare measuring-device education with dose/source scope, oral syringe caveat, caregiver recipient, and receipt.
- `caregivermessaging.caregiver_consent_contact_packet` (50/50): Validate caregiver consent and contact scope with authorized recipient, no-sensitive-content rule, opt-out, and receipt.
- `caregivermessaging.school_medication_authorization_handoff_packet` (48/50): Prepare school medication handoffs with caregiver consent, medication/source scope, authorized school recipient, and receipt.
- `pediatricspecialty.vaccine_vis_caregiver_packet` (49/50): Track pediatric vaccine VIS and caregiver consent with vaccine/source scope, VFC caveat, timestamp, and receipt.
- `pediatricasthma.inhaler_spacer_education_packet` (49/50): Prepare pediatric inhaler/spacer education with asthma/source scope, technique caveat, caregiver recipient, and receipt.
- `pediatricasthma.exacerbation_rescue_plan_packet` (50/50): Route pediatric asthma rescue-plan packets with symptom/source scope, urgent boundary, clinician/caregiver recipient, and receipt.
- `pediatriccysticfibrosis.cftr_modulator_eligibility_packet` (50/50): Review pediatric CFTR modulator eligibility with genotype/source scope, age and weight caveat, specialist review, and receipt.
- `pediatriccysticfibrosis.pancreatic_enzyme_dose_review_packet` (49/50): Review pancreatic enzyme dose packets with meal/weight/source scope, maximum-dose caveat, pharmacist review, and receipt.
- `pediatricdiabetes.insulin_pump_supply_authorization_packet` (49/50): Prepare pediatric insulin pump supply authorizations with diabetes/source scope, device supply caveat, payer evidence, and receipt.
- `pediatricdiabetes.cgm_supply_benefit_packet` (49/50): Prepare pediatric CGM benefit packets with diabetes/source scope, device supply caveat, payer status, and receipt.
- `pediatricgrowth.growth_hormone_authorization_packet` (49/50): Prepare growth hormone authorizations with diagnosis/source scope, growth evidence, payer caveat, and receipt.
- `pediatricgrowth.growth_hormone_injection_training_packet` (48/50): Route growth hormone injection training with product/source scope, storage and injection caveat, caregiver education, and receipt.
- `pediatriconcology.oral_oncology_dose_surface_area_packet` (50/50): Review pediatric oral oncology BSA dosing with diagnosis/source scope, height/weight caveat, oncology pharmacist review, and receipt.
- `pediatriconcology.neutropenia_fever_escalation_packet` (50/50): Escalate fever reports in pediatric oncology with symptom/source scope, urgent boundary, oncology-team recipient, and receipt.
- `pediatricbenefits.specialty_drug_benefit_packet` (49/50): Prepare pediatric specialty drug benefit packets with diagnosis/source scope, age and weight caveat, payer status, and receipt.
- `pediatricauth.weight_based_prior_authorization_packet` (49/50): Prepare weight-based pediatric authorizations with age/weight/source scope, dose evidence, payer caveat, and receipt.
- `pediatricadverseevent.pediatric_drug_event_packet` (50/50): Route pediatric drug adverse events with product/source scope, age/weight and severity caveat, FDA context, and receipt.
- `pediatricrecall.pediatric_drug_device_recall_notice_packet` (50/50): Prepare pediatric drug/device recall notices with product/device source scope, affected child match, caregiver message, opt-out, and receipt.
- `pediatricdispensing.vaccine_cold_chain_release_packet` (49/50): Release pediatric vaccine inventory with product/source scope, temperature excursion caveat, quarantine owner, and receipt.

## Highest-Fit Candidates

- `caregivermessaging.caregiver_consent_contact_packet` - Caregiver Consent Contact Packet
- `pediatricadverseevent.pediatric_drug_event_packet` - Pediatric Drug Event Packet
- `pediatricasthma.exacerbation_rescue_plan_packet` - Pediatric Asthma Rescue Plan Packet
- `pediatriccysticfibrosis.cftr_modulator_eligibility_packet` - Pediatric CFTR Modulator Eligibility Packet
- `pediatricdispensing.liquid_concentration_check_packet` - Pediatric Liquid Concentration Check Packet
- `pediatriconcology.neutropenia_fever_escalation_packet` - Pediatric Oncology Fever Escalation Packet
- `pediatriconcology.oral_oncology_dose_surface_area_packet` - Pediatric Oral Oncology BSA Dose Packet
- `pediatricpharmacy.pediatric_specialty_medication_history_packet` - Pediatric Specialty Medication History Packet
- `pediatricrecall.pediatric_drug_device_recall_notice_packet` - Pediatric Drug Device Recall Notice Packet
- `weightbaseddosing.current_weight_capture_validation_packet` - Current Weight Capture Validation Packet
- `pediatricasthma.inhaler_spacer_education_packet` - Pediatric Inhaler Spacer Education Packet
- `pediatricauth.weight_based_prior_authorization_packet` - Weight-Based Prior Authorization Packet

## Teleon Takeaways

- Pediatric dosing workflows need current age, weight, unit, date, BSA,
  concentration, formulation, labs, caregiver education, and pharmacist-review
  receipts.
- Caregiver messaging workflows need caregiver authority, school recipient,
  no-sensitive-content boundary, urgency, opt-out, and timestamp receipts.
- Pediatric specialty workflows need diagnosis, age/weight, genotype/device,
  product, training, benefit, authorization, payer, and specialist-review
  receipts.
- Adverse-event, vaccine cold-chain, and recall workflows need FDA/CDC source,
  product/device, lot, temperature, severity, affected-child match, caregiver
  recipient, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no MedlinePlus, FDA, CDC, NHLBI, NCI, DailyMed,
  RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, pediatric EHR, specialty pharmacy system, school system,
  vaccine registry, lab system, payer portal, authorization platform, inventory
  system, messaging platform, or production care system was executed or called
  by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any pediatric specialty pharmacy,
  weight-based dosing, benefit, authorization, dispensing, adverse-event,
  caregiver messaging, vaccine, recall, or production care integration is
  configured or healthy.
