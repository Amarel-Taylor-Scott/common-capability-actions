# Public Health Outreach, Immunization, Screening, Community Clinics, And Prevention Worker Actions

Batch 101 completed: `2026-06-10T08:48:29Z`

This slice adds public-health outreach consent, language-access materials,
community event registration, community health worker follow-up, health-equity
outreach, immunization schedule review, vaccine finder referrals, VIS consent,
vaccine storage excursions, school clinic rosters, reminder-recall,
cancer-screening referrals, blood-pressure screening follow-up, diabetes
prevention referrals, HIV/STI testing referrals, screening-result follow-up
boundaries, FQHC locator referrals, sliding-fee screening, uninsured new-patient
packets, mobile clinic events, 340B/coverage boundaries, tobacco cessation,
lead screening, falls prevention, and overdose/naloxone education referrals.

## Sources

- CDC Vaccines and Immunizations: https://www.cdc.gov/vaccines/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccine Storage and Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/index.html
- Vaccines.gov: https://www.vaccines.gov/
- CDC Cancer Screening: https://www.cdc.gov/cancer/screening/
- CDC High Blood Pressure: https://www.cdc.gov/high-blood-pressure/
- CDC National Diabetes Prevention Program: https://www.cdc.gov/diabetes-prevention/
- CDC HIV Testing: https://www.cdc.gov/hiv/testing/index.html
- CDC STI Testing: https://www.cdc.gov/sti/testing/index.html
- CDC Quit Smoking: https://www.cdc.gov/tobacco/campaign/tips/quit-smoking/index.html
- CDC Lead Prevention: https://www.cdc.gov/lead-prevention/
- CDC Older Adult Falls: https://www.cdc.gov/falls/
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- CDC Health Literacy: https://www.cdc.gov/health-literacy/
- CDC Community Health Workers: https://www.cdc.gov/chronic-disease/php/community-health-workers/index.html
- HRSA Find a Health Center: https://findahealthcenter.hrsa.gov/
- HRSA Health Center Program: https://bphc.hrsa.gov/about-health-centers/health-center-program
- HRSA Sliding Fee Discount Program: https://bphc.hrsa.gov/compliance/site-visits/site-visit-protocol/sliding-fee-discount-program
- HRSA 340B Drug Pricing Program: https://www.hrsa.gov/opa
- HHS Civil Rights for Individuals: https://www.hhs.gov/civil-rights/for-individuals/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `publichealth.outreach_campaign_consent_packet` (49/50): Prepare public-health outreach messages with audience, consent, language level, opt-out, privacy scope, and receipt.
- `publichealth.language_access_material_packet` (48/50): Review public-health materials with language-access need, reading level, accessibility caveat, source, and receipt.
- `publichealth.community_event_registration_packet` (48/50): Coordinate community health events with registration, location, reminder consent, service scope, and receipt.
- `publichealth.community_health_worker_followup_packet` (49/50): Route community health worker follow-ups with client goal, referral boundary, privacy scope, escalation owner, and receipt.
- `publichealth.health_equity_outreach_packet` (48/50): Review outreach plans for access barriers, service area, language need, clinic referral, and source receipt.
- `immunization.schedule_review_packet` (50/50): Review immunization schedules with age/risk caveat, vaccine source, patient privacy scope, and clinician-review receipt.
- `immunization.vaccine_finder_referral_packet` (49/50): Route vaccine-location referrals with vaccine type, location source, eligibility caveat, message consent, and receipt.
- `immunization.vis_consent_packet` (50/50): Prepare immunization consent with VIS source, patient/guardian status, vaccine, privacy scope, and receipt.
- `immunization.storage_temperature_excursion_packet` (50/50): Record vaccine storage excursions with temperature log, affected lot scope, hold/use decision caveat, and reviewer receipt.
- `immunization.school_clinic_roster_packet` (49/50): Prepare school clinic rosters with guardian consent, vaccine schedule source, minimum-necessary roster data, and receipt.
- `immunization.reminder_recall_packet` (49/50): Send immunization reminders with schedule source, recipient consent, no-diagnosis message boundary, and receipt.
- `screening.cancer_referral_packet` (49/50): Route cancer-screening referrals with screening type, age/risk caveat, clinic source, privacy scope, and receipt.
- `screening.blood_pressure_followup_packet` (49/50): Route blood-pressure screening follow-ups with reading category caveat, clinic referral, message consent, and receipt.
- `screening.diabetes_prevention_referral_packet` (49/50): Route diabetes-prevention referrals with risk/screener caveat, recognized-program source, follow-up consent, and receipt.
- `screening.hiv_sti_testing_referral_packet` (50/50): Route HIV/STI testing referrals with confidential contact, testing source, privacy boundary, and reviewer receipt.
- `screening.results_followup_boundary_packet` (50/50): Control screening-result follow-ups with authorized recipient, result scope, message boundary, escalation owner, and receipt.
- `communityclinic.fqhc_locator_referral_packet` (49/50): Match clients to health centers with service need, location, language/access need, clinic source timestamp, and receipt.
- `communityclinic.sliding_fee_screening_packet` (49/50): Prepare sliding-fee screening with household size, income-document scope, privacy boundary, clinic policy caveat, and receipt.
- `communityclinic.uninsured_new_patient_packet` (49/50): Prepare uninsured new-patient packets with clinic source, intake scope, privacy boundary, eligibility caveat, and receipt.
- `communityclinic.mobile_clinic_event_packet` (48/50): Coordinate mobile clinic events with service menu, location, outreach language, reminder consent, and receipt.
- `communityclinic.coverage_340b_boundary_packet` (48/50): Review 340B or clinic coverage questions with program-source caveat, patient relationship boundary, privacy scope, and receipt.
- `prevention.tobacco_cessation_referral_packet` (49/50): Route tobacco-cessation referrals with client goal, resource source, follow-up consent, and receipt.
- `prevention.lead_screening_referral_packet` (49/50): Route lead-screening referrals with child/household scope, exposure caveat, clinic source, privacy boundary, and receipt.
- `prevention.falls_prevention_referral_packet` (48/50): Route falls-prevention referrals with risk factors, home-safety caveat, CHW/clinic source, and receipt.
- `prevention.naloxone_overdose_education_packet` (50/50): Route overdose-prevention education with naloxone resource source, safety caveat, privacy boundary, and reviewer receipt.

