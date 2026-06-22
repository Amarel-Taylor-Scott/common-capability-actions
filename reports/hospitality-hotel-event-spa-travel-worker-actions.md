# Hospitality Operations, Hotel Facilities, Guest Experience, Event Venues, Spa/Wellness, And Travel Service Worker Actions

Batch 79 completed: `2026-06-10T05:25:12Z`

This slice adds accessible room assignment, service-animal response, fire-safe
lodging registry checks, total price/resort fee disclosure, payment-card
incidental authorization, room turnover quality, bed bug response, Legionella
water management, pool/spa operations, energy/water benchmarking, indoor-air
complaints, lost-and-found custody, guest privacy minimization, service
recovery/refund/comp review, guest injury incident reporting, event capacity and
egress, accessible seating and assistive listening, event ticket fee disclosure,
event emergency/weather actions, spa consent/contraindication screening, hot-tub
chemical logs, fitness/amenity safety, travel advisory health refresh, air
disruption hotel voucher eligibility, and identity-document travel preflight.

## Sources

- ADA 2010 Standards for Accessible Design: https://www.ada.gov/law-and-regs/design-standards/2010-stds/
- ADA Service Animals: https://www.ada.gov/resources/service-animals-2010-requirements/
- USFA Fire-Safe Hotels and Motels: https://apps.usfa.fema.gov/hotel/
- Ready.gov Business: https://www.ready.gov/business
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Economic Analysis of Hotel Resort Fees: https://www.ftc.gov/reports/economic-analysis-hotel-resort-fees
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- EPA Bed Bugs: https://www.epa.gov/bedbugs
- EPA Indoor Air Quality: https://www.epa.gov/indoor-air-quality-iaq
- CDC Legionella Building Water Systems: https://www.cdc.gov/legionella/php/building-water-system/index.html
- CDC Model Aquatic Health Code: https://www.cdc.gov/healthy-swimming/php/mahc/index.html
- CDC Hot Tub User Information: https://www.cdc.gov/healthy-swimming/safety/hot-tub-user-information.html
- CDC Travelers' Health Destinations: https://wwwnc.cdc.gov/travel/destinations/list
- U.S. State Department Travel Advisories: https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html/
- DOT Airline Refunds: https://www.transportation.gov/airconsumer/refunds
- DOT Airline Customer Service Dashboard: https://www.transportation.gov/airconsumer/airline-customer-service-dashboard
- TSA Travel: https://www.tsa.gov/travel
- OpenTravel Specifications: https://opentravel.org/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- ENERGY STAR Portfolio Manager: https://portfoliomanager.energystar.gov/pm/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- CDC Vessel Sanitation Program: https://www.cdc.gov/vessel-sanitation/index.html
- CPSC Public Playground Safety: https://www.cpsc.gov/safety-education/safety-guides/playgrounds/public-playground-safety-handbook

## New Actions

