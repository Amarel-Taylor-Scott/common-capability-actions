# Behavioral Health, Psychiatry, Therapy, Crisis, Benefits, Authorization, And Recall Worker Actions

Batch 111 completed: `2026-06-10T10:08:59Z`

This slice adds behavioral-health intake, risk safety planning, crisis
follow-up, teletherapy consent, care coordination, psychiatry initial
evaluation, medication reconciliation, side-effect monitoring, lab monitoring,
controlled-substance boundaries, therapy treatment plans, progress notes,
missed-session follow-up, group privacy, discharge transition, substance-use
screening, medication-assisted treatment, relapse-prevention follow-up, suicide
risk escalation, crisis warm handoff, Medicare mental-health benefits, Medicaid
EPSDT behavioral-health context, Marketplace parity context, behavioral-health
prior authorization, and medication/device recall notice workflows.

## Sources

- 988 Suicide & Crisis Lifeline: https://988lifeline.org/
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- SAMHSA National Helpline: https://www.samhsa.gov/find-help/national-helpline
- SAMHSA 42 CFR Part 2 Confidentiality FAQs: https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs
- NIMH Mental Health Medications: https://www.nimh.nih.gov/health/topics/mental-health-medications
- NIMH Psychotherapies: https://www.nimh.nih.gov/health/topics/psychotherapies
- NIMH Suicide Prevention: https://www.nimh.nih.gov/health/topics/suicide-prevention
- NIMH Depression: https://www.nimh.nih.gov/health/topics/depression
- NIMH Bipolar Disorder: https://www.nimh.nih.gov/health/topics/bipolar-disorder
- MedlinePlus Mental Health: https://medlineplus.gov/mentalhealth.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- MedlinePlus Substance Use Disorder: https://medlineplus.gov/substanceusedisorder.html
- Medicare Outpatient Mental Health Care: https://www.medicare.gov/coverage/mental-health-care-outpatient
- HHS Mental Health And Substance Use Insurance Help: https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- FDA Drug Safety Communications: https://www.fda.gov/drugs/drug-safety-and-availability/drug-safety-communications
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa

## New Actions

- `behavioralhealth.intake_screening_packet` (50/50): Prepare behavioral-health intake with presenting concern, screening scope, consent, privacy boundary, and receipt.
- `behavioralhealth.risk_safety_plan_packet` (50/50): Route safety-plan packets with risk source, urgent escalation path, authorized message boundary, and receipt.
- `behavioralhealth.crisis_followup_packet` (50/50): Prepare crisis follow-up with prior contact source, safety check scope, escalation caveat, recipient authorization, and receipt.
- `behavioralhealth.teletherapy_consent_packet` (49/50): Assemble teletherapy consent with modality, privacy/security scope, emergency-location caveat, and receipt.
- `behavioralhealth.care_coordination_packet` (49/50): Coordinate behavioral-health care with referral/source scope, authorized recipient, handoff status, and receipt.
- `psychiatry.initial_evaluation_packet` (50/50): Prepare psychiatry initial evaluation packets with history source, symptom/medication scope, consent, and clinician receipt.
- `psychiatry.medication_reconciliation_packet` (50/50): Reconcile psychiatric medications with active list, source handle, interaction/side-effect caveat, prescriber review, and receipt.
- `psychiatry.side_effect_monitoring_packet` (50/50): Track psychiatric medication side-effect reports with severity source, urgent caveat, prescriber routing, and receipt.
- `psychiatry.lab_monitoring_packet` (49/50): Prepare psychiatry lab-monitoring packets with medication context, due-date/source scope, privacy boundary, and receipt.
- `psychiatry.controlled_substance_boundary_packet` (50/50): Route controlled-substance boundary packets with medication class, confidentiality scope, prescriber review, and receipt.
- `therapy.treatment_plan_packet` (49/50): Prepare therapy treatment-plan packets with goals, modality, session cadence, privacy scope, and therapist receipt.
- `therapy.progress_note_packet` (49/50): Assemble therapy progress-note evidence with session/source scope, goals, privacy boundary, and therapist review receipt.
- `therapy.missed_session_followup_packet` (48/50): Send missed-session follow-ups with appointment scope, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.
- `therapy.group_session_privacy_packet` (49/50): Prepare group-therapy privacy packets with participant scope, disclosure limits, consent status, and receipt.
- `therapy.discharge_transition_packet` (49/50): Coordinate therapy discharge with progress summary, referral options, authorized handoff, privacy scope, and receipt.
- `substanceuse.screening_brief_intervention_packet` (50/50): Route substance-use screening and brief-intervention packets with consent, confidentiality boundary, referral path, and receipt.
- `substanceuse.medication_assisted_treatment_packet` (50/50): Prepare medication-assisted treatment packets with treatment/source scope, confidentiality boundary, prescriber review, and receipt.
- `substanceuse.relapse_prevention_followup_packet` (49/50): Route relapse-prevention follow-up with support plan, confidentiality boundary, escalation path, authorized message, and receipt.
- `crisis.suicide_risk_escalation_packet` (50/50): Escalate suicide-risk signals with source, immediacy, emergency path, human-review lock, and receipt.
- `crisis.warm_handoff_packet` (50/50): Coordinate crisis warm handoffs with recipient authorization, resource/source scope, safety caveat, and receipt.
- `behavioralbenefits.medicare_mental_health_packet` (49/50): Summarize Medicare outpatient mental-health benefit context with service/source scope, financial caveat, and receipt.
- `behavioralbenefits.medicaid_epsdt_packet` (48/50): Prepare Medicaid EPSDT behavioral-health packets with pediatric service scope, eligibility caveat, source handle, and receipt.
- `behavioralbenefits.marketplace_parity_packet` (48/50): Prepare Marketplace parity packets with plan/source scope, service limits, appeal/prior-auth caveat, and receipt.
- `behavioralauth.prior_authorization_packet` (49/50): Prepare behavioral-health prior-authorization packets with service request, payer/source context, evidence scope, and receipt.
- `behavioralrecall.medication_device_recall_notice_packet` (48/50): Prepare behavioral medication/device recall notices with product/source scope, prescriber/device-owner routing, and receipt.

