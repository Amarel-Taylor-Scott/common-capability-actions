# School Health Clinic, Student Injury, Immunization, Testing, Benefits, Authorization, Adverse-Event, Family Messaging, And Recall Worker Actions

Batch 154 completed: `2026-06-10T15:57:54Z`

This slice adds school nurse intake, student health-record release, chronic
condition action plans, emergency contact/guardian authorization, school
medication administration authorization, rescue-medication availability, field
trip medication packets, diabetes supply/medication packets, concussion
return-to-learn, playground/sports injury triage, first-aid family
notifications, immunization record gaps, VFC eligibility referrals, VIS
delivery consent, respiratory virus test follow-up, screening result
Medicaid school-based service packets, school health service
documentation, medication administration consent, school health referral
authorization, medication reactions, vaccine adverse events, family aftercare
instructions, medication refill/supply reminders, medication recall notices,
and vaccine-clinic recall/safety notices.

## Sources

- CDC Healthy Schools: https://www.cdc.gov/healthy-schools/about/index.html
- CDC HEADS UP: https://www.cdc.gov/heads-up/
- CMS Medicaid School-Based Services Guidance: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23006.pdf
- FERPA: https://studentprivacy.ed.gov/ferpa
- Eligible Student Guide To FERPA: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccines For Children Program: https://www.cdc.gov/vaccines-for-children/
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `schoolhealth.nurse_visit_intake_privacy_packet` (50/50): Prepare school nurse visit intake packets with student, guardian, presenting concern, FERPA/HIPAA boundary, and receipt.
- `schoolhealth.student_health_record_release_packet` (50/50): Review student health-record release packets with education-record scope, health-record scope, consent, recipient, and receipt.
- `schoolhealth.chronic_condition_action_plan_packet` (49/50): Prepare school chronic-condition action plans with condition, medication, emergency action, guardian consent, privacy boundary, and receipt.
- `schoolhealth.emergency_contact_guardian_authorization_packet` (48/50): Prepare emergency contact and guardian authorization packets with contact priority, consent, communication boundary, and receipt.
- `schoolmedication.medication_administration_authorization_packet` (50/50): Prepare school medication administration authorizations with medication vocabulary, dose/time, prescriber/guardian authorization, and receipt.
- `schoolmedication.rescue_medication_availability_packet` (50/50): Check school rescue-medication availability with medication label, location, expiration, emergency action plan, and reviewer receipt.
- `schoolmedication.field_trip_medication_packet` (49/50): Prepare field-trip medication packets with trip, dose schedule, authorized staff, guardian consent, communication boundary, and receipt.
- `schoolmedication.diabetes_supplies_medication_packet` (49/50): Prepare school diabetes supply/medication packets with medication, device/supply, emergency action, guardian consent, and receipt.
- `studentinjury.concussion_return_to_learn_packet` (50/50): Route concussion return-to-learn packets with injury source, symptoms, academic accommodation boundary, privacy, and clinician review receipt.
- `studentinjury.playground_sports_injury_triage_packet` (49/50): Route playground/sports injury triage with incident source, symptoms, red-flag caveat, guardian notification, and receipt.
- `studentinjury.first_aid_family_notification_packet` (48/50): Prepare student first-aid family notifications with incident scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `schoolimmunization.immunization_record_gap_packet` (50/50): Identify school immunization record gaps with schedule source, school-record scope, guardian notification boundary, and receipt.
- `schoolimmunization.vfc_eligibility_referral_packet` (49/50): Prepare school VFC eligibility referrals with age/coverage source, guardian consent, school-record privacy, and receipt.
- `schoolimmunization.vis_delivery_consent_packet` (49/50): Track school vaccine information statement delivery and consent with vaccine, recipient, timestamp, guardian scope, and receipt.
- `schooltesting.respiratory_virus_test_followup_packet` (49/50): Prepare respiratory-virus test follow-up packets with test result, school attendance boundary, family message boundary, and receipt.
- `schoolbenefits.medicaid_school_based_service_packet` (50/50): Prepare Medicaid school-based service packets with service, student eligibility, consent/privacy boundary, documentation, and receipt.
- `schoolbenefits.health_service_documentation_packet` (48/50): Prepare school health service documentation packets with service log, practitioner scope, privacy boundary, and billing caveat receipt.
- `schoolauth.medication_administration_consent_packet` (50/50): Prepare medication administration consent packets with medication, prescriber order, guardian consent, staff authorization, and receipt.
- `schoolauth.school_health_referral_authorization_packet` (48/50): Prepare school health referral authorizations with service need, referral source, guardian consent, privacy, and payer caveat receipt.
- `schooladverseevent.medication_reaction_school_packet` (50/50): Route school medication reaction packets with drug exposure, symptom severity, guardian notification, FDA reporting caveat, and receipt.
- `schooladverseevent.vaccine_adverse_event_school_packet` (50/50): Route school vaccine adverse-event packets with vaccine, VIS, severity, VAERS context, guardian notification, and clinician receipt.
- `schoolmessaging.family_aftercare_instruction_packet` (48/50): Prepare family aftercare instructions with education source, authorized recipient, school-record privacy, opt-out, and receipt.
- `schoolmessaging.medication_refill_supply_reminder_packet` (48/50): Prepare school medication refill/supply reminders with medication, supply status, authorized recipient, privacy boundary, opt-out, and receipt.
- `schoolrecall.school_dispensed_medication_recall_packet` (50/50): Prepare school-dispensed medication recall notices with FDA source, medication match, exposed student match, authorized recipient, and receipt.
- `schoolrecall.vaccine_clinic_recall_safety_notice_packet` (49/50): Prepare school vaccine-clinic safety notices with safety source, vaccine lot/context, exposed student match, guardian recipient, and receipt.

