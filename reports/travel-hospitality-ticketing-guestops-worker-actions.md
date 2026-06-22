# Travel, Hospitality, Reservations, Ticketing, Events, And Guest-Ops Worker Actions

Batch completed: `2026-06-10T06:08:00Z`

This slice adds flight offer/order, fare recheck, seat/baggage ancillary,
flight-status, itinerary calendar, hotel ARI, lodging reservation, room
inventory, guest profile, check-in, housekeeping, maintenance, folio/refund,
restaurant reservation, event listing, ticket availability, ticket reserve,
ticket commit, and attendee calendar capability candidates.

## Sources

- IATA Distribution with Offers and Orders (NDC): https://www.iata.org/en/programs/airline-distribution/retailing/ndc/
- IATA ONE Record Specification: https://iata-cargo.github.io/ONE-Record/stable/
- Amadeus Flight APIs Tutorial: https://developers.amadeus.com/self-service/apis-docs/guides/developer-guides/resources/flights/
- Google Hotel Prices ARI Overview: https://developers.google.com/hotels/hotel-prices/dev-guide/ari-overview
- Mews Connector API: https://docs.mews.com/connector-api/
- Oracle Hospitality Integration Platform: https://docs.oracle.com/en/industries/hospitality/integration-platform/
- OpenTravel: https://opentravel.org/
- Ticketmaster Discovery API: https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/
- Ticketmaster Partner API: https://developer.ticketmaster.com/products-and-docs/apis/partner/
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Schema.org Event: https://schema.org/Event
- Schema.org Ticket: https://schema.org/Ticket
- Schema.org Reservation: https://schema.org/Reservation
- Schema.org LodgingReservation: https://schema.org/LodgingReservation
- Schema.org FlightReservation: https://schema.org/FlightReservation
- Schema.org FoodEstablishmentReservation: https://schema.org/FoodEstablishmentReservation
- Schema.org EventReservation: https://schema.org/EventReservation
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds

## New Actions

- `travel.flight_offer_search_normalize_receipt` (50/50): Normalize flight offers by origin, destination, dates, passengers, fare basis, baggage, airline, price, taxes, availability, and source freshness.
- `travel.flight_offer_price_recheck_receipt` (50/50): Recheck flight offer price and availability with fare rules, tax/fee changes, cabin, segments, expiration, and discrepancy markers.
- `travel.flight_order_create_approval_gate` (50/50): Gate flight order creation by traveler, itinerary, fare, rules, documents, contact, payment authorization, ticketing deadline, and approval policy.
- `travel.flight_order_cancel_change_gate` (49/50): Gate flight cancellation or change by order, segments, penalties, fare difference, refund estimate, traveler consent, deadline, and supplier rules.
- `travel.seatmap_seat_selection_hold_packet` (48/50): Prepare seat-selection packets with cabin map, seat, availability, price, passenger, accessibility/preference notes, hold expiry, and source timestamp.
- `travel.baggage_ancillary_offer_packet` (48/50): Package baggage and ancillary offers by segment, passenger, allowance, dimensions, fee, currency, restrictions, expiration, and approval decision.
- `travel.flight_status_disruption_monitor` (49/50): Monitor flight status, gate, terminal, delay, cancellation, disruption, check-in link, calendar impact, and traveler notification eligibility.
- `travel.trip_itinerary_calendar_sync_packet` (48/50): Create itinerary calendar packets with reservation, transport/lodging segments, time zones, attendees, attachments, conference fields, privacy flags, and update policy.
- `travel.air_cargo_one_record_linkage_packet` (47/50): Prepare linked air-cargo travel records with shipment, piece, waybill, logistics object, event, participant, source URL, and access-scope evidence.
- `hospitality.hotel_rate_availability_ari_snapshot` (50/50): Snapshot hotel availability, rate, inventory, restrictions, room type, occupancy, date range, channel, currency, tax/fee, and source freshness.
- `hospitality.lodging_reservation_intake_receipt` (50/50): Normalize lodging reservation intake with guest scope, dates, room/unit, party size, rate plan, guarantee, source channel, status, and policy.
- `hospitality.room_inventory_overbooking_guard` (49/50): Check room inventory, out-of-order rooms, holds, channel allocations, overbooking limits, arrivals/departures, and manager override policy.
- `hospitality.guest_profile_minimized_snapshot` (49/50): Snapshot guest profile with minimized identity, stay history, preferences, consents, incidents, payment guarantee marker, retention policy, and access scope.
- `hospitality.checkin_identity_payment_preflight` (49/50): Preflight guest check-in by reservation, identity status, deposit, payment authorization, room readiness, policy exceptions, and staff approval.
- `hospitality.housekeeping_turnover_task_packet` (48/50): Create housekeeping turnover packets with room, departure/arrival times, status, priority, tasks, inspections, lost/found markers, and completion evidence.
- `hospitality.maintenance_guest_issue_route` (48/50): Route guest maintenance issues by room, severity, safety flag, guest impact, SLA, technician skill, parts, out-of-order decision, and closure evidence.
- `hospitality.hotel_charge_refund_adjustment_gate` (50/50): Gate lodging folio charges, adjustments, deposits, refunds, no-show fees, taxes, service recovery credits, and approval authority.
- `reservations.restaurant_table_reservation_packet` (48/50): Prepare restaurant reservation packets with party size, start/end time, table/area, contact scope, notes, dietary/accessibility needs, deposit, and policy.
- `reservations.no_show_cancellation_policy_gate` (49/50): Gate no-show and cancellation actions by reservation, deadline, supplier policy, deposit/penalty, guest communication, refund estimate, and approval.
- `events.event_listing_structured_data_validate` (49/50): Validate event listings with name, venue, timezone, dates, status, performer, offers, images, accessibility, source, locale, and structured-data parity.
- `events.ticket_inventory_availability_snapshot` (49/50): Snapshot ticket availability by event, venue, section, row, price level, inventory type, sale window, fees, accessibility, and source freshness.
- `ticketing.ticket_reserve_cart_hold_gate` (50/50): Gate ticket cart holds by event, seat/area, quantity, best-available fallback, price, fees, captcha/partner requirements, hold expiry, and user approval.
- `ticketing.ticket_order_commit_approval_gate` (50/50): Gate ticket order commits by cart, payment, delivery, fees/taxes, transfer restrictions, accessibility, fulfillment, hold expiry, and final approval.
- `ticketing.ticket_refund_transfer_policy_packet` (48/50): Prepare ticket refund/transfer policy packets with order, event status, transfer eligibility, refund rules, fees, deadline, payout path, and reviewer decision.
- `events.attendee_calendar_guest_sync_receipt` (48/50): Sync attendee/guest event calendars with event, ticket/reservation, timezone, venue, attachments, attendee visibility, response status, and privacy policy.