## Highest-Fit Candidates

- `behavioralhealth.crisis_followup_packet` - Behavioral Health Crisis Follow-Up Packet
- `behavioralhealth.intake_screening_packet` - Behavioral Health Intake Screening Packet
- `behavioralhealth.risk_safety_plan_packet` - Behavioral Health Risk Safety Plan Packet
- `crisis.suicide_risk_escalation_packet` - Suicide Risk Escalation Packet
- `crisis.warm_handoff_packet` - Crisis Warm Handoff Packet
- `psychiatry.controlled_substance_boundary_packet` - Psychiatry Controlled Substance Boundary Packet
- `psychiatry.initial_evaluation_packet` - Psychiatry Initial Evaluation Packet
- `psychiatry.medication_reconciliation_packet` - Psychiatry Medication Reconciliation Packet
- `psychiatry.side_effect_monitoring_packet` - Psychiatry Side Effect Monitoring Packet
- `substanceuse.medication_assisted_treatment_packet` - Substance Use Medication Assisted Treatment Packet
- `substanceuse.screening_brief_intervention_packet` - Substance Use Screening Brief Intervention Packet
- `behavioralauth.prior_authorization_packet` - Behavioral Health Prior Authorization Packet

## Teleon Takeaways

- Behavioral-health workflows need consent, risk, escalation, privacy,
  authorized-recipient, treatment-plan, and clinician review receipts.
- Psychiatry workflows need medication-list, side-effect, lab-monitoring,
  controlled-substance, prescriber-review, and drug-safety receipts.
- Therapy workflows need treatment-plan, progress-note, session, group privacy,
  discharge, no-sensitive-content messaging, and therapist receipts.
- Substance-use workflows need consent, Part 2/confidentiality, support-plan,
  medication, relapse-prevention, referral, and clinician review receipts.
- Benefits, authorization, parity, crisis, and recall workflows need
  payer/source, service/medication/device scope, financial consent, authorized
  recipient, opt-out, and receipt-backed notices.

## Honest Gaps

- No package was installed and no SAMHSA, 988, NIMH, MedlinePlus, Medicare,
  Medicaid, HHS, HealthCare.gov, HIPAA, NIST, Twilio, FDA, DEA, cloud resource,
  paid API, secret, browser, container, EHR, practice-management system, payer
  portal, authorization platform, messaging platform, crisis system, pharmacy
  system, or production behavioral-health system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any behavioral-health, psychiatry,
  therapy, substance-use, crisis, benefits, authorization, messaging, recall, or
  production care integration is configured or healthy.
