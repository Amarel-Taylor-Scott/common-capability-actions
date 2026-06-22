# Vision, Optometry, Ophthalmology, Eye Exams, Eyewear, Benefits, And Recall Worker Actions

Batch 105 completed: `2026-06-10T09:22:08Z`

This slice adds eye-exam intake, visual-acuity screening, refraction
prescription release, eyeglass order/fitting, contact-lens fit and safety,
dilated eye exams, diabetic eye exam recall, glaucoma screening follow-up,
cataract referral, macular degeneration monitoring, dry-eye follow-up,
pediatric vision screening, low-vision services, eye-injury triage,
teleophthalmology image review, ophthalmology surgery prior authorization,
postoperative follow-up, retinal imaging release, optometry referrals, lens
benefit orders, contact-lens reorders, Medicaid vision, Medicare eye exam,
Marketplace vision, and annual eye exam recall packets.

## Sources

- CDC Vision Health: https://www.cdc.gov/vision-health/
- NEI Get A Dilated Eye Exam: https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam
- NEI Diabetic Retinopathy: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy
- NEI Glaucoma: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/glaucoma
- NEI Cataracts: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts
- NEI Age-Related Macular Degeneration: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration
- NEI Low Vision: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/low-vision
- NEI Children's Vision: https://www.nei.nih.gov/eye-health-information/healthy-vision/childrens-vision
- FDA Contact Lenses: https://www.fda.gov/medical-devices/consumer-products/contact-lenses
- FTC Complying With The Eyeglass Rule: https://www.ftc.gov/business-guidance/resources/complying-eyeglass-rule
- FTC Contact Lens Rule: https://www.ftc.gov/business-guidance/resources/contact-lens-rule-guide-prescribers-sellers
- MedlinePlus Eye Care: https://medlineplus.gov/eyecare.html
- MedlinePlus Eye Diseases: https://medlineplus.gov/eyediseases.html
- MedlinePlus Eye Injuries: https://medlineplus.gov/eyeinjuries.html
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- Medicare Eye Exams: https://www.medicare.gov/coverage/eye-exams
- Medicare Glaucoma Tests: https://www.medicare.gov/coverage/glaucoma-tests
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- OSHA Eye And Face Protection: https://www.osha.gov/eye-face-protection
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- HL7 FHIR: https://hl7.org/fhir/

## New Actions

