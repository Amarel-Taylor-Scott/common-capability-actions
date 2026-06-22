# Community Reentry Health Medication Continuity, Benefits, Housing, Transportation, Authorization, Adverse-Event, Messaging, And Recall Worker Actions

Batch 157 completed: `2026-06-10T16:24:04Z`

This slice adds reentry medication continuity plans, release coverage SEP
packets, MOUD treatment handoffs, mental-health crisis handoffs,
infectious-disease follow-up, primary-care appointment handoffs, pharmacy
transfers, case-manager consent release, identity/benefits document packets,
release supply/refill bridges, high-risk medication monitoring, Medicaid
reactivation, marketplace SEP packets, coverage appeal evidence, housing
voucher referrals, CoC homelessness referrals, medication-storage housing
review, appointment transportation plans, pharmacy pickup transportation,
nonformulary authorization, specialty referral authorization, post-release
medication reactions, care-gap escalations, appointment/medication reminders,
and post-release medication recall notices.

## Sources

- BOP Reentry: https://www.bop.gov/inmates/custody_and_care/reentry.jsp
- HealthCare.gov Coverage For Incarcerated People: https://www.healthcare.gov/incarcerated-people/
- HealthCare.gov Special Enrollment Period: https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- CMS Medicaid Reentry SMD 23-003: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23003.pdf
- CMS Medicaid Reentry SMD 23-004: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23004.pdf
- HUD Housing Choice Voucher Program: https://www.hud.gov/topics/housing_choice_voucher_program_section_8
- HUD Continuum Of Care Program: https://www.hud.gov/program_offices/comm_planning/coc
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
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `reentryhealth.medication_continuity_plan_packet` (50/50): Prepare reentry medication continuity plans with active list, days supply, pharmacy handoff, RxNorm/label scope, and receipt.
- `reentryhealth.release_coverage_sep_packet` (50/50): Prepare release coverage packets with custody status, release date, Medicaid/marketplace pathway, SEP caveat, and receipt.
- `reentryhealth.moud_treatment_handoff_packet` (50/50): Route reentry MOUD treatment handoffs with medication, appointment, treatment provider, consent, and review receipt.
- `reentryhealth.mental_health_crisis_handoff_packet` (50/50): Route reentry mental-health crisis handoffs with risk signal, crisis resource, warm handoff, privacy boundary, and receipt.
- `reentryhealth.infectious_disease_followup_packet` (49/50): Prepare infectious-disease reentry follow-up with condition, medication, appointment, privacy boundary, and receipt.
- `communityreentry.primary_care_appointment_handoff_packet` (49/50): Prepare primary-care reentry handoffs with release date, clinic appointment, coverage status, consent, and receipt.
- `communityreentry.pharmacy_transfer_packet` (49/50): Prepare pharmacy-transfer packets with medication list, preferred pharmacy, prescriber contact, consent, and receipt.
- `communityreentry.case_manager_consent_release_packet` (50/50): Review case-manager consent/release packets with reentry partner, data scope, minimum-necessary boundary, and receipt.
- `communityreentry.identity_benefits_document_packet` (48/50): Prepare identity/benefits document packets with release proof, identity document status, coverage pathway, and receipt.
- `reentrymedication.release_supply_refill_bridge_packet` (50/50): Prepare release medication supply/refill bridge packets with days supply, refill date, coverage caveat, pharmacy handoff, and receipt.
- `reentrymedication.high_risk_medication_monitoring_packet` (50/50): Route high-risk medication monitoring packets with drug label, safety concern, follow-up interval, and reviewer receipt.
- `reentrybenefits.medicaid_reactivation_packet` (50/50): Prepare Medicaid reactivation packets with release status, eligibility evidence, application pathway, renewal caveat, and receipt.
- `reentrybenefits.marketplace_sep_packet` (49/50): Prepare marketplace SEP packets with release date, eligibility caveat, plan/application status, appeal boundary, and receipt.
- `reentrybenefits.coverage_appeal_evidence_packet` (48/50): Prepare coverage appeal evidence packets with denial, release/custody evidence, medical necessity, privacy boundary, and receipt.
- `reentryhousing.housing_choice_voucher_referral_packet` (48/50): Prepare housing voucher referral packets with housing need, release status, privacy boundary, and referral receipt.
- `reentryhousing.coc_homelessness_referral_packet` (49/50): Prepare Continuum-of-Care homelessness referrals with release date, housing status, behavioral-health need, and receipt.
- `reentryhousing.medication_storage_housing_packet` (48/50): Review medication storage needs in housing plans with drug label, storage condition, housing setting, privacy, and receipt.
- `reentrytransport.appointment_transport_plan_packet` (48/50): Prepare appointment transportation plans with release location, appointment, transport gap, reminder boundary, and receipt.
- `reentrytransport.pharmacy_pickup_transport_packet` (48/50): Prepare pharmacy pickup transportation packets with medication urgency, pickup window, route support, reminder boundary, and receipt.
- `reentryauth.nonformulary_authorization_packet` (49/50): Prepare nonformulary authorization packets with drug, prior therapy evidence, release continuity caveat, payer status, and receipt.
- `reentryauth.specialty_referral_authorization_packet` (49/50): Prepare specialty referral authorizations with clinical need, release continuity, payer status, appeal caveat, and receipt.
- `reentryadverseevent.postrelease_medication_reaction_packet` (50/50): Route post-release medication reactions with drug exposure, symptom severity, FDA reporting context, privacy, and reviewer receipt.
- `postreleasehealth.care_gap_escalation_packet` (49/50): Route post-release care-gap escalations with missed appointment, medication gap, risk signal, privacy, and reviewer receipt.
- `reentrymessaging.appointment_medication_reminder_packet` (48/50): Prepare appointment and medication reminders with authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `reentryrecall.postrelease_medication_recall_notice_packet` (50/50): Prepare post-release medication recall notices with FDA source, product match, exposed person match, authorized recipient, and receipt.

