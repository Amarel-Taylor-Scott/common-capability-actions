# Home Organization, Junk Removal, Donation, Recycling, Resale, And Circular-Commerce Worker Actions

Batch 92 completed: `2026-06-10T07:32:54Z`

This slice adds home organization, declutter disposition, sensitive-data
disposal, household hazardous item sorting, accessibility/safety paths, junk
removal quoting, heavy-item labor safety, appliance/refrigerant recycling,
mattress/bedbug bulk-item handling, construction debris, e-waste data wipe,
donation charity eligibility, item condition acceptance, noncash donation tax
acknowledgement, donation handoff proof, recycling material streams, battery
lithium hazards, scrap/appliance recycling, compost/food scraps, resale listing
disclosures, recalled-product blocks, resale payment/refund/dispute handling,
meetup pickup safety, repair/reuse/refurbish, and circular-commerce impact
diversion receipts.

## Sources

- EPA Sustainable Materials Management: https://www.epa.gov/smm
- EPA Reduce, Reuse, Recycle: https://www.epa.gov/recycle
- EPA Household Hazardous Waste: https://www.epa.gov/hw/household-hazardous-waste-hhw
- EPA Electronics Donation and Recycling: https://www.epa.gov/recycle/electronics-donation-and-recycling
- EPA Used Household Batteries: https://www.epa.gov/recycle/used-household-batteries
- EPA Composting at Home: https://www.epa.gov/recycle/composting-home
- IRS Publication 526 Charitable Contributions: https://www.irs.gov/publications/p526
- IRS Form 8283: https://www.irs.gov/forms-pubs/about-form-8283
- EPA WARM: https://www.epa.gov/warm
- EPA RCRAInfo: https://www.epa.gov/enviro/rcrainfo
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- EPA Section 608: https://www.epa.gov/section608
- EPA Bed Bugs: https://www.epa.gov/bedbugs
- CPSC Recalls: https://www.cpsc.gov/Recalls
- SaferProducts.gov: https://www.saferproducts.gov/
- CPSC Business Education: https://www.cpsc.gov/Business--Manufacturing/Business-Education
- IRS Tax Exempt Organization Search: https://www.irs.gov/charities-non-profits/tax-exempt-organization-search
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Nixing the Fix: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Google Routes API: https://developers.google.com/maps/documentation/routes
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## New Actions

- `homeorg.room_inventory_declutter_plan_packet` (48/50): Build room-by-room declutter plans with customer scope, item categories, sensitivity caveats, lifecycle destinations, and receipt.
- `homeorg.keep_donate_recycle_discard_packet` (49/50): Classify household items into keep, donate, recycle, or discard lanes with customer approval, recall screen, donation caveat, and destination receipt.
- `homeorg.sensitive_document_data_disposal_packet` (50/50): Handle sensitive papers and devices with privacy classification, customer authorization, data-wipe or shredding path, and disposal receipt.
- `homeorg.household_hazardous_item_sort_packet` (50/50): Sort household hazardous items with category, label/SDS caveat, storage condition, local drop-off requirement, and reviewer receipt.
- `homeorg.accessibility_safety_path_packet` (48/50): Review household organization plans for walking-path, trip-hazard, accessibility, privacy, and customer approval evidence.
- `junkremoval.volume_weight_quote_packet` (49/50): Prepare junk removal quotes with volume/weight, labor, route, fees, disposal caveats, customer approval, and payment/order receipt.
- `junkremoval.heavy_item_labor_safety_packet` (49/50): Review heavy item removal with item size/weight, stairs/access path, equipment/PPE, crew caveat, and approval receipt.
- `junkremoval.appliance_refrigerant_recycling_packet` (50/50): Route appliance pickup with refrigerant caveat, recall check, removal destination, technician/recycler handoff, and receipt.
- `junkremoval.mattress_bedbug_bulk_item_packet` (48/50): Screen mattress and bulk textile pickups for bed bug caveat, bagging/PPE, route exception, customer notice, and disposal receipt.
- `junkremoval.construction_debris_disposal_packet` (49/50): Classify construction debris with material type, prohibited/hazard caveat, handling method, destination, and reviewer receipt.
- `junkremoval.electronics_ewaste_data_wipe_packet` (50/50): Process electronics pickup with device type, data-bearing status, wipe/destruction authorization, recycler/donation destination, and receipt.
- `donationpickup.charity_eligibility_receipt_packet` (50/50): Prepare donation pickup receipts with charity eligibility source, donor, pickup notice, item summary, acknowledgement caveat, and receipt.
- `donationpickup.item_condition_acceptance_packet` (49/50): Validate donated item condition with acceptance criteria, recall screen, item photos/notes, pickup order, and destination receipt.
- `donationpickup.tax_acknowledgement_8283_packet` (50/50): Assemble noncash donation acknowledgement packets with donor, charity, item summary, valuation caveat, Form 8283 flag, and reviewer receipt.
- `donationpickup.route_handoff_proof_packet` (49/50): Capture donation pickup handoff proof with route stop, customer notice, item count, photos/signature/PIN, privacy scope, and receipt.
- `recycling.material_stream_sort_packet` (49/50): Sort recyclables into material streams with contamination checks, destination, chain-of-custody, diversion estimate, and receipt.
- `recycling.battery_lithium_hazard_packet` (50/50): Route household battery recycling with chemistry, lithium/fire caveat, tape/bag instruction, PPE/handling caveat, and destination receipt.
- `recycling.scrap_metal_appliance_packet` (49/50): Process scrap metal and appliances with material class, refrigerant caveat, recall screen, recycler handoff, and receipt.
- `recycling.compost_food_scrap_packet` (48/50): Create compost/food-scrap packets with accepted materials, contamination caveat, storage/odor/pest handling, food-safety caveat, and receipt.
- `resale.item_listing_condition_disclosure_packet` (49/50): Prepare resale listings with item condition, defects, photos, product-safety/recall check, pricing source, and disclosure receipt.
- `resale.recalled_product_block_packet` (50/50): Block unsafe resale candidates with recall/product-safety source, item match confidence, seller notice, disposition path, and reviewer receipt.
- `resale.payment_refund_dispute_packet` (49/50): Handle resale payment issues with order, payment/refund state, dispute evidence, card-data boundary, buyer/seller notice, and receipt.
- `resale.customer_meetup_pickup_safety_packet` (48/50): Coordinate resale pickup or meetup with route/location scope, buyer/seller contact consent, safety note, proof event, and privacy receipt.
- `circularcommerce.repair_reuse_refurbish_packet` (49/50): Route repair/reuse/refurbish candidates with repairability caveat, parts/source status, safety/recall screen, destination, and receipt.
- `circularcommerce.impact_diversion_receipt_packet` (49/50): Produce circular-commerce impact receipts with item/material lifecycle event, reuse/recycle/donation destination, diversion estimate, and source caveat.

