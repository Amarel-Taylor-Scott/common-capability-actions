# Transportation / Mobility / Transit / Fleet / Parking / Tolling / Micromobility Use Cases

## Batch 72 Expansion

High-fit CapabilityAction families:

- Transit operations: GTFS validation, GTFS Realtime freshness, service alerts,
  fares, accessibility, paratransit, and NTD reporting.
- Micromobility and curb management: GBFS status, MDS policy/geofences,
  trip-event privacy, curb inventory, parking occupancy, and curb rates.
- Road and route operations: toll estimates, WZDx lane closures, DATEX
  incidents, route matrices, OSM restrictions, OpenLR/GeoJSON location
  references, and work-zone advisories.
- Fleet and EV charging: VIN decoding, recall holds, ELD hours, alternative
  fuel station matching, OCPP health, OCPI roaming, and SmartWay reporting.

Representative Batch 72 action IDs:

- `transit.gtfs_feed_validation_packet`
- `transit.gtfs_realtime_trip_update_freshness_packet`
- `transit.service_alert_impact_publish_packet`
- `transit.fare_product_capping_packet`
- `transit.accessibility_pathways_paratransit_packet`
- `transit.ntd_service_reporting_packet`
- `micromobility.gbfs_station_status_packet`
- `micromobility.vehicle_availability_rebalance_packet`
- `micromobility.mds_policy_geofence_packet`
- `micromobility.trip_event_privacy_packet`
- `parking.curb_zone_inventory_packet`
- `parking.session_occupancy_metrics_packet`
- `tolling.route_toll_estimate_packet`
- `roadwork.wzdx_lane_closure_packet`
- `traffic.datex_incident_feed_packet`
- `route.matrix_eta_uncertainty_packet`
- `route.osm_restriction_validation_packet`
- `fleet.vin_master_decode_packet`
- `fleet.recall_safety_hold_packet`
- `fleet.eld_hours_compliance_packet`
- `fleet.alt_fuel_station_match_packet`
- `evcharging.ocpp_station_health_packet`
- `evcharging.ocpi_roaming_session_packet`
- `fleet.smartway_emissions_reporting_packet`
- `transportation.work_zone_route_advisory_packet`

Primary Batch 72 report:

```text
/home/username/code_projects/common-capability-actions/reports/transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md
```
