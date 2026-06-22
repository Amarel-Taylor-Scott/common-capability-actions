# Transportation, Mobility, Transit, Fleet, Parking, Tolling, Route Planning, And Micromobility Worker Actions

Batch 72 completed: `2026-06-10T04:19:31Z`

This slice adds transit-feed validation, GTFS Realtime freshness, service-alert
publishing, fare product capping, accessibility and paratransit review, NTD
reporting, GBFS station and vehicle availability, MDS policy/geofence/privacy
packets, curb-zone and parking metrics, toll estimates, WZDx lane closures,
DATEX incidents, route matrices and OSM restrictions, VIN decoding, recalls,
ELD hours compliance, alternative-fuel station matching, OCPP charger health,
OCPI roaming sessions, SmartWay reporting, and work-zone route advisories.

## Sources

- GTFS Schedule Reference: https://gtfs.org/schedule/reference/
- GTFS Realtime Reference: https://gtfs.org/documentation/realtime/reference/
- GTFS Flex / Booking Rules Fields: https://gtfs.org/schedule/reference/#booking_rulestxt
- General Bikeshare Feed Specification: https://github.com/MobilityData/gbfs/blob/master/gbfs.md
- Mobility Data Specification: https://github.com/openmobilityfoundation/mobility-data-specification
- Curb Data Specification: https://github.com/openmobilityfoundation/curb-data-specification
- Work Zone Data Exchange: https://github.com/usdot-jpo-ode/wzdx
- DATEX II: https://datex2.eu/
- Google Maps Routes API: https://developers.google.com/maps/documentation/routes
- OSRM API Documentation: https://project-osrm.org/docs/v5.24.0/api/
- OpenStreetMap Overpass API: https://wiki.openstreetmap.org/wiki/Overpass_API
- National Transit Database: https://www.transit.dot.gov/ntd
- NHTSA vPIC API: https://vpic.nhtsa.dot.gov/api/
- NHTSA Datasets and APIs: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- FMCSA Electronic Logging Devices: https://www.fmcsa.dot.gov/hours-service/elds/electronic-logging-devices
- NREL Alternative Fuel Stations API: https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/
- Open Charge Point Protocol: https://openchargealliance.org/protocols/open-charge-point-protocol/
- Open Charge Point Interface: https://evroaming.org/ocpi/
- ADA Transportation: https://www.ada.gov/topics/transportation/
- FHWA Operations: https://ops.fhwa.dot.gov/
- EPA SmartWay: https://www.epa.gov/smartway
- OpenLR: https://www.openlr-association.com/
- Alliance for Parking Data Standards: https://www.allianceforparkingdatastandards.org/
- RFC 7946 GeoJSON: https://www.rfc-editor.org/rfc/rfc7946
- TOMP-API: https://github.com/TOMP-WG/TOMP-API

## New Actions

