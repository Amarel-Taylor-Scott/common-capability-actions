# Emergency Department Pharmacy, Urgent Medications, Transitions, Benefits, Authorization, Dispensing, Adverse-Event, Follow-Up Messaging, And Recall Worker Actions

Batch 140 completed: `2026-06-10T14:02:24Z`

This slice adds urgent medication histories, best-possible medication-history
validation, critical allergy reconciliation, high-alert medication
verification, EMTALA transfer medication packets, initial sepsis antibiotic
bundles, sepsis antibiotic de-escalation follow-up, ED antibiotic time-outs,
naloxone administration follow-up, opioid discharge harm-reduction, toxic
exposure handoff, warfarin and DOAC bleed-reversal routing, acute pain
opioid/nonopioid review, asthma and COPD rescue-medication packets, ED
discharge medication reconciliation, short-course antibiotic follow-up,
prescription pickup barrier routing, take-home medication packets, after-hours
starter packs, ED drug coverage review, urgent medication prior-authorization
exceptions, emergency drug adverse-event routing, and emergency drug/device
recall notices.

## Sources

- CMS Emergency Medical Treatment And Labor Act: https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act
- Medicare Emergency Department Services: https://www.medicare.gov/coverage/emergency-department-services
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- CDC Sepsis Clinical Care: https://www.cdc.gov/sepsis/hcp/clinical-care/index.html
- CDC Core Elements Of Hospital Antibiotic Stewardship Programs: https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- Poison Help: https://poisonhelp.hrsa.gov/
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- FDA Disposal Of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- MedlinePlus Warfarin: https://medlineplus.gov/druginfo/meds/a682277.html
- MedlinePlus Apixaban: https://medlineplus.gov/druginfo/meds/a613032.html
- MedlinePlus Pain: https://medlineplus.gov/pain.html
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- MedlinePlus Albuterol Inhalation: https://medlineplus.gov/druginfo/meds/a682145.html
- MedlinePlus COPD: https://medlineplus.gov/copd.html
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

