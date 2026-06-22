# Mental Health, Therapy, Coaching, Peer Support, Crisis Routing, And Behavioral-Care Worker Actions

Batch 99 completed: `2026-06-10T08:34:04Z`

This slice adds mental-health intake, symptom screening, therapy note
boundaries, teletherapy privacy readiness, treatment-plan review, psychotherapy
record access boundaries, medication/prescriber follow-up, group-session
confidentiality, outcome-measure progress, step-up/step-down referral, therapy
no-show/reschedule, benefit coverage, sliding-scale payment, minor/guardian
consent, release of information, coaching scope/claims, package cancellation,
goal progress, testimonials, peer-support matching, recovery-resource referral,
peer boundary escalation, 988 suicide-risk escalation, safety-plan handoff, and
substance-use Part 2 consent workflows.

## Sources

- SAMHSA 988 Suicide & Crisis Lifeline: https://www.samhsa.gov/find-help/988
- FCC 988 Suicide & Crisis Lifeline: https://www.fcc.gov/988-suicide-and-crisis-lifeline
- SAMHSA National Helpline: https://www.samhsa.gov/find-help/national-helpline
- FindTreatment.gov: https://www.findtreatment.gov/
- SAMHSA Co-Occurring Disorders: https://www.samhsa.gov/find-help/disorders
- SAMHSA Confidentiality Regulations 42 CFR Part 2: https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs
- SAMHSA National Guidelines for Behavioral Health Crisis Care: https://www.samhsa.gov/resource/dbhis/national-guidelines-behavioral-health-crisis-care
- HHS HIPAA Behavioral Health Special Topic: https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Right of Access: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html
- Medicare Outpatient Mental Health Coverage: https://www.medicare.gov/coverage/mental-health-care-outpatient
- Medicare Telehealth Coverage: https://www.medicare.gov/coverage/telehealth
- NIMH Psychotherapies: https://www.nimh.nih.gov/health/topics/psychotherapies
- NIMH Suicide Prevention: https://www.nimh.nih.gov/health/topics/suicide-prevention
- CDC Mental Health: https://www.cdc.gov/mental-health/
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Square Orders API: https://developer.squareup.com/reference/square/orders-api

## New Actions

- `mentalhealth.intake_triage_consent_packet` (50/50): Prepare mental health intake with presenting concern, provider/referral fit, consent, privacy scope, crisis caveat, and receipt.
- `mentalhealth.symptom_screener_result_packet` (49/50): Capture symptom screener outputs with instrument/source, non-diagnostic caveat, escalation flag, privacy scope, and receipt.
- `mentalhealth.therapy_session_note_boundary_packet` (50/50): Classify therapy session notes with minimum-necessary scope, secure storage caveat, disclosure boundary, and reviewer receipt.
- `mentalhealth.teletherapy_privacy_readiness_packet` (50/50): Review teletherapy readiness with modality, private location, access controls, contingency contact, and security receipt.
- `mentalhealth.treatment_plan_review_packet` (49/50): Prepare treatment-plan reviews with goals, modality, provider review, coverage caveat, privacy scope, and receipt.
- `mentalhealth.psychotherapy_notes_access_boundary_packet` (50/50): Review behavioral-health record access with requester identity, psychotherapy-note boundary, authorization, and privacy receipt.
- `mentalhealth.medication_prescriber_followup_packet` (49/50): Coordinate medication-related behavioral-health follow-ups with prescriber scope, reminder consent, escalation caveat, and receipt.
- `mentalhealth.group_session_confidentiality_packet` (49/50): Manage group-session participation with participant scope, confidentiality notice, communication boundary, and receipt.
- `mentalhealth.outcome_measure_progress_packet` (48/50): Track outcome measures with source, interval, non-diagnostic caveat, trend summary, privacy scope, and reviewer receipt.
- `mentalhealth.referral_stepup_stepdown_packet` (50/50): Route step-up or step-down behavioral-health referrals with care level, receiving program, consent, and review receipt.
- `therapy.appointment_no_show_reschedule_packet` (48/50): Handle therapy no-shows, late cancellations, reschedules, fees, refunds, and notice with receipt.
- `therapy.insurance_benefit_coverage_packet` (49/50): Review therapy coverage with service type, modality, benefit caveat, patient notice, privacy scope, and receipt.
- `therapy.sliding_scale_payment_packet` (48/50): Manage sliding-scale therapy payment requests with eligibility source, privacy scope, fee decision, and receipt.
- `therapy.minor_guardian_consent_packet` (50/50): Review minor therapy workflows with guardian consent, minor privacy boundary, communication scope, and human receipt.
- `therapy.release_of_information_packet` (50/50): Process behavioral-health releases with requester, recipient, record scope, expiration, revocation, and privacy receipt.
- `coaching.scope_claims_boundary_packet` (49/50): Review coaching offers with non-clinical scope, outcome-claim caveat, referral boundary, privacy scope, and receipt.
- `coaching.package_subscription_cancellation_packet` (48/50): Handle coaching packages and subscriptions with recurring-billing disclosure, cancellation path, refund status, and notice receipt.
- `coaching.client_goal_progress_packet` (48/50): Summarize coaching goals and progress with client-approved facts, claim caveat, privacy scope, and receipt.
- `coaching.testimonial_results_claim_packet` (48/50): Review coaching testimonials with client release, incentive disclosure, typicality/result caveat, privacy scope, and receipt.
- `peersupport.peer_match_support_plan_packet` (49/50): Match peer-support requests with support goals, lived-experience boundary, confidentiality caveat, escalation owner, and receipt.
- `peersupport.recovery_resource_referral_packet` (49/50): Route recovery-resource referrals with resource type, client consent, co-occurring caveat, and referral receipt.
- `peersupport.boundary_escalation_packet` (50/50): Escalate peer-support boundary or safety concerns with concern type, crisis caveat, supervisor owner, and receipt.
- `crisisrouting.suicide_risk_988_escalation_packet` (50/50): Escalate suicide-risk signals with 988/911 caveat, imminent-risk flag, human-review owner, and crisis-routing receipt.
- `crisisrouting.safety_plan_handoff_packet` (50/50): Create crisis safety-plan handoffs with support contacts, warning signs, lethal-means caveat, provider owner, and receipt.
- `behavioralhealth.substance_use_part2_consent_packet` (50/50): Review substance-use information sharing with Part 2 consent, recipient, purpose, expiration, revocation, and receipt.

