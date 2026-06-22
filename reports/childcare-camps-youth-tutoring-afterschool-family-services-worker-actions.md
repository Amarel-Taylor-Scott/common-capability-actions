# Childcare, Camps, Youth, Tutoring, After-School, And Family-Service Worker Actions

Batch 86 completed: `2026-06-10T06:38:51Z`

This slice adds childcare license/capacity/ratio, staff background/training,
enrollment and guardian emergency contacts, health/immunization/medication,
daily attendance and release authorization, incident and parent notification,
food allergy/CACFP meal, safe sleep, playground inspection, emergency drill and
reunification, camp registration/waiver, transportation, activity risk
permission, water activity and swim safety, camp medication/allergy care, youth
staff/volunteer screening, youth digital privacy/COPPA/media, behavior and
bullying incidents, field trips, tutoring intake, tutoring progress,
accommodations, after-school homework/pickup/snack, family-service referral,
and subsidy eligibility document workflows.

## Sources

- ChildCare.gov Health and Safety Requirements: https://childcare.gov/consumer-education/health-and-safety-requirements
- ChildCare.gov Child Care Licensing and Regulations: https://childcare.gov/consumer-education/child-care-licensing-and-regulations
- ChildCare.gov Ratios and Group Sizes: https://childcare.gov/consumer-education/ratios-and-group-sizes
- ChildCare.gov Background Checks: https://childcare.gov/consumer-education/background-checks
- ACF Office of Child Care: https://www.acf.hhs.gov/occ
- ACF Child Care and Development Fund: https://www.acf.hhs.gov/occ/programs/child-care-and-development-fund
- Head Start Active Supervision: https://eclkc.ohs.acf.hhs.gov/safety-practices/article/active-supervision
- CDC Early Care and Education: https://www.cdc.gov/early-care-education/
- CDC Child and Adolescent Immunization Schedule: https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html
- CDC Food Safety: https://www.cdc.gov/food-safety/
- CDC Model Aquatic Health Code: https://www.cdc.gov/model-aquatic-health-code/
- CPSC Public Playground Safety Handbook: https://www.cpsc.gov/s3fs-public/325.pdf
- CPSC Recalls: https://www.cpsc.gov/Recalls
- NHTSA Car Seats and Booster Seats: https://www.nhtsa.gov/vehicle-safety/car-seats-and-booster-seats
- USDA FNS Child and Adult Care Food Program: https://www.fns.usda.gov/cacfp
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- StopBullying.gov: https://www.stopbullying.gov/
- Child Welfare Information Gateway Mandatory Reporting: https://www.childwelfare.gov/topics/systemwide/laws-policies/statutes/manda/
- Student Privacy Policy Office FERPA: https://studentprivacy.ed.gov/
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/

## New Actions