- `emergencypharmacy.urgent_medication_history_packet` (50/50): Prepare urgent ED medication histories with source scope, patient/caregiver caveat, emergency boundary, pharmacist review, and receipt.
- `emergencypharmacy.best_possible_medication_history_packet` (50/50): Validate best-possible medication histories with reconciliation evidence, product normalization, uncertainty flags, and pharmacist review receipt.
- `emergencypharmacy.critical_allergy_reconciliation_packet` (50/50): Reconcile critical ED allergies with reaction/source scope, product class caveat, urgency boundary, clinician/pharmacist review, and receipt.
- `emergencypharmacy.high_alert_medication_verification_packet` (50/50): Verify ED high-alert medication packets with product/source scope, dose/route/time caveat, dual-review owner, and receipt.
- `emergencypharmacy.emtala_medication_transfer_packet` (50/50): Prepare EMTALA transfer medication packets with stabilization/source scope, medication list, receiving-recipient boundary, and receipt.
- `sepsispharmacy.initial_antibiotic_bundle_packet` (50/50): Coordinate initial sepsis antibiotic packets with time/source scope, allergy and culture caveats, dose/renal review, and receipt.
- `sepsispharmacy.antibiotic_deescalation_followup_packet` (49/50): Route sepsis antibiotic de-escalation follow-up with culture/source scope, discharge plan caveat, stewardship review, and receipt.
- `antibioticstewardship.ed_antibiotic_time_out_packet` (49/50): Prepare ED antibiotic time-out packets with indication/source scope, duration and follow-up caveats, stewardship owner, and receipt.
- `overdose.naloxone_administration_followup_packet` (50/50): Route naloxone administration follow-up with overdose/source scope, recurrence-risk caveat, observation and handoff owner, and receipt.
- `overdose.opioid_discharge_harm_reduction_packet` (50/50): Prepare opioid discharge harm-reduction packets with source scope, naloxone education, medicine disposal, follow-up owner, and receipt.
- `poisoncontrol.toxic_exposure_handoff_packet` (50/50): Route toxic-exposure handoffs with poison/source scope, substance and timing caveats, Poison Help boundary, clinician review, and receipt.
- `anticoagulation.warfarin_bleed_reversal_packet` (50/50): Prepare warfarin bleed-reversal packets with product/source scope, bleed severity and INR caveats, reversal owner, and receipt.
- `anticoagulation.doac_bleed_reversal_packet` (50/50): Prepare DOAC bleed-reversal packets with product/source scope, last-dose and renal caveats, severity boundary, reversal owner, and receipt.
- `analgesia.acute_pain_opioid_nonopioid_review_packet` (49/50): Review acute ED pain medication packets with pain/source scope, opioid/nonopioid caveat, contraindication screen, and receipt.
- `respiratoryed.asthma_rescue_medication_packet` (49/50): Coordinate asthma rescue-medication packets with symptom/source scope, inhaler education, discharge follow-up owner, and receipt.
- `respiratoryed.copd_rescue_medication_packet` (48/50): Coordinate COPD rescue-medication packets with symptom/source scope, inhaler or steroid/antibiotic caveats, discharge owner, and receipt.
- `edtransition.discharge_medication_reconciliation_packet` (50/50): Prepare ED discharge medication reconciliation with continued/stopped/new medication scope, patient instructions, follow-up owner, and receipt.
- `edtransition.short_course_antibiotic_followup_packet` (48/50): Track short-course antibiotic follow-up with indication/source scope, duration and return-precaution caveats, message owner, and receipt.
- `edtransition.prescription_pickup_barrier_packet` (48/50): Route ED prescription pickup barriers with medication/source scope, cost/transport/pharmacy caveat, authorized message, and receipt.
- `eddispensing.take_home_medication_packet` (49/50): Prepare ED take-home medication packets with product/source scope, lot/quantity, counseling caveat, chain-of-custody owner, and receipt.
- `eddispensing.after_hours_starter_pack_packet` (48/50): Coordinate after-hours starter packs with product/source scope, pharmacy-access caveat, counseling and follow-up owner, and receipt.
- `edbenefits.emergency_department_drug_coverage_packet` (48/50): Prepare ED drug coverage packets with emergency service/source scope, Part D or plan caveat, cost/appeal boundary, and receipt.
- `edauth.urgent_medication_prior_authorization_exception_packet` (48/50): Prepare urgent medication authorization exception packets with medication/source scope, clinical urgency, prior therapy evidence, payer caveat, and receipt.
- `edadverseevent.emergency_drug_event_packet` (50/50): Route ED drug adverse-event packets with product/source scope, severity and emergency encounter caveats, FDA context, and review receipt.
- `edrecall.emergency_drug_device_recall_notice_packet` (50/50): Prepare ED drug/device recall notices with product or device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `anticoagulation.doac_bleed_reversal_packet` - DOAC Bleed Reversal Packet
- `anticoagulation.warfarin_bleed_reversal_packet` - Warfarin Bleed Reversal Packet
- `edadverseevent.emergency_drug_event_packet` - Emergency Drug Event Packet
- `edrecall.emergency_drug_device_recall_notice_packet` - Emergency Drug Device Recall Notice Packet
- `edtransition.discharge_medication_reconciliation_packet` - ED Discharge Medication Reconciliation Packet
- `emergencypharmacy.best_possible_medication_history_packet` - Best Possible Medication History Packet
- `emergencypharmacy.critical_allergy_reconciliation_packet` - Critical Allergy Reconciliation Packet
- `emergencypharmacy.emtala_medication_transfer_packet` - EMTALA Medication Transfer Packet
- `emergencypharmacy.high_alert_medication_verification_packet` - High-Alert Medication Verification Packet
- `emergencypharmacy.urgent_medication_history_packet` - Urgent Medication History Packet
- `overdose.naloxone_administration_followup_packet` - Naloxone Administration Follow-Up Packet
- `overdose.opioid_discharge_harm_reduction_packet` - Opioid Discharge Harm Reduction Packet

## Teleon Takeaways

- Emergency department pharmacy workflows need encounter, emergency boundary,
  medication-history, allergy, dose/route/time, transfer, recipient,
  pharmacist/clinician-review, and EMTALA-sensitive receipts.
- Time-critical medication workflows need sepsis, antibiotic timing, culture,
  allergy, stewardship, overdose, naloxone, toxic exposure, anticoagulation,
  pain, and respiratory rescue receipts.
- ED transition workflows need discharge medication-change, patient
  instruction, prescription-access, pickup barrier, starter-pack, coverage,
  prior-authorization, follow-up owner, chain-of-custody, and message receipts.
- Safety workflows need FDA product/device, adverse-event severity, recall,
  encounter match, affected-patient match, authorized-recipient, opt-out, and
  human-review receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, AHRQ, CDC, HRSA Poison Help,
  FDA, MedlinePlus, DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud
  resource, paid API, secret, browser, container, ED EHR, hospital pharmacy
  system, medication-administration system, poison-control platform, payer
  portal, authorization platform, dispensing cabinet, messaging platform, or
  production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any emergency department pharmacy,
  urgent medication, transition, benefit, authorization, dispensing,
  adverse-event, follow-up messaging, recall, or production care integration is
  configured or healthy.
