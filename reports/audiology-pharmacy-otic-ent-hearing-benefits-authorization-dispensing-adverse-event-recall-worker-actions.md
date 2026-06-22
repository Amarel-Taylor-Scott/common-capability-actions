# Audiology Pharmacy, Otic Medications, ENT Medication Support, Hearing Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 120 completed: `2026-06-10T11:20:58Z`

This slice adds ototoxic medication-history review, ear-medication
reconciliation, tinnitus medication review, vertigo medication review,
hearing-change medication escalation, otic antibiotic-drop counseling, otic
steroid-drop monitoring, cerumenolytic use support, ear-pain analgesic support,
pediatric otitis media medication packets, otitis externa medication packets,
sinusitis medication handoffs, allergic-rhinitis hearing-symptom medication
support, eustachian-tube medication support, post-tympanostomy drop schedules,
cochlear implant medication-safety review, hearing-aid cleaning supply
dispensing, battery safe-storage support, otic product storage and expiry,
otic-drop adverse events, hearing-aid skin reactions, cochlear implant
device-medication events, otic medication coverage, otic medication prior
authorization, and hearing-device or otic-drug recall notices.

## Sources

- NIDCD Hearing Aids: https://www.nidcd.nih.gov/health/hearing-aids
- NIDCD Tinnitus: https://www.nidcd.nih.gov/health/tinnitus
- NIDCD Ear Infections In Children: https://www.nidcd.nih.gov/health/ear-infections-children
- NIDCD Sudden Deafness: https://www.nidcd.nih.gov/health/sudden-deafness
- NIDCD Cochlear Implants: https://www.nidcd.nih.gov/health/cochlear-implants
- NIDCD Balance Disorders: https://www.nidcd.nih.gov/health/balance-disorders
- FDA Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/hearing-aids
- FDA OTC Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/otc-hearing-aids-what-you-should-know
- FDA Cochlear Implants: https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- MedlinePlus Hearing Disorders And Deafness: https://medlineplus.gov/hearingdisordersanddeafness.html
- MedlinePlus Hearing Aids: https://medlineplus.gov/hearingaids.html
- MedlinePlus Dizziness And Vertigo: https://medlineplus.gov/dizzinessandvertigo.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- Medicare Hearing Aids: https://www.medicare.gov/coverage/hearing-aids
- Medicare Hearing And Balance Exams: https://www.medicare.gov/coverage/hearing-balance-exams
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `audiologypharmacy.ototoxic_medication_history_packet` (50/50): Prepare ototoxic medication-history packets with hearing-change scope, medication/source caveat, prescriber/audiology/pharmacist review, and receipt.
- `audiologypharmacy.ear_medication_reconciliation_packet` (49/50): Reconcile ear-related medications with active list, indication/source scope, duplication caveat, reviewer, and receipt.
- `audiologypharmacy.tinnitus_medication_review_packet` (49/50): Review tinnitus medication context with symptom/source scope, medication caveat, referral status, and receipt.
- `audiologypharmacy.vertigo_medication_review_packet` (49/50): Review vertigo medication support with symptom/source scope, fall-risk caveat, medication review, and receipt.
- `audiologypharmacy.hearing_change_medication_escalation_packet` (50/50): Escalate hearing-change medication concerns with urgent caveat, medication/source scope, authorized message, and receipt.
- `oticpharmacy.otic_antibiotic_drop_counseling_packet` (49/50): Prepare otic antibiotic-drop counseling with infection/source scope, administration caveat, stewardship context, and receipt.
- `oticpharmacy.otic_steroid_drop_monitoring_packet` (49/50): Monitor otic steroid-drop workflows with product/source scope, adverse-event caveat, follow-up owner, and receipt.
- `oticpharmacy.cerumenolytic_use_packet` (48/50): Prepare cerumenolytic use packets with symptom/product source scope, contraindication caveat, escalation criteria, and receipt.
- `oticpharmacy.ear_pain_analgesic_packet` (48/50): Prepare ear-pain analgesic packets with symptom/source scope, age caveat, medication review, and receipt.
- `oticpharmacy.pediatric_otitis_media_medication_packet` (50/50): Route pediatric otitis media medication packets with caregiver consent, infection/source scope, antibiotic caveat, and receipt.
- `oticpharmacy.otitis_externa_medication_packet` (49/50): Prepare otitis externa medication packets with ear-canal/source scope, drop-use caveat, follow-up criteria, and receipt.
- `entpharmacy.sinusitis_medication_handoff_packet` (48/50): Prepare sinusitis medication handoffs with symptom/source scope, antibiotic stewardship caveat, care-team recipient, and receipt.
- `entpharmacy.allergic_rhinitis_hearing_symptom_packet` (48/50): Prepare allergic-rhinitis hearing-symptom medication packets with symptom/source scope, medication caveat, and reviewer receipt.
- `entpharmacy.eustachian_tube_medication_packet` (48/50): Route eustachian-tube medication support with symptom/source scope, ear-pressure caveat, clinician review, and receipt.
- `entpharmacy.post_tympanostomy_drop_schedule_packet` (49/50): Coordinate post-tympanostomy drop schedules with procedure/source scope, caregiver message boundary, and receipt.
- `entpharmacy.cochlear_implant_medication_safety_packet` (49/50): Route cochlear-implant medication-safety reviews with device/source scope, infection caveat, specialist review, and receipt.
- `hearingdispensing.hearing_aid_cleaning_supply_dispense_packet` (48/50): Track hearing-aid cleaning supply dispensing with device/source scope, compatibility caveat, patient education, and receipt.
- `hearingdispensing.battery_safe_storage_packet` (48/50): Prepare hearing-device battery safe-storage packets with device/source scope, household risk caveat, education status, and receipt.
- `hearingdispensing.otic_product_storage_expiry_packet` (49/50): Check otic product storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.
- `hearingadverseevent.otic_drop_adverse_event_packet` (50/50): Route otic-drop adverse events with drug/source scope, severity caveat, FDA reporting context, clinician/pharmacist review, and receipt.
- `hearingadverseevent.hearing_aid_skin_reaction_packet` (49/50): Route hearing-aid skin reaction packets with device/source scope, severity caveat, fit/material review, and receipt.
- `hearingadverseevent.cochlear_implant_device_medication_event_packet` (50/50): Route cochlear implant device-medication events with implanted-device/drug scope, severity caveat, specialist review, and receipt.
- `hearingbenefits.otic_medication_coverage_packet` (48/50): Prepare otic medication coverage packets with payer/source scope, service/drug caveat, consent, and receipt.
- `hearingauth.otic_medication_prior_authorization_packet` (49/50): Prepare otic medication prior-authorizations with drug/source scope, clinical evidence, payer caveat, and receipt.
- `hearingrecall.hearing_device_otic_drug_recall_notice_packet` (50/50): Prepare hearing-device or otic-drug recall notices with product/source scope, affected patient match, authorized message, and review receipt.