## Highest-Fit Candidates

- `hospitality.hotel_charge_refund_adjustment_gate` - Hotel Charge Refund Adjustment Gate
- `hospitality.hotel_rate_availability_ari_snapshot` - Hotel Rate Availability ARI Snapshot
- `hospitality.lodging_reservation_intake_receipt` - Lodging Reservation Intake Receipt
- `ticketing.ticket_order_commit_approval_gate` - Ticket Order Commit Approval Gate
- `ticketing.ticket_reserve_cart_hold_gate` - Ticket Reserve Cart Hold Gate
- `travel.flight_offer_price_recheck_receipt` - Flight Offer Price Recheck Receipt
- `travel.flight_offer_search_normalize_receipt` - Flight Offer Search Normalize Receipt
- `travel.flight_order_create_approval_gate` - Flight Order Create Approval Gate
- `events.event_listing_structured_data_validate` - Event Listing Structured Data Validate
- `events.ticket_inventory_availability_snapshot` - Ticket Inventory Availability Snapshot
- `hospitality.checkin_identity_payment_preflight` - Check-In Identity Payment Preflight
- `hospitality.guest_profile_minimized_snapshot` - Guest Profile Minimized Snapshot

## Teleon Takeaways

- Travel and ticketing automation needs sharp separation between evidence
  packets and irreversible mutations such as bookings, cancellations, ticket
  holds, order commits, payments, refunds, and calendar updates.
- Flight and hotel workflows are freshness-sensitive: live price, availability,
  ARI, fare/rate rules, supplier policy, time zones, and hold/booking deadlines
  must be receipts.
- Hospitality and guest operations need data minimization, consent/scope,
  room-readiness, payment guarantee, service recovery, and staff approval
  boundaries.
- Events and ticketing workers need event source, venue, timezone, seat/area,
  accessibility, fee, hold expiry, delivery, transfer, and refund policy
  receipts.

## Honest Gaps

- No package was installed and no IATA, Amadeus, Mews, Oracle Hospitality,
  Google Hotel, Ticketmaster, Google Calendar, Stripe, hotel PMS, booking
  engine, airline, restaurant, venue, ticketing, payment, refund, cloud
  resource, paid API, secret, browser, container, traveler, guest, attendee, or
  reservation account was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local travel, hospitality, ticketing, event,
  payment, calendar, or guest-operations integration is configured or healthy.
