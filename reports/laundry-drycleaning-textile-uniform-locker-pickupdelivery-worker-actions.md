# Laundry, Dry Cleaning, Textile Services, Uniforms, Lockers, And Local Pickup-Delivery Worker Actions

Batch 90 completed: `2026-06-10T07:12:50Z`

This slice adds laundry order intake and care-label review, wash/fold sorting,
stain-treatment consent, lost/damaged item claims, subscription pickup billing,
payment/refund disputes, water discharge housekeeping, dry-cleaning care-label
acceptance, perc solvent controls, spotting chemical SDS/PPE, preexisting damage
condition capture, specialty flammability review, healthcare linen infection
control, soiled linen biohazard transport, textile alterations, textile EPCIS
inventory, uniform issue/return, PPE/flame-resistant
uniform care, size/fit role assignment, biohazard uniform returns, smart locker
access release, failed pickup exceptions, locker accessibility placement, route
window proof, and driver handoff chain workflows.

## Sources

- FTC Care Labeling Rule: https://www.ftc.gov/legal-library/browse/rules/care-labeling-textile-wearing-apparel-certain-piece-goods
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- CPSC Flammable Fabrics Act: https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Flammable-Fabrics-Act
- CDC Laundry and Bedding Infection Control: https://www.cdc.gov/infection-control/hcp/environmental-control/laundry-bedding.html
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- EPA Safer Choice: https://www.epa.gov/saferchoice
- EPA Stormwater Discharges from Industrial Activities: https://www.epa.gov/npdes/stormwater-discharges-industrial-activities
- 40 CFR Part 63 Subpart M Dry Cleaning Facilities: https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-M
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/
- USPS Returns: https://www.usps.com/business/returns.htm

## New Actions

- `laundry.order_intake_care_label_packet` (49/50): Capture laundry orders with customer, item count, care-label caveat, preferences, declared value, privacy scope, and receipt.
- `laundry.wash_fold_sorting_preference_packet` (48/50): Coordinate wash/fold sorting with color/fabric preference, allergen/fragrance note, household grouping, sanitation caveat, and closeout receipt.
- `laundry.stain_treatment_consent_packet` (49/50): Review stain treatment with fabric/care label, chemical/product, SDS/PPE, risk caveat, customer consent, and result receipt.
- `laundry.lost_damaged_item_claim_packet` (49/50): Process lost or damaged item claims with order, item description, intake evidence, customer notice, refund/credit route, and reviewer receipt.
- `laundry.subscription_pickup_billing_packet` (48/50): Manage laundry subscriptions with customer, pickup cadence, recurring terms, cancellation path, reminder consent, invoice state, and receipt.
- `laundry.payment_refund_dispute_packet` (49/50): Handle laundry payment disputes with order, payment, item/claim evidence, refund/adjustment, PCI caveat, and decision receipt.
- `laundry.water_discharge_housekeeping_packet` (48/50): Track laundry housekeeping with wet-floor hazards, discharge/stormwater caveat, lint/debris controls, incident status, and closeout receipt.
- `drycleaning.garment_care_label_acceptance_packet` (49/50): Accept dry-cleaning items with care-label method, solvent caveat, customer acknowledgement, risk note, and intake receipt.
- `drycleaning.perc_solvent_air_rule_packet` (50/50): Track dry-cleaning solvent controls with machine, solvent type, leak/inspection note, emissions rule caveat, staff owner, and receipt.
- `drycleaning.spotting_chemical_sds_ppe_packet` (49/50): Review spotting chemicals with garment, chemical/SDS, ventilation caveat, PPE, staff acknowledgement, customer risk note, and receipt.
- `drycleaning.preexisting_damage_discoloration_packet` (48/50): Record preexisting garment damage with item photos/notes, stains, discoloration, care-label caveat, customer acknowledgement, and receipt.
- `drycleaning.specialty_item_flammability_packet` (49/50): Review specialty textiles with care label, fabric/fire caveat, embellishments, cleaning method, customer acknowledgement, and approval receipt.
- `textile.healthcare_linen_infection_control_packet` (50/50): Coordinate healthcare linen handling with source unit, soiled/clean separation, exposure caveat, bagging/transport, privacy scope, and receipt.
- `textile.soiled_linen_biohazard_transport_packet` (50/50): Track soiled linen transport with container/bagging, exposure flag, route, handler, notification, exception, and receipt.
- `textile.repair_alteration_measurement_packet` (48/50): Prepare alteration work with measurements, garment condition, care label, repair scope, customer approval, fitting schedule, and receipt.
- `textile.inventory_barcode_epcis_packet` (49/50): Track textile inventory with item ID, barcode/digital link, lifecycle event, location, custody, retention, and receipt.
- `uniforms.employee_issue_return_packet` (49/50): Issue and return uniforms with employee/customer, item ID, size, condition, deposit/charge caveat, return due date, and receipt.
- `uniforms.ppe_flame_resistant_care_packet` (50/50): Review PPE or flame-resistant uniform care with garment, assigned role, care limits, retirement criteria, contamination caveat, and receipt.
- `uniforms.size_fit_role_assignment_packet` (48/50): Assign uniforms with role, size/fit, safety/PPE caveat, accommodation/privacy scope, order, and approval receipt.
- `uniforms.soiled_biohazard_return_packet` (50/50): Process soiled or biohazard uniform returns with contamination flag, bagging, handler PPE, cleaning route, exception, and receipt.
- `lockers.smart_locker_access_release_packet` (49/50): Release locker orders with customer, order, locker ID, access code/token, expiration, pickup event, and privacy receipt.
- `lockers.failed_pickup_exception_packet` (48/50): Handle failed locker pickups with order, attempt, expiration, customer notice, refund/return/reschedule path, and exception receipt.
- `lockers.accessibility_placement_packet` (48/50): Review locker placement with accessible route, reach range caveat, obstruction, signage, customer accommodation path, and receipt.
- `pickupdelivery.route_window_proof_packet` (49/50): Coordinate pickup/delivery routes with customer, address scope, route, time window, proof event, contact consent, and receipt.
- `pickupdelivery.driver_handoff_chain_packet` (49/50): Track pickup/delivery handoffs with order, driver, bag count, route stop, custody transfer, exception, and closeout receipt.

