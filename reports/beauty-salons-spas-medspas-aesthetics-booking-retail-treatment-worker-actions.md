# Beauty Salons, Spas, Medspas, Aesthetics, Booking, Retail, And Treatment Worker Actions

Batch 97 completed: `2026-06-10T08:14:51Z`

This slice adds beauty client consent, cosmetic retail label review, patch
tests, before/after testimonial releases, memberships/packages, salon bookings
and no-shows, provider service scope, tool disinfection, chemical service SDS,
minor guardian consent, spa treatment intake, hot tub sanitation, massage
privacy boundaries, packages/gift cards/refunds, retail commissions, medspa
provider scope, injectable filler consent, laser safety, microneedling consent,
adverse-event escalation, aesthetics claim review, treatment series planning,
aftercare messaging, waitlists/reschedules/deposits, and treatment upsell
follow-up.

## Sources

- FDA Cosmetics: https://www.fda.gov/cosmetics
- FDA Dermal Fillers: https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers
- FDA Laser Products and Instruments: https://www.fda.gov/radiation-emitting-products/home-business-and-entertainment-products/laser-products-and-instruments
- FDA Microneedling Devices: https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/microneedling-devices
- CDC Hand Hygiene: https://www.cdc.gov/hand-hygiene/
- FDA Cosmetics and U.S. Law: https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law
- FDA Tattoos and Permanent Makeup Fact Sheet: https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet
- FDA Dietary Supplements: https://www.fda.gov/food/dietary-supplements
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Consumer Reviews and Testimonials Rule: https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- IRS Publication 583: https://www.irs.gov/publications/p583
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- CDC Hygiene Basics: https://www.cdc.gov/hygiene/about/index.html
- CDC Healthy Swimming: https://www.cdc.gov/healthy-swimming/
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- CPSC Recalls: https://www.cpsc.gov/Recalls

## New Actions

- `beauty.client_profile_consent_packet` (49/50): Capture beauty client profiles with service consent, allergies/sensitivity caveat, communication opt-in, privacy scope, and receipt.
- `beauty.cosmetic_retail_product_label_packet` (49/50): Validate beauty retail products with cosmetic category, label/source caveat, catalog item, recall check, and receipt.
- `beauty.patch_test_allergy_packet` (50/50): Track beauty patch tests with product/chemical, client sensitivity, timing, result caveat, privacy scope, and receipt.
- `beauty.before_after_photo_testimonial_packet` (49/50): Review before/after photos and testimonials with release, incentive status, claim caveat, privacy scope, and approval receipt.
- `beauty.membership_package_negative_option_packet` (49/50): Review beauty memberships and packages with recurring billing, included services, fees, cancellation path, and receipt.
- `salonops.appointment_booking_no_show_packet` (49/50): Handle salon bookings, deposits, no-shows, and late cancellations with fee/refund policy, notice, and receipt.
- `salonops.license_roster_service_scope_packet` (48/50): Track salon service roster scope with provider role, service category, client data scope, license-source placeholder, and receipt.
- `salonops.tool_disinfection_station_packet` (50/50): Record salon tool disinfection with station, implement category, chemical/SDS caveat, hand-hygiene status, and receipt.
- `salonops.chemical_service_sds_packet` (50/50): Review chemical beauty services with product, SDS/hazard caveat, PPE, ventilation note, client sensitivity, and receipt.
- `salonops.minor_service_guardian_packet` (49/50): Review minor salon services with guardian authorization, service scope, messaging consent, data scope, and receipt.
- `spaops.treatment_intake_contraindication_packet` (50/50): Collect spa treatment intake with client goals, contraindication caveat, privacy scope, provider review, and receipt.
- `spaops.hot_tub_water_sanitation_packet` (49/50): Track spa water sanitation with hot tub/pool reference, chemical log caveat, closure threshold, and receipt.
- `spaops.massage_privacy_boundary_packet` (49/50): Review massage service boundaries with client consent, accommodation note, communication preference, privacy scope, and receipt.
- `spaops.package_giftcard_refund_packet` (48/50): Resolve spa package, gift card, credit, and refund requests with order, policy, fee caveat, payment state, and receipt.
- `spaops.retail_inventory_commission_packet` (48/50): Track spa retail inventory and commission with product, service provider, order, revenue caveat, and closeout receipt.
- `medspa.provider_credential_scope_packet` (50/50): Review medspa provider scope with treatment type, training/credential source placeholder, device/product caveat, and approval receipt.
- `medspa.injectable_filler_consent_packet` (50/50): Prepare injectable filler consent with approved-use caveat, risk disclosure, client history, photo/privacy scope, and receipt.
- `medspa.laser_device_safety_packet` (50/50): Review laser treatments with device, treatment area, eye/PPE caveat, client contraindication note, and receipt.
- `medspa.microneedling_consent_packet` (50/50): Capture microneedling consent with device, needle/depth caveat, bloodborne pathogen controls, aftercare, and receipt.
- `medspa.adverse_event_escalation_packet` (50/50): Escalate medspa adverse events with treatment, symptom, product/device, urgent warning caveat, privacy scope, and reviewer receipt.
- `aesthetics.before_after_claim_review_packet` (49/50): Review aesthetics before/after and outcome claims with substantiation caveat, testimonial disclosure, incentive status, and receipt.
- `aesthetics.treatment_plan_series_packet` (49/50): Create aesthetics treatment series plans with visits, goals, claim caveat, consent state, privacy scope, and receipt.
- `aesthetics.post_treatment_aftercare_packet` (49/50): Send post-treatment aftercare with treatment type, risk caveat, follow-up window, message consent, and receipt.
- `booking.waitlist_reschedule_deposit_packet` (49/50): Manage beauty booking waitlists, reschedules, and deposits with fee/refund policy, appointment status, and notice receipt.
- `treatment.upsell_subscription_followup_packet` (48/50): Review treatment follow-up offers with subscription caveat, endorsement/disclosure status, message consent, and receipt.

