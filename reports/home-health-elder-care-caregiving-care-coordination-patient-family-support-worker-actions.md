# Home Health, Elder Care, Caregiving, Care Coordination, And Patient-Family Support Worker Actions

Batch 98 completed: `2026-06-10T08:25:32Z`

This slice adds home health eligibility/referral intake, care-plan visit
scheduling, skilled nursing wound monitoring, medication reconciliation
reminders, DME/supply delivery, worker-safety home visits, elder fall-risk home
safety, elder-abuse safeguarding, advance care planning, cognitive impairment
wandering plans, caregiver support referrals, respite scheduling, task handoffs,
caregiver safety training, meal hygiene prompts, appointment/transport
coordination, discharge follow-up, patient record requests, medication pickup
and adherence, remote monitoring triage, family update consent, caregiver portal
access, 988 crisis escalation, goals-of-care meetings, and billing/coverage
review.

## Sources

- Medicare Home Health Services Coverage: https://www.medicare.gov/coverage/home-health-services
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Right of Access: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html
- ACL National Family Caregiver Support Program: https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program
- ACL Elder Justice: https://acl.gov/programs/elder-justice
- CDC STEADI Older Adult Fall Prevention: https://www.cdc.gov/steadi/
- CDC Older Adult Falls: https://www.cdc.gov/falls/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- MedlinePlus Home Care Services: https://medlineplus.gov/homecareservices.html
- OSHA Home Healthcare: https://www.osha.gov/home-healthcare
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Workplace Violence: https://www.osha.gov/workplace-violence
- AHRQ Care Coordination: https://www.ahrq.gov/ncepcr/care/coordination.html
- AHRQ Patient and Family Engagement: https://www.ahrq.gov/patient-safety/patients-families/engagingfamilies/index.html
- CMS Advance Care Planning: https://www.cms.gov/medicare/coverage/advance-care-planning
- SAMHSA 988 Suicide & Crisis Lifeline: https://www.samhsa.gov/find-help/988
- FCC 988 Suicide & Crisis Lifeline: https://www.fcc.gov/988-suicide-and-crisis-lifeline
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- CDC Hygiene Basics: https://www.cdc.gov/hygiene/about/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Google Routes API: https://developers.google.com/maps/documentation/routes
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Square Orders API: https://developer.squareup.com/reference/square/orders-api

## New Actions

- `homehealth.eligibility_referral_intake_packet` (50/50): Prepare home health intake with referral, homebound/skilled-service caveat, agency/provider requirement, privacy scope, and receipt.
- `homehealth.care_plan_visit_schedule_packet` (50/50): Coordinate home health visit schedules with ordered services, visit frequency, provider update, patient notice, and receipt.
- `homehealth.skilled_nursing_wound_monitor_packet` (50/50): Track skilled nursing wound monitoring with ordered service, observation note, worker safety caveat, privacy scope, and receipt.
- `homehealth.medication_reconciliation_reminder_packet` (50/50): Coordinate medication reminders and reconciliation prompts with medication source, recipient consent, access caveat, and receipt.
- `homehealth.dme_supply_delivery_packet` (49/50): Route home health supplies or durable equipment with order, coverage caveat, delivery route, handoff proof, and receipt.
- `homehealth.worker_safety_home_visit_packet` (50/50): Screen home visits for worker safety with biological, lifting, violence, driving, and home-environment hazards plus receipt.
- `eldercare.fall_risk_home_safety_packet` (50/50): Review elder fall risk with home hazards, mobility aids, medication caveat, caregiver notes, and action receipt.
- `eldercare.elder_abuse_safeguarding_packet` (50/50): Escalate elder abuse, neglect, or exploitation concerns with observed indicators, privacy scope, mandatory-review flag, and receipt.
- `eldercare.advance_care_planning_packet` (49/50): Prepare advance care planning meeting packets with participants, document status, goals, privacy scope, and reviewer receipt.
- `eldercare.cognitive_impairment_wandering_packet` (49/50): Create wandering-risk packets with cognitive concern, caregiver plan, location/privacy boundary, emergency contact, and receipt.
- `caregiving.family_support_referral_packet` (49/50): Route family caregiver support referrals with caregiver needs, support category, message consent, and receipt.
- `caregiving.respite_schedule_authorization_packet` (49/50): Coordinate respite schedules with caregiver authorization, substitute caregiver, care scope, privacy boundary, and receipt.
- `caregiving.task_handoff_shift_packet` (49/50): Create caregiver shift handoffs with tasks, risks, escalation contacts, secure communication caveat, and receipt.
- `caregiving.training_safety_packet` (49/50): Track caregiver training with lifting, hygiene, household hazard, emergency, and client-specific caveats plus receipt.
- `caregiving.meal_hygiene_nutrition_prompt_packet` (48/50): Prepare caregiver meal prompts with food-safety caveat, hygiene instruction, preferences, caregiver authorization, and receipt.
- `carecoordination.provider_appointment_transport_packet` (49/50): Coordinate appointments and transport with provider, route, caregiver/patient consent, privacy scope, and receipt.
- `carecoordination.discharge_followup_transition_packet` (50/50): Prepare discharge follow-up with transition tasks, home health referral caveat, record access, family/caregiver scope, and receipt.
- `carecoordination.patient_record_request_release_packet` (50/50): Manage patient record requests with requester identity, authorization, data scope, delivery method, and privacy receipt.
- `carecoordination.medication_pickup_adherence_packet` (49/50): Coordinate medication pickup and adherence nudges with authorized recipient, reminder consent, privacy scope, and receipt.
- `carecoordination.remote_monitoring_alert_triage_packet` (50/50): Triage remote monitoring alerts with alert source, threshold, escalation owner, privacy/security scope, and reviewer receipt.
- `patientfamily.family_update_consent_packet` (49/50): Send patient-family updates with authorized recipient, topic scope, message consent, privacy caveat, and receipt.
- `patientfamily.caregiver_portal_access_packet` (50/50): Grant caregiver portal access with identity, role, least-privilege scope, MFA/security caveat, and receipt.
- `patientfamily.crisis_escalation_988_packet` (50/50): Escalate patient-family crisis concerns with crisis resource caveat, communication path, human review, and receipt.
- `patientfamily.goals_of_care_meeting_packet` (49/50): Prepare goals-of-care meetings with family participants, care preferences, documentation scope, privacy caveat, and reviewer receipt.
- `patientfamily.billing_coverage_abn_packet` (49/50): Review home health billing and coverage with noncovered-service caveat, patient/family notice, payment/refund path, and receipt.