## Highest-Fit Candidates

- `donationpickup.charity_eligibility_receipt_packet` - Donation Pickup Charity Eligibility Receipt Packet
- `donationpickup.tax_acknowledgement_8283_packet` - Donation Pickup Tax Acknowledgement 8283 Packet
- `homeorg.household_hazardous_item_sort_packet` - Household Hazardous Item Sort Packet
- `homeorg.sensitive_document_data_disposal_packet` - Sensitive Document Data Disposal Packet
- `junkremoval.appliance_refrigerant_recycling_packet` - Appliance Refrigerant Recycling Packet
- `junkremoval.electronics_ewaste_data_wipe_packet` - Electronics E-Waste Data Wipe Packet
- `recycling.battery_lithium_hazard_packet` - Battery Lithium Hazard Packet
- `resale.recalled_product_block_packet` - Recalled Product Block Packet
- `circularcommerce.impact_diversion_receipt_packet` - Impact Diversion Receipt Packet
- `circularcommerce.repair_reuse_refurbish_packet` - Repair Reuse Refurbish Packet
- `donationpickup.item_condition_acceptance_packet` - Donation Pickup Item Condition Acceptance Packet
- `donationpickup.route_handoff_proof_packet` - Donation Pickup Route Handoff Proof Packet

## Teleon Takeaways

- Home organization workflows need customer authorization, item categories,
  sensitive-data screens, hazardous-item caveats, disposition destinations, and
  safety-path receipts.
- Junk removal workflows need quote, route, labor-safety, refrigerant,
  construction-debris, mattress/pest, e-waste/privacy, and disposal receipts.
- Donation workflows need charity eligibility, donor acknowledgement, item
  condition, tax-document caveat, route handoff, and communication receipts.
- Recycling, resale, and circular-commerce workflows need material stream,
  contamination, battery/e-waste, recall, condition disclosure, payment/refund,
  meetup safety, repair provenance, and impact diversion receipts.

## Honest Gaps

- No package was installed and no EPA, CPSC, IRS, FTC, OSHA, CDC, Stripe,
  Square, Twilio, Google Routes, NIST, GS1, PCI, cloud resource, paid API,
  secret, browser, container, home organization system, junk removal platform,
  donation platform, recycling facility, resale marketplace, POS, payment
  processor, messaging system, route system, or production circular-commerce
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home organization, junk removal,
  donation, recycling, resale, payment, routing, messaging, product-safety,
  tax, or circular-commerce integration is configured or healthy.
