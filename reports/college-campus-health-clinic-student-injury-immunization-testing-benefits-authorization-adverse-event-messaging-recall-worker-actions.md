# College Campus Health Clinic, Student Injury, Immunization, Testing, Benefits, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 155 completed: `2026-06-10T16:05:11Z`

This slice adds campus health visit intake, student record consent release,
mental-health crisis referrals, campus safety emergency handoffs, sexual-health
confidential visits, chronic condition action plans, concussion return-to-class,
sports injury medication packets, medication administration/storage, rescue
medication availability, meningococcal requirements, immunization record gaps,
VIS consent, STI test follow-up, respiratory-virus test follow-up,
pregnancy/contraception counseling, student health fee service packets, plan
referrals, medication prior authorization, specialist referral authorization,
medication reactions, vaccine adverse events, aftercare instructions,
test-result follow-up messages, and campus-dispensed medication recall notices.

## Sources

- CDC STI Clinical Guidance: https://www.cdc.gov/sti/hcp/clinical-guidance/index.html
- CDC Contraception: https://www.cdc.gov/contraception/
- CDC Meningococcal Vaccines: https://www.cdc.gov/meningococcal/vaccines/index.html
- CDC Meningococcal Risk Factors: https://www.cdc.gov/meningococcal/about/risk-factors.html
- Department Of Education Campus Security: https://www.ed.gov/teaching-and-administration/safe-learning-environments/school-safety-and-security/campus-security
- FERPA: https://studentprivacy.ed.gov/ferpa
- Eligible Student Guide To FERPA: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- SAMHSA 988: https://www.samhsa.gov/mental-health/988
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- CDC HEADS UP: https://www.cdc.gov/heads-up/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `collegehealth.student_health_visit_intake_packet` (50/50): Prepare college student health visit intake packets with student identity, visit concern, FERPA/HIPAA boundary, and receipt.
- `collegehealth.student_record_consent_release_packet` (50/50): Review student health-record release packets with education-record scope, health-record scope, consent, authorized recipient, and receipt.
- `collegehealth.mental_health_crisis_referral_packet` (50/50): Route campus mental-health crisis referral packets with risk signal, crisis resource, privacy boundary, escalation status, and receipt.
- `collegehealth.campus_safety_emergency_handoff_packet` (49/50): Prepare campus safety emergency handoffs with incident source, care concern, authorized recipient, message boundary, and receipt.
- `collegehealth.sexual_health_confidential_visit_packet` (50/50): Prepare confidential sexual-health visit packets with concern, testing/counseling scope, contraception source, privacy boundary, and receipt.
- `campusclinic.chronic_condition_action_plan_packet` (49/50): Prepare campus chronic-condition action plans with condition, medication, emergency plan, academic support boundary, and receipt.
- `campusclinic.concussion_return_to_class_packet` (50/50): Route campus concussion return-to-class packets with injury source, symptoms, academic accommodation boundary, privacy, and review receipt.
- `campusclinic.sports_injury_medication_packet` (49/50): Prepare campus sports-injury medication packets with injury, medication, red-flag caveat, athletic participation boundary, and receipt.
- `campusmedication.medication_administration_storage_packet` (49/50): Prepare campus medication administration/storage packets with medication vocabulary, dose/time, storage boundary, authorization, and receipt.
- `campusmedication.rescue_medication_availability_packet` (50/50): Check campus rescue-medication availability with medication label, location, expiration, emergency plan, and reviewer receipt.
- `campusimmunization.meningococcal_requirement_packet` (50/50): Prepare campus meningococcal requirement packets with vaccine source, risk context, VIS status, student record boundary, and receipt.
- `campusimmunization.immunization_record_gap_packet` (49/50): Identify campus immunization record gaps with schedule source, student-record scope, notification boundary, and receipt.
- `campusimmunization.vis_delivery_consent_packet` (49/50): Track campus vaccine information statement delivery and consent with vaccine, recipient, timestamp, student-record scope, and receipt.
- `campustesting.sti_test_result_followup_packet` (50/50): Prepare STI test-result follow-up packets with test source, result boundary, counseling/referral scope, authorized recipient, and receipt.
- `campustesting.respiratory_virus_test_followup_packet` (49/50): Prepare respiratory-virus test follow-up with result source, class/residence boundary, authorized recipient, message boundary, and receipt.
- `campustesting.pregnancy_contraception_counseling_packet` (49/50): Route pregnancy/contraception counseling packets with student concern, counseling source, medication context, privacy boundary, and receipt.
- `campusbenefits.student_health_fee_service_packet` (48/50): Prepare student health fee service packets with service scope, coverage caveat, student-record/privacy boundary, and receipt.
- `campusbenefits.medicaid_or_plan_referral_packet` (48/50): Prepare Medicaid or student-plan referral packets with service, payer, authorization/appeal caveat, privacy boundary, and receipt.
- `campusauth.medication_prior_authorization_packet` (49/50): Prepare campus medication prior-authorization packets with drug, diagnosis, student visit evidence, payer status, and receipt.
- `campusauth.specialist_referral_authorization_packet` (48/50): Prepare campus specialist referral authorizations with service need, medical necessity, payer status, appeal caveat, and receipt.
- `campusadverseevent.medication_reaction_packet` (50/50): Route campus medication reaction packets with drug exposure, symptom severity, FDA reporting context, privacy, and reviewer receipt.
- `campusadverseevent.vaccine_adverse_event_packet` (50/50): Route campus vaccine adverse-event packets with vaccine, VIS status, severity, VAERS context, privacy, and clinician receipt.
- `campusmessaging.aftercare_instruction_packet` (48/50): Prepare campus aftercare instructions with education source, authorized recipient, privacy boundary, opt-out, and receipt.
- `campusmessaging.test_result_followup_message_packet` (48/50): Prepare campus test-result follow-up messages with result source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `campusrecall.campus_dispensed_medication_recall_packet` (50/50): Prepare campus-dispensed medication recall notices with FDA source, product match, exposed student match, authorized recipient, and receipt.

