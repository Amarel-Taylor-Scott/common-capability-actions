# Parking, Mobility Hubs, Car Wash, Fueling, EV Charging, Tolling, And Curbside Worker Actions

Batch 89 completed: `2026-06-10T07:03:43Z`

This slice adds parking permit/session authorization, parking rate/fee
disclosure, accessible-space inventory, violation/citation appeals, garage
safety incidents, monthly permits, mobility hub station inventory, shared
mobility availability, transfer accessibility/wayfinding, mobility-hub incidents,
car wash package cancellation, vehicle damage claims, chemical SDS/PPE,
wastewater/stormwater controls, equipment maintenance safety, fueling UST
spill/release response, fuel price/grade inventory, pump payment disputes, fuel
delivery safety, fleet card/loyalty, EV charging accessibility, EV payment
disputes, EV tariff/idle fees, tolling violation appeals, and curbside
loading-zone permit/enforcement workflows.

## Sources

- Alliance for Parking Data Standards: https://www.allianceforparkingdatastandards.org/
- Open Mobility Foundation Curb Data Specification: https://www.openmobilityfoundation.org/about-cds/
- Open Mobility Foundation Mobility Data Specification: https://www.openmobilityfoundation.org/about-mds/
- General Bikeshare Feed Specification: https://gbfs.org/
- TOMP API: https://github.com/TOMP-WG/TOMP-API
- Open Charge Point Protocol: https://openchargealliance.org/protocols/open-charge-point-protocol/
- Open Charge Point Interface: https://evroaming.org/ocpi/
- Accessible Electric Vehicle Charging Stations: https://www.access-board.gov/tad/ev/
- FHWA Tolling and Pricing: https://ops.fhwa.dot.gov/tolling_pricing/
- NREL Alternative Fuel Stations API: https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/
- EPA Underground Storage Tanks: https://www.epa.gov/ust
- EPA Spill Prevention, Control, and Countermeasure: https://www.epa.gov/oil-spills-prevention-and-preparedness-regulations/spill-prevention-control-and-countermeasure-spcc
- EPA Stormwater Discharges from Industrial Activities: https://www.epa.gov/npdes/stormwater-discharges-industrial-activities
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Stripe Terminal: https://docs.stripe.com/terminal
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Square Loyalty API: https://developer.squareup.com/reference/square/loyalty-api
- Google Maps Places API: https://developers.google.com/maps/documentation/places/web-service
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- ADA Title III: https://www.ada.gov/topics/title-iii/
- ADA Transportation: https://www.ada.gov/topics/transportation/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## New Actions

- `parking.permit_session_authorization_packet` (49/50): Authorize parking permits and sessions with customer, plate/vehicle, facility, zone, rate, access credential, payment state, and privacy receipt.
- `parking.rate_fee_disclosure_packet` (49/50): Review parking rates and fees with facility, time window, taxes, surcharges, grace period, validation, disclosure, and receipt.
- `parking.accessible_space_inventory_packet` (49/50): Inventory accessible spaces with facility, route, signage, access aisle, van-space caveat, obstruction status, and remediation receipt.
- `parking.violation_citation_appeal_packet` (48/50): Process parking violations and appeals with citation, plate/session, evidence, notice, appeal window, reviewer, and decision receipt.
- `parking.garage_safety_incident_packet` (49/50): Record garage incidents with location, hazard, person/vehicle, injury/damage, camera/evidence caveat, notification, and follow-up receipt.
- `parking.monthly_permit_subscription_packet` (48/50): Manage monthly parking permits with customer, vehicle/plate, renewal terms, cancellation path, access credential, payment state, and receipt.
- `mobilityhub.station_asset_inventory_packet` (48/50): Catalog mobility hub assets with station, docks/spaces, modes, services, availability feed, operator, and source receipt.
- `mobilityhub.shared_mobility_availability_packet` (49/50): Normalize shared mobility availability with station/vehicle status, service area, policy caveat, stale-feed check, privacy boundary, and receipt.
- `mobilityhub.transfer_accessibility_wayfinding_packet` (48/50): Review transfer and wayfinding information with hub, mode, path, accessible route, signage, service disruption caveat, and receipt.
- `mobilityhub.lost_found_safety_incident_packet` (48/50): Coordinate lost-and-found or safety incidents with hub, item/person, operator, notification channel, privacy scope, and closeout receipt.
- `carwash.package_subscription_cancel_packet` (48/50): Manage unlimited wash packages with vehicle, customer, terms, renewal, cancellation path, access tag, invoice, and receipt.
- `carwash.vehicle_damage_claim_packet` (49/50): Review vehicle damage claims with vehicle, wash session, pre/post evidence, incident time, customer notice, reviewer, and resolution receipt.
- `carwash.chemical_sds_ppe_packet` (49/50): Track car-wash chemicals with SDS/label, dilution, storage, PPE, runoff caveat, staff acknowledgement, and receipt.
- `carwash.wastewater_stormwater_discharge_packet` (49/50): Review wastewater and stormwater controls with facility, drain/discharge path, oil/grit handling, permit caveat, exception, and receipt.
- `carwash.equipment_maintenance_safety_packet` (48/50): Coordinate car-wash equipment maintenance with asset, electrical/mechanical hazard, wet-floor caveat, lockout step, work order, and reopen receipt.
- `fueling.ust_spill_release_response_packet` (50/50): Respond to fuel spills or UST release signals with tank/site, release indicator, containment step, notification owner, cleanup status, and receipt.
- `fueling.fuel_price_grade_inventory_packet` (48/50): Validate fueling prices and grades with station, product, posted price, taxes/fees, inventory status, signage, and source receipt.
- `fueling.pump_payment_dispute_packet` (49/50): Handle pump payment disputes with transaction, pump/session, authorization, receipt, refund/adjustment evidence, PCI caveat, and decision receipt.
- `fueling.fuel_delivery_safety_packet` (49/50): Coordinate fuel deliveries with tank, product, volume, overfill/spill prevention, SDS/PPE, delivery ticket, exception, and receipt.
- `fueling.fleet_card_loyalty_packet` (48/50): Manage fleet card or loyalty fueling with account, driver/vehicle, spend limit, rewards, transaction scope, privacy boundary, and receipt.
- `evcharging.accessibility_site_readiness_packet` (50/50): Review EV charging sites with accessible route, charger height/reach, parking/aisle, connector status, station listing, and remediation receipt.
- `evcharging.payment_receipt_dispute_packet` (49/50): Handle EV charging payment disputes with session/CDR, tariff, payment terminal, receipt, roaming party, refund evidence, and PCI caveat.
- `evcharging.energy_tariff_idle_fee_packet` (49/50): Review EV tariffs and idle fees with station, connector, session, tariff components, idle threshold, notice, and approval receipt.
- `tolling.transponder_violation_appeal_packet` (49/50): Process toll transactions and violations with transponder/plate, plaza/route, toll rate, invoice, notice, appeal evidence, and decision receipt.
- `curbside.loading_zone_permit_enforcement_packet` (49/50): Manage curbside loading zones with curb regulation, permit, vehicle/use, time window, route impact, enforcement evidence, and privacy receipt.

