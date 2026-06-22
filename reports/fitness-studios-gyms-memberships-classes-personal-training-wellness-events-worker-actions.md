# Fitness Studios, Gyms, Memberships, Classes, Personal Training, And Wellness Events Worker Actions

Batch 96 completed: `2026-06-10T08:07:02Z`

This slice adds fitness studio accessibility/layout, equipment safety and
maintenance, cleaning/disinfection schedules, emergency incident response,
heat/hydration for outdoor classes, gym member check-in entitlements,
locker-room privacy and lost-found, pool/sauna/aquatics safety, child-watch
minor/guardian check-in, room capacity, membership pause/cancel/refund,
intro-offer trial disclosures, contract/waiver acknowledgements, chargeback
disputes, revenue closeout, class schedule/waitlist, attendance/no-show/late
cancel, instructor substitute credentials, intensity/readiness modifications,
media/testimonial release, personal training intake, progress plans, client
messaging consent, injury incident referral, and wellness event health-claim and
supplement review.

## Sources

- ODPHP Physical Activity Guidelines for Americans: https://odphp.health.gov/our-work/nutrition-physical-activity/physical-activity-guidelines/current-guidelines
- CDC Physical Activity: https://www.cdc.gov/physical-activity/index.html
- CDC Hygiene Basics: https://www.cdc.gov/hygiene/about/index.html
- CDC Healthy Swimming: https://www.cdc.gov/healthy-swimming/
- FDA Dietary Supplements: https://www.fda.gov/food/dietary-supplements
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Emergency Preparedness and Response: https://www.osha.gov/emergency-preparedness
- OSHA Heat: https://www.osha.gov/heat
- OSHA Workplace Violence: https://www.osha.gov/workplace-violence
- Ready.gov Severe Weather: https://www.ready.gov/severe-weather
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Consumer Reviews and Testimonials Rule: https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- IRS Publication 583: https://www.irs.gov/publications/p583
- IRS Form 1099-K: https://www.irs.gov/businesses/understanding-your-form-1099-k
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Checkout: https://docs.stripe.com/payments/checkout
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- CPSC Recalls: https://www.cpsc.gov/Recalls

## New Actions

- `fitnessstudio.facility_accessibility_layout_packet` (49/50): Review fitness studio layouts with accessible routes, equipment spacing, trip hazards, public-accommodation caveat, and receipt.
- `fitnessstudio.equipment_safety_maintenance_packet` (50/50): Track gym equipment safety with maintenance interval, recall check, inspection evidence, out-of-service state, and receipt.
- `fitnessstudio.cleaning_disinfection_schedule_packet` (49/50): Create studio cleaning schedules with surface zones, disinfectant/hazcom caveat, staff assignment, exception, and receipt.
- `fitnessstudio.emergency_incident_response_packet` (50/50): Capture fitness studio incidents with location, event type, emergency response, privacy scope, escalation, and reviewer receipt.
- `fitnessstudio.heat_hydration_outdoor_class_packet` (49/50): Screen outdoor fitness classes with heat/weather threshold, hydration caveat, modification/cancel rule, and receipt.
- `gym.member_checkin_access_entitlement_packet` (49/50): Validate gym check-ins with membership entitlement, access time, customer identity, privacy scope, and receipt.
- `gym.locker_room_privacy_lost_found_packet` (48/50): Handle locker-room privacy and lost-found items with item class, hygiene caveat, owner contact consent, and custody receipt.
- `gym.pool_sauna_aquatics_safety_packet` (50/50): Review gym aquatic and sauna operations with water/sanitation caveat, heat exposure, accessibility, closure threshold, and receipt.
- `gym.child_watch_minor_guardian_packet` (50/50): Review gym child-watch check-ins with minor profile, guardian authorization, messaging consent, pickup rule, and receipt.
- `gym.facility_capacity_classroom_packet` (49/50): Set room capacity for classes with booking count, egress/accessibility caveat, room status, and hold/release receipt.
- `membership.pause_cancel_refund_packet` (50/50): Process membership pause, cancellation, and refunds with recurring billing status, policy, customer notice, and receipt.
- `membership.intro_offer_trial_disclosure_packet` (49/50): Review intro offers and trials with price, fees, renewal date, cancellation path, checkout text, and receipt.
- `membership.contract_waiver_acknowledgement_packet` (48/50): Capture membership contract and waiver acknowledgement with member profile, activity caveat, data scope, and receipt.
- `membership.chargeback_dispute_packet` (49/50): Resolve membership payment disputes with subscription/order evidence, check-in history, refund state, card-data boundary, and receipt.
- `membership.tax_receipt_revenue_closeout_packet` (48/50): Close fitness revenue periods with orders, payment channels, taxes/fees, 1099-K caveat, refunds, and receipt.
- `classbooking.schedule_waitlist_packet` (49/50): Manage class bookings and waitlists with schedule, roster, capacity, message consent, privacy scope, and receipt.
- `classbooking.attendance_no_show_late_cancel_packet` (49/50): Handle class attendance, no-shows, and late cancellations with booking evidence, fee/refund policy, and customer notice receipt.
- `classbooking.instructor_substitute_credential_packet` (48/50): Approve substitute instructors with class type, role/credential source, member notice, schedule change, and reviewer receipt.
- `classbooking.intensity_readiness_modification_packet` (49/50): Review class intensity and modifications with member readiness caveat, privacy scope, instructor note, and receipt.
- `classbooking.media_testimonial_release_packet` (48/50): Review class photos, testimonials, and transformation stories with release, incentive status, privacy scope, and approval receipt.
- `personaltraining.intake_goal_contraindication_packet` (50/50): Collect personal training intake with goals, limitations, contraindication caveat, privacy scope, and trainer review receipt.
- `personaltraining.progress_plan_packet` (49/50): Update personal training plans with goals, sessions, progress evidence, privacy scope, modification, and receipt.
- `personaltraining.client_messaging_consent_packet` (48/50): Manage trainer-client messaging with consent, content type, testimonial/endorsement caveat, opt-out path, and receipt.
- `personaltraining.injury_incident_referral_packet` (50/50): Document personal training injuries with session, incident type, response/referral caveat, privacy scope, and reviewer receipt.
- `wellnessevents.health_claim_supplement_review_packet` (50/50): Review wellness event health, supplement, and transformation claims with substantiation caveat, endorsement status, and receipt.