## Highest-Fit Candidates

- `immunization.schedule_review_packet` - Immunization Schedule Review Packet
- `immunization.storage_temperature_excursion_packet` - Immunization Storage Temperature Excursion Packet
- `immunization.vis_consent_packet` - Vaccine Information Statement Consent Packet
- `prevention.naloxone_overdose_education_packet` - Naloxone Overdose Education Packet
- `screening.hiv_sti_testing_referral_packet` - HIV STI Testing Referral Packet
- `screening.results_followup_boundary_packet` - Screening Results Follow-Up Boundary Packet
- `communityclinic.fqhc_locator_referral_packet` - FQHC Locator Referral Packet
- `communityclinic.sliding_fee_screening_packet` - Community Clinic Sliding Fee Screening Packet
- `communityclinic.uninsured_new_patient_packet` - Uninsured Community Clinic New Patient Packet
- `immunization.reminder_recall_packet` - Immunization Reminder Recall Packet
- `immunization.school_clinic_roster_packet` - School Immunization Clinic Roster Packet
- `immunization.vaccine_finder_referral_packet` - Vaccine Finder Referral Packet

## Teleon Takeaways

- Public-health outreach workflows need source, consent, language-access,
  opt-out, privacy, and accessibility receipts.
- Immunization workflows need CDC schedule, VIS, consent, roster, vaccine
  location, lot/storage, reminder, and reviewer receipts.
- Screening workflows need non-diagnostic caveats, clinic handoffs, result
  boundaries, confidential contact, privacy, and follow-up receipts.
- Community clinic and prevention workflows need HRSA source, service area,
  sliding-fee, uninsured intake, mobile-clinic, 340B/program-boundary, and
  sensitive prevention referral receipts.

## Honest Gaps

- No package was installed and no CDC, Vaccines.gov, HRSA, HHS, NIST, Twilio,
  cloud resource, paid API, secret, browser, container, immunization registry,
  EHR, lab system, community clinic system, vaccine inventory system, public
  health outreach platform, payment system, messaging system, or production
  prevention system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any public health, immunization,
  screening, community clinic, vaccine, lab, outreach, referral, messaging, or
  production prevention integration is configured or healthy.