## Highest-Fit Candidates

- `evcharging.accessibility_site_readiness_packet` - EV Charging Accessibility Site Readiness Packet
- `fueling.ust_spill_release_response_packet` - Fueling UST Spill Release Response Packet
- `carwash.chemical_sds_ppe_packet` - Car Wash Chemical SDS PPE Packet
- `carwash.vehicle_damage_claim_packet` - Car Wash Vehicle Damage Claim Packet
- `carwash.wastewater_stormwater_discharge_packet` - Car Wash Wastewater Stormwater Discharge Packet
- `curbside.loading_zone_permit_enforcement_packet` - Curbside Loading Zone Permit Enforcement Packet
- `evcharging.energy_tariff_idle_fee_packet` - EV Charging Energy Tariff Idle Fee Packet
- `evcharging.payment_receipt_dispute_packet` - EV Charging Payment Receipt Dispute Packet
- `fueling.fuel_delivery_safety_packet` - Fuel Delivery Safety Packet
- `fueling.pump_payment_dispute_packet` - Fueling Pump Payment Dispute Packet
- `mobilityhub.shared_mobility_availability_packet` - Shared Mobility Availability Packet
- `parking.accessible_space_inventory_packet` - Parking Accessible Space Inventory Packet

## Teleon Takeaways

- Parking workflows need facility, vehicle/plate, permit/session, rate, fee,
  access, citation, appeal, accessibility, incident, subscription, and privacy
  receipts.
- Mobility hub and curbside workflows need operator, asset, station, policy,
  route, accessibility, feed freshness, location, right-of-way, and privacy
  receipts.
- Car wash and fueling workflows need vehicle/customer, subscription, claim,
  chemical, SDS/PPE, wastewater/stormwater, tank, spill, delivery, inventory,
  payment, and dispute receipts.
- EV charging and tolling workflows need station/session/CDR, tariff, idle fee,
  accessibility, payment, roaming, invoice, transponder/plate, appeal, and
  notice receipts.

## Honest Gaps

- No package was installed and no APDS, OMF, GBFS, TOMP, OCPP, OCPI, Access
  Board, FHWA, NREL, EPA, OSHA, FTC, PCI, Stripe, Square, Google Maps, Twilio,
  ADA, NIST, cloud resource, paid API, secret, browser, container, parking
  system, mobility platform, car wash system, fueling system, EV charging
  network, tolling system, curbside platform, POS, payment processor, or
  production mobility system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any parking, mobility, car wash, fueling,
  EV charging, tolling, curbside, payment, or notification integration is
  configured or healthy.
