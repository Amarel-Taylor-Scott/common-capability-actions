# Rehabilitation Therapy, Physical Therapy, Occupational Therapy, Speech Therapy, Benefits, Authorization, And Recall Worker Actions

Batch 110 completed: `2026-06-10T09:58:15Z`

This slice adds rehabilitation intake and plan-of-care packets, functional
status assessment, home exercise program, progress notes, discharge transition,
PT initial evaluation, gait/balance training, postoperative protocol, fall-risk
follow-up, PT DME referrals, OT ADL/IADL assessment, OT home safety assessment,
splint/orthosis training, OT cognitive function, work hardening, SLP swallowing
and dysphagia, communication evaluation, cognitive-linguistic therapy, voice
therapy, AAC, Medicare therapy services, Medicaid EPSDT therapy, Marketplace
rehab benefits, therapy prior authorization, and missed-visit follow-up.

## Sources

- Medicare Physical Therapy Services: https://www.medicare.gov/coverage/physical-therapy-services
- Medicare Occupational Therapy Services: https://www.medicare.gov/coverage/occupational-therapy-services
- Medicare Speech-Language Pathology Services: https://www.medicare.gov/coverage/speech-language-pathology-services
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CDC STEADI: https://www.cdc.gov/steadi/
- MedlinePlus Falls: https://medlineplus.gov/falls.html
- MedlinePlus Rehabilitation: https://medlineplus.gov/rehabilitation.html
- MedlinePlus Physical Therapy: https://medlineplus.gov/physicaltherapy.html
- MedlinePlus Speech And Communication Disorders: https://medlineplus.gov/speechandcommunicationdisorders.html
- MedlinePlus Swallowing Disorders: https://medlineplus.gov/swallowingdisorders.html
- MedlinePlus Aphasia: https://medlineplus.gov/aphasia.html
- MedlinePlus Voice Disorders: https://medlineplus.gov/voicedisorders.html
- MedlinePlus Stroke: https://medlineplus.gov/stroke.html
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `rehabtherapy.intake_plan_of_care_packet` (50/50): Prepare rehab intake with referral/order, diagnosis/function scope, plan-of-care owner, consent, and receipt.
- `rehabtherapy.functional_status_assessment_packet` (49/50): Track functional status with baseline/current measures, activity limits, non-diagnostic caveat, and receipt.
- `rehabtherapy.home_exercise_program_packet` (48/50): Prepare home exercise program packets with therapist instructions, precautions, adherence message boundary, and receipt.
- `rehabtherapy.progress_note_packet` (49/50): Assemble therapy progress notes with visit count, goals, objective measures, clinician review, and receipt.
- `rehabtherapy.discharge_transition_packet` (49/50): Coordinate rehab discharge with functional status, home program, equipment/referral needs, privacy scope, and receipt.
- `physicaltherapy.initial_eval_packet` (50/50): Prepare PT initial evaluation packets with referral/order, mobility/pain/function scope, goals, and receipt.
- `physicaltherapy.gait_balance_training_packet` (49/50): Track gait/balance training with fall-risk source, assistive device scope, precautions, and therapist receipt.
- `physicaltherapy.postop_protocol_packet` (49/50): Route postop PT protocols with procedure/source scope, restrictions, surgeon/therapist review, and receipt.
- `physicaltherapy.fall_risk_followup_packet` (50/50): Route fall-risk follow-up with screening source, action plan, urgent caveat, authorized message boundary, and receipt.
- `physicaltherapy.durable_equipment_referral_packet` (48/50): Prepare PT DME referrals with functional need, device type, payer/source caveat, consent, and receipt.
- `occupationaltherapy.adl_iadl_assessment_packet` (50/50): Prepare OT ADL/IADL assessments with self-care/home-task scope, goals, privacy boundary, and receipt.
- `occupationaltherapy.home_safety_assessment_packet` (49/50): Coordinate home-safety assessments with fall-risk source, hazard/action scope, caregiver task boundary, and receipt.
- `occupationaltherapy.splint_orthosis_training_packet` (48/50): Prepare splint/orthosis training with device source, wear schedule, skin/safety caveat, and receipt.
- `occupationaltherapy.cognitive_function_packet` (49/50): Track OT cognitive-function support with activity scope, safety/caregiver caveat, clinician review, and receipt.
- `occupationaltherapy.work_hardening_packet` (48/50): Prepare work-hardening packets with job-task scope, restrictions, progression plan, privacy boundary, and receipt.
- `speechtherapy.swallowing_dysphagia_packet` (50/50): Route dysphagia packets with swallowing assessment scope, diet/safety caveat, clinician review, and receipt.
- `speechtherapy.communication_eval_packet` (49/50): Prepare speech/communication evaluations with communication context, goals, privacy scope, and SLP receipt.
- `speechtherapy.cognitive_linguistic_packet` (49/50): Track cognitive-linguistic therapy with impairment/source scope, functional goals, caregiver boundary, and receipt.
- `speechtherapy.voice_therapy_packet` (48/50): Prepare voice therapy packets with symptom/source scope, vocal hygiene instructions, referral caveat, and receipt.
- `speechtherapy.augmentative_communication_packet` (49/50): Route AAC packets with communication goals, device/source scope, training plan, privacy boundary, and receipt.
- `therapybenefits.medicare_therapy_services_packet` (49/50): Summarize Medicare PT/OT/SLP coverage with discipline, visit/service scope, medical-necessity caveat, and receipt.
- `therapybenefits.medicaid_epsdt_packet` (48/50): Summarize Medicaid EPSDT therapy context with pediatric service scope, eligibility caveat, and receipt.
- `therapybenefits.marketplace_rehab_packet` (48/50): Prepare Marketplace rehab benefit packets with plan/source scope, therapy-service caveat, and receipt.
- `therapyauth.prior_authorization_packet` (49/50): Prepare therapy prior-authorization packets with referral/order, progress evidence, visit request, payer caveat, and receipt.
- `therapyrecall.missed_visit_followup_packet` (48/50): Send missed-therapy-visit follow-ups with appointment scope, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.

