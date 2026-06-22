# Restaurant / Grocery / Foodservice / Menu / Cold Chain Use Cases

## Batch 78 Expansion

High-fit CapabilityAction families:

- Restaurant operations: Food Code inspection readiness, PIC duties, employee
  health exclusions, hygiene, TCS temperature, cooling/reheating, date marking,
  sanitation, pest control, equipment maintenance, and power outage decisions.
- Grocery retail: receiving temperature checks, recall shelf pulls, perishable
  markdown/discard, deli slicer sanitation, bulk-food cross-contact, shelf life,
  and store scan completion evidence.
- Menu and customer-facing food information: consumer advisories, allergen
  matrices, recipe substitutions, menu nutrition claims, and channel updates.
- Foodservice and fulfillment: catering transport, buffet monitoring,
  last-mile temperature, frozen/thaw/refreeze disposition, click-and-collect
  substitutions, and cold-chain handoff receipts.

Representative Batch 78 action IDs:

- `restaurant.food_code_inspection_readiness_packet`
- `restaurant.person_in_charge_duty_packet`
- `restaurant.employee_health_exclusion_packet`
- `restaurant.handwashing_personal_hygiene_packet`
- `restaurant.tcs_time_temperature_control_packet`
- `restaurant.cooling_reheating_log_packet`
- `restaurant.consumer_advisory_raw_undercooked_packet`
- `restaurant.date_marking_ready_to_eat_packet`
- `restaurant.clean_sanitize_concentration_packet`
- `restaurant.pest_facility_sanitation_packet`
- `restaurant.food_contact_equipment_maintenance_packet`
- `restaurant.power_outage_food_safety_packet`
- `restaurant.receiving_temperature_supplier_packet`
- `grocery.recall_shelf_pull_scan_packet`
- `grocery.perishable_markdown_expiration_packet`
- `grocery.deli_slicer_sanitation_listeria_packet`
- `grocery.bulk_food_cross_contact_packet`
- `menu.allergen_matrix_cross_contact_packet`
- `menu.nutrition_claim_recipe_calculation_packet`
- `menu.substitution_allergen_change_packet`
- `foodservice.catering_transport_hot_cold_holding_packet`
- `foodservice.self_service_buffet_monitoring_packet`
- `coldchain.last_mile_delivery_temperature_packet`
- `coldchain.frozen_thawing_refreeze_packet`
- `fulfillment.click_collect_substitution_cold_chain_packet`

Primary Batch 78 report:

```text
/home/username/code_projects/common-capability-actions/reports/restaurant-grocery-foodservice-menu-coldchain-worker-actions.md
```
