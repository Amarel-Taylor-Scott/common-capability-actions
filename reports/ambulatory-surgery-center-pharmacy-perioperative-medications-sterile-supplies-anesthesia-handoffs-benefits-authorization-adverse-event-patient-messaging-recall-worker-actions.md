# Ambulatory Surgery Center Pharmacy, Perioperative Medications, Sterile Supplies, Anesthesia Handoffs, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 142 completed: `2026-06-10T14:18:45Z`

This slice adds ASC pre-op medication reconciliation, same-day hold/resume,
anticoagulant hold clearance, diabetes medication perioperative instructions,
surgical antibiotic prophylaxis, procedure time-out medication readiness,
discharge analgesia planning, local-anesthetic maximum-dose review,
neuromuscular blocker reversal, procedure sedation monitoring, recovery
readiness, airway-risk medication handoff, controlled-substance waste, single
dose vial safety, multi-dose vial dating, sterile syringe preparation, USP 797
point-of-care sterile prep, hazardous-drug procedures, post-op prescription
access, post-op antibiotic or pain follow-up, ASC medication coverage, implant
or specialty medication authorization, perioperative medication events, and
ASC drug/device/supply recall notices.

## Sources

- Medicare Ambulatory Surgical Centers: https://www.medicare.gov/coverage/ambulatory-surgical-centers
- Medicare Surgery Coverage: https://www.medicare.gov/coverage/surgery
- CMS Ambulatory Surgical Center Payment: https://www.cms.gov/medicare/payment/prospective-payment-systems/ambulatory-surgical-center-asc
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- The Joint Commission National Patient Safety Goals: https://www.jointcommission.org/standards/national-patient-safety-goals/
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- CDC Hand Hygiene: https://www.cdc.gov/hand-hygiene/
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- MedlinePlus Anesthesia: https://medlineplus.gov/anesthesia.html
- MedlinePlus Pain: https://medlineplus.gov/pain.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- FDA Disposal Of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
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