## Highest-Fit Candidates

- `occupationaltherapy.adl_iadl_assessment_packet` - OT ADL IADL Assessment Packet
- `physicaltherapy.fall_risk_followup_packet` - Fall Risk Follow-Up Packet
- `physicaltherapy.initial_eval_packet` - Physical Therapy Initial Evaluation Packet
- `rehabtherapy.intake_plan_of_care_packet` - Rehabilitation Intake Plan Of Care Packet
- `speechtherapy.swallowing_dysphagia_packet` - SLP Swallowing Dysphagia Packet
- `occupationaltherapy.cognitive_function_packet` - OT Cognitive Function Packet
- `occupationaltherapy.home_safety_assessment_packet` - OT Home Safety Assessment Packet
- `physicaltherapy.gait_balance_training_packet` - Gait Balance Training Packet
- `physicaltherapy.postop_protocol_packet` - Postoperative PT Protocol Packet
- `rehabtherapy.discharge_transition_packet` - Rehabilitation Discharge Transition Packet
- `rehabtherapy.functional_status_assessment_packet` - Functional Status Assessment Packet
- `rehabtherapy.progress_note_packet` - Rehabilitation Progress Note Packet

## Teleon Takeaways

- Rehabilitation workflows need referral, plan-of-care, functional status,
  home program, progress, discharge, visit, and privacy receipts.
- PT workflows need mobility, fall-risk, postop restriction, equipment,
  precaution, and therapist review receipts.
- OT workflows need ADL/IADL, home safety, device/splint, cognition, work-task,
  caregiver, and privacy receipts.
- SLP workflows need swallowing safety, communication goals,
  cognitive-linguistic function, voice, AAC device, and clinician review
  receipts.
- Benefits and authorization workflows need payer/source, discipline/service
  scope, visit evidence, plan-of-care, financial consent, authorized-recipient,
  opt-out, no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no Medicare, Medicaid, HealthCare.gov, CDC,
  MedlinePlus, FDA, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, therapy EMR, rehab practice-management system, home-health
  agency system, payer portal, authorization platform, DME supplier, messaging
  system, or production rehabilitation/PT/OT/SLP system was executed or called
  by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any rehabilitation, therapy, benefits,
  authorization, messaging, payer, supplier, or production care integration is
  configured or healthy.
