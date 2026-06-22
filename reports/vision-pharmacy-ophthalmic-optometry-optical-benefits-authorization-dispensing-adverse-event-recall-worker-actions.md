# Vision Pharmacy, Ophthalmic Medications, Optometry Medication Support, Optical Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 119 completed: `2026-06-10T11:13:54Z`

This slice adds ophthalmic medication-history review, eye-drop administration
counseling, glaucoma drop adherence, dry-eye therapy review, contact-lens
solution safety, ocular-allergy medication support, post-cataract drop
schedules, anti-infective eye-drop review, steroid eye-drop monitoring, retinal
injection premedication, pediatric ophthalmic medication support, contact-lens
red-eye triage, myopia-control medication, diabetic-eye medication handoffs,
low-vision medication review, contact-lens solution dispensing, ophthalmic
sample logs, eye-drop storage and expiry checks, eye-drop adverse events,
contact-lens solution reactions, ophthalmic device-medication events,
ophthalmic medication coverage, contact-lens solution benefits, ophthalmic
medication prior authorization, and ophthalmic drug/device recall notices.

## Sources

- CDC Vision And Eye Health: https://www.cdc.gov/vision-health/
- NEI Dilated Eye Exam: https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam
- NEI Diabetic Retinopathy: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy
- NEI Glaucoma: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/glaucoma
- NEI Cataracts: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts
- NEI Age-Related Macular Degeneration: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration
- NEI Low Vision: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/low-vision
- NEI Children's Vision: https://www.nei.nih.gov/eye-health-information/healthy-vision/childrens-vision
- FDA Contact Lenses: https://www.fda.gov/medical-devices/consumer-products/contact-lenses
- FTC Eyeglass Rule: https://www.ftc.gov/business-guidance/resources/complying-eyeglass-rule
- FTC Contact Lens Rule: https://www.ftc.gov/business-guidance/resources/contact-lens-rule-guide-prescribers-sellers
- MedlinePlus Eye Care: https://medlineplus.gov/eyecare.html
- MedlinePlus Eye Diseases: https://medlineplus.gov/eyediseases.html
- MedlinePlus Eye Injuries: https://medlineplus.gov/eyeinjuries.html
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- Medicare Eye Exams: https://www.medicare.gov/coverage/eye-exams
- Medicare Glaucoma Tests: https://www.medicare.gov/coverage/glaucoma-tests
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `visionpharmacy.ophthalmic_medication_history_packet` (50/50): Prepare ophthalmic medication-history packets with active eye medication scope, allergy/condition caveat, optometrist/ophthalmologist/pharmacist review, and receipt.
- `visionpharmacy.eye_drop_administration_counseling_packet` (49/50): Prepare eye-drop administration counseling with drug/source scope, technique caveat, patient questions, reviewer, and receipt.
- `visionpharmacy.glaucoma_drop_adherence_packet` (50/50): Route glaucoma drop adherence packets with diagnosis/source scope, refill evidence, pressure-test caveat, clinician/pharmacist review, and receipt.
- `visionpharmacy.dry_eye_therapy_review_packet` (48/50): Review dry-eye therapy with symptom/source scope, medication/product caveat, authorized message boundary, and receipt.
- `visionpharmacy.contact_lens_solution_safety_packet` (49/50): Prepare contact-lens solution safety packets with product/source scope, hygiene caveat, prescription/device boundary, and receipt.
- `visionpharmacy.ocular_allergy_medication_packet` (48/50): Prepare ocular-allergy medication packets with symptom/drug source scope, contraindication caveat, clinician/pharmacist review, and receipt.
- `ophthalmicpharmacy.post_cataract_drop_schedule_packet` (50/50): Coordinate post-cataract drop schedules with procedure/source scope, regimen caveat, authorized reminder boundary, and receipt.
- `ophthalmicpharmacy.anti_infective_eye_drop_review_packet` (49/50): Route anti-infective eye-drop review with infection/source scope, drug caveat, escalation criteria, clinician review, and receipt.
- `ophthalmicpharmacy.steroid_eye_drop_monitoring_packet` (50/50): Monitor steroid eye-drop workflows with drug/source scope, risk caveat, follow-up owner, adverse-event context, and receipt.
- `ophthalmicpharmacy.retinal_injection_premedication_packet` (49/50): Prepare retinal-injection premedication packets with condition/procedure source scope, medication caveat, consent/review status, and receipt.
- `ophthalmicpharmacy.pediatric_ophthalmic_medication_packet` (49/50): Prepare pediatric ophthalmic medication packets with child/source scope, guardian consent, benefit caveat, clinician review, and receipt.
- `optometrypharmacy.contact_lens_red_eye_triage_packet` (50/50): Route contact-lens red-eye triage with symptom/device source scope, urgent caveat, authorized message, and receipt.
- `optometrypharmacy.myopia_control_medication_packet` (48/50): Prepare myopia-control medication packets with child/source scope, treatment caveat, guardian consent, and clinician receipt.
- `optometrypharmacy.diabetic_eye_medication_handoff_packet` (49/50): Prepare diabetic-eye medication handoffs with condition/source scope, medication caveat, care-team recipient, and receipt.
- `optometrypharmacy.low_vision_medication_review_packet` (48/50): Review low-vision medication support with functional/source scope, medication-access caveat, clinician/pharmacist review, and receipt.
- `opticaldispensing.contact_lens_solution_dispense_packet` (48/50): Track contact-lens solution dispensing with product/source scope, lens-prescription boundary, patient education, and receipt.
- `opticaldispensing.ophthalmic_sample_log_packet` (49/50): Maintain ophthalmic sample logs with product/source scope, custody, patient assignment, security boundary, and receipt.
- `opticaldispensing.eye_drop_storage_expiry_packet` (49/50): Check eye-drop storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.
- `visionadverseevent.eye_drop_adverse_event_packet` (50/50): Route eye-drop adverse events with drug/source scope, severity caveat, FDA reporting context, clinician/pharmacist review, and receipt.
- `visionadverseevent.contact_lens_solution_reaction_packet` (50/50): Route contact-lens solution reactions with product/device source scope, severity caveat, urgent escalation, and review receipt.
- `visionadverseevent.ophthalmic_device_medication_event_packet` (49/50): Route ophthalmic device plus medication events with device/drug source scope, severity caveat, reviewer, and receipt.
- `visionbenefits.ophthalmic_medication_coverage_packet` (48/50): Prepare ophthalmic medication coverage packets with payer/source scope, service/drug caveat, consent, and receipt.
- `visionbenefits.contact_lens_solution_benefit_packet` (47/50): Prepare contact-lens solution benefit packets with product/source scope, plan caveat, prescription boundary, and receipt.
- `visionauth.ophthalmic_medication_prior_authorization_packet` (49/50): Prepare ophthalmic medication prior-authorizations with drug/source scope, clinical evidence, payer caveat, and receipt.
- `visionrecall.ophthalmic_drug_device_recall_notice_packet` (50/50): Prepare ophthalmic drug/device recall notices with product/source scope, affected patient match, authorized message, and review receipt.