- `ascpharmacy.preop_medication_reconciliation_packet` (50/50): Prepare ASC pre-op medication reconciliation with procedure/source scope, home-medication uncertainty, anesthesia handoff, and pharmacist review receipt.
- `ascpharmacy.same_day_medication_hold_resume_packet` (49/50): Coordinate same-day medication holds and resumes with product/source scope, timing caveat, discharge instruction owner, and receipt.
- `ascpharmacy.anticoagulant_hold_clearance_packet` (50/50): Route anticoagulant hold clearance with product/source scope, bleed/thrombosis caveat, procedure timing, prescriber/anesthesia review, and receipt.
- `ascpharmacy.diabetes_medication_perioperative_packet` (49/50): Prepare perioperative diabetes medication packets with product/source scope, fasting and glucose caveats, anesthesia review, and receipt.
- `ambulatorysurgery.surgical_antibiotic_prophylaxis_packet` (50/50): Coordinate ASC surgical antibiotic prophylaxis with procedure/source scope, allergy and timing caveats, dose review, and receipt.
- `ambulatorysurgery.timeout_medication_readiness_packet` (49/50): Validate procedure time-out medication readiness with patient/procedure/source scope, implants/supplies, allergy status, and receipt.
- `surgicalsupplies.implant_lot_traceability_packet` (49/50): Validate ASC implant lot traceability with device/source scope, case exposure, lot/serial evidence, recall caveat, and receipt.
- `ambulatorysurgery.discharge_analgesia_plan_packet` (50/50): Prepare ASC discharge analgesia plans with opioid/nonopioid source scope, disposal education, naloxone caveat if needed, and receipt.
- `periopmedication.local_anesthetic_max_dose_packet` (50/50): Review local-anesthetic maximum dose packets with product/source scope, weight and cumulative dose caveats, toxicity boundary, and receipt.
- `periopmedication.neuromuscular_blocker_reversal_packet` (49/50): Route neuromuscular blocker reversal packets with product/source scope, monitoring caveat, anesthesia owner, and receipt.
- `proceduresedation.sedation_medication_monitoring_packet` (50/50): Track procedure sedation medication monitoring with drug/source scope, airway and device-monitoring caveats, anesthesia review, and receipt.
- `proceduresedation.recovery_readiness_medication_packet` (49/50): Coordinate recovery-readiness medication packets with sedation/source scope, nausea/pain/respiratory caveats, discharge owner, and receipt.
- `anesthesiahandoff.airway_risk_medication_handoff_packet` (49/50): Prepare airway-risk medication handoffs with anesthesia/source scope, airway event caveat, receiving-team owner, and receipt.
- `anesthesiahandoff.controlled_substance_waste_packet` (49/50): Track anesthesia controlled-substance waste with product/source scope, administered amount, waste witness, discrepancy caveat, and receipt.
- `sterilesupplies.single_dose_vial_safety_packet` (50/50): Validate single-dose vial safety with product/source scope, patient-use boundary, discard status, and reviewer receipt.
- `sterilesupplies.multi_dose_vial_date_packet` (49/50): Validate multi-dose vial dates with product/source scope, beyond-use/open-date caveat, storage status, and receipt.
- `sterilesupplies.sterile_syringe_prep_packet` (49/50): Prepare sterile syringe preparation packets with medication/source scope, preparation time, labeling, storage, and verification receipt.
- `ascsterilecompounding.usp797_point_of_care_prep_packet` (50/50): Prepare ASC point-of-care sterile prep records with USP/source scope, environment, personnel, product, and pharmacist verification receipt.
- `ascsterilecompounding.hazardous_drug_procedure_packet` (49/50): Route ASC hazardous-drug procedure packets with drug/source scope, containment and PPE caveats, exposure boundary, and receipt.
- `asctransition.postop_prescription_access_packet` (49/50): Coordinate post-op prescription access with medication/source scope, pickup barrier, authorized message, and follow-up receipt.
- `asctransition.postop_antibiotic_or_pain_followup_packet` (48/50): Prepare post-op antibiotic or pain follow-up messages with symptom/source scope, return-precaution caveat, opt-out, and receipt.
- `ascbenefits.asc_procedure_medication_coverage_packet` (48/50): Prepare ASC procedure medication coverage packets with procedure/source scope, included versus separately covered caveat, payer status, and receipt.
- `ascauth.implant_or_specialty_medication_authorization_packet` (48/50): Prepare ASC implant or specialty medication authorization packets with product/device source scope, medical-necessity evidence, payer caveat, and receipt.
- `ascadverseevent.perioperative_medication_event_packet` (50/50): Route ASC perioperative medication events with product/source scope, anesthesia context, severity, disclosure boundary, and review receipt.
- `ascrecall.asc_drug_device_supply_recall_notice_packet` (50/50): Prepare ASC drug/device/supply recall notices with product or device source scope, case exposure match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `ambulatorysurgery.discharge_analgesia_plan_packet` - ASC Discharge Analgesia Plan Packet
- `ambulatorysurgery.surgical_antibiotic_prophylaxis_packet` - ASC Surgical Antibiotic Prophylaxis Packet
- `ascadverseevent.perioperative_medication_event_packet` - Perioperative Medication Event Packet
- `ascpharmacy.anticoagulant_hold_clearance_packet` - Anticoagulant Hold Clearance Packet
- `ascpharmacy.preop_medication_reconciliation_packet` - ASC Pre-Op Medication Reconciliation Packet
- `ascrecall.asc_drug_device_supply_recall_notice_packet` - ASC Drug Device Supply Recall Notice Packet
- `ascsterilecompounding.usp797_point_of_care_prep_packet` - ASC USP 797 Point-Of-Care Prep Packet
- `periopmedication.local_anesthetic_max_dose_packet` - Local Anesthetic Maximum Dose Packet
- `proceduresedation.sedation_medication_monitoring_packet` - Procedure Sedation Medication Monitoring Packet
- `sterilesupplies.single_dose_vial_safety_packet` - Single-Dose Vial Safety Packet
- `ambulatorysurgery.timeout_medication_readiness_packet` - Procedure Time-Out Medication Readiness Packet
- `anesthesiahandoff.airway_risk_medication_handoff_packet` - Airway Risk Medication Handoff Packet

## Teleon Takeaways

- ASC pharmacy workflows need procedure, pre-op, same-day medication,
  antibiotic, allergy, timing, anesthesia, pharmacist, and discharge receipts.
- Sedation and anesthesia workflows need product, dose, airway, monitoring,
  reversal, recovery, controlled-substance waste, witness, and reviewer
  receipts.
- Sterile supply workflows need CDC injection-safety, USP 797/800, vial,
  syringe, preparation, open-date, discard, environment, PPE, and verification
  receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  procedure, payer, evidence, product/device/supply, severity, case-exposure
  match, authorized-recipient, opt-out, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, AHRQ, Joint Commission, CDC,
  USP, FDA, NIOSH, MedlinePlus, DailyMed, RxNorm, HealthCare.gov, HHS, Twilio,
  cloud resource, paid API, secret, browser, container, ASC EHR, anesthesia
  record system, pharmacy system, dispensing cabinet, sterile processing
  system, compounding platform, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any ambulatory surgery center pharmacy,
  perioperative medication, sterile supply, anesthesia handoff, benefit,
  authorization, adverse-event, patient messaging, recall, or production care
  integration is configured or healthy.
