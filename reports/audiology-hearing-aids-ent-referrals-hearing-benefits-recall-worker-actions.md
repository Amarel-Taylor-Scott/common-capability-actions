# Audiology, Hearing Aids, ENT Referrals, Hearing Benefits, And Recall Worker Actions

Batch 106 completed: `2026-06-10T09:29:23Z`

This slice adds audiology intake, hearing screening, comprehensive audiograms,
speech-recognition assessments, tympanometry/middle-ear routing, tinnitus
assessment/referral, noise-exposure hearing conservation, pediatric hearing
screening, ear-infection ENT referrals, sudden hearing-loss triage, OTC
hearing-aid eligibility, prescription fit verification, device orientation,
follow-up adjustment, battery/supply reorder, loss/damage repair, assistive
listening devices, cochlear implant candidacy, cochlear mapping follow-up, ENT
balance/dizziness referral, medical clearance for hearing aids, Medicare
hearing coverage, Medicaid EPSDT hearing packets, Marketplace hearing benefit
packets, and annual hearing-check recall.

## Sources

- NIDCD Hearing Aids: https://www.nidcd.nih.gov/health/hearing-aids
- NIDCD Assistive Devices: https://www.nidcd.nih.gov/health/assistive-devices-people-hearing-voice-speech-or-language-disorders
- NIDCD Age-Related Hearing Loss: https://www.nidcd.nih.gov/health/age-related-hearing-loss
- NIDCD Noise-Induced Hearing Loss: https://www.nidcd.nih.gov/health/noise-induced-hearing-loss
- NIDCD Tinnitus: https://www.nidcd.nih.gov/health/tinnitus
- NIDCD Ear Infections In Children: https://www.nidcd.nih.gov/health/ear-infections-children
- NIDCD Sudden Deafness: https://www.nidcd.nih.gov/health/sudden-deafness
- NIDCD Cochlear Implants: https://www.nidcd.nih.gov/health/cochlear-implants
- NIDCD Balance Disorders: https://www.nidcd.nih.gov/health/balance-disorders
- FDA Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/hearing-aids
- FDA OTC Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/otc-hearing-aids-what-you-should-know
- FDA Cochlear Implants: https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants
- CDC Hearing Loss In Children: https://www.cdc.gov/hearing-loss-children/
- CDC NIOSH Noise And Hearing Loss Prevention: https://www.cdc.gov/niosh/noise/
- OSHA Occupational Noise Exposure: https://www.osha.gov/noise
- MedlinePlus Hearing Disorders And Deafness: https://medlineplus.gov/hearingdisordersanddeafness.html
- MedlinePlus Hearing Aids: https://medlineplus.gov/hearingaids.html
- MedlinePlus Dizziness And Vertigo: https://medlineplus.gov/dizzinessandvertigo.html
- Medicare Hearing Aids: https://www.medicare.gov/coverage/hearing-aids
- Medicare Hearing And Balance Exams: https://www.medicare.gov/coverage/hearing-balance-exams
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `audiology.intake_case_history_packet` (50/50): Prepare audiology intake with hearing history, communication goals, medications/exposures, privacy scope, and receipt.
- `audiology.hearing_screening_packet` (49/50): Track hearing screening with age/context, screening source, result scope, referral caveat, and receipt.
- `audiology.comprehensive_audiogram_packet` (50/50): Assemble audiogram records with test scope, thresholds, interpretation caveat, privacy boundary, and audiologist receipt.
- `audiology.speech_recognition_assessment_packet` (48/50): Capture speech-recognition assessment results with listening context, test caveat, communication goal, and receipt.
- `audiology.tympanometry_middle_ear_packet` (49/50): Route middle-ear assessment findings with test scope, pediatric/adult context, referral caveat, and receipt.
- `audiology.tinnitus_assessment_referral_packet` (49/50): Prepare tinnitus assessment/referral packets with symptom scope, non-diagnostic caveat, follow-up path, and receipt.
- `audiology.noise_exposure_conservation_packet` (50/50): Build noise-exposure and hearing-conservation packets with source, exposure context, protection plan, and receipt.
- `audiology.pediatric_hearing_screening_packet` (49/50): Prepare pediatric hearing-screening packets with caregiver consent, age/source context, EPSDT caveat, and receipt.
- `audiology.ear_infection_ent_referral_packet` (49/50): Route recurrent or concerning ear-infection referrals with symptom/source scope, records, consent, and receipt.
- `audiology.sudden_hearing_loss_triage_packet` (50/50): Triage sudden hearing-loss reports with urgency caveat, contact method, escalation status, and receipt.
- `hearingaid.otc_eligibility_packet` (50/50): Assess OTC hearing-aid eligibility boundaries with FDA source, adult/self-fit caveat, red-flag referral, and receipt.
- `hearingaid.prescription_fit_verification_packet` (49/50): Verify prescription hearing-aid fitting with audiogram scope, device source, fitting goals, follow-up status, and receipt.
- `hearingaid.device_orientation_packet` (48/50): Create hearing-aid orientation packets with device model scope, care/use instructions, safety caveat, and receipt.
- `hearingaid.followup_adjustment_packet` (49/50): Track hearing-aid follow-up adjustments with listening goal, issue scope, appointment/message boundary, and receipt.
- `hearingaid.battery_supplies_reorder_packet` (48/50): Route hearing-aid battery or supply reorders with device compatibility, order scope, message boundary, and receipt.
- `hearingaid.loss_damage_repair_packet` (48/50): Coordinate hearing-aid loss/damage repair with device identity, warranty/benefit caveat, privacy scope, and receipt.
- `hearingaid.assistive_listening_device_packet` (48/50): Prepare assistive-listening device options with communication goals, source caveat, privacy boundary, and receipt.
- `cochlear.candidacy_referral_packet` (50/50): Route cochlear-implant candidacy referrals with audiogram/source scope, device caveat, consent, and specialist receipt.
- `cochlear.device_mapping_followup_packet` (49/50): Track cochlear-device mapping follow-ups with device/program scope, appointment state, message boundary, and receipt.
- `ent.balance_dizziness_referral_packet` (49/50): Prepare balance/dizziness referrals with symptom scope, exam coverage caveat, records, and receipt.
- `ent.medical_clearance_hearing_aid_packet` (49/50): Prepare hearing-aid medical-clearance packets with red-flag review, waiver/consent status, records scope, and receipt.
- `hearingbenefits.medicare_coverage_packet` (49/50): Review Medicare hearing coverage with device/exam source, service scope, exception caveat, and receipt.
- `hearingbenefits.medicaid_epsdt_packet` (49/50): Summarize Medicaid hearing context with EPSDT source, pediatric screening/treatment scope, eligibility caveat, and receipt.
- `hearingbenefits.marketplace_benefit_packet` (48/50): Prepare Marketplace hearing benefit packets with plan/source scope, pediatric/adult caveat, service boundary, and receipt.
- `hearingrecall.annual_hearing_check_packet` (49/50): Send annual hearing-check recall reminders with due status, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.

