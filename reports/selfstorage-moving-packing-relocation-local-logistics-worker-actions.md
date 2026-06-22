# Self-Storage, Moving, Packing, Relocation, And Local Logistics Worker Actions

Batch 91 completed: `2026-06-10T07:21:27Z`

This slice adds self-storage rental/access, tenant gate-code identity, prohibited
items/hazmat, climate-control moisture alerts, delinquency/lien auction review,
move-in inventory condition, lock-cut access exceptions, insurance/declared
value, facility safety/fire/access, pest/mold/bedbug claims, mover
registration/estimates, household-goods bill of lading and inventory, fragile
high-value packing, moving damage/loss claims, delivery-window address changes,
local route crew dispatch, heavy-item stairs/elevator risk, storage-in-transit
release, packing material labels and hazmat caveats, inventory photo manifests,
relocation mail forwarding, accessibility accommodations, pickup/delivery proof,
route dispatch access instructions, and item custody exceptions.

## Sources

- Self Storage Association: https://www.selfstorage.org/
- FMCSA Protect Your Move: https://www.fmcsa.dot.gov/protect-your-move
- FMCSA Registered Mover Search: https://www.fmcsa.dot.gov/protect-your-move/search-mover
- FMCSA File a Household Goods Complaint: https://www.fmcsa.dot.gov/protect-your-move/file-a-complaint
- FMCSA Cargo Securement Rules: https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules
- USPS Change of Address: https://moversguide.usps.com/
- USPS Returns: https://www.usps.com/business/returns.htm
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- OSHA Powered Industrial Trucks: https://www.osha.gov/powered-industrial-trucks
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- EPA Mold: https://www.epa.gov/mold
- EPA Bed Bugs: https://www.epa.gov/bedbugs
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Cooling-Off Rule: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/

## New Actions

- `selfstorage.rental_agreement_unit_access_packet` (49/50): Create self-storage rental packets with tenant, unit, term, access rules, rate/fees, recurring billing, cancellation, and privacy receipt.
- `selfstorage.tenant_identity_gate_code_packet` (49/50): Issue storage access credentials with tenant identity, unit, gate code/token, expiration, authorized users, notification consent, and receipt.
- `selfstorage.prohibited_items_hazmat_packet` (50/50): Screen storage contents for prohibited items with hazardous material caveat, customer acknowledgement, exception, and remediation receipt.
- `selfstorage.climate_control_moisture_packet` (48/50): Review climate-controlled units with humidity/moisture alert, power outage caveat, customer notice, inspection owner, and receipt.
- `selfstorage.delinquency_lien_auction_packet` (50/50): Prepare delinquency and lien-auction packets with tenant, unit, balance, notices, cure window, hold reason, reviewer, and decision receipt.
- `selfstorage.move_in_inventory_condition_packet` (48/50): Capture move-in condition with unit, inventory summary, photos/notes, lock/seal status, customer acknowledgement, and custody receipt.
- `selfstorage.unit_lock_cut_access_exception_packet` (49/50): Review lock-cut or access exceptions with tenant, unit, reason, notice, authorized staff, evidence, and approval receipt.
- `selfstorage.insurance_declared_value_packet` (48/50): Record insurance or declared-value selections with tenant, unit, coverage choice, exclusions caveat, invoice state, and acknowledgement receipt.
- `selfstorage.facility_safety_fire_access_packet` (49/50): Inspect facility safety with egress, fire/life-safety caveat, accessible route, emergency plan, obstruction, and remediation receipt.
- `selfstorage.pest_mold_bedbug_claim_packet` (49/50): Review pest, mold, or bedbug claims with unit, evidence, inspection, customer notice, remediation plan, privacy scope, and decision receipt.
- `moving.mover_registration_estimate_packet` (50/50): Prepare moving estimates with mover registration check, customer, origin/destination, inventory scope, fees, valuation caveat, and receipt.
- `moving.household_goods_bill_lading_inventory_packet` (50/50): Assemble household-goods move packets with inventory, bill of lading reference, pickup/delivery windows, valuation, custody events, and receipt.
- `moving.packing_fragile_high_value_packet` (49/50): Track fragile and high-value items with declared value, packing method, photos, exception, customer acknowledgement, and custody receipt.
- `moving.damage_loss_claim_packet` (50/50): Process moving damage or loss claims with item, inventory evidence, delivery exception, customer notice, refund/adjustment path, and reviewer receipt.
- `moving.delivery_window_address_change_packet` (48/50): Manage delivery windows and address changes with route, new address, customer authorization, ETA, notice, and privacy receipt.
- `moving.local_route_crew_dispatch_packet` (49/50): Dispatch moving crews with route, crew, job scope, customer contact consent, access notes, time window, and completion receipt.
- `moving.heavy_item_stairs_elevator_risk_packet` (49/50): Review heavy-item moves with item weight/size, stairs/elevator/access path, PPE/equipment, building rules, risk caveat, and approval receipt.
- `moving.storage_in_transit_release_packet` (49/50): Release storage-in-transit goods with move, storage location, balance, custody events, delivery authorization, exception, and receipt.
- `packing.materials_box_label_hazmat_packet` (49/50): Prepare packing materials and labels with box type, contents class, fragile/hazmat caveat, seal/label, and receipt.
- `packing.inventory_photo_manifest_packet` (49/50): Build packing manifests with photo evidence, item IDs, box IDs, room, custody event, sensitive-item caveat, and receipt.
- `relocation.change_address_mail_forwarding_packet` (48/50): Coordinate relocation address changes with old/new address, mail-forwarding status, customer authorization, notification, and privacy receipt.
- `relocation.accessibility_accommodation_moving_packet` (48/50): Review relocation accommodations with customer request, access path, building/service constraints, privacy scope, staff instructions, and approval receipt.
- `locallogistics.pickup_delivery_proof_packet` (49/50): Capture local logistics proof with pickup/delivery stop, address scope, item count, photo/signature/PIN, contact consent, and receipt.
- `locallogistics.route_dispatch_access_instruction_packet` (48/50): Dispatch local logistics routes with access instructions, time window, driver, customer notice, location scope, and exception receipt.
- `locallogistics.item_chain_of_custody_exception_packet` (49/50): Resolve local logistics custody exceptions with item, order, scan/event history, exception type, authorized recipient, and decision receipt.