## Highest-Fit Candidates

- `fitnessstudio.emergency_incident_response_packet` - Fitness Studio Emergency Incident Response Packet
- `fitnessstudio.equipment_safety_maintenance_packet` - Fitness Studio Equipment Safety Maintenance Packet
- `gym.child_watch_minor_guardian_packet` - Gym Child Watch Minor Guardian Packet
- `gym.pool_sauna_aquatics_safety_packet` - Gym Pool Sauna Aquatics Safety Packet
- `membership.pause_cancel_refund_packet` - Fitness Membership Pause Cancel Refund Packet
- `personaltraining.injury_incident_referral_packet` - Personal Training Injury Incident Referral Packet
- `personaltraining.intake_goal_contraindication_packet` - Personal Training Intake Goal Contraindication Packet
- `wellnessevents.health_claim_supplement_review_packet` - Wellness Event Health Claim Supplement Review Packet
- `classbooking.attendance_no_show_late_cancel_packet` - Fitness Class Attendance No-Show Late Cancel Packet
- `classbooking.intensity_readiness_modification_packet` - Fitness Class Intensity Readiness Modification Packet
- `classbooking.schedule_waitlist_packet` - Fitness Class Schedule Waitlist Packet
- `fitnessstudio.cleaning_disinfection_schedule_packet` - Fitness Studio Cleaning Disinfection Schedule Packet

## Teleon Takeaways

- Fitness facilities need accessibility, equipment, recall, cleaning,
  disinfectant, emergency, incident, heat, weather, pool/sauna, capacity, and
  safety receipts.
- Gym and membership workflows need entitlement, check-in, guardian, privacy,
  recurring billing, cancellation, refund, fee, waiver, chargeback, and revenue
  receipts.
- Class and personal training workflows need schedule, waitlist, attendance,
  instructor, readiness, goal, progress, injury, referral, messaging consent,
  and privacy receipts.
- Wellness event workflows need health-claim, supplement, endorsement,
  testimonial, substantiation, member media, and reviewer receipts.

## Honest Gaps

- No package was installed and no ODPHP, CDC, FDA, ADA, Access Board, NFPA,
  OSHA, Ready.gov, FTC, IRS, Stripe, Square, Twilio, NIST, PCI, CPSC, cloud
  resource, paid API, secret, browser, container, fitness studio, gym access
  system, booking system, personal training system, membership billing system,
  pool/aquatics system, payment processor, messaging system, or production
  wellness system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any fitness, gym, membership, booking,
  class, training, wellness, payment, messaging, cleaning, pool, or incident
  integration is configured or healthy.
