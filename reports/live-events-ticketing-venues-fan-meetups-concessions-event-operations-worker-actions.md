# Live Events, Ticketing, Venues, Fan Meetups, Concessions, And Event Operations Worker Actions

Batch 95 completed: `2026-06-10T07:59:27Z`

This slice adds live-event permit/site plans, capacity/egress, weather/power
emergency, run-of-show staffing, accessibility/accommodation/service-animal
review, ticket price/fee disclosure, seat inventory holds, refunds/cancellations
and exchanges, presale codes, disputes, venue seating maps, entry scan/ID/bag
policy, incidents, lost-and-found, vendor credentials, VIP check-in/photo
release, meet-and-greet queues, minor/guardian consent, harassment safety
escalation, concessions menu/allergen review, inventory/temperature control,
cashless concession refunds, vendor load-in/out routes,
event settlement, and post-event reconciliation.

## Sources

- ADA Ticket Sales: https://www.ada.gov/resources/ticket-sales/
- ADA Service Animals: https://www.ada.gov/resources/service-animals-2010-requirements/
- FEMA IS-15.b Special Events Contingency Planning: https://training.fema.gov/is/courseoverview.aspx?code=IS-15.b
- Ready.gov Severe Weather: https://www.ready.gov/severe-weather
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- U.S. Copyright Office Copyright Basics: https://www.copyright.gov/circs/circ01.pdf
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- OSHA Emergency Preparedness and Response: https://www.osha.gov/emergency-preparedness
- OSHA Heat: https://www.osha.gov/heat
- OSHA Workplace Violence: https://www.osha.gov/workplace-violence
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- IRS Publication 583: https://www.irs.gov/publications/p583
- IRS Form 1099-K: https://www.irs.gov/businesses/understanding-your-form-1099-k
- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- Stripe Checkout: https://docs.stripe.com/payments/checkout
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Connect: https://docs.stripe.com/connect
- Stripe Tax: https://docs.stripe.com/tax
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## New Actions

- `liveevents.permit_site_plan_packet` (49/50): Prepare live-event permit and site-plan packets with venue, layout, public-safety caveat, permit source, and approval receipt.
- `liveevents.crowd_capacity_egress_packet` (50/50): Review live-event capacity with occupancy, egress, crowd-flow, ADA caveat, hold/release decision, and receipt.
- `liveevents.weather_power_emergency_packet` (50/50): Create weather, power, and emergency packets with forecast/power caveat, evacuation/communication path, threshold, and receipt.
- `liveevents.run_of_show_staffing_packet` (48/50): Build run-of-show staffing packets with schedule, role coverage, communication channel, escalation caveat, and receipt.
- `liveevents.accessibility_accommodation_service_animal_packet` (50/50): Review event accommodations with accessible route/seating, service-animal caveat, patron privacy scope, and approval receipt.
- `ticketing.event_listing_price_fee_disclosure_packet` (49/50): Review ticket listings with face value, fees, taxes, seating/standing caveat, delivery method, and display receipt.
- `ticketing.seat_inventory_hold_release_packet` (49/50): Manage ticket inventory holds with seat/section, accessible-seat caveat, hold expiration, release rule, and receipt.
- `ticketing.refund_cancellation_exchange_packet` (50/50): Handle ticket refunds, cancellations, and exchanges with event status, policy, notice, refund path, and receipt.
- `ticketing.presale_code_waitlist_packet` (48/50): Issue presale and waitlist codes with eligibility rule, scarcity claim, messaging consent, privacy scope, and receipt.
- `ticketing.chargeback_fraud_dispute_packet` (49/50): Resolve ticketing disputes with order, scan/entry evidence, refund state, chargeback evidence, card-data boundary, and receipt.
- `venue.seating_map_accessible_seat_packet` (50/50): Validate venue seating maps with accessible seats, companion seats, sightline/egress caveat, and publication receipt.
- `venue.entry_scan_id_bag_policy_packet` (49/50): Review entry policies with scan flow, ID/bag policy, patron privacy scope, security escalation, and receipt.
- `venue.incident_medical_security_report_packet` (50/50): Capture venue incidents with event, location, incident type, medical/security caveat, privacy scope, reviewer, and receipt.
- `venue.lost_found_privacy_chain_packet` (48/50): Manage lost-and-found items with item class, custody events, owner contact consent, release proof, and receipt.
- `venue.vendor_credential_backstage_access_packet` (49/50): Issue venue vendor credentials with role, zone, time window, communication channel, privacy scope, and access receipt.
- `fanmeetup.vip_checkin_photo_release_packet` (49/50): Run VIP check-in with attendee identity, photo/video release caveat, endorsement/content use caveat, and privacy receipt.
- `fanmeetup.meet_greet_queue_timing_packet` (48/50): Coordinate meet-and-greet queues with route/location, time slots, communication consent, cutoff threshold, and receipt.
- `fanmeetup.minor_guardian_consent_packet` (50/50): Review minor fan participation with guardian contact, data collection scope, messaging consent, release caveat, and reviewer receipt.
- `fanmeetup.harassment_safety_escalation_packet` (49/50): Escalate fan safety reports with behavior category, staff contact, communication path, response status, and receipt.
- `concessions.menu_allergen_label_packet` (50/50): Review concession menus with ingredients, allergen caveat, food-safety note, display status, and approval receipt.
- `concessions.inventory_prep_temperature_packet` (50/50): Track concessions inventory and prep with temperature controls, hold-time caveat, SKU counts, exception, and receipt.
- `concessions.pos_cashless_refund_packet` (49/50): Resolve concession payment issues with order, payment method, fulfillment status, refund path, card-data boundary, and receipt.
- `eventops.vendor_load_in_out_route_packet` (49/50): Schedule vendor load-in/load-out with route, dock/staging zone, time window, handling caveat, and receipt.
- `eventops.settlement_revenue_share_packet` (50/50): Settle event revenue with ticket, concession, vendor, fee, payout, tax-reporting caveat, and receipt.
- `eventops.post_event_reconciliation_report_packet` (49/50): Produce post-event reconciliation with attendance, tickets, concessions, refunds, tax caveat, exceptions, and receipt.

