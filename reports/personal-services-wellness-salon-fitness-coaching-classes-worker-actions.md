# Personal Services, Wellness, Salons, Fitness, Coaching, Classes, And Appointment-Based Worker Actions

Batch 85 completed: `2026-06-10T06:20:23Z`

This slice adds client intake/privacy profiles, appointment booking,
deposit/cancellation/no-show review, package/membership billing, gift-card and
package redemption, waitlist fill notifications, minor/guardian consent,
photo/media releases, incident reports, client-note retention, cosmetic product
label safety, sanitation/tool disinfection, chemical patch-test and
contraindication review, salon license rosters, tattoo/permanent-makeup consent,
fitness class capacity and attendance, member waiver readiness, training-plan
progress, equipment room safety, subscription pause/cancel, wellness claim
review, treatment consent, coaching session progress,
coaching outcome-claim review, and instructor credential/attendance workflows.

## Sources

- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Loyalty API: https://developer.squareup.com/reference/square/loyalty-api
- Square Gift Cards API: https://developer.squareup.com/reference/square/gift-cards-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Calendly Developer API: https://developer.calendly.com/
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Terminal: https://docs.stripe.com/terminal
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Google Drive API Files: https://developers.google.com/drive/api/reference/rest/v3/files
- Google Drive API Changes: https://developers.google.com/drive/api/reference/rest/v3/changes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Mailchimp Marketing API List Members: https://mailchimp.com/developer/marketing/api/list-members/
- Schema.org Event: https://schema.org/Event
- Schema.org MemberProgram: https://schema.org/MemberProgram
- Schema.org Reservation: https://schema.org/Reservation
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FDA Cosmetics Under U.S. Law: https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law
- FDA Tattoos and Permanent Makeup Fact Sheet: https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet
- CDC Physical Activity Basics: https://www.cdc.gov/physical-activity-basics/
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- CPSC Recalls: https://www.cpsc.gov/Recalls
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## New Actions

- `personalservices.client_intake_privacy_profile_packet` (49/50): Collect personal-service client intake with profile, contact preferences, service history, sensitive-data scope, marketing consent, and retention receipt.
- `personalservices.appointment_booking_reschedule_packet` (49/50): Book or reschedule appointments with service, provider, location, duration, timezone, availability, client confirmation, and reminder status.
- `personalservices.deposit_cancellation_no_show_packet` (49/50): Review deposits, cancellation windows, no-show fees, payment authorization, reminders, exception reason, and refund/waiver decision.
- `personalservices.package_membership_billing_packet` (50/50): Validate packages and memberships with terms, sessions/credits, billing frequency, renewal, cancellation path, consent, access state, and receipt.
- `personalservices.gift_card_package_redemption_packet` (49/50): Redeem gift cards and service packages with card/package reference, balance, service eligibility, order, partial use, fraud check, and receipt.
- `personalservices.waitlist_fill_notification_packet` (47/50): Fill cancellations from waitlists with service/class, client order, availability, contact consent, expiration, acceptance, and audit receipt.
- `personalservices.minor_guardian_consent_packet` (50/50): Validate services for minors with client age flag, guardian identity, consent, service scope, emergency contact, accessibility/accommodation note, and approval.
- `personalservices.photo_media_release_packet` (49/50): Approve before/after photos and testimonials with client release, use scope, platform, edits, disclosure, retention, revocation route, and publication receipt.
- `personalservices.incident_injury_report_packet` (49/50): Record service incidents with client/staff, location, activity, injury/near-miss, first aid/escalation, witness, privacy scope, and follow-up.
- `personalservices.client_notes_retention_packet` (48/50): Manage client notes with service purpose, sensitive fields, retention policy, authorized staff, change history, redaction, export/delete route, and receipt.
- `salon.cosmetic_product_label_safety_packet` (48/50): Screen cosmetic products with product, label/ingredient source, intended use, warnings, lot/batch, retail/service use, and client notice.
- `salon.sanitation_tool_disinfection_packet` (49/50): Track sanitation with tool/station, disinfectant/SDS, contact time, PPE, staff, service window, exception, and closeout receipt.
- `salon.chemical_patch_test_contraindication_packet` (48/50): Review chemical services with product, client history, patch/test note, contraindication, SDS/warning, waiver caveat, and proceed/decline decision.
- `salon.license_roster_renewal_packet` (48/50): Maintain provider licenses with role, license/jurisdiction, expiration, allowed services, continuing-education caveat, renewal owner, and scheduling gate.
- `salon.tattoo_permanent_makeup_consent_packet` (49/50): Prepare tattoo/permanent-makeup consent with service area, pigment/source, infection/allergy warning, age/ID, aftercare, permit caveat, and approval.
- `fitness.class_capacity_attendance_packet` (48/50): Manage classes with event, instructor, capacity, waitlist, attendance, accessibility/accommodation note, cancellation rule, and closeout receipt.
- `fitness.member_waiver_readiness_packet` (49/50): Validate fitness participation readiness with member profile, waiver/acknowledgement, emergency contact, limitations note, accommodation caveat, and approval.
- `fitness.personal_training_plan_progress_packet` (48/50): Track training plans with goals, sessions, exercises, progress notes, limitations, review cadence, privacy scope, and client acknowledgement.
- `fitness.equipment_room_safety_inspection_packet` (49/50): Inspect fitness rooms with equipment, layout, trip hazards, recalls, accessibility route, maintenance issue, owner, and closure receipt.
- `fitness.subscription_pause_cancel_packet` (49/50): Process subscription pause/cancel requests with member, plan, terms, effective date, confirmation, retention offer consent, and billing adjustment receipt.
- `wellness.health_claim_advertising_review_packet` (50/50): Review wellness claims with service/product, claim, substantiation, disclosure, testimonial context, limitations, approval, and publication receipt.
- `wellness.treatment_consent_contraindication_packet` (49/50): Review wellness services with client intake, treatment scope, contraindications, product/device caveat, consent, referral/escalation path, and closeout.
- `coaching.goal_session_progress_packet` (47/50): Manage coaching sessions with client goals, session plan, notes, assignments, boundaries, next step, privacy scope, and acknowledgement.
- `coaching.program_outcome_claim_review_packet` (48/50): Review coaching outcome claims with program, audience, claim, evidence, testimonial/disclosure, limits, risk caveat, and approval receipt.
- `classes.instructor_credentials_attendance_packet` (48/50): Validate classes with instructor credential/license caveat, roster, capacity, attendance, completion, refund/credit rule, and closeout receipt.