## Highest-Fit Candidates

- `ophthalmicpharmacy.post_cataract_drop_schedule_packet` - Post Cataract Drop Schedule Packet
- `ophthalmicpharmacy.steroid_eye_drop_monitoring_packet` - Steroid Eye Drop Monitoring Packet
- `optometrypharmacy.contact_lens_red_eye_triage_packet` - Contact Lens Red Eye Triage Packet
- `visionadverseevent.contact_lens_solution_reaction_packet` - Contact Lens Solution Reaction Packet
- `visionadverseevent.eye_drop_adverse_event_packet` - Eye Drop Adverse Event Packet
- `visionpharmacy.glaucoma_drop_adherence_packet` - Glaucoma Drop Adherence Packet
- `visionpharmacy.ophthalmic_medication_history_packet` - Ophthalmic Medication History Packet
- `visionrecall.ophthalmic_drug_device_recall_notice_packet` - Ophthalmic Drug Device Recall Notice Packet
- `ophthalmicpharmacy.anti_infective_eye_drop_review_packet` - Anti-Infective Eye Drop Review Packet
- `ophthalmicpharmacy.pediatric_ophthalmic_medication_packet` - Pediatric Ophthalmic Medication Packet
- `ophthalmicpharmacy.retinal_injection_premedication_packet` - Retinal Injection Premedication Packet
- `opticaldispensing.eye_drop_storage_expiry_packet` - Eye Drop Storage Expiry Packet

## Teleon Takeaways

- Vision pharmacy workflows need eye-medication, product, allergy, symptom,
  adherence, condition, and optometrist/ophthalmologist/pharmacist review
  receipts.
- Ophthalmic procedure workflows need cataract, infection, steroid-monitoring,
  retinal, pediatric, consent, guardian, and reminder-message receipts.
- Optometry and optical dispensing workflows need contact-lens, red-eye,
  myopia, diabetic-eye, low-vision, sample-custody, storage, expiry, and product
  safety receipts.
- Vision adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Vision benefit and authorization workflows need payer/source, product/service,
  clinical-evidence, financial-consent, and authorization receipts.

## Honest Gaps

- No package was installed and no CDC, NEI, FDA, FTC, DailyMed, RxNorm,
  MedlinePlus, Medicaid, Medicare, HealthCare.gov, CMS, HHS, NIST, Twilio,
  cloud resource, paid API, secret, browser, container, eye-care EHR,
  optometry system, ophthalmology system, optical dispensing system, pharmacy
  system, payer portal, authorization platform, inventory system, messaging
  platform, or production vision/pharmacy system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any vision pharmacy, ophthalmic,
  optometry, optical, benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
