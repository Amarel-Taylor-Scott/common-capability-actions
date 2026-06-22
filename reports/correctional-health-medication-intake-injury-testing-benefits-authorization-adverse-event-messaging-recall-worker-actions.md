# Correctional Health Medication, Intake, Injury, Testing, Benefits, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 156 completed: `2026-06-10T16:13:38Z`

This slice adds correctional medical intake, medication continuity
reconciliation, chronic-condition care plans, mental-health/suicide-risk
referrals, substance-use withdrawal/MOUD packets, infectious-disease screening,
booking medication property transfer, segregation health rounds, specialty
referral requests, emergency response handoffs, incarcerated-patient consent
release/privacy packets, observed medication administration, controlled
medication count discrepancies, formulary substitution review, release
medication supply, respiratory symptom/testing, intake STI/bloodborne
referrals, release health-coverage navigation, nonformulary medication
authorization, offsite specialty transport authorization, medication reactions,
injury/use-of-force health reviews, release-care instructions, custody
medication recall notices, and community care warm handoffs.

## Sources

- BOP Medical Care: https://www.bop.gov/inmates/custody_and_care/medical_care.jsp
- BOP Mental Health: https://www.bop.gov/inmates/custody_and_care/mental_health.jsp
- BOP Substance Abuse Treatment: https://www.bop.gov/inmates/custody_and_care/substance_abuse_treatment.jsp
- BOP Reentry: https://www.bop.gov/inmates/custody_and_care/reentry.jsp
- CDC Correctional Health: https://www.cdc.gov/correctional-health/about/index.html
- National PREA Resource Center: https://www.prearesourcecenter.org
- HealthCare.gov Coverage For Incarcerated People: https://www.healthcare.gov/incarcerated-people/
- HealthCare.gov Special Enrollment Period: https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- SAMHSA Substance Use Treatment Options: https://www.samhsa.gov/substance-use/treatment/options
- SAMHSA 988: https://www.samhsa.gov/mental-health/988
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `correctionalhealth.intake_medical_screening_packet` (50/50): Prepare correctional intake medical screening packets with custody intake, medical concern, privacy boundary, urgent review, and receipt.
- `correctionalhealth.medication_continuity_reconciliation_packet` (50/50): Reconcile correctional medication continuity with active medications, outside source caveat, RxNorm/label scope, and receipt.
- `correctionalhealth.chronic_condition_care_plan_packet` (49/50): Prepare chronic-condition care plans with condition, medication, monitoring interval, custody access boundary, and receipt.
- `correctionalhealth.mental_health_suicide_risk_referral_packet` (50/50): Route mental-health and suicide-risk referrals with risk signal, crisis resource, observation status, clinician review, and receipt.
- `correctionalhealth.substance_use_withdrawal_moud_packet` (50/50): Route substance-use withdrawal/MOUD packets with withdrawal signal, medication source, custody observation, and clinician receipt.
- `correctionalhealth.infectious_disease_screening_packet` (49/50): Prepare correctional infectious-disease screening packets with intake/test source, housing boundary, privacy scope, and receipt.
- `jailhealth.booking_medication_property_transfer_packet` (49/50): Prepare booking medication property transfer packets with medication, chain-of-custody, verification, custody boundary, and receipt.
- `jailhealth.segregation_health_round_packet` (49/50): Route segregation health round packets with placement source, medical/mental-health concern, observation, privacy, and reviewer receipt.
- `prisonhealth.specialty_referral_request_packet` (49/50): Prepare specialty referral requests with diagnosis, requested service, custody transport caveat, payer/authorization status, and receipt.
- `prisonhealth.emergency_response_handoff_packet` (50/50): Prepare correctional emergency response handoffs with incident, vital concern, transport destination, authorized recipient, and receipt.
- `incarceratedpatient.consent_release_privacy_packet` (50/50): Review incarcerated-patient record release packets with custody context, consent, authorized recipient, minimum-necessary scope, and receipt.
- `custodymedication.observed_medication_administration_packet` (49/50): Prepare observed medication administration packets with medication, dose/time, patient identity, custody location, exception, and receipt.
- `custodymedication.controlled_medication_count_discrepancy_packet` (50/50): Route controlled-medication count discrepancies with medication, count source, discrepancy scope, security boundary, and reviewer receipt.
- `custodymedication.formulary_substitution_review_packet` (49/50): Review formulary substitutions with original medication, substitute, indication, allergy caveat, patient notification boundary, and receipt.
- `custodymedication.release_medication_supply_packet` (50/50): Prepare release medication supply packets with medication list, days supply, reentry plan, coverage handoff, and receipt.
- `correctionaltesting.respiratory_symptom_test_packet` (49/50): Prepare correctional respiratory symptom/test packets with symptom source, test status, housing/work-detail boundary, and receipt.
- `correctionaltesting.intake_sti_bloodborne_referral_packet` (49/50): Route intake STI/bloodborne referral packets with screening source, test/referral scope, consent/privacy boundary, and receipt.
- `correctionalbenefits.release_health_coverage_navigation_packet` (50/50): Prepare release health-coverage navigation packets with custody status, release date, SEP caveat, reentry handoff, and receipt.
- `correctionalauth.nonformulary_medication_authorization_packet` (49/50): Prepare nonformulary medication authorizations with drug, indication, prior therapy evidence, substitution caveat, and receipt.
- `correctionalauth.offsite_specialty_transport_authorization_packet` (49/50): Prepare offsite specialty transport authorizations with clinical need, transport/security caveat, payer status, and receipt.
- `correctionaladverseevent.medication_reaction_custody_packet` (50/50): Route custody medication reaction packets with drug exposure, symptom severity, FDA reporting context, custody observation, and receipt.
- `correctionaladverseevent.injury_use_of_force_health_review_packet` (50/50): Route injury/use-of-force health reviews with incident source, injury severity, mandated-reporting caveat, privacy, and reviewer receipt.
- `correctionalmessaging.release_care_instruction_packet` (48/50): Prepare release-care instructions with reentry plan, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `correctionalrecall.custody_medication_recall_packet` (50/50): Prepare custody medication recall notices with FDA source, product match, exposed patient match, facility stock status, and receipt.
- `reentryhealth.community_care_warm_handoff_packet` (50/50): Prepare community care warm handoffs with release date, medications, appointment/referral, coverage handoff, and receipt.