## Highest-Fit Candidates

- `carecoordination.discharge_followup_transition_packet` - Care Coordination Discharge Follow-Up Transition Packet
- `carecoordination.patient_record_request_release_packet` - Care Coordination Patient Record Request Release Packet
- `carecoordination.remote_monitoring_alert_triage_packet` - Care Coordination Remote Monitoring Alert Triage Packet
- `eldercare.elder_abuse_safeguarding_packet` - Elder Care Abuse Safeguarding Packet
- `eldercare.fall_risk_home_safety_packet` - Elder Care Fall Risk Home Safety Packet
- `homehealth.care_plan_visit_schedule_packet` - Home Health Care Plan Visit Schedule Packet
- `homehealth.eligibility_referral_intake_packet` - Home Health Eligibility Referral Intake Packet
- `homehealth.medication_reconciliation_reminder_packet` - Home Health Medication Reconciliation Reminder Packet
- `homehealth.skilled_nursing_wound_monitor_packet` - Home Health Skilled Nursing Wound Monitor Packet
- `homehealth.worker_safety_home_visit_packet` - Home Health Worker Safety Home Visit Packet
- `patientfamily.caregiver_portal_access_packet` - Patient Family Caregiver Portal Access Packet
- `patientfamily.crisis_escalation_988_packet` - Patient Family Crisis Escalation 988 Packet

## Teleon Takeaways

- Home health workflows need eligibility, provider order, care-plan, visit,
  clinical note, medication, coverage, supply, worker-safety, and HIPAA receipts.
- Elder care workflows need fall-risk, safeguarding, advance-care, cognitive
  risk, wandering, caregiver/family, privacy, and human-review receipts.
- Caregiving workflows need referral, respite, task handoff, training, hygiene,
  meal, communication, and authorization receipts.
- Care coordination and patient-family workflows need appointment, transport,
  discharge, record access, medication pickup, monitoring alert, family update,
  portal access, crisis, goals-of-care, billing, and coverage receipts.

## Honest Gaps

- No package was installed and no Medicare, HHS, ACL, CDC, MedlinePlus, OSHA,
  AHRQ, CMS, SAMHSA, FCC, Twilio, Google Routes, NIST, Stripe, Square, cloud
  resource, paid API, secret, browser, container, EHR, home health agency,
  caregiver portal, remote monitoring system, medication system, billing system,
  route system, messaging system, or production care-coordination system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home health, elder care, caregiving,
  care coordination, patient-family, clinical, coverage, crisis, payment,
  routing, messaging, portal, or monitoring integration is configured or healthy.