## Highest-Fit Candidates

- `behavioralhealth.substance_use_part2_consent_packet` - Behavioral Health Substance Use Part 2 Consent Packet
- `crisisrouting.safety_plan_handoff_packet` - Crisis Routing Safety Plan Handoff Packet
- `crisisrouting.suicide_risk_988_escalation_packet` - Crisis Routing Suicide Risk 988 Escalation Packet
- `mentalhealth.intake_triage_consent_packet` - Mental Health Intake Triage Consent Packet
- `mentalhealth.psychotherapy_notes_access_boundary_packet` - Mental Health Psychotherapy Notes Access Boundary Packet
- `mentalhealth.referral_stepup_stepdown_packet` - Mental Health Step-Up Step-Down Referral Packet
- `mentalhealth.teletherapy_privacy_readiness_packet` - Mental Health Teletherapy Privacy Readiness Packet
- `mentalhealth.therapy_session_note_boundary_packet` - Mental Health Therapy Session Note Boundary Packet
- `peersupport.boundary_escalation_packet` - Peer Support Boundary Escalation Packet
- `therapy.minor_guardian_consent_packet` - Therapy Minor Guardian Consent Packet
- `therapy.release_of_information_packet` - Therapy Release Of Information Packet
- `coaching.scope_claims_boundary_packet` - Coaching Scope Claims Boundary Packet

## Teleon Takeaways

- Mental-health and therapy workflows need consent, non-diagnostic caveats,
  provider review, record-scope boundaries, HIPAA privacy/security, coverage,
  messaging, and escalation receipts.
- Coaching workflows need non-clinical scope, claims substantiation, testimonial
  release, subscription/cancellation, refund, privacy, and marketing-review
  receipts.
- Peer-support workflows need consent, peer/lived-experience boundaries,
  confidentiality, recovery-resource, supervisor, and escalation receipts.
- Crisis-routing workflows need 988/911 boundary, imminent-risk caveat,
  human-review owner, safety-plan handoff, Part 2
  confidentiality, and routing receipts.

## Honest Gaps

- No package was installed and no SAMHSA, HHS, FCC, Medicare, NIMH, CDC, FTC,
  Twilio, NIST, Stripe, Square, cloud resource, paid API, secret, browser,
  container, EHR, therapy practice system, telehealth platform, crisis line,
  peer support system, coaching platform, payment system, messaging system, or
  production behavioral-care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any mental health, therapy, coaching,
  peer support, crisis, substance-use, clinical, coverage, payment, record,
  messaging, or production behavioral-care integration is configured or healthy.