## Highest-Fit Candidates

- `beauty.patch_test_allergy_packet` - Beauty Patch Test Allergy Packet
- `medspa.adverse_event_escalation_packet` - Medspa Adverse Event Escalation Packet
- `medspa.injectable_filler_consent_packet` - Medspa Injectable Filler Consent Packet
- `medspa.laser_device_safety_packet` - Medspa Laser Device Safety Packet
- `medspa.microneedling_consent_packet` - Medspa Microneedling Consent Packet
- `medspa.provider_credential_scope_packet` - Medspa Provider Credential Scope Packet
- `salonops.chemical_service_sds_packet` - Salon Chemical Service SDS Packet
- `salonops.tool_disinfection_station_packet` - Salon Tool Disinfection Station Packet
- `spaops.treatment_intake_contraindication_packet` - Spa Treatment Intake Contraindication Packet
- `aesthetics.before_after_claim_review_packet` - Aesthetics Before After Claim Review Packet
- `aesthetics.post_treatment_aftercare_packet` - Aesthetics Post-Treatment Aftercare Packet
- `aesthetics.treatment_plan_series_packet` - Aesthetics Treatment Plan Series Packet

## Teleon Takeaways

- Beauty workflows need client consent, privacy, cosmetic label, allergy,
  photo/testimonial, recurring package, fee, and message-consent receipts.
- Salon workflows need booking, no-show, provider scope, sanitation, tool,
  chemical/SDS, PPE, minor guardian, and refund receipts.
- Spa workflows need treatment intake, contraindication, water sanitation,
  bodywork boundary, package/gift card, retail, commission, and payment
  receipts.
- Medspa and aesthetics workflows need provider scope, device/product source,
  consent, bloodborne/infection control, PPE, aftercare, adverse-event,
  health-claim, before/after, and reviewer receipts.

## Honest Gaps

- No package was installed and no FDA, FTC, OSHA, CDC, ADA, Access Board,
  Square, Stripe, Twilio, NIST, PCI, CPSC, cloud resource, paid API, secret,
  browser, container, salon system, spa system, medspa system, booking system,
  treatment system, payment processor, messaging system, retail system, device,
  product, or production aesthetics system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any beauty, salon, spa, medspa,
  aesthetics, booking, payment, retail, messaging, device, treatment, consent,
  or aftercare integration is configured or healthy.