## Highest-Fit Candidates

- `concessions.inventory_prep_temperature_packet` - Concessions Inventory Prep Temperature Packet
- `concessions.menu_allergen_label_packet` - Concessions Menu Allergen Label Packet
- `eventops.settlement_revenue_share_packet` - Event Ops Settlement Revenue Share Packet
- `fanmeetup.minor_guardian_consent_packet` - Fan Meetup Minor Guardian Consent Packet
- `liveevents.accessibility_accommodation_service_animal_packet` - Live Event Accessibility Accommodation Service Animal Packet
- `liveevents.crowd_capacity_egress_packet` - Live Event Crowd Capacity Egress Packet
- `liveevents.weather_power_emergency_packet` - Live Event Weather Power Emergency Packet
- `ticketing.refund_cancellation_exchange_packet` - Ticketing Refund Cancellation Exchange Packet
- `venue.incident_medical_security_report_packet` - Venue Incident Medical Security Report Packet
- `venue.seating_map_accessible_seat_packet` - Venue Seating Map Accessible Seat Packet
- `concessions.pos_cashless_refund_packet` - Concessions POS Cashless Refund Packet
- `eventops.post_event_reconciliation_report_packet` - Event Ops Post-Event Reconciliation Report Packet

## Teleon Takeaways

- Live event workflows need permit, site plan, capacity, egress, weather,
  power, emergency, staffing, accessibility, accommodation, and communication
  receipts.
- Ticketing workflows need price/fee, seat inventory, accessible-seat,
  refund/exchange, presale/waitlist, payment, fraud, and dispute receipts.
- Venue and fan meetup workflows need entry policy, incident, lost-found,
  credential, VIP check-in, photo release, guardian consent, harassment, and
  safety-escalation receipts.
- Concessions and event operations need allergen, temperature, POS refund,
  load-in/out, settlement, tax, payout, and reconciliation receipts.

## Honest Gaps

- No package was installed and no ADA, Access Board, FEMA, Ready.gov, OSHA,
  NFPA, SBA, FTC, IRS, FDA, CDC, Stripe, Square, Google Routes, Twilio, NIST,
  GS1, PCI, cloud resource, paid API, secret, browser, container, ticketing
  platform, venue system, access-control system, concession system, payment
  processor, route system, messaging system, or production event-operations
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any permit, ticketing, venue, access,
  food-safety, payment, incident, messaging, settlement, or event-operations
  integration is configured or healthy.