## Highest-Fit Candidates

- `audiology.comprehensive_audiogram_packet` - Comprehensive Audiogram Packet
- `audiology.intake_case_history_packet` - Audiology Intake Case History Packet
- `audiology.noise_exposure_conservation_packet` - Noise Exposure Conservation Packet
- `audiology.sudden_hearing_loss_triage_packet` - Sudden Hearing Loss Triage Packet
- `cochlear.candidacy_referral_packet` - Cochlear Implant Candidacy Referral Packet
- `hearingaid.otc_eligibility_packet` - OTC Hearing Aid Eligibility Packet
- `audiology.ear_infection_ent_referral_packet` - Ear Infection ENT Referral Packet
- `audiology.hearing_screening_packet` - Hearing Screening Packet
- `audiology.pediatric_hearing_screening_packet` - Pediatric Hearing Screening Packet
- `audiology.tinnitus_assessment_referral_packet` - Tinnitus Assessment Referral Packet
- `audiology.tympanometry_middle_ear_packet` - Tympanometry Middle Ear Packet
- `cochlear.device_mapping_followup_packet` - Cochlear Device Mapping Follow-Up Packet

## Teleon Takeaways

- Audiology workflows need intake, screening, audiogram, test scope,
  interpretation, referral, noise exposure, pediatric, urgent triage, and
  clinician review receipts.
- Hearing-aid workflows need device/source, OTC eligibility, red-flag review,
  fitting, orientation, adjustment, repair, supplies, and patient education
  receipts.
- Cochlear and ENT workflows need implanted-device caveats, specialist review,
  mapping, balance/dizziness symptom scope, record-sharing, and referral
  receipts.
- Benefits and recall workflows need payer/source, plan/service scope, device
  coverage caveat, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, appointment, and message receipts.

## Honest Gaps

- No package was installed and no NIDCD, FDA, CDC, NIOSH, OSHA, MedlinePlus,
  Medicare, Medicaid, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, audiology practice-management system, EHR,
  audiometer, hearing-aid programming system, device vendor, payer portal,
  benefits platform, messaging system, cochlear implant clinic, ENT practice,
  or production hearing-care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any audiology, hearing aid, cochlear,
  ENT, benefits, recall, messaging, payer, or production hearing-care
  integration is configured or healthy.