- `childcare.license_capacity_ratio_packet` (50/50): Validate child care licensing, operating capacity, classroom ratios, group sizes, age bands, jurisdiction caveat, and supervisor approval receipt.
- `childcare.staff_background_training_packet` (50/50): Track staff role, background-check status, required training, renewal dates, supervised access, exception, and reviewer receipt.
- `childcare.enrollment_guardian_emergency_contact_packet` (49/50): Collect enrollment with guardian identity, custody/release caveat, emergency contacts, authorized pickup list, communication preference, and privacy receipt.
- `childcare.health_immunization_medication_packet` (50/50): Review child health packet with immunization note, medication authorization, allergy/condition caveat, privacy scope, staff acknowledgement, and escalation route.
- `childcare.daily_attendance_release_authorization_packet` (49/50): Record daily attendance, check-in/out, authorized release person, timestamp, exception, notification status, and closeout receipt.
- `childcare.incident_injury_parent_notification_packet` (50/50): Document incident or injury with child, location, witnesses, response, guardian notification, mandatory-reporting caveat, and follow-up receipt.
- `childcare.food_allergy_meal_cacfp_packet` (49/50): Validate meal service with allergy note, menu/substitution, CACFP meal context, safe handling caveat, staff acknowledgement, and receipt.
- `childcare.safe_sleep_infant_room_packet` (50/50): Review infant room safe-sleep and supervision packet with child age, sleep space, check cadence, staff assignment, exception, and supervisor receipt.
- `childcare.playground_safety_inspection_packet` (49/50): Inspect playgrounds with equipment, surfacing, age zone, hazards, recall check, closure/repair owner, and reopening receipt.
- `childcare.emergency_drill_reunification_packet` (49/50): Prepare emergency drills with scenario, roster, evacuation/shelter route, family reunification plan, outage caveat, notification, and after-action receipt.
- `camp.camper_registration_waiver_packet` (48/50): Collect camp registration with camper profile, guardian, session, waiver/acknowledgement, emergency contacts, medical caveat, and privacy receipt.
- `camp.transportation_pickup_dropoff_packet` (49/50): Manage camp transportation with route, vehicle/seat caveat, pickup/dropoff roster, authorized person, notification channel, and exception receipt.
- `camp.activity_risk_permission_packet` (49/50): Review camp activity risks with activity, age/skill fit, supervision ratio, equipment/hazard note, guardian permission, and approval receipt.
- `camp.water_activity_swim_safety_packet` (50/50): Prepare swim or water activity records with venue, roster, swim ability, supervision, health/allergy caveat, emergency plan, and approval receipt.
- `camp.medication_allergy_care_packet` (49/50): Coordinate camp medication and allergy care with guardian authorization, dosage/storage note, allergy action plan, staff handoff, and escalation receipt.
- `youth.program_staff_volunteer_screen_packet` (50/50): Screen youth program staff and volunteers with role, background/training status, mandated-reporter caveat, access scope, supervision plan, and renewal receipt.
- `youth.digital_privacy_coppa_media_packet` (50/50): Review youth digital, media, and online account use with age, guardian consent, FERPA/COPPA caveat, photo/video scope, retention, and approval receipt.
- `youth.behavior_bullying_incident_packet` (49/50): Record youth behavior or bullying incidents with involved parties, severity, witnesses, response, guardian notification, escalation caveat, and follow-up receipt.
- `youth.field_trip_permission_roster_packet` (48/50): Manage field trips with destination, itinerary, roster, guardian permission, transportation/medical caveat, notification status, and attendance receipt.
- `tutoring.student_intake_learning_plan_packet` (48/50): Create tutoring intake with student/guardian, learning goals, data-sharing scope, baseline notes, schedule preferences, and privacy receipt.
- `tutoring.session_attendance_progress_packet` (48/50): Track tutoring session attendance, lesson objective, progress note, homework, guardian update, privacy scope, and next-step receipt.
- `tutoring.assessment_accommodation_packet` (49/50): Review tutoring assessments and accommodations with student need, accommodation request, accessibility caveat, guardian consent, evaluator note, and approval receipt.
- `afterschool.homework_pickup_snack_packet` (48/50): Coordinate after-school homework, attendance, pickup authorization, snack/allergy note, family notification, and closeout receipt.
- `familyservices.referral_consent_case_note_packet` (50/50): Prepare family-service referrals and case notes with consent, authorized recipient, need category, source evidence, retention, mandated-reporting caveat, and receipt.
- `familyservices.subsidy_eligibility_document_packet` (49/50): Assemble subsidy eligibility and billing document packets with family, program, income/document caveat, invoice/payment reference, source evidence, and review receipt.

## Highest-Fit Candidates

- `camp.water_activity_swim_safety_packet` - Camp Water Activity Swim Safety Packet
- `childcare.health_immunization_medication_packet` - Childcare Health Immunization Medication Packet
- `childcare.incident_injury_parent_notification_packet` - Childcare Incident Injury Parent Notification Packet
- `childcare.license_capacity_ratio_packet` - Childcare License Capacity Ratio Packet
- `childcare.safe_sleep_infant_room_packet` - Childcare Safe Sleep Infant Room Packet
- `childcare.staff_background_training_packet` - Childcare Staff Background Training Packet
- `familyservices.referral_consent_case_note_packet` - Family Services Referral Consent Case Note Packet
- `youth.digital_privacy_coppa_media_packet` - Youth Digital Privacy COPPA Media Packet
- `youth.program_staff_volunteer_screen_packet` - Youth Program Staff Volunteer Screen Packet
- `camp.activity_risk_permission_packet` - Camp Activity Risk Permission Packet
- `camp.medication_allergy_care_packet` - Camp Medication Allergy Care Packet
- `camp.transportation_pickup_dropoff_packet` - Camp Transportation Pickup Dropoff Packet

## Teleon Takeaways

- Childcare workflows need license, ratio, room, guardian, custody/release,
  health, attendance, incident, pickup, meal, sleep, playground, emergency, and
  notification receipts before agents can close operational tasks.
- Camp and youth workflows need roster, permission, transportation, activity
  risk, swim safety, staff/volunteer screening, child privacy, media, behavior,
  bullying, field-trip, and escalation receipts.
- Tutoring and after-school workflows need student privacy, guardian consent,
  learning-plan, attendance, progress, accommodation, pickup, snack/allergy, and
  family notification receipts.
- Family-service workflows need consent, authorized recipient, mandatory
  reporting caveat, source evidence, case-note retention, subsidy eligibility,
  invoice/payment boundary, and reviewer receipts.

## Honest Gaps

- No package was installed and no ChildCare.gov, ACF, Head Start, CDC, CPSC,
  NHTSA, USDA FNS, FTC, StopBullying.gov, Child Welfare Information Gateway,
  Student Privacy/FERPA, Square, Stripe, Google Calendar, Twilio, NIST, FEMA,
  Ready.gov, ADA, Access Board, cloud resource, paid API, secret, browser,
  container, childcare system, camp system, youth program system, tutoring
  system, after-school platform, family-service case system, POS, payment
  processor, or production education/family-service system was executed or
  called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any childcare, youth, camp, tutoring,
  after-school, family-service, subsidy, payment, or notification integration is
  configured or healthy.