## Highest-Fit Candidates

- `communityreentry.case_manager_consent_release_packet` - Community Reentry Case Manager Consent Release Packet
- `reentryadverseevent.postrelease_medication_reaction_packet` - Post-Release Medication Reaction Packet
- `reentrybenefits.medicaid_reactivation_packet` - Reentry Medicaid Reactivation Packet
- `reentryhealth.medication_continuity_plan_packet` - Reentry Medication Continuity Plan Packet
- `reentryhealth.mental_health_crisis_handoff_packet` - Reentry Mental Health Crisis Handoff Packet
- `reentryhealth.moud_treatment_handoff_packet` - Reentry MOUD Treatment Handoff Packet
- `reentryhealth.release_coverage_sep_packet` - Release Coverage SEP Packet
- `reentrymedication.high_risk_medication_monitoring_packet` - Reentry High-Risk Medication Monitoring Packet
- `reentrymedication.release_supply_refill_bridge_packet` - Release Supply Refill Bridge Packet
- `reentryrecall.postrelease_medication_recall_notice_packet` - Post-Release Medication Recall Notice Packet
- `communityreentry.pharmacy_transfer_packet` - Community Reentry Pharmacy Transfer Packet
- `communityreentry.primary_care_appointment_handoff_packet` - Community Reentry Primary Care Appointment Handoff Packet

## Teleon Takeaways

- Reentry health workflows need release, medication, coverage, treatment,
  consent, privacy, appointment, pharmacy, and reviewer receipts.
- Benefit workflows need custody/release status, Medicaid or marketplace path,
  SEP, eligibility, evidence, payer, appeal, and renewal receipts.
- Housing and transportation workflows need housing status, voucher or CoC
  referral, medication storage, appointment, pickup, route support, consent,
  and message-boundary receipts.
- Authorization, adverse-event, messaging, and recall workflows need drug,
  clinical need, payer, FDA source, severity, authorized recipient, opt-out,
  product match, exposure match, and reviewer receipts.

## Honest Gaps

- No package was installed and no BOP, HealthCare.gov, CMS, HUD, SAMHSA, HHS,
  FDA, DailyMed, RxNorm, MedlinePlus, Twilio, cloud resource, paid API, secret,
  browser, container, reentry provider, housing provider, transportation
  provider, EHR, pharmacy, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any community reentry health,
  medication, benefit, housing, transportation, authorization, adverse-event,
  messaging, recall, or production reentry integration is configured or
  healthy.
