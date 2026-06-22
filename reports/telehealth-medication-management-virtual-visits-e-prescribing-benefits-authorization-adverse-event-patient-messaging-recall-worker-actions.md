# Telehealth Medication Management, Virtual Visits, E-Prescribing, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 151 completed: `2026-06-10T15:36:38Z`

This slice adds telehealth medication intake, patient identity/location,
audio/video platform privacy, virtual visit medication reconciliation, symptom
triage, chronic medication follow-up, controlled-substance prescribing review,
e-prescribing payload validation, drug/allergy/interaction review,
controlled-substance identity proofing, pharmacy routing failure, refill
renewal, prescription change/cancel, medication-error correction, virtual
pharmacist counseling, virtual MTM action plans, telehealth visit coverage,
copay estimates, virtual medication prior authorization, e-prescribing
formulary exceptions, adverse drug events, remote prescribing medication
errors, aftercare instructions, prescription pickup/delivery messages, and
e-prescribed drug recall notices.

## Sources

- Medicare Telehealth: https://www.medicare.gov/coverage/telehealth
- HHS Telehealth: https://telehealth.hhs.gov/
- HHS Telehealth Policy: https://telehealth.hhs.gov/providers/telehealth-policy
- HealthIT.gov Interoperability: https://www.healthit.gov/topic/interoperability
- Health IT Certification Program: https://www.healthit.gov/topic/certification-ehrs/certification-health-it
- HealthIT.gov Privacy, Security, And HIPAA: https://www.healthit.gov/topic/privacy-security-and-hipaa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Federal Register DEA Electronic Prescriptions For Controlled Substances: https://www.federalregister.gov/documents/2010/03/31/2010-6687/electronic-prescriptions-for-controlled-substances
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- Medicare Chronic Care Management Services: https://www.medicare.gov/coverage/chronic-care-management-services
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## New Actions

- `telehealth.visit_medication_intake_packet` (50/50): Prepare telehealth medication intake packets with patient, visit, active medication, consent, and privacy receipts.
- `telehealth.patient_identity_location_packet` (50/50): Validate telehealth identity and location packets with patient, jurisdiction, emergency-contact, access-control, and review receipts.
- `telehealth.audio_video_platform_privacy_packet` (49/50): Review telehealth audio/video platform privacy with platform, session, data-sharing, minimum-necessary, and security receipts.
- `virtualvisit.medication_reconciliation_packet` (50/50): Reconcile virtual-visit medication lists with RxNorm/label source scope, patient-reported changes, reviewer status, and receipt.
- `virtualvisit.symptom_medication_triage_packet` (50/50): Route virtual-visit symptom/medication triage with symptom, drug exposure, severity, adverse-event caveat, and reviewer receipt.
- `virtualvisit.chronic_medication_followup_packet` (49/50): Coordinate chronic medication follow-up from virtual visits with condition, medication, care-plan, message boundary, and receipt.
- `virtualvisit.controlled_substance_prescribing_review_packet` (50/50): Route virtual controlled-substance prescribing review with prescription, identity, EPCS source scope, prescriber review, and receipt.
- `eprescribing.prescription_payload_validation_packet` (50/50): Validate e-prescribing payloads with medication vocabulary, dose, route, quantity, pharmacy routing, and source receipts.
- `eprescribing.drug_allergy_interaction_review_packet` (50/50): Route e-prescribing drug/allergy/interaction reviews with medication, allergy, reaction, severity, and clinician receipt.
- `eprescribing.controlled_substance_identity_proofing_packet` (50/50): Prepare controlled-substance e-prescribing identity proofing packets with prescriber, patient, authentication, audit, and review receipts.
- `eprescribing.pharmacy_routing_failure_packet` (48/50): Route pharmacy e-prescribing failures with prescription, pharmacy, error, retry, patient-message boundary, and receipt.
- `eprescribing.refill_renewal_request_packet` (49/50): Prepare refill renewal requests with prescription, visit, medication label, patient consent, prescriber routing, and receipt.
- `eprescribing.prescription_change_cancel_packet` (49/50): Route e-prescription change/cancel packets with prescription version, reason, medication-error caveat, pharmacy status, and receipt.
- `eprescribing.medication_error_correction_packet` (50/50): Route e-prescribing medication-error corrections with error type, drug label, patient impact, reporting caveat, and reviewer receipt.
- `telepharmacy.virtual_pharmacist_counseling_packet` (49/50): Prepare virtual pharmacist counseling packets with medication, patient questions, education source, privacy boundary, and receipt.
- `telepharmacy.virtual_mtm_action_plan_packet` (49/50): Prepare virtual MTM action plans with medication problems, goal, recommendation, prescriber handoff, consent, and receipt.
- `telehealthbenefits.telehealth_medication_visit_coverage_packet` (49/50): Prepare telehealth medication-visit coverage packets with service, payer, authorization, appeal caveat, and receipt.
- `telehealthbenefits.virtual_visit_copay_estimate_packet` (48/50): Prepare virtual-visit copay estimate packets with service, coverage source, plan caveat, privacy boundary, and receipt.
- `telehealthauth.virtual_medication_prior_authorization_packet` (49/50): Prepare virtual medication prior-authorization packets with drug, visit, medical-necessity evidence, payer status, and receipt.
- `telehealthauth.e_prescribing_formulary_exception_packet` (49/50): Prepare e-prescribing formulary exception packets with drug, alternatives, prior therapy evidence, appeal caveat, and receipt.
- `telehealthadverseevent.virtual_visit_adverse_drug_event_packet` (50/50): Route virtual-visit adverse drug events with exposure, symptom, severity, FDA reporting context, clinician review, and receipt.
- `telehealthadverseevent.remote_prescribing_medication_error_packet` (50/50): Route remote-prescribing medication errors with system/source scope, prescription version, patient impact, and reviewer receipt.
- `telehealthmessaging.virtual_visit_aftercare_instruction_packet` (48/50): Prepare virtual-visit aftercare instructions with education source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `telehealthmessaging.prescription_ready_pickup_delivery_packet` (48/50): Prepare prescription-ready pickup/delivery messages with prescription, authorized recipient, privacy boundary, opt-out, and receipt.
- `telehealthrecall.e_prescribed_drug_recall_notice_packet` (50/50): Prepare e-prescribed drug recall notices with FDA recall source, drug/fill match, authorized recipient, pharmacist review, and receipt.