- `hotel.accessible_room_inventory_assignment_packet` (49/50): Validate accessible room inventory and assignment with room features, reservation request, route/amenity access, hold status, override reason, and reviewer decision.
- `hotel.service_animal_policy_response_packet` (48/50): Prepare service-animal accommodation evidence with guest request, permitted questions, animal role, restricted areas, staff response, fees exclusion, and review.
- `hotel.fire_safe_lodging_registry_packet` (48/50): Review lodging fire-safety evidence with property, registry/listing status, alarm/sprinkler context, inspection date, life-safety caveat, and booking decision.
- `hotel.total_price_resort_fee_disclosure_packet` (49/50): Validate lodging price disclosure with base rate, mandatory fees, taxes, resort/amenity fee, channel, display order, booking step, and approval.
- `hotel.payment_card_incidental_authorization_packet` (48/50): Review card and incidental authorization evidence with folio, card-present/card-not-present status, authorization amount, disclosure, PCI scope, refund/release route, and decision.
- `hotel.housekeeping_turnover_quality_safety_packet` (48/50): Track room turnover evidence with room, cleaning checklist, linen/amenity status, safety hazards, supervisor inspection, guest-ready decision, and exception notes.
- `hotel.bed_bug_guest_room_response_packet` (48/50): Coordinate suspected bed bug response with room, guest report, evidence/photo, inspection, isolation, remediation vendor, room move, compensation route, and closure.
- `hotel.legionella_water_management_packet` (49/50): Review water management evidence with property, water system, control locations, temperature/disinfectant measures, stagnation event, corrective action, and reviewer decision.
- `hotel.pool_spa_mahc_operations_packet` (49/50): Validate aquatic amenity operations with pool/spa, disinfectant, pH, temperature, bather load, safety equipment, closure threshold, and operator approval.
- `hotel.energy_water_benchmark_packet` (47/50): Refresh hotel building benchmark evidence with property, meters, occupancy, floor area, energy/water/waste metrics, indoor-air caveats, period, and source hash.
- `hotel.indoor_air_quality_guest_comfort_packet` (47/50): Triage indoor-air and comfort complaints with room/area, odor/humidity/ventilation signal, sensor or inspection source, work order, guest impact, and decision.
- `hotel.lost_found_guest_property_chain_packet` (47/50): Track lost-and-found custody with item description, finder, location, guest claim, identity check, storage, release/shipping, privacy scope, and decision.
- `guest.privacy_preference_minimization_packet` (49/50): Create guest profile evidence with purpose, consent/preference, retention scope, payment separation, loyalty identifiers, data minimization, and reviewer status.
- `guest.service_recovery_refund_comp_packet` (48/50): Review service recovery with complaint, stay/event, charge, refund/comp authority, guest communication, tax/fee caveat, payment route, and approval.
- `guest.injury_incident_report_packet` (49/50): Prepare guest incident evidence with location, timestamp, injury/near-miss report, witness, photos, hazard condition, immediate action, escalation, and privacy scope.
- `eventvenue.capacity_egress_life_safety_packet` (49/50): Validate venue capacity and egress evidence with event layout, occupant load, exits, accessible routes, staff plan, fire/life-safety caveat, and approval.
- `eventvenue.accessible_seating_assistive_listening_packet` (48/50): Review accessible seating and assistive-listening evidence with event, seat map, companion seats, sightlines, device inventory, request status, and decision.
- `eventvenue.ticket_fee_disclosure_packet` (48/50): Validate event ticket price disclosure with base price, mandatory fees, taxes, delivery charges, channel, timing, refund terms, and approval.
- `eventvenue.emergency_weather_action_packet` (49/50): Prepare event emergency evidence with weather/security/travel risk, venue plan, shelter/evacuation route, staff roles, guest communications, trigger, and approval.
- `spa.treatment_consent_contraindication_packet` (48/50): Review spa treatment evidence with service, consent, contraindication screen, practitioner, product/equipment, guest privacy scope, adverse-event route, and decision.
- `spa.hot_tub_chemical_log_packet` (49/50): Record hot-tub operations with disinfectant, pH, temperature, bather load, closure threshold, corrective action, reopening check, and operator signoff.
- `wellness.fitness_equipment_room_safety_packet` (47/50): Inspect guest fitness or amenity safety with equipment, floor/clearance, signage, maintenance, incident history, accessibility caveat, and reopen decision.
- `travelservice.travel_advisory_health_packet` (48/50): Refresh destination advisory evidence with destination, travel dates, advisory level, health notices, traveler profile caveats, source timestamp, and communication decision.
- `travelservice.air_disruption_hotel_voucher_packet` (49/50): Coordinate disruption support with flight, carrier commitment, cancellation/delay reason, refund/voucher eligibility, hotel/meal transport offer, guest acceptance, and receipt.
- `travelservice.identity_document_preflight_packet` (48/50): Validate trip preflight evidence with itinerary, traveler identity-document status, TSA/security caveats, destination advisory, ticket/reservation reference, and privacy scope.

## Highest-Fit Candidates

- `eventvenue.capacity_egress_life_safety_packet` - Capacity Egress Life Safety Packet
- `eventvenue.emergency_weather_action_packet` - Event Emergency Weather Action Packet
- `guest.injury_incident_report_packet` - Guest Injury Incident Report Packet
- `guest.privacy_preference_minimization_packet` - Guest Privacy Preference Minimization Packet
- `hotel.accessible_room_inventory_assignment_packet` - Accessible Room Inventory Assignment Packet
- `hotel.legionella_water_management_packet` - Legionella Water Management Packet
- `hotel.pool_spa_mahc_operations_packet` - Pool Spa MAHC Operations Packet
- `hotel.total_price_resort_fee_disclosure_packet` - Total Price Resort Fee Disclosure Packet
- `spa.hot_tub_chemical_log_packet` - Hot Tub Chemical Log Packet
- `travelservice.air_disruption_hotel_voucher_packet` - Air Disruption Hotel Voucher Packet
- `eventvenue.accessible_seating_assistive_listening_packet` - Accessible Seating Assistive Listening Packet
- `eventvenue.ticket_fee_disclosure_packet` - Ticket Fee Disclosure Packet

## Teleon Takeaways

- Hotel workflows need property, room, accessibility, safety, fee, payment,
  maintenance, water, IAQ, pest, turnover, and guest-impact receipts.
- Guest workflows need purpose, privacy scope, payment separation, complaint,
  incident, custody, health/wellness, and authorized-recipient receipts.
- Event workflows need capacity, egress, accessible seating, assistive
  listening, ticket-fee, weather/security trigger, communication, and approval
  receipts.
- Spa/wellness and travel-service workflows need consent, contraindication,
  chemical/safety logs, destination/date scope, advisory source timestamp,
  carrier policy, eligibility, and trip-document receipts.

## Honest Gaps

- No package was installed and no ADA/DOJ, FEMA/USFA, FTC, PCI, OSHA, EPA, CDC,
  State Department, DOT, TSA, OpenTravel, NIST, ENERGY STAR, NFPA, CPSC, cloud
  resource, paid API, secret, browser, container, hotel PMS, payment system,
  event ticketing system, spa system, travel system, or production hospitality
  system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local hospitality, hotel, guest,
  event, spa/wellness, travel, payment, accessibility, or facility integration
  is configured or healthy.
