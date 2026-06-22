# Restaurant, Grocery Retail, Foodservice, Kitchen Production, Menu Allergen, And Cold-Chain Fulfillment Worker Actions

Batch 78 completed: `2026-06-10T05:16:43Z`

This slice adds Food Code inspection readiness, person-in-charge duties,
employee health exclusions, handwashing/personal hygiene, TCS
time-temperature controls, cooling/reheating logs, consumer advisories,
ready-to-eat date marking, cleaning/sanitizing concentration, pest/facility
sanitation, food-contact equipment maintenance, power-outage food safety,
receiving temperature checks, grocery recall shelf pulls, perishable markdowns,
deli slicer sanitation, bulk-food cross-contact, menu allergen matrices, menu
nutrition claims, ingredient substitution allergen changes, catering transport
hot/cold holding, buffet monitoring, last-mile delivery temperature, frozen
thaw/refreeze disposition, and click-collect substitution cold-chain controls.

## Sources

- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA Voluntary National Retail Food Regulatory Program Standards: https://www.fda.gov/food/voluntary-national-retail-food-regulatory-program-standards
- FDA Employee Health and Personal Hygiene Handbook: https://www.fda.gov/food/retail-food-protection/employee-health-and-personal-hygiene-handbook
- FDA Food Code Sesame Major Food Allergen Factsheet: https://www.fda.gov/food/fda-food-code/addition-2022-food-code-sesame-added-major-food-allergen-factsheet
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- FDA Food Labeling and Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- FDA Recalls, Market Withdrawals, and Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA FSMA Food Traceability Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods
- FDA FSMA Preventive Controls for Human Food: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-preventive-controls-human-food
- USDA FSIS Danger Zone: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40f-140f
- USDA FSIS Refrigeration and Food Safety: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/refrigeration-and-food-safety
- USDA FSIS Safe Food Handling and Preparation: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation
- USDA FSIS HACCP: https://www.fsis.usda.gov/inspection/compliance-guidance/haccp
- USDA FSIS Recalls and Public Health Alerts: https://www.fsis.usda.gov/recalls
- FoodSafety.gov Safe Minimum Internal Temperatures: https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures
- FoodSafety.gov Cold Food Storage Chart: https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts
- FoodSafety.gov Four Steps to Food Safety: https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety
- FoodSafety.gov Food Safety During Power Outage: https://www.foodsafety.gov/food-safety-charts/food-safety-during-power-outage
- FoodSafety.gov FoodKeeper App: https://www.foodsafety.gov/keep-food-safe/foodkeeper-app
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- CDC Restaurant Food Safety: https://www.cdc.gov/restaurant-food-safety/index.html
- CDC Foodborne Outbreaks: https://www.cdc.gov/foodborne-outbreaks/index.html
- GS1 EPCIS Standard: https://ref.gs1.org/standards/epcis/
- USDA FoodData Central API: https://fdc.nal.usda.gov/

## New Actions

