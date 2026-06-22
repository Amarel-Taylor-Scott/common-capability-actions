# Ophthalmology Pharmacy, Glaucoma/Retinal Medications, Injection And Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 131 completed: `2026-06-10T12:45:42Z`

This slice adds glaucoma medication histories, retinal medication histories,
latanoprost adherence, timolol safety reviews, eye-drop technique checks,
glaucoma test follow-up, anti-VEGF injection histories, AMD and diabetic
retinopathy injection handoffs, post-injection symptom escalation, dilated exam
follow-up, ranibizumab prior-dose review, aflibercept interval review, OCT
result handoffs, home tonometry validation, glaucoma drop dispensing,
ophthalmic drop storage, intravitreal drug cold-chain checks, glaucoma test and
retinal injection benefits, glaucoma drop and anti-VEGF authorizations, eye-drop
and intravitreal injection adverse events, and ophthalmic drug/device recall
notices.

## Sources

- NEI Glaucoma: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/glaucoma
- NEI Age-Related Macular Degeneration: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/age-related-macular-degeneration
- NEI Diabetic Retinopathy: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy
- NEI Dilated Eye Exam: https://www.nei.nih.gov/learn-about-eye-health/eye-health-data-and-statistics/dilated-eye-exams
- CDC Vision Health Initiative: https://www.cdc.gov/vision-health/
- MedlinePlus Glaucoma: https://medlineplus.gov/glaucoma.html
- MedlinePlus Macular Degeneration: https://medlineplus.gov/maculardegeneration.html
- MedlinePlus Diabetic Eye Problems: https://medlineplus.gov/diabeticeyeproblems.html
- MedlinePlus Latanoprost Ophthalmic: https://medlineplus.gov/druginfo/meds/a697003.html
- MedlinePlus Timolol Ophthalmic: https://medlineplus.gov/druginfo/meds/a682043.html
- MedlinePlus Ranibizumab Injection: https://medlineplus.gov/druginfo/meds/a607044.html
- MedlinePlus Aflibercept Injection: https://medlineplus.gov/druginfo/meds/a612004.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Glaucoma Tests: https://www.medicare.gov/coverage/glaucoma-tests
- Medicare Eye Exams: https://www.medicare.gov/coverage/eye-exams
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `ophthalmologypharmacy.glaucoma_medication_history_packet` (50/50): Prepare glaucoma medication-history packets with eye-drop scope, intraocular-pressure caveat, eye-care/pharmacist review, and receipt.
- `ophthalmologypharmacy.retinal_medication_history_packet` (50/50): Prepare retinal medication-history packets with AMD/diabetic-retinopathy source scope, injection caveat, reviewer, and receipt.
- `glaucomapharmacy.latanoprost_adherence_packet` (49/50): Route latanoprost adherence packets with eye/source scope, missed-dose caveat, authorized message, and receipt.
- `glaucomapharmacy.timolol_safety_review_packet` (49/50): Review ophthalmic timolol with medication/source scope, cardiopulmonary caveat, pharmacist review, and receipt.
- `glaucomapharmacy.eye_drop_technique_check_packet` (49/50): Validate eye-drop technique with medication/source scope, contamination and punctal-occlusion caveat, education status, and receipt.
- `glaucomapharmacy.glaucoma_test_followup_packet` (48/50): Coordinate glaucoma test follow-up with screening/source scope, medication caveat, care-team recipient, and receipt.
- `retinapharmacy.anti_vegf_injection_history_packet` (50/50): Prepare anti-VEGF injection-history packets with drug/source scope, eye/laterality caveat, interval context, and receipt.
- `retinapharmacy.amd_injection_handoff_packet` (50/50): Prepare AMD injection handoffs with diagnosis/source scope, eye laterality, medication interval, retina-clinic recipient, and receipt.
- `retinapharmacy.diabetic_retinopathy_injection_handoff_packet` (50/50): Prepare diabetic-retinopathy injection handoffs with diabetes/eye source scope, injection caveat, clinic recipient, and receipt.
- `retinapharmacy.post_injection_symptom_escalation_packet` (50/50): Escalate post-injection eye symptoms with symptom/source scope, endophthalmitis caveat, urgent boundary, and receipt.
- `retinapharmacy.dilated_exam_retinal_followup_packet` (48/50): Coordinate dilated retinal exam follow-up with exam/source scope, diabetes or retinal caveat, care-team recipient, and receipt.
- `ophthalmologyinjection.ranibizumab_prior_dose_packet` (49/50): Review ranibizumab prior-dose packets with eye/source scope, injection interval caveat, safety review, and receipt.
- `ophthalmologyinjection.aflibercept_interval_review_packet` (49/50): Review aflibercept injection intervals with drug/source scope, eye laterality, missed-visit caveat, and receipt.
- `ophthalmologydevice.oct_device_result_handoff_packet` (48/50): Prepare OCT result handoffs with device/source scope, image date caveat, retina-clinic recipient, and receipt.
- `ophthalmologydevice.home_tonometry_device_packet` (48/50): Validate home tonometry device packets with device/source scope, reading context, privacy boundary, and review receipt.
- `ophthalmologydispensing.glaucoma_drop_dispense_education_packet` (49/50): Track glaucoma drop dispensing with product/source scope, technique and contamination education, and receipt.
- `ophthalmologydispensing.ophthalmic_drop_storage_packet` (48/50): Check ophthalmic drop storage and expiry with product/source scope, contamination caveat, quarantine owner, and receipt.
- `ophthalmologydispensing.intravitreal_drug_cold_chain_packet` (49/50): Check intravitreal drug cold-chain packets with product/source scope, temperature caveat, delivery status, and receipt.
- `ophthalmologybenefits.glaucoma_test_benefit_packet` (48/50): Prepare glaucoma test benefit packets with screening/source scope, risk-factor caveat, payer status, and receipt.
- `ophthalmologybenefits.retinal_injection_benefit_packet` (49/50): Prepare retinal injection benefit packets with drug/source scope, diagnosis and site-of-care caveat, payer status, and receipt.
- `ophthalmologyauth.glaucoma_drop_prior_authorization_packet` (48/50): Prepare glaucoma drop prior authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.
- `ophthalmologyauth.anti_vegf_prior_authorization_packet` (50/50): Prepare anti-VEGF prior authorizations with retinal diagnosis/source scope, injection history, payer caveat, and receipt.
- `ophthalmologyadverseevent.eye_drop_adverse_event_packet` (49/50): Route eye-drop adverse events with product/source scope, ocular/systemic severity caveat, FDA context, and receipt.
- `ophthalmologyadverseevent.intravitreal_injection_event_packet` (50/50): Route intravitreal injection events with drug/source scope, vision-symptom severity caveat, FDA context, and receipt.
- `ophthalmologyrecall.ophthalmic_drug_device_recall_notice_packet` (50/50): Prepare ophthalmic drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `ophthalmologyadverseevent.intravitreal_injection_event_packet` - Intravitreal Injection Event Packet
- `ophthalmologyauth.anti_vegf_prior_authorization_packet` - Anti-VEGF Prior Authorization Packet
- `ophthalmologypharmacy.glaucoma_medication_history_packet` - Glaucoma Medication History Packet
- `ophthalmologypharmacy.retinal_medication_history_packet` - Retinal Medication History Packet
- `ophthalmologyrecall.ophthalmic_drug_device_recall_notice_packet` - Ophthalmic Drug Device Recall Notice Packet
- `retinapharmacy.amd_injection_handoff_packet` - AMD Injection Handoff Packet
- `retinapharmacy.anti_vegf_injection_history_packet` - Anti-VEGF Injection History Packet
- `retinapharmacy.diabetic_retinopathy_injection_handoff_packet` - Diabetic Retinopathy Injection Handoff Packet
- `retinapharmacy.post_injection_symptom_escalation_packet` - Post-Injection Symptom Escalation Packet
- `glaucomapharmacy.eye_drop_technique_check_packet` - Eye Drop Technique Check Packet
- `glaucomapharmacy.latanoprost_adherence_packet` - Latanoprost Adherence Packet
- `glaucomapharmacy.timolol_safety_review_packet` - Timolol Ophthalmic Safety Review Packet

## Teleon Takeaways

- Glaucoma workflows need patient, eye, laterality, drop product, adherence,
  intraocular-pressure, technique, education, and eye-care/pharmacist-review
  receipts.
- Retinal workflows need AMD/diabetic-retinopathy diagnosis, injection drug,
  interval, laterality, OCT/exam date, urgent symptom, and retina-clinic
  receipts.
- Ophthalmology device and cold-chain workflows need device identity, source,
  reading/image date, privacy, product, temperature, delivery, and reviewer
  receipts.
- Ophthalmology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and clinician-review
  receipts.

## Honest Gaps

- No package was installed and no NEI, CDC, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, ophthalmology EHR, pharmacy system, retina clinic system,
  device platform, payer portal, authorization platform, inventory system,
  messaging platform, or production eye-care system was executed or called by
  this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any ophthalmology pharmacy,
  glaucoma/retinal medication, injection, device, benefit, authorization,
  dispensing, adverse-event, messaging, recall, or production care integration
  is configured or healthy.
