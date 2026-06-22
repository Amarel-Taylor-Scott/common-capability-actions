# Infusion Center Pharmacy, Biologics, Chemotherapy Support Medications, Infusion Pumps, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 145 completed: `2026-06-10T14:43:36Z`

This slice adds infusion regimen intake reconciliation, premedication checks,
treatment-day lab gates, chemotherapy dose validation, cycle delay messaging,
antiemetic protocols, growth-factor timing, extravasation-kit readiness,
biologic first-dose observation, immune-related adverse events, biosimilar
interchangeability authorization, oncology REMS verification, acute and delayed
infusion reactions, central-line patency, line infection escalation, infusion
pump programming, USP 797 sterile prep, USP 800
hazardous-drug handling, chemotherapy coverage, pump supply coverage, biologic
prior authorization, infusion drug/device events, treatment-day instructions,
and infusion drug/pump/supply recall notices.

## Sources

- NCI Chemotherapy: https://www.cancer.gov/about-cancer/treatment/types/chemotherapy
- NCI Immunotherapy: https://www.cancer.gov/about-cancer/treatment/types/immunotherapy
- NCI Cancer Drugs: https://www.cancer.gov/about-cancer/treatment/drugs
- NCI Cancer Treatment Side Effects: https://www.cancer.gov/about-cancer/treatment/side-effects
- FDA Biosimilars: https://www.fda.gov/drugs/biosimilars
- Drugs@FDA: https://www.accessdata.fda.gov/scripts/cder/daf/
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- Medicare Chemotherapy Coverage: https://www.medicare.gov/coverage/chemotherapy
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `infusioncenter.regimen_intake_reconciliation_packet` (50/50): Prepare infusion regimen intake reconciliation with diagnosis/regimen/source scope, current medication list, allergy status, and pharmacist review receipt.
- `infusioncenter.premedication_order_check_packet` (50/50): Validate infusion premedication orders with regimen/source scope, reaction history, timing, dose, and review receipt.
- `infusioncenter.treatment_day_lab_gate_packet` (50/50): Route treatment-day lab gates with regimen/source scope, lab timing, hold/escalate caveat, and clinician/pharmacist review receipt.
- `chemotherapyinfusion.dose_surface_area_weight_check_packet` (50/50): Validate chemotherapy dose calculations with regimen/source scope, BSA or weight basis, dose cap caveat, and pharmacist review receipt.
- `chemotherapyinfusion.cycle_delay_reschedule_packet` (49/50): Coordinate chemotherapy cycle delays with regimen/source scope, reason, lab or toxicity caveat, authorized message, and receipt.
- `chemosupport.antiemetic_protocol_packet` (49/50): Prepare antiemetic protocol packets with regimen/source scope, emetogenic risk caveat, medication timing, and receipt.
- `chemosupport.growth_factor_timing_packet` (49/50): Coordinate growth-factor timing with regimen/source scope, neutropenia-risk caveat, administration window, and receipt.
- `chemosupport.extravasation_kit_readiness_packet` (50/50): Validate extravasation-kit readiness with product/source scope, antidote and supply expiration, location, and receipt.
- `biologicinfusion.first_dose_observation_packet` (50/50): Prepare biologic first-dose observation packets with product/source scope, reaction history, observation duration, and review receipt.
- `biologicinfusion.immune_related_adverse_event_packet` (50/50): Route immune-related adverse-event packets with biologic/source scope, symptom severity, hold/escalation boundary, and review receipt.
- `biosimilar.interchangeability_authorization_packet` (49/50): Prepare biosimilar interchangeability packets with reference product/source scope, payer or formulary caveat, evidence, and receipt.
- `oncologyinfusion.rems_enrollment_verification_packet` (50/50): Verify oncology infusion REMS requirements with drug/source scope, enrollment status, patient/prescriber boundary, and receipt.
- `infusionreaction.acute_reaction_response_packet` (50/50): Route acute infusion-reaction response packets with product/source scope, severity, medication response, escalation owner, and receipt.
- `infusionreaction.delayed_reaction_followup_packet` (48/50): Prepare delayed infusion-reaction follow-up messages with symptom/source scope, return-precaution caveat, authorized recipient, opt-out, and receipt.
- `infusionaccess.central_line_patency_packet` (49/50): Review central-line patency with device/source scope, access status, flush or declot medication caveat, and receipt.
- `infusionaccess.line_infection_escalation_packet` (49/50): Escalate infusion-line infection concerns with access/source scope, symptom severity, antibiotic handoff, and review receipt.
- `infusionpump.pump_programming_verification_packet` (50/50): Validate infusion pump programming with drug/source scope, dose/rate, pump profile, alert caveat, and receipt.
- `sterileinfusion.usp797_compounded_prep_packet` (50/50): Prepare infusion sterile-compounding records with USP/source scope, preparation, lot, beyond-use date, and pharmacist verification receipt.
- `sterileinfusion.usp800_hazardous_drug_packet` (50/50): Route hazardous infusion drug packets with drug/source scope, containment and PPE caveats, exposure boundary, and receipt.
- `infusionbenefits.chemotherapy_infusion_coverage_packet` (48/50): Prepare chemotherapy infusion coverage packets with regimen/source scope, site-of-service and drug benefit caveats, payer status, and receipt.
- `infusionbenefits.infusion_pump_supply_coverage_packet` (48/50): Prepare infusion pump and supply coverage packets with device/source scope, supply list, home or center setting caveat, payer status, and receipt.
- `infusionauth.biologic_prior_authorization_packet` (49/50): Prepare biologic prior authorization packets with drug/source scope, diagnosis/evidence, prior therapy, payer caveat, and receipt.
- `infusionadverseevent.infusion_drug_device_event_packet` (50/50): Route infusion drug/device adverse events with product or pump source scope, severity, treatment context, FDA context, and review receipt.
- `infusionmessaging.treatment_day_instruction_packet` (48/50): Prepare treatment-day instruction messages with regimen/source scope, premedication or arrival caveat, authorized recipient, opt-out, and receipt.
- `infusionrecall.infusion_drug_pump_supply_recall_notice_packet` (50/50): Prepare infusion drug/pump/supply recall notices with product or device source scope, treatment exposure match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `biologicinfusion.first_dose_observation_packet` - Biologic First-Dose Observation Packet
- `biologicinfusion.immune_related_adverse_event_packet` - Immune-Related Adverse Event Packet
- `chemosupport.extravasation_kit_readiness_packet` - Extravasation Kit Readiness Packet
- `chemotherapyinfusion.dose_surface_area_weight_check_packet` - Chemotherapy Dose BSA Weight Check Packet
- `infusionadverseevent.infusion_drug_device_event_packet` - Infusion Drug Device Event Packet
- `infusioncenter.premedication_order_check_packet` - Infusion Premedication Order Check Packet
- `infusioncenter.regimen_intake_reconciliation_packet` - Infusion Regimen Intake Reconciliation Packet
- `infusioncenter.treatment_day_lab_gate_packet` - Treatment Day Lab Gate Packet
- `infusionpump.pump_programming_verification_packet` - Infusion Pump Programming Verification Packet
- `infusionreaction.acute_reaction_response_packet` - Acute Infusion Reaction Response Packet
- `infusionrecall.infusion_drug_pump_supply_recall_notice_packet` - Infusion Drug Pump Supply Recall Notice Packet
- `oncologyinfusion.rems_enrollment_verification_packet` - Oncology Infusion REMS Enrollment Packet

## Teleon Takeaways

- Infusion regimen workflows need diagnosis, regimen, dose, lab, timing,
  premedication, toxicity, supportive-care, REMS, and pharmacist/clinician
  review receipts.
- Biologic workflows need product, reference product, biosimilar,
  observation, reaction, immune-related adverse-event, severity, payer, and
  reviewer receipts.
- Infusion access and pump workflows need line, device, pump profile, dose/rate,
  sterile preparation, hazardous-drug, PPE, extravasation-kit, lot, expiration,
  and reviewer receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  regimen, device, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

## Honest Gaps

- No package was installed and no NCI, FDA, Medicare, CMS, USP, NIOSH,
  DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, infusion EHR, oncology system, infusion
  pump, compounding platform, pharmacy system, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any infusion center pharmacy, biologic,
  chemotherapy support medication, infusion pump, benefit, authorization,
  adverse-event, patient messaging, recall, or production care integration is
  configured or healthy.