## Highest-Fit Candidates

- `campusadverseevent.medication_reaction_packet` - Campus Medication Reaction Packet
- `campusadverseevent.vaccine_adverse_event_packet` - Campus Vaccine Adverse Event Packet
- `campusclinic.concussion_return_to_class_packet` - Campus Concussion Return-To-Class Packet
- `campusimmunization.meningococcal_requirement_packet` - Campus Meningococcal Requirement Packet
- `campusmedication.rescue_medication_availability_packet` - Campus Rescue Medication Availability Packet
- `campusrecall.campus_dispensed_medication_recall_packet` - Campus Dispensed Medication Recall Packet
- `campustesting.sti_test_result_followup_packet` - Campus STI Test Result Follow-Up Packet
- `collegehealth.mental_health_crisis_referral_packet` - College Mental Health Crisis Referral Packet
- `collegehealth.sexual_health_confidential_visit_packet` - College Sexual Health Confidential Visit Packet
- `collegehealth.student_health_visit_intake_packet` - College Student Health Visit Intake Packet
- `collegehealth.student_record_consent_release_packet` - College Student Record Consent Release Packet
- `campusauth.medication_prior_authorization_packet` - Campus Medication Prior Authorization Packet

## Teleon Takeaways

- Campus health workflows need student, visit, education-record,
  health-record, FERPA/HIPAA, consent, confidentiality, crisis escalation, and
  reviewer receipts.
- Injury, medication, immunization, STI, respiratory, contraception, and
  testing workflows need clinical source, medication, vaccine, test, privacy,
  counseling, and reviewer receipts.
- Benefit and authorization workflows need service, payer, authorization,
  evidence, appeal, student-plan, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

## Honest Gaps

- No package was installed and no CDC, Department of Education, HHS, SAMHSA,
  FDA, DailyMed, RxNorm, MedlinePlus, HealthCare.gov, Twilio, VAERS, cloud
  resource, paid API, secret, browser, container, campus health clinic,
  student information system, EHR, pharmacy, payer portal, authorization
  platform, messaging platform, campus safety system, or production care
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any campus health, student injury,
  immunization, testing, benefit, authorization, adverse-event, messaging,
  recall, or production campus system integration is configured or healthy.