## Highest-Fit Candidates

- `correctionaladverseevent.injury_use_of_force_health_review_packet` - Injury Use-Of-Force Health Review Packet
- `correctionaladverseevent.medication_reaction_custody_packet` - Custody Medication Reaction Packet
- `correctionalbenefits.release_health_coverage_navigation_packet` - Release Health Coverage Navigation Packet
- `correctionalhealth.intake_medical_screening_packet` - Correctional Health Intake Medical Screening Packet
- `correctionalhealth.medication_continuity_reconciliation_packet` - Correctional Medication Continuity Reconciliation Packet
- `correctionalhealth.mental_health_suicide_risk_referral_packet` - Correctional Mental Health Suicide Risk Referral Packet
- `correctionalhealth.substance_use_withdrawal_moud_packet` - Correctional Substance Use Withdrawal MOUD Packet
- `correctionalrecall.custody_medication_recall_packet` - Custody Medication Recall Packet
- `custodymedication.controlled_medication_count_discrepancy_packet` - Controlled Medication Count Discrepancy Packet
- `custodymedication.release_medication_supply_packet` - Release Medication Supply Packet
- `incarceratedpatient.consent_release_privacy_packet` - Incarcerated Patient Consent Release Privacy Packet
- `prisonhealth.emergency_response_handoff_packet` - Correctional Emergency Response Handoff Packet

## Teleon Takeaways

- Correctional intake and clinical workflows need patient, custody, intake,
  medication, risk, infectious-disease, mental-health, substance-use, privacy,
  and reviewer receipts.
- Custody medication and referral workflows need chain-of-custody, property,
  administration, count, formulary, transport, security, and reviewer receipts.
- Release, benefit, authorization, and reentry workflows need release date,
  coverage, special enrollment, prior authorization, payer, referral, consent,
  and handoff receipts.
- Adverse-event, injury, messaging, and recall workflows need FDA/PREA/source
  context, severity, reporting caveat, authorized recipient, opt-out, product
  match, exposure match, and reviewer receipts.

## Honest Gaps

- No package was installed and no BOP, CDC, PREA Resource Center,
  HealthCare.gov, SAMHSA, HHS, FDA, DailyMed, RxNorm, MedlinePlus, Twilio,
  cloud resource, paid API, secret, browser, container, correctional facility,
  jail system, prison system, EHR, pharmacy, payer portal, authorization
  platform, messaging platform, or production care system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any correctional health, intake, injury,
  testing, benefit, authorization, adverse-event, messaging, recall, or
  production custody system integration is configured or healthy.