## Highest-Fit Candidates

- `drycleaning.perc_solvent_air_rule_packet` - Dry Cleaning Perc Solvent Air Rule Packet
- `textile.healthcare_linen_infection_control_packet` - Healthcare Linen Infection Control Packet
- `textile.soiled_linen_biohazard_transport_packet` - Soiled Linen Biohazard Transport Packet
- `uniforms.ppe_flame_resistant_care_packet` - Uniform PPE Flame-Resistant Care Packet
- `uniforms.soiled_biohazard_return_packet` - Uniform Soiled Biohazard Return Packet
- `drycleaning.garment_care_label_acceptance_packet` - Dry Cleaning Garment Care Label Acceptance Packet
- `drycleaning.specialty_item_flammability_packet` - Dry Cleaning Specialty Item Flammability Packet
- `drycleaning.spotting_chemical_sds_ppe_packet` - Dry Cleaning Spotting Chemical SDS PPE Packet
- `laundry.lost_damaged_item_claim_packet` - Laundry Lost Damaged Item Claim Packet
- `laundry.order_intake_care_label_packet` - Laundry Order Intake Care Label Packet
- `laundry.payment_refund_dispute_packet` - Laundry Payment Refund Dispute Packet
- `laundry.stain_treatment_consent_packet` - Laundry Stain Treatment Consent Packet

## Teleon Takeaways

- Laundry and dry-cleaning workflows need customer, item, care-label, condition,
  chemical, solvent, SDS/PPE, consent, pricing, claim, and refund receipts.
- Textile and healthcare linen workflows need infection-control, biohazard,
  chain-of-custody, inventory, repair, and privacy receipts.
- Uniform workflows need employee/customer, item ID, size/fit, role, PPE/care
  limits, contamination, retirement, issue/return, and approval receipts.
- Locker and pickup-delivery workflows need access-token, expiration, address
  scope, route, proof, driver handoff, authorized recipient, and privacy
  receipts.

## Honest Gaps

- No package was installed and no FTC, CPSC, CDC, OSHA, EPA, eCFR, Square,
  Stripe, PCI, Google Routes, Twilio, NIST, ADA, Access Board, GS1, USPS,
  cloud resource, paid API, secret, browser, container, laundry system,
  dry-cleaning system, textile plant, uniform platform, smart locker system,
  delivery platform, POS, payment processor, or production garment/textile
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any laundry, dry-cleaning, textile,
  uniform, locker, pickup-delivery, payment, inventory, or notification
  integration is configured or healthy.