- `restaurant.food_code_inspection_readiness_packet` (50/50): Prepare retail food inspection readiness evidence with establishment, permit, risk category, priority items, logs, corrective actions, person-in-charge, and readiness decision.
- `restaurant.person_in_charge_duty_packet` (48/50): Track person-in-charge coverage with shift, certified manager status, duties, employee health controls, active violations, delegation, and approval.
- `restaurant.employee_health_exclusion_packet` (50/50): Review food-worker illness evidence with symptoms/diagnosis exposure, exclusion/restriction status, return-to-work criteria, role, shift, and reviewer decision.
- `restaurant.handwashing_personal_hygiene_packet` (47/50): Capture handwashing and personal-hygiene evidence with station availability, supplies, glove use, task change, observation, corrective action, and shift signoff.
- `restaurant.tcs_time_temperature_control_packet` (50/50): Validate TCS food time/temperature evidence with product, batch, cooking/holding/cooling step, measured temperature, time window, threshold, and disposition.
- `restaurant.cooling_reheating_log_packet` (49/50): Collect cooling and reheating logs with batch, container depth, start/end times, temperatures, method, corrective action, and release/discard decision.
- `restaurant.consumer_advisory_raw_undercooked_packet` (48/50): Validate consumer advisory evidence for raw or undercooked menu items with disclosure, reminder, menu placement, product, preparation, and approval.
- `restaurant.date_marking_ready_to_eat_packet` (48/50): Review ready-to-eat TCS date marking with product, prep/open date, shelf-life basis, discard date, storage temperature, label status, and decision.
- `restaurant.clean_sanitize_concentration_packet` (48/50): Record cleaning and sanitizing evidence with surface/equipment, chemical, concentration, test strip, contact time, frequency, corrective action, and verifier.
- `restaurant.pest_facility_sanitation_packet` (47/50): Assemble facility sanitation evidence with pest sightings, structural gaps, waste, cleaning schedule, contractor findings, corrective actions, and reopen decision.
- `restaurant.food_contact_equipment_maintenance_packet` (47/50): Track food-contact equipment maintenance with unit, food zone, failure mode, calibration/sanitation status, repair, verification, and release decision.
- `restaurant.power_outage_food_safety_packet` (49/50): Triage power-outage food safety with affected units, outage duration, highest temperatures, product lots, door-open status, disposition, and reviewer approval.
- `restaurant.receiving_temperature_supplier_packet` (49/50): Validate receiving evidence with supplier, product, lot, delivery time, vehicle condition, temperature, packaging integrity, rejection reason, and acceptance decision.
- `grocery.recall_shelf_pull_scan_packet` (50/50): Coordinate recalled product shelf pull with recall notice, UPC/GTIN, lot/date, store inventory, shelf/backroom scan, customer sale exposure, and completion receipt.
- `grocery.perishable_markdown_expiration_packet` (47/50): Review perishable markdown or discard evidence with product, date mark, storage condition, shelf-life basis, markdown window, donation/disposal route, and approval.
- `grocery.deli_slicer_sanitation_listeria_packet` (49/50): Track deli slicer sanitation evidence with equipment, RTE food risk, cleaning frequency, disassembly, sanitizer, environmental concern, verification, and release decision.
- `grocery.bulk_food_cross_contact_packet` (48/50): Assess bulk-food allergen and cross-contact evidence with bin, scoop, ingredient, allergen, label/signage, cleaning, refill lot, and customer-facing decision.
- `menu.allergen_matrix_cross_contact_packet` (50/50): Validate menu allergen matrix evidence with recipe, ingredients, supplier changes, major allergens, cross-contact controls, channel, effective date, and approver.
- `menu.nutrition_claim_recipe_calculation_packet` (48/50): Reconcile menu nutrition claims with recipe, portion, ingredient source, nutrient values, yield, substitutions, rounding, claim threshold, and approval.
- `menu.substitution_allergen_change_packet` (49/50): Review ingredient substitution evidence with menu item, supplier/product change, allergen delta, recipe impact, POS/channel update, staff notice, and approval.
- `foodservice.catering_transport_hot_cold_holding_packet` (49/50): Track catering transport evidence with event, menu items, departure/arrival times, hot/cold holding units, temperatures, corrective actions, and service decision.
- `foodservice.self_service_buffet_monitoring_packet` (48/50): Collect buffet monitoring evidence with menu item, pan/batch, time on line, hot/cold holding temperature, utensil/guard status, replenishment, and disposition.
- `coldchain.last_mile_delivery_temperature_packet` (49/50): Review last-mile delivery evidence with order, product, packaging, route time, vehicle/bag condition, sensor reading, delivery handoff, and disposition.
- `coldchain.frozen_thawing_refreeze_packet` (48/50): Validate frozen, thawing, and refreeze evidence with product, lot, storage state, time/temperature history, package condition, thaw method, and disposition.
- `fulfillment.click_collect_substitution_cold_chain_packet` (48/50): Review grocery pickup substitutions with ordered item, substitute, allergen/nutrition delta, cold-chain handling, customer approval, staging time, and handoff.

## Highest-Fit Candidates

- `grocery.recall_shelf_pull_scan_packet` - Recall Shelf Pull Scan Packet
- `menu.allergen_matrix_cross_contact_packet` - Menu Allergen Matrix Cross-Contact Packet
- `restaurant.employee_health_exclusion_packet` - Employee Health Exclusion Packet
- `restaurant.food_code_inspection_readiness_packet` - Food Code Inspection Readiness Packet
- `restaurant.tcs_time_temperature_control_packet` - TCS Time Temperature Control Packet
- `coldchain.last_mile_delivery_temperature_packet` - Last-Mile Delivery Temperature Packet
- `foodservice.catering_transport_hot_cold_holding_packet` - Catering Transport Hot Cold Holding Packet
- `grocery.deli_slicer_sanitation_listeria_packet` - Deli Slicer Sanitation Listeria Packet
- `menu.substitution_allergen_change_packet` - Menu Substitution Allergen Change Packet
- `restaurant.cooling_reheating_log_packet` - Cooling Reheating Log Packet
- `restaurant.power_outage_food_safety_packet` - Power Outage Food Safety Packet
- `restaurant.receiving_temperature_supplier_packet` - Receiving Temperature Supplier Packet

## Teleon Takeaways

- Restaurant workflows need establishment, shift, person-in-charge, employee
  health, product/batch, time, temperature, corrective action, and reviewer
  receipts.
- Grocery retail workflows need recall notice, product identifier, lot/date
  code, store scan, backroom/shelf state, date mark, shelf-life, sanitation,
  allergen, and completion receipts.
- Menu workflows need recipe version, ingredient/supplier change, allergen and
  cross-contact state, nutrition basis, serving/portion, customer-facing
  channel, effective date, and approval receipts.
- Foodservice and fulfillment workflows need event/order, route/staging time,
  hot/cold holding unit, packaging, sensor/temperature, handoff, and disposition
  receipts.

## Honest Gaps

- No package was installed and no FDA, USDA, FSIS, FoodSafety.gov, CDC, GS1,
  FoodData Central, cloud resource, paid API, secret, browser, container,
  restaurant, grocery store, POS, menu, delivery, kitchen, cold-chain sensor, or
  production foodservice system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local restaurant, grocery,
  foodservice, menu, allergen, delivery, or cold-chain integration is configured
  or healthy.
