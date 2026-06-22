# Parking / Mobility / Car Wash / Fueling / EV Charging / Tolling / Curbside Use Cases

## Batch 89 Expansion

High-fit CapabilityAction families:

- Parking: permits, sessions, rates, fees, accessibility inventory, citations,
  appeals, garage incidents, and monthly subscriptions.
- Mobility hubs and curbside: station assets, GBFS/MDS/TOMP feeds, shared
  mobility availability, transfer accessibility, lost-and-found, safety
  incidents, loading zones, permits, and enforcement.
- Car wash and fueling: package cancellation, damage claims, SDS/PPE,
  wastewater, stormwater, equipment maintenance, UST spill response, fuel
  delivery, price/grade inventory, pump disputes, and fleet cards.
- EV charging and tolling: accessibility readiness, payment disputes, tariffs,
  idle fees, OCPP/OCPI context, toll transactions, transponders, invoices,
  notices, and appeals.

Representative Batch 89 action IDs:

- `parking.permit_session_authorization_packet`
- `parking.rate_fee_disclosure_packet`
- `parking.accessible_space_inventory_packet`
- `parking.violation_citation_appeal_packet`
- `parking.garage_safety_incident_packet`
- `parking.monthly_permit_subscription_packet`
- `mobilityhub.station_asset_inventory_packet`
- `mobilityhub.shared_mobility_availability_packet`
- `mobilityhub.transfer_accessibility_wayfinding_packet`
- `mobilityhub.lost_found_safety_incident_packet`
- `carwash.package_subscription_cancel_packet`
- `carwash.vehicle_damage_claim_packet`
- `carwash.chemical_sds_ppe_packet`
- `carwash.wastewater_stormwater_discharge_packet`
- `carwash.equipment_maintenance_safety_packet`
- `fueling.ust_spill_release_response_packet`
- `fueling.fuel_price_grade_inventory_packet`
- `fueling.pump_payment_dispute_packet`
- `fueling.fuel_delivery_safety_packet`
- `fueling.fleet_card_loyalty_packet`
- `evcharging.accessibility_site_readiness_packet`
- `evcharging.payment_receipt_dispute_packet`
- `evcharging.energy_tariff_idle_fee_packet`
- `tolling.transponder_violation_appeal_packet`
- `curbside.loading_zone_permit_enforcement_packet`

Primary Batch 89 report:

```text
/home/username/code_projects/common-capability-actions/reports/parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md
```