## Highest-Fit Candidates

- `personalservices.minor_guardian_consent_packet` - Minor Guardian Consent Packet
- `personalservices.package_membership_billing_packet` - Package Membership Billing Packet
- `wellness.health_claim_advertising_review_packet` - Health Claim Advertising Review Packet
- `fitness.equipment_room_safety_inspection_packet` - Fitness Equipment Room Safety Inspection Packet
- `fitness.member_waiver_readiness_packet` - Fitness Member Waiver Readiness Packet
- `fitness.subscription_pause_cancel_packet` - Fitness Subscription Pause Cancel Packet
- `personalservices.appointment_booking_reschedule_packet` - Personal Service Appointment Booking Reschedule Packet
- `personalservices.client_intake_privacy_profile_packet` - Client Intake Privacy Profile Packet
- `personalservices.deposit_cancellation_no_show_packet` - Personal Service Deposit Cancellation No-Show Packet
- `personalservices.gift_card_package_redemption_packet` - Gift Card Package Redemption Packet
- `personalservices.incident_injury_report_packet` - Incident Injury Report Packet
- `personalservices.photo_media_release_packet` - Photo Media Release Packet

## Teleon Takeaways

- Personal-service workflows need identity, contact consent, sensitive-data
  scope, booking terms, guardian/release state, client-note retention, and
  payment boundary receipts.
- Salon workflows need product labels, SDS/warnings, sanitation logs, provider
  license status, client history, contraindications, consent, and aftercare
  receipts.
- Fitness and class workflows need capacity, attendance, waiver/readiness,
  equipment hazards, accessibility, package/subscription state, and
  cancellation/credit receipts.
- Wellness and coaching workflows need claim substantiation, limitations,
  consent, referral/escalation, session goals, progress scope, and reviewer
  receipts.

## Honest Gaps

- No package was installed and no Square, Calendly, Stripe, Google, Twilio,
  Mailchimp, Schema.org, FTC, FDA, CDC, OSHA, ADA, Access Board, SBA, CPSC,
  NIST, PCI, cloud resource, paid API, secret, browser, container, appointment
  platform, salon system, fitness system, wellness system, POS, payment
  processor, or production personal-service system was executed or called by
  this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any personal-service, wellness, salon,
  fitness, coaching, class, membership, package, POS, or appointment integration
  is configured or healthy.