- `transit.gtfs_feed_validation_packet` (50/50): Validate transit feeds with agency, routes, stops, trips, stop times, calendars, transfers, pathways, fares, feed version, errors, and publish decision.
- `transit.gtfs_realtime_trip_update_freshness_packet` (50/50): Check realtime trip updates against schedule with feed timestamp, entity freshness, delay, skipped stops, cancellations, vehicle linkage, and stale markers.
- `transit.service_alert_impact_publish_packet` (49/50): Publish service-alert evidence with affected agency, route, stop, trip, cause, effect, active period, accessibility impact, translations, and approval.
- `transit.fare_product_capping_packet` (48/50): Normalize fare products, rider categories, transfers, caps, passes, time windows, zones, payment caveats, and audit evidence.
- `transit.accessibility_pathways_paratransit_packet` (50/50): Review station pathways, wheelchair boarding, flex booking, paratransit notes, service alternatives, rider communication, and human approval.
- `transit.ntd_service_reporting_packet` (48/50): Prepare transit reporting evidence with service supplied, service consumed, vehicles, assets, safety, mode, route, period, source tables, and variance checks.
- `micromobility.gbfs_station_status_packet` (49/50): Snapshot shared-mobility station status with bikes/scooters available, docks, disabled state, last reported time, pricing, geometry, and freshness.
- `micromobility.vehicle_availability_rebalance_packet` (48/50): Plan vehicle rebalance with availability, battery/fuel, disabled state, demand zone, operations window, vehicle constraints, and operator approval.
- `micromobility.mds_policy_geofence_packet` (49/50): Validate agency policies, geofences, caps, parking rules, speed limits, fees, effective dates, operator scope, and compliance decision.
- `micromobility.trip_event_privacy_packet` (50/50): Gate trip-event use with event type, coarse geography, aggregation threshold, privacy scope, retention, audit purpose, and agency/operator review.
- `parking.curb_zone_inventory_packet` (48/50): Validate curb zones with geometry, asset inventory, regulations, rates, permitted uses, time windows, loading restrictions, signs, and source authority.
- `parking.session_occupancy_metrics_packet` (48/50): Measure parking occupancy and sessions with facility, space type, entry/exit, duration, pricing, payment state, occupancy denominator, and privacy threshold.
- `tolling.route_toll_estimate_packet` (48/50): Estimate route toll exposure with path, road segments, vehicle class, transponder/cash caveat, currency, timestamp, source tariff, and uncertainty.
- `roadwork.wzdx_lane_closure_packet` (49/50): Publish lane-closure evidence with work zone, road event, lanes affected, restriction, time window, geometry, source owner, and traveler-safety review.
- `traffic.datex_incident_feed_packet` (48/50): Ingest traffic incidents with event type, location reference, affected network, severity, validity window, source confidence, and traveler information status.
- `route.matrix_eta_uncertainty_packet` (49/50): Compare route matrices with origin/destination, mode, departure time, traffic model, restrictions, open-source fallback, ETA range, and uncertainty caveats.
- `route.osm_restriction_validation_packet` (48/50): Validate routing restrictions with OSM tags, access rules, turn restrictions, height/weight/vehicle limits, geometry, route match, and review status.
- `fleet.vin_master_decode_packet` (49/50): Decode and reconcile VIN master data with make, model, year, body, fuel, manufacturer, equipment, source timestamp, and fleet asset link.
- `fleet.recall_safety_hold_packet` (50/50): Check recalls and safety holds with VIN or model scope, campaign, remedy, completion status, severity, affected asset, and dispatch/maintenance decision.
- `fleet.eld_hours_compliance_packet` (50/50): Review ELD hours-of-service evidence with driver, vehicle, duty status, edits, supporting documents, violations, exemptions, and compliance review.
- `fleet.alt_fuel_station_match_packet` (48/50): Match fleet stops to alternative-fuel stations with fuel type, connector, access, hours, distance, status, payment caveat, and source timestamp.
- `evcharging.ocpp_station_health_packet` (49/50): Track charging-station health with charger identity, connector status, heartbeat, fault codes, firmware, security profile, availability, and operator decision.
- `evcharging.ocpi_roaming_session_packet` (49/50): Reconcile EV roaming sessions with location, EVSE, token, tariff, session, CDR, party IDs, timestamps, currency, and dispute route.
- `fleet.smartway_emissions_reporting_packet` (48/50): Prepare freight emissions evidence with carrier, fleet class, miles, fuel, load, mode, equipment, reporting period, methodology, and reviewer decision.
- `transportation.work_zone_route_advisory_packet` (49/50): Generate route advisory evidence with work-zone event, detour, route impact, restriction, affected users, public message, expiration, and safety approval.

## Highest-Fit Candidates

- `fleet.eld_hours_compliance_packet` - ELD Hours Compliance Packet
- `fleet.recall_safety_hold_packet` - Recall Safety Hold Packet
- `micromobility.trip_event_privacy_packet` - Trip Event Privacy Packet
- `transit.accessibility_pathways_paratransit_packet` - Accessibility Pathways Paratransit Packet
- `transit.gtfs_feed_validation_packet` - GTFS Feed Validation Packet
- `transit.gtfs_realtime_trip_update_freshness_packet` - GTFS Realtime Trip Update Freshness Packet
- `evcharging.ocpi_roaming_session_packet` - OCPI Roaming Session Packet
- `evcharging.ocpp_station_health_packet` - OCPP Station Health Packet
- `fleet.vin_master_decode_packet` - VIN Master Decode Packet
- `micromobility.gbfs_station_status_packet` - GBFS Station Status Packet
- `micromobility.mds_policy_geofence_packet` - MDS Policy Geofence Packet
- `roadwork.wzdx_lane_closure_packet` - WZDx Lane Closure Packet

## Teleon Takeaways

- Transit workflows need feed version, realtime timestamp, service-impact,
  accessibility, fare, public notice, and agency approval receipts.
- Micromobility workflows need policy, geofence, vehicle availability,
  aggregation, retention, privacy, operator, and safety receipts.
- Curb, parking, toll, roadwork, and routing workflows need geometry,
  tariff/rule source, validity window, vehicle class, uncertainty, and
  traveler-safety receipts.
- Fleet and EV charging workflows need vehicle identity, recall status, HOS,
  station health, roaming/tariff, emissions method, and compliance receipts.

## Honest Gaps

- No package was installed and no GTFS, GBFS, MDS, CDS, WZDx, DATEX II,
  Google Routes, OSRM, Overpass, NTD, NHTSA, FMCSA, NREL, OCPP, OCPI, ADA,
  FHWA, EPA, OpenLR, APDS, TOMP, cloud resource, paid API, secret, browser,
  container, vehicle, charging station, transit agency, or production mobility
  system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local transportation integration is
  configured or healthy.