## Highest-Fit Candidates

- `schooladverseevent.medication_reaction_school_packet` - School Medication Reaction Packet
- `schooladverseevent.vaccine_adverse_event_school_packet` - School Vaccine Adverse Event Packet
- `schoolauth.medication_administration_consent_packet` - School Medication Administration Consent Packet
- `schoolbenefits.medicaid_school_based_service_packet` - Medicaid School-Based Service Packet
- `schoolhealth.nurse_visit_intake_privacy_packet` - School Nurse Visit Intake Privacy Packet
- `schoolhealth.student_health_record_release_packet` - Student Health Record Release Packet
- `schoolimmunization.immunization_record_gap_packet` - School Immunization Record Gap Packet
- `schoolmedication.medication_administration_authorization_packet` - School Medication Administration Authorization Packet
- `schoolmedication.rescue_medication_availability_packet` - School Rescue Medication Availability Packet
- `schoolrecall.school_dispensed_medication_recall_packet` - School Dispensed Medication Recall Packet
- `studentinjury.concussion_return_to_learn_packet` - Student Concussion Return-To-Learn Packet
- `schoolhealth.chronic_condition_action_plan_packet` - School Chronic Condition Action Plan Packet

## Teleon Takeaways

- School health workflows need student, guardian, visit, school-record,
  health-record, FERPA/HIPAA, consent, medication, emergency action, and
  reviewer receipts.
- Student injury, immunization, and testing workflows need injury, symptom,
  vaccine, test, VIS, VFC, guardian, school attendance, message, and reviewer
  receipts.
- School benefit and authorization workflows need service, eligibility,
  documentation, practitioner, payer, consent, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

## Honest Gaps

- No package was installed and no CDC, CMS, Department of Education, HHS, FDA,
  DailyMed, RxNorm, MedlinePlus, Twilio, VAERS, cloud resource, paid API,
  secret, browser, container, school health clinic, school information system,
  Medicaid system, EHR, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any school health, student injury,
  immunization, testing, benefit, authorization, adverse-event, messaging,
  recall, or production school system integration is configured or healthy.