- `vision.eye_exam_intake_packet` (50/50): Prepare eye-exam intake with patient history, vision concerns, medications/allergies, consent, privacy scope, and receipt.
- `vision.visual_acuity_screening_packet` (49/50): Track visual-acuity screening with age/context, screening source, result scope, referral caveat, and receipt.
- `vision.refraction_prescription_packet` (49/50): Prepare refraction prescription records with prescription scope, release requirement source, patient request, and receipt.
- `vision.eyeglass_order_fit_packet` (48/50): Coordinate eyeglass order and fit with prescription scope, lens/frame order state, fitting caveat, and receipt.
- `vision.contact_lens_fit_safety_packet` (50/50): Prepare contact-lens fit and safety packets with prescription source, device caveat, hygiene instructions, and receipt.
- `vision.dilated_eye_exam_packet` (50/50): Prepare dilated-eye-exam packets with risk/source context, exam scope, patient instructions, and clinician receipt.
- `vision.diabetic_eye_exam_recall_packet` (50/50): Send diabetic-eye-exam recall with due status, coverage/source caveat, authorized recipient, opt-out, and receipt.
- `vision.glaucoma_screening_followup_packet` (50/50): Route glaucoma screening follow-up with risk/source context, test scope, urgency caveat, message boundary, and receipt.
- `vision.cataract_referral_packet` (49/50): Prepare cataract referral packets with symptom/source context, exam records, recipient scope, and receipt.
- `vision.macular_degeneration_monitor_packet` (49/50): Track macular degeneration monitoring with condition source, symptom-change caveat, follow-up status, and receipt.
- `vision.dry_eye_followup_packet` (48/50): Route dry-eye follow-up with symptom scope, non-diagnostic caveat, treatment-plan owner, message boundary, and receipt.
- `vision.pediatric_vision_screening_packet` (49/50): Prepare pediatric vision-screening packets with age/source context, caregiver consent, benefit caveat, and receipt.
- `vision.low_vision_services_packet` (49/50): Coordinate low-vision services with functional-goal scope, referral/resource source, privacy boundary, and receipt.
- `vision.eye_injury_triage_packet` (50/50): Triage eye injuries with urgency caveat, exposure/protection context, contact method, escalation status, and receipt.
- `vision.teleophthalmology_image_review_packet` (50/50): Review teleophthalmology image workflows with consent, image scope, exchange method, security boundary, and receipt.
- `ophthalmology.surgery_priorauth_packet` (49/50): Prepare ophthalmology surgery prior-auth packets with procedure scope, payer source, records, consent boundary, and receipt.
- `ophthalmology.postop_followup_packet` (49/50): Track postop eye-care follow-up with procedure scope, symptom caveat, appointment/message boundary, and receipt.
- `ophthalmology.retinal_imaging_release_packet` (49/50): Release retinal imaging records with requester identity, image/report scope, exchange method, privacy boundary, and receipt.
- `optometry.practice_referral_packet` (48/50): Prepare optometry-to-ophthalmology referrals with reason, records scope, patient consent, appointment status, and receipt.
- `eyewear.lens_benefit_order_packet` (48/50): Coordinate lens benefit orders with prescription source, benefit/plan scope, order status, coverage caveat, and receipt.
- `eyewear.contact_lens_reorder_packet` (48/50): Route contact-lens reorders with valid prescription source, verification status, safety caveat, message boundary, and receipt.
- `visionbenefits.medicaid_vision_packet` (49/50): Summarize Medicaid vision context with EPSDT/source caveat, service scope, eligibility status, and receipt.
- `visionbenefits.medicare_eye_exam_packet` (49/50): Review Medicare eye-exam coverage with condition/test source, service scope, exception caveat, and receipt.
- `visionbenefits.marketplace_vision_packet` (48/50): Prepare Marketplace vision coverage packets with essential-benefit source, pediatric/adult caveat, plan scope, and receipt.
- `visionrecall.annual_eye_exam_recall_packet` (49/50): Send annual eye-exam recall reminders with due status, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.

## Highest-Fit Candidates

- `vision.contact_lens_fit_safety_packet` - Contact Lens Fit Safety Packet
- `vision.diabetic_eye_exam_recall_packet` - Diabetic Eye Exam Recall Packet
- `vision.dilated_eye_exam_packet` - Dilated Eye Exam Packet
- `vision.eye_exam_intake_packet` - Eye Exam Intake Packet
- `vision.eye_injury_triage_packet` - Eye Injury Triage Packet
- `vision.glaucoma_screening_followup_packet` - Glaucoma Screening Follow-Up Packet
- `vision.teleophthalmology_image_review_packet` - Teleophthalmology Image Review Packet
- `ophthalmology.postop_followup_packet` - Ophthalmology Postoperative Follow-Up Packet
- `ophthalmology.retinal_imaging_release_packet` - Retinal Imaging Release Packet
- `ophthalmology.surgery_priorauth_packet` - Ophthalmology Surgery Prior Authorization Packet
- `vision.cataract_referral_packet` - Cataract Referral Packet
- `vision.low_vision_services_packet` - Low Vision Services Packet

## Teleon Takeaways

- Vision workflows need intake, screening, exam, prescription, eyewear, contact
  lens, device/safety, condition, referral, and clinician review receipts.
- Ophthalmology workflows need dilation, retinal/teleophthalmology image,
  surgery prior authorization, postop, release, security, exchange, and privacy
  receipts.
- Benefits and eyewear workflows need payer/source, plan/service scope,
  prescription verification, order state, coverage caveat, financial consent,
  and receipt.
- Recall workflows need due status, authorized recipient, opt-out,
  no-sensitive-copy, appointment scope, and message receipts.

## Honest Gaps

- No package was installed and no CDC, NEI, FDA, FTC, MedlinePlus, Medicaid,
  Medicare, HealthCare.gov, CMS, OSHA, HHS, NIST, Twilio, HL7, cloud resource,
  paid API, secret, browser, container, optometry practice-management system,
  EHR, imaging system, payer portal, benefits platform, eyewear lab, contact
  lens seller, messaging system, or production vision/ophthalmology system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any vision, optometry, ophthalmology,
  eyewear, benefits, recall, messaging, payer, or production practice
  integration is configured or healthy.