## Highest-Fit Candidates

- `audiologypharmacy.hearing_change_medication_escalation_packet` - Hearing Change Medication Escalation Packet
- `audiologypharmacy.ototoxic_medication_history_packet` - Ototoxic Medication History Packet
- `hearingadverseevent.cochlear_implant_device_medication_event_packet` - Cochlear Implant Device Medication Event Packet
- `hearingadverseevent.otic_drop_adverse_event_packet` - Otic Drop Adverse Event Packet
- `hearingrecall.hearing_device_otic_drug_recall_notice_packet` - Hearing Device Otic Drug Recall Notice Packet
- `oticpharmacy.pediatric_otitis_media_medication_packet` - Pediatric Otitis Media Medication Packet
- `audiologypharmacy.ear_medication_reconciliation_packet` - Ear Medication Reconciliation Packet
- `audiologypharmacy.tinnitus_medication_review_packet` - Tinnitus Medication Review Packet
- `audiologypharmacy.vertigo_medication_review_packet` - Vertigo Medication Review Packet
- `entpharmacy.cochlear_implant_medication_safety_packet` - Cochlear Implant Medication Safety Packet
- `entpharmacy.post_tympanostomy_drop_schedule_packet` - Post Tympanostomy Drop Schedule Packet
- `hearingadverseevent.hearing_aid_skin_reaction_packet` - Hearing Aid Skin Reaction Packet

## Teleon Takeaways

- Audiology pharmacy workflows need medication, hearing-change, tinnitus,
  vertigo, ototoxicity, urgency, and clinician/pharmacist review receipts.
- Otic medication workflows need condition, age/caregiver, administration,
  antibiotic stewardship, follow-up, and reviewer receipts.
- ENT medication workflows need symptom, procedure, device, implanted-device,
  authorized-recipient, specialist-review, and message receipts.
- Hearing dispensing and adverse-event workflows need product, device, storage,
  expiry, severity, FDA reporting context, and reviewer receipts.
- Hearing benefit, authorization, and recall workflows need payer/source,
  product/service, clinical evidence, affected-patient match, financial consent,
  authorized recipient, opt-out, and notice receipts.

## Honest Gaps

- No package was installed and no NIDCD, FDA, DailyMed, RxNorm, MedlinePlus,
  CDC, Medicare, Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, audiology EHR, ENT system, hearing-aid
  dispensing system, cochlear implant system, pharmacy system, payer portal,
  authorization platform, inventory system, messaging platform, or production
  audiology/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any audiology pharmacy, otic medication,
  ENT medication, hearing benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