## Highest-Fit Candidates

- `eprescribing.controlled_substance_identity_proofing_packet` - E-Prescribing Controlled Substance Identity Proofing Packet
- `eprescribing.drug_allergy_interaction_review_packet` - E-Prescribing Drug Allergy Interaction Review Packet
- `eprescribing.medication_error_correction_packet` - E-Prescribing Medication Error Correction Packet
- `eprescribing.prescription_payload_validation_packet` - E-Prescribing Prescription Payload Validation Packet
- `telehealth.patient_identity_location_packet` - Telehealth Patient Identity Location Packet
- `telehealth.visit_medication_intake_packet` - Telehealth Visit Medication Intake Packet
- `telehealthadverseevent.remote_prescribing_medication_error_packet` - Remote Prescribing Medication Error Packet
- `telehealthadverseevent.virtual_visit_adverse_drug_event_packet` - Virtual Visit Adverse Drug Event Packet
- `telehealthrecall.e_prescribed_drug_recall_notice_packet` - E-Prescribed Drug Recall Notice Packet
- `virtualvisit.controlled_substance_prescribing_review_packet` - Virtual Visit Controlled Substance Prescribing Review Packet
- `virtualvisit.medication_reconciliation_packet` - Virtual Visit Medication Reconciliation Packet
- `virtualvisit.symptom_medication_triage_packet` - Virtual Visit Symptom Medication Triage Packet

## Teleon Takeaways

- Telehealth visit setup needs patient, identity, location, consent, platform,
  privacy, and reviewer receipts before medication work begins.
- Virtual medication and telepharmacy workflows need medication-source,
  symptom, severity, chronic-care, controlled-substance, pharmacist, MTM, and
  prescriber-review receipts.
- E-prescribing workflows need prescription payload, RxNorm, DailyMed,
  allergy, interaction, identity-proofing, routing, refill, change/cancel,
  medication-error, pharmacy, audit, and reviewer receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, evidence, appeal, FDA source, authorized-recipient, opt-out, product
  match, and pharmacist/clinician review receipts.

## Honest Gaps

- No package was installed and no Medicare, HHS, HealthIT.gov, HHS OCR, Federal
  Register, DEA, FDA, DailyMed, RxNorm, MedLinePlus, CDC, HealthCare.gov,
  Twilio, NIST, cloud resource, paid API, secret, browser, container,
  telehealth platform, EHR, e-prescribing network, pharmacy, payer portal,
  authorization platform, messaging platform, or production care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any telehealth, e-prescribing, benefit,
  authorization, adverse-event, messaging, recall, or production care
  integration is configured or healthy.