## Highest-Fit Candidates

- `moving.damage_loss_claim_packet` - Moving Damage Loss Claim Packet
- `moving.household_goods_bill_lading_inventory_packet` - Household Goods Bill of Lading Inventory Packet
- `moving.mover_registration_estimate_packet` - Moving Mover Registration Estimate Packet
- `selfstorage.delinquency_lien_auction_packet` - Self-Storage Delinquency Lien Auction Packet
- `selfstorage.prohibited_items_hazmat_packet` - Self-Storage Prohibited Items Hazmat Packet
- `locallogistics.item_chain_of_custody_exception_packet` - Local Logistics Item Chain of Custody Exception Packet
- `locallogistics.pickup_delivery_proof_packet` - Local Logistics Pickup Delivery Proof Packet
- `moving.heavy_item_stairs_elevator_risk_packet` - Moving Heavy Item Stairs Elevator Risk Packet
- `moving.local_route_crew_dispatch_packet` - Moving Local Route Crew Dispatch Packet
- `moving.packing_fragile_high_value_packet` - Moving Packing Fragile High Value Packet
- `moving.storage_in_transit_release_packet` - Moving Storage-In-Transit Release Packet
- `packing.inventory_photo_manifest_packet` - Packing Inventory Photo Manifest Packet

## Teleon Takeaways

- Self-storage workflows need tenant, unit, terms, gate/access, prohibited item,
  billing, notice, lock-cut, insurance, fire/life-safety, and claim receipts.
- Moving workflows need mover registration, estimate, bill of lading,
  household-goods inventory, valuation, high-value item, route, delivery window,
  storage-in-transit, and damage/loss receipts.
- Packing workflows need item IDs, boxes, labels, photos, fragile/hazmat
  caveats, custody events, and customer acknowledgement receipts.
- Relocation and local logistics workflows need address authorization,
  accommodation, route, driver, access instruction, proof, recipient, and
  privacy receipts.

## Honest Gaps

- No package was installed and no Self Storage Association, FMCSA, USPS, OSHA,
  EPA, FEMA, Ready.gov, NFPA, ADA, Access Board, FTC, CFPB, Stripe, PCI,
  Square, Google Routes, Twilio, NIST, GS1, cloud resource, paid API, secret,
  browser, container, self-storage system, mover platform, packing system,
  relocation system, local logistics system, POS, payment processor, or
  production moving/storage system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any storage, moving, packing, relocation,
  local logistics, payment, routing, or notification integration is configured
  or healthy.
