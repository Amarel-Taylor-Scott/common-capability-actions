#!/usr/bin/env python3
"""Append Batch 78 restaurant, grocery retail, foodservice, kitchen, menu allergen, and cold-chain fulfillment actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:16:43Z"
BATCH = 78
SLICE = "restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows"
NEXT_SLICE = "hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("fda.food_code_2022", "FDA Food Code 2022", "https://www.fda.gov/food/fda-food-code/food-code-2022", "U.S. FDA", "Official FDA Food Code context for retail and foodservice food safety controls, TCS foods, person in charge duties, employee health, equipment, and operations."),
    ("fda.retail_food_protection", "FDA Retail Food Protection", "https://www.fda.gov/food/retail-food-protection", "U.S. FDA", "Official FDA context for retail food protection programs and foodservice/retail risk controls."),
    ("fda.retail_program_standards", "FDA Voluntary National Retail Food Regulatory Program Standards", "https://www.fda.gov/food/voluntary-national-retail-food-regulatory-program-standards", "U.S. FDA", "Official FDA context for retail food regulatory program standards, inspections, training, HACCP, and enforcement infrastructure."),
    ("fda.employee_health_personal_hygiene", "FDA Employee Health and Personal Hygiene Handbook", "https://www.fda.gov/food/retail-food-protection/employee-health-and-personal-hygiene-handbook", "U.S. FDA", "Official FDA context for retail food employee health, personal hygiene, illness exclusion/restriction, and handwashing controls."),
    ("fda.food_code_sesame_allergen", "FDA Food Code Sesame Major Food Allergen Factsheet", "https://www.fda.gov/food/fda-food-code/addition-2022-food-code-sesame-added-major-food-allergen-factsheet", "U.S. FDA", "Official FDA context for sesame as a major food allergen in the 2022 Food Code context."),
    ("fda.food_allergens", "FDA Food Allergies", "https://www.fda.gov/food/food-labeling-nutrition/food-allergies", "U.S. FDA", "Official FDA context for major food allergens, labeling, and consumer allergy risks."),
    ("fda.food_labeling_nutrition", "FDA Food Labeling and Nutrition", "https://www.fda.gov/food/food-labeling-nutrition", "U.S. FDA", "Official FDA context for food labels, nutrition labeling, claims, and consumer-facing food information."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, and Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "U.S. FDA", "Official FDA context for food recalls, withdrawals, safety alerts, enforcement notices, and public recall communications."),
    ("fda.fsma_food_traceability", "FDA FSMA Food Traceability Rule", "https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods", "U.S. FDA", "Official FDA context for additional traceability records, critical tracking events, key data elements, and foods on the Food Traceability List."),
    ("fda.fsma_preventive_controls_human_food", "FDA FSMA Preventive Controls for Human Food", "https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-preventive-controls-human-food", "U.S. FDA", "Official FDA context for hazard analysis and risk-based preventive controls for human food facilities."),
    ("fsis.danger_zone", "USDA FSIS Danger Zone", "https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40f-140f", "USDA FSIS", "Official FSIS context for the 40 F to 140 F temperature danger zone."),
    ("fsis.refrigeration_freezing", "USDA FSIS Refrigeration and Food Safety", "https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/refrigeration-and-food-safety", "USDA FSIS", "Official FSIS context for refrigeration, freezing, storage, and food safety."),
    ("fsis.safe_food_handling", "USDA FSIS Safe Food Handling and Preparation", "https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation", "USDA FSIS", "Official FSIS context for safe food handling and preparation practices."),
    ("fsis.haccp", "USDA FSIS HACCP", "https://www.fsis.usda.gov/inspection/compliance-guidance/haccp", "USDA FSIS", "Official FSIS context for HACCP systems, critical control points, records, and verification."),
    ("fsis.recalls", "USDA FSIS Recalls and Public Health Alerts", "https://www.fsis.usda.gov/recalls", "USDA FSIS", "Official FSIS context for meat, poultry, and egg product recalls and public health alerts."),
    ("foodsafety.safe_minimum_temperatures", "FoodSafety.gov Safe Minimum Internal Temperatures", "https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures", "FoodSafety.gov", "Official U.S. government context for safe minimum internal cooking temperatures."),
    ("foodsafety.cold_food_storage", "FoodSafety.gov Cold Food Storage Chart", "https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts", "FoodSafety.gov", "Official U.S. government context for cold storage times for refrigerated and frozen foods."),
    ("foodsafety.four_steps", "FoodSafety.gov Four Steps to Food Safety", "https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety", "FoodSafety.gov", "Official U.S. government context for clean, separate, cook, and chill consumer food safety practices."),
    ("foodsafety.food_safety_during_power_outage", "FoodSafety.gov Food Safety During Power Outage", "https://www.foodsafety.gov/food-safety-charts/food-safety-during-power-outage", "FoodSafety.gov", "Official U.S. government context for food safety decisions during power outages."),
    ("foodsafety.foodkeeper_app", "FoodSafety.gov FoodKeeper App", "https://www.foodsafety.gov/keep-food-safe/foodkeeper-app", "FoodSafety.gov", "Official U.S. government context for food storage guidance, shelf life, and freshness tracking."),
    ("cdc.food_safety", "CDC Food Safety", "https://www.cdc.gov/food-safety/index.html", "CDC", "Official CDC context for food safety and prevention of foodborne illness."),
    ("cdc.restaurant_food_safety", "CDC Restaurant Food Safety", "https://www.cdc.gov/restaurant-food-safety/index.html", "CDC", "Official CDC context for restaurant food safety, food worker practices, and outbreak prevention."),
    ("cdc.foodborne_outbreaks", "CDC Foodborne Outbreaks", "https://www.cdc.gov/foodborne-outbreaks/index.html", "CDC", "Official CDC context for foodborne outbreaks, investigation, illness evidence, and public health response."),
    ("gs1.epcis", "GS1 EPCIS Standard", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 context for EPCIS event capture, traceability events, and supply-chain visibility."),
    ("usda.fooddata_central_api", "USDA FoodData Central API", "https://fdc.nal.usda.gov/", "USDA", "Official USDA FoodData Central context for nutrient profile lookup and food composition records."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_restaurant_grocery_foodservice_menu_cold_chain_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_restaurant_grocery_foodservice_menu_allergen_or_cold_chain_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "store_kitchen_menu_lot_or_order_scope_recorded", "food_safety_or_quality_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + store_kitchen_menu_lot_order_or_product_ref + source_hash + standard_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_restaurant_grocery_foodservice_menu_cold_chain_refresh_with_same_idempotency_key_source_hash_and_standard_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_restaurant_grocery_foodservice_menu_allergen_or_cold_chain_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "serve_sell_release_substitute_or_dispose_food_without_lot_temperature_allergen_label_and_approval_receipts",
                "alter_menu_allergen_recall_temperature_or_inspection_record_without_authorized_review",
                "treat_unreviewed_restaurant_grocery_foodservice_menu_or_cold_chain_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "store_kitchen_menu_lot_order_or_product_ref", "standard_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "restaurant.food_code_inspection_readiness_packet", "name": "Food Code Inspection Readiness Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.food_code_2022", "fda.retail_program_standards"], "one": "Prepare retail food inspection readiness evidence with establishment, permit, risk category, priority items, logs, corrective actions, person-in-charge, and readiness decision.", "problem": "Agents need inspection receipts before claiming restaurant or grocery food-code readiness.", "receipts": ["establishment_ref", "inspection_scope", "priority_item_status", "corrective_action_count", "decision"], "forbidden": ["claim_inspection_readiness_without_food_code_scope_logs_corrective_actions_and_pic_receipts", "hide_priority_violation_or_repeat_gap", "treat_self_check_as_regulatory_inspection"]},
    {"id": "restaurant.person_in_charge_duty_packet", "name": "Person In Charge Duty Packet", "cat": "human_approval_review", "score": 48, "sources": ["fda.food_code_2022", "fda.employee_health_personal_hygiene"], "one": "Track person-in-charge coverage with shift, certified manager status, duties, employee health controls, active violations, delegation, and approval.", "problem": "Agents need PIC receipts before opening, staffing, or closing corrective action workflows.", "receipts": ["establishment_ref", "shift_ref", "pic_ref", "certification_status", "decision"], "forbidden": ["open_or_continue_foodservice_shift_without_pic_coverage_and_duty_receipts", "hide_certification_or_employee_health_gap", "delegate_pic_responsibility_without_review"]},
    {"id": "restaurant.employee_health_exclusion_packet", "name": "Employee Health Exclusion Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.employee_health_personal_hygiene", "cdc.restaurant_food_safety"], "one": "Review food-worker illness evidence with symptoms/diagnosis exposure, exclusion/restriction status, return-to-work criteria, role, shift, and reviewer decision.", "problem": "Agents need employee-health receipts before scheduling food handlers or closing illness reports.", "receipts": ["employee_or_role_ref", "shift_ref", "symptom_or_diagnosis_status", "restriction_status", "decision"], "forbidden": ["schedule_or_clear_food_worker_without_employee_health_exclusion_and_return_criteria_receipts", "expose_private_health_details_beyond_authorized_scope", "hide_reportable_symptom_or_outbreak_link"]},
    {"id": "restaurant.handwashing_personal_hygiene_packet", "name": "Handwashing Personal Hygiene Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["fda.food_code_2022", "fda.employee_health_personal_hygiene", "foodsafety.four_steps"], "one": "Capture handwashing and personal-hygiene evidence with station availability, supplies, glove use, task change, observation, corrective action, and shift signoff.", "problem": "Agents need hygiene receipts before closing audit findings or training remediation tasks.", "receipts": ["shift_ref", "station_ref", "observation_ref", "corrective_action_status", "decision"], "forbidden": ["close_hygiene_observation_without_station_supply_observation_and_corrective_action_receipts", "hide_handwash_station_or_glove_misuse_gap", "treat_training_plan_as_completed_observation"]},
    {"id": "restaurant.tcs_time_temperature_control_packet", "name": "TCS Time Temperature Control Packet", "cat": "data_validation", "score": 50, "sources": ["fda.food_code_2022", "fsis.danger_zone", "foodsafety.safe_minimum_temperatures"], "one": "Validate TCS food time/temperature evidence with product, batch, cooking/holding/cooling step, measured temperature, time window, threshold, and disposition.", "problem": "Agents need TCS receipts before serving, holding, cooling, reheating, or discarding food.", "receipts": ["product_ref", "batch_ref", "process_step", "temperature_reading", "decision"], "forbidden": ["serve_or_hold_tcs_food_without_time_temperature_threshold_and_disposition_receipts", "hide_missing_thermometer_or_timestamp", "average_temperatures_across_critical_steps_without_review"]},
    {"id": "restaurant.cooling_reheating_log_packet", "name": "Cooling Reheating Log Packet", "cat": "data_ingestion", "score": 49, "sources": ["fda.food_code_2022", "fsis.safe_food_handling"], "one": "Collect cooling and reheating logs with batch, container depth, start/end times, temperatures, method, corrective action, and release/discard decision.", "problem": "Agents need cooling/reheating receipts before batch release or deviation closure.", "receipts": ["batch_ref", "cooling_or_reheating_step", "start_time", "end_time", "decision"], "forbidden": ["release_reheated_or_cooled_food_without_time_temperature_method_and_corrective_action_receipts", "hide_missed_cooling_checkpoint", "reuse_log_for_different_batch"]},
    {"id": "restaurant.consumer_advisory_raw_undercooked_packet", "name": "Consumer Advisory Raw Undercooked Packet", "cat": "legal_ops", "score": 48, "sources": ["fda.food_code_2022", "foodsafety.safe_minimum_temperatures"], "one": "Validate consumer advisory evidence for raw or undercooked menu items with disclosure, reminder, menu placement, product, preparation, and approval.", "problem": "Agents need advisory receipts before publishing menus or selling raw/undercooked foods.", "receipts": ["menu_ref", "menu_item_ref", "disclosure_status", "reminder_status", "decision"], "forbidden": ["publish_raw_or_undercooked_item_without_consumer_advisory_disclosure_and_reminder_receipts", "hide_advisory_on_dynamic_menu_channel", "use_advisory_to_override_required_cooking_temperature"]},
    {"id": "restaurant.date_marking_ready_to_eat_packet", "name": "Ready-To-Eat Date Marking Packet", "cat": "data_validation", "score": 48, "sources": ["fda.food_code_2022", "foodsafety.foodkeeper_app"], "one": "Review ready-to-eat TCS date marking with product, prep/open date, shelf-life basis, discard date, storage temperature, label status, and decision.", "problem": "Agents need date-marking receipts before shelf-life extensions, disposal, or serving decisions.", "receipts": ["product_ref", "batch_ref", "prep_or_open_date", "discard_date", "decision"], "forbidden": ["serve_or_extend_ready_to_eat_tcs_food_without_date_marking_storage_and_discard_receipts", "hide_relabel_or_unknown_prep_date", "apply_foodkeeper_guidance_without_product_and_storage_context"]},
    {"id": "restaurant.clean_sanitize_concentration_packet", "name": "Clean Sanitize Concentration Packet", "cat": "data_ingestion", "score": 48, "sources": ["fda.food_code_2022", "cdc.restaurant_food_safety"], "one": "Record cleaning and sanitizing evidence with surface/equipment, chemical, concentration, test strip, contact time, frequency, corrective action, and verifier.", "problem": "Agents need sanitation receipts before opening lines, closing findings, or releasing equipment to production.", "receipts": ["equipment_or_surface_ref", "chemical_ref", "concentration_reading", "contact_time", "decision"], "forbidden": ["release_food_contact_surface_without_cleaning_sanitizing_concentration_and_contact_time_receipts", "hide_expired_test_strip_or_out_of_range_result", "mark_cleaning_complete_without_verifier"]},
    {"id": "restaurant.pest_facility_sanitation_packet", "name": "Pest And Facility Sanitation Packet", "cat": "security_compliance", "score": 47, "sources": ["fda.food_code_2022", "fda.retail_food_protection"], "one": "Assemble facility sanitation evidence with pest sightings, structural gaps, waste, cleaning schedule, contractor findings, corrective actions, and reopen decision.", "problem": "Agents need pest/facility receipts before reopening affected areas or closing sanitation findings.", "receipts": ["establishment_ref", "area_ref", "pest_or_sanitation_finding", "corrective_action_status", "decision"], "forbidden": ["reopen_or_clear_area_without_pest_facility_sanitation_and_corrective_action_receipts", "hide_repeat_pest_activity", "treat_vendor_visit_as_corrective_action_completion"]},
    {"id": "restaurant.food_contact_equipment_maintenance_packet", "name": "Food Contact Equipment Maintenance Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["fda.food_code_2022", "fda.retail_food_protection"], "one": "Track food-contact equipment maintenance with unit, food zone, failure mode, calibration/sanitation status, repair, verification, and release decision.", "problem": "Agents need equipment receipts before returning slicers, coolers, thermometers, dish machines, or prep equipment to service.", "receipts": ["equipment_ref", "failure_ref", "calibration_or_sanitation_status", "repair_status", "decision"], "forbidden": ["return_food_contact_equipment_to_service_without_repair_sanitation_calibration_and_verification_receipts", "hide_food_contact_or_temperature_control_failure", "reuse_maintenance_receipt_for_different_unit"]},
    {"id": "restaurant.power_outage_food_safety_packet", "name": "Power Outage Food Safety Packet", "cat": "human_approval_review", "score": 49, "sources": ["foodsafety.food_safety_during_power_outage", "fsis.refrigeration_freezing"], "one": "Triage power-outage food safety with affected units, outage duration, highest temperatures, product lots, door-open status, disposition, and reviewer approval.", "problem": "Agents need outage receipts before reopening, discarding, or releasing refrigerated/frozen inventory.", "receipts": ["outage_ref", "unit_ref", "duration", "temperature_status", "decision"], "forbidden": ["release_food_after_power_outage_without_duration_temperature_unit_inventory_and_disposition_receipts", "hide_unknown_temperature_interval", "override_discard_decision_without_qa_review"]},
    {"id": "restaurant.receiving_temperature_supplier_packet", "name": "Receiving Temperature Supplier Packet", "cat": "data_validation", "score": 49, "sources": ["fda.food_code_2022", "fsis.refrigeration_freezing"], "one": "Validate receiving evidence with supplier, product, lot, delivery time, vehicle condition, temperature, packaging integrity, rejection reason, and acceptance decision.", "problem": "Agents need receiving receipts before accepting or rejecting chilled, frozen, or hot-held deliveries.", "receipts": ["supplier_ref", "delivery_ref", "product_ref", "temperature_reading", "decision"], "forbidden": ["accept_temperature_sensitive_delivery_without_supplier_lot_temperature_packaging_and_decision_receipts", "hide_partial_rejection_or_vehicle_condition", "change_receiving_status_without_review"]},
    {"id": "grocery.recall_shelf_pull_scan_packet", "name": "Recall Shelf Pull Scan Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["fda.recalls_market_withdrawals_safety_alerts", "fsis.recalls", "gs1.epcis"], "one": "Coordinate recalled product shelf pull with recall notice, UPC/GTIN, lot/date, store inventory, shelf/backroom scan, customer sale exposure, and completion receipt.", "problem": "Agents need shelf-pull receipts before claiming a grocery recall is executed.", "receipts": ["recall_ref", "store_ref", "product_ref", "lot_or_date_code", "completion_status"], "forbidden": ["close_recall_shelf_pull_without_notice_product_lot_store_scan_and_completion_receipts", "hide_backroom_or_customer_sale_exposure", "substitute_nonmatching_lot_without_review"]},
    {"id": "grocery.perishable_markdown_expiration_packet", "name": "Perishable Markdown Expiration Packet", "cat": "finance_accounting", "score": 47, "sources": ["foodsafety.foodkeeper_app", "fda.food_code_2022"], "one": "Review perishable markdown or discard evidence with product, date mark, storage condition, shelf-life basis, markdown window, donation/disposal route, and approval.", "problem": "Agents need perishables receipts before markdown, donation, or discard automation.", "receipts": ["store_ref", "product_ref", "date_mark", "markdown_or_discard_route", "decision"], "forbidden": ["markdown_donate_or_sell_perishable_without_date_storage_shelf_life_and_disposition_receipts", "hide_spoilage_or_temperature_gap", "extend_date_mark_without_authorized_review"]},
    {"id": "grocery.deli_slicer_sanitation_listeria_packet", "name": "Deli Slicer Sanitation Listeria Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.food_code_2022", "cdc.restaurant_food_safety"], "one": "Track deli slicer sanitation evidence with equipment, RTE food risk, cleaning frequency, disassembly, sanitizer, environmental concern, verification, and release decision.", "problem": "Agents need slicer sanitation receipts before using equipment for ready-to-eat foods.", "receipts": ["equipment_ref", "department_ref", "cleaning_frequency_status", "verification_status", "decision"], "forbidden": ["use_deli_slicer_for_rte_food_without_sanitation_disassembly_and_verification_receipts", "hide_listeria_or_environmental_concern", "mark_slicer_clean_without_equipment_specific_receipt"]},
    {"id": "grocery.bulk_food_cross_contact_packet", "name": "Bulk Food Cross-Contact Packet", "cat": "context_verification", "score": 48, "sources": ["fda.food_code_2022", "fda.food_allergens"], "one": "Assess bulk-food allergen and cross-contact evidence with bin, scoop, ingredient, allergen, label/signage, cleaning, refill lot, and customer-facing decision.", "problem": "Agents need bulk-food receipts before changing labels, refilling bins, or selling unpackaged foods.", "receipts": ["store_ref", "bin_ref", "ingredient_or_lot_ref", "allergen_status", "decision"], "forbidden": ["sell_or_refill_bulk_food_without_bin_ingredient_allergen_cleaning_and_label_receipts", "hide_shared_scoop_or_cross_contact_gap", "reuse_label_from_different_lot_or_recipe"]},
    {"id": "menu.allergen_matrix_cross_contact_packet", "name": "Menu Allergen Matrix Cross-Contact Packet", "cat": "data_validation", "score": 50, "sources": ["fda.food_allergens", "fda.food_code_sesame_allergen", "cdc.food_safety"], "one": "Validate menu allergen matrix evidence with recipe, ingredients, supplier changes, major allergens, cross-contact controls, channel, effective date, and approver.", "problem": "Agents need allergen matrix receipts before publishing menus or answering customer allergen questions.", "receipts": ["menu_ref", "recipe_ref", "ingredient_version", "allergen_status", "decision"], "forbidden": ["publish_or_answer_menu_allergen_status_without_recipe_ingredient_supplier_and_cross_contact_receipts", "hide_sesame_or_major_allergen_change", "treat_no_allergen_detected_as_no_cross_contact_risk"]},
    {"id": "menu.nutrition_claim_recipe_calculation_packet", "name": "Menu Nutrition Claim Recipe Calculation Packet", "cat": "data_validation", "score": 48, "sources": ["fda.food_labeling_nutrition", "usda.fooddata_central_api"], "one": "Reconcile menu nutrition claims with recipe, portion, ingredient source, nutrient values, yield, substitutions, rounding, claim threshold, and approval.", "problem": "Agents need recipe-calculation receipts before publishing calorie, nutrient, or dietary claims.", "receipts": ["menu_item_ref", "recipe_version", "portion_basis", "nutrient_or_claim_ref", "decision"], "forbidden": ["publish_menu_nutrition_claim_without_recipe_portion_ingredient_nutrient_and_threshold_receipts", "hide_substitution_or_yield_change", "compare_unaligned_serving_sizes"]},
    {"id": "menu.substitution_allergen_change_packet", "name": "Menu Substitution Allergen Change Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.food_allergens", "fda.food_code_2022"], "one": "Review ingredient substitution evidence with menu item, supplier/product change, allergen delta, recipe impact, POS/channel update, staff notice, and approval.", "problem": "Agents need substitution receipts before changing ingredients or customer-facing allergen answers.", "receipts": ["menu_item_ref", "substitution_ref", "allergen_delta", "channel_update_status", "decision"], "forbidden": ["substitute_menu_ingredient_without_allergen_delta_recipe_channel_and_staff_notice_receipts", "hide_temporary_substitution", "answer_customer_allergen_question_from_stale_menu_data"]},
    {"id": "foodservice.catering_transport_hot_cold_holding_packet", "name": "Catering Transport Hot Cold Holding Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.food_code_2022", "fsis.danger_zone"], "one": "Track catering transport evidence with event, menu items, departure/arrival times, hot/cold holding units, temperatures, corrective actions, and service decision.", "problem": "Agents need catering transport receipts before serving offsite hot or cold foods.", "receipts": ["event_ref", "menu_item_ref", "transport_unit_ref", "temperature_status", "decision"], "forbidden": ["serve_catered_food_without_departure_arrival_holding_temperature_and_corrective_action_receipts", "hide_uncontrolled_time_interval", "reuse_transport_log_across_events"]},
    {"id": "foodservice.self_service_buffet_monitoring_packet", "name": "Self-Service Buffet Monitoring Packet", "cat": "data_ingestion", "score": 48, "sources": ["fda.food_code_2022", "foodsafety.safe_minimum_temperatures"], "one": "Collect buffet monitoring evidence with menu item, pan/batch, time on line, hot/cold holding temperature, utensil/guard status, replenishment, and disposition.", "problem": "Agents need buffet receipts before extending service, replenishing pans, or discarding leftovers.", "receipts": ["service_ref", "menu_item_ref", "pan_or_batch_ref", "time_on_line", "decision"], "forbidden": ["extend_buffet_service_without_time_temperature_utensil_guard_and_disposition_receipts", "mix_new_food_with_uncontrolled_old_batch_without_review", "hide_customer_contamination_event"]},
    {"id": "coldchain.last_mile_delivery_temperature_packet", "name": "Last-Mile Delivery Temperature Packet", "cat": "context_verification", "score": 49, "sources": ["fda.food_code_2022", "fsis.refrigeration_freezing"], "one": "Review last-mile delivery evidence with order, product, packaging, route time, vehicle/bag condition, sensor reading, delivery handoff, and disposition.", "problem": "Agents need delivery temperature receipts before closing grocery, meal-kit, or prepared-food delivery orders.", "receipts": ["order_ref", "product_or_bag_ref", "route_time", "temperature_reading", "decision"], "forbidden": ["complete_temperature_sensitive_delivery_without_packaging_route_time_temperature_and_handoff_receipts", "hide_no-contact_or_delay_interval", "override_discard_or_refund_without_review"]},
    {"id": "coldchain.frozen_thawing_refreeze_packet", "name": "Frozen Thawing Refreeze Packet", "cat": "data_validation", "score": 48, "sources": ["fsis.refrigeration_freezing", "foodsafety.cold_food_storage"], "one": "Validate frozen, thawing, and refreeze evidence with product, lot, storage state, time/temperature history, package condition, thaw method, and disposition.", "problem": "Agents need frozen/thawing receipts before refreezing, selling, cooking, or discarding product.", "receipts": ["product_ref", "lot_ref", "storage_state", "time_temperature_history", "decision"], "forbidden": ["refreeze_sell_or_cook_product_without_storage_state_time_temperature_and_package_condition_receipts", "hide_partial_thaw_or_unknown_history", "reuse_disposition_for_different_lot"]},
    {"id": "fulfillment.click_collect_substitution_cold_chain_packet", "name": "Click Collect Substitution Cold Chain Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.food_allergens", "fsis.refrigeration_freezing", "foodsafety.cold_food_storage"], "one": "Review grocery pickup substitutions with ordered item, substitute, allergen/nutrition delta, cold-chain handling, customer approval, staging time, and handoff.", "problem": "Agents need substitution and cold-chain receipts before completing pickup orders with perishable or allergen-sensitive changes.", "receipts": ["order_ref", "ordered_item_ref", "substitute_item_ref", "allergen_or_cold_chain_status", "decision"], "forbidden": ["complete_click_collect_substitution_without_customer_allergen_cold_chain_staging_and_handoff_receipts", "hide_nutrition_or_allergen_delta", "substitute_temperature_sensitive_item_without_handling_record"]},
]

QUARANTINE = [
    {"item": "Restaurant Food Code, PIC, employee-health, hygiene, TCS, cooling/reheating, consumer advisory, date marking, sanitation, pest, or equipment action completed without establishment, shift, product/batch, time/temperature, corrective action, and reviewer receipts", "url": URLS["fda.food_code_2022"], "reason": "Retail food operations can expose customers to unsafe food, allergens, employee illness, or unverified corrective actions.", "risk": "unsafe", "safe_alternative": "Use Food Code inspection, PIC duty, employee health, hygiene, TCS, cooling/reheating, date marking, sanitation, pest, and equipment packets."},
    {"item": "Grocery recall, shelf pull, perishable markdown, deli sanitation, bulk food, or shelf-life action completed without recall notice, product/lot, store scan, date mark, sanitation, allergen, and completion receipts", "url": URLS["fda.recalls_market_withdrawals_safety_alerts"], "reason": "Retail shortcuts can leave recalled, expired, allergen-unsafe, or contaminated product on sale.", "risk": "unsafe", "safe_alternative": "Use recall shelf pull, perishable markdown, deli slicer sanitation, and bulk-food cross-contact packets."},
    {"item": "Menu allergen, menu nutrition, raw/undercooked advisory, ingredient substitution, or customer allergen answer completed without recipe, ingredient version, supplier change, allergen/cross-contact, nutrition basis, channel update, and approval receipts", "url": URLS["fda.food_allergens"], "reason": "Menu outputs can create allergen exposure, misleading nutrition claims, or missing consumer advisories.", "risk": "privacy", "safe_alternative": "Use allergen matrix, nutrition claim, substitution allergen change, and consumer advisory packets."},
    {"item": "Catering, buffet, hot/cold holding, last-mile delivery, frozen/thaw/refreeze, or click-and-collect action completed without product/order, route/time, holding unit, temperature, sensor, package condition, handoff, and disposition receipts", "url": URLS["fsis.danger_zone"], "reason": "Foodservice and delivery workflows can lose temperature control across preparation, transport, service, storage, and pickup.", "risk": "unsafe", "safe_alternative": "Use catering transport, buffet monitoring, last-mile delivery, frozen/thawing/refreeze, and click-collect cold-chain packets."},
    {"item": "Retail food inspection, risk-factor, outbreak, or public-health action completed without establishment, product/lot, symptoms/illness link, observations, corrective action, source authority, and public-health review receipts", "url": URLS["cdc.restaurant_food_safety"], "reason": "Public-health and outbreak-adjacent decisions require evidence, privacy scoping, and competent review before action or publication.", "risk": "privacy", "safe_alternative": "Use inspection readiness, employee health, recall effectiveness, foodborne outbreak, and corrective-action review packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 78 - Restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for FDA Food Code, retail food protection, employee health/personal hygiene, sesame/allergen facts, food labeling, recalls, FSMA traceability/preventive controls, FSIS danger zone/refrigeration/safe handling/HACCP/recalls, FoodSafety.gov internal temperatures/cold storage/four steps/power outage/FoodKeeper, CDC food safety/restaurant food safety/outbreaks, GS1 EPCIS, and USDA FoodData Central workflows.\n\n{rows}\n")
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["restaurant Food Code inspection workflow", "grocery recall shelf pull workflow", "menu allergen substitution workflow", "foodservice catering hot cold holding workflow", "last-mile cold-chain fulfillment workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["TCS temperature validation endpoint", "menu allergen matrix validation endpoint", "grocery recall shelf scan endpoint", "delivery temperature handoff endpoint", "employee health exclusion endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["restaurant log reconciliation worker", "grocery recall execution worker", "menu recipe allergen change worker", "cold-chain excursion review worker", "perishable markdown expiration worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["Food Code violation caveat reviewer", "menu allergen cross-contact reviewer", "temperature log deviation explainer", "recall shelf-pull gap reviewer", "cold-chain delivery exception reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["restaurant inspection MCP tool", "grocery recall MCP tool", "menu allergen MCP tool", "foodservice temperature MCP tool", "cold-chain delivery MCP tool"])
    write_json(ROOT / "catalog" / "restaurant-grocery-foodservice-menu-coldchain-patterns.json", {"schema": "common-capability-actions.restaurant_grocery_foodservice_menu_coldchain_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "restaurant-grocery-foodservice-menu-coldchain-worker-actions.md").write_text(f"""# Restaurant, Grocery Retail, Foodservice, Kitchen Production, Menu Allergen, And Cold-Chain Fulfillment Worker Actions

Batch 78 completed: `{NOW}`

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

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "restaurant-grocery-foodservice-menu-coldchain.md"
    marker = "## Batch 78 Expansion"
    text = path.read_text() if path.exists() else "# Restaurant / Grocery / Foodservice / Menu / Cold Chain Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 78 report:

```text
/home/username/code_projects/common-capability-actions/reports/restaurant-grocery-foodservice-menu-coldchain-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 78 added restaurant, grocery retail, foodservice, kitchen production,
menu allergen, and cold-chain fulfillment workflow actions. High-fit additions
include Food Code inspection readiness, person-in-charge duties, employee
health exclusions, TCS time-temperature controls, cooling/reheating logs,
consumer advisories, date marking, sanitation, pest/facility controls, food
contact equipment maintenance, power outage food safety, receiving checks,
grocery recall shelf pulls, perishable markdowns, deli slicer sanitation,
bulk-food cross-contact, menu allergen matrices, menu nutrition claims,
ingredient substitutions, catering transport, buffet monitoring, last-mile
delivery temperature, frozen/thaw/refreeze disposition, and click-collect
substitution cold-chain controls.

Strategic finding:

Teleon should treat retail and foodservice automation as high-frequency,
safety-critical evidence work. Agents need establishment, shift, product, lot,
menu item, recipe, ingredient, allergen, time, temperature, sensor, corrective
action, customer-facing channel, handoff, and reviewer receipts before serving,
selling, substituting, delivering, discarding, or claiming food-safety status.

No packages were installed. No FDA, USDA, FSIS, FoodSafety.gov, CDC, GS1,
FoodData Central, cloud, paid API, secret, browser, container, restaurant,
grocery store, POS, menu, delivery, kitchen, cold-chain sensor, or production
foodservice system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "FDA Food Code, retail food protection, employee health/personal hygiene, Food Code sesame/allergen facts, food labeling, recalls, FSMA traceability/preventive controls, FSIS danger zone/refrigeration/safe handling/HACCP/recalls, FoodSafety.gov temperature/storage/power outage/FoodKeeper, CDC food safety/restaurant safety/outbreaks, GS1 EPCIS, and USDA FoodData Central official sources",
        "Restaurant and kitchen workflows covering inspection readiness, PIC coverage, employee health, hygiene, TCS time-temperature, cooling/reheating, consumer advisories, date marking, sanitation, pest/facility controls, equipment maintenance, and power-outage disposition",
        "Grocery, menu, foodservice, and fulfillment workflows covering receiving temperature, recall shelf pull, perishable markdown, deli sanitation, bulk cross-contact, allergen matrices, nutrition claims, substitutions, catering, buffet monitoring, last-mile delivery, frozen/thaw/refreeze, and click-collect cold-chain controls",
    ]
    state["batch_78"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/restaurant-grocery-foodservice-menu-coldchain-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_78"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 78 - Restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/restaurant-grocery-foodservice-menu-coldchain-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/restaurant-grocery-foodservice-menu-coldchain-worker-actions.md`.
- Added `use-cases/restaurant-grocery-foodservice-menu-coldchain.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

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

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FDA, USDA, FSIS, FoodSafety.gov, CDC, GS1, FoodData Central, cloud
  resource, paid API, secret, browser, container, restaurant, grocery store,
  POS, menu, delivery, kitchen, cold-chain sensor, or production foodservice
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 78" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 78

Completed restaurant, grocery retail, foodservice, kitchen production, menu
allergen, and cold-chain fulfillment workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/restaurant-grocery-foodservice-menu-coldchain-worker-actions.md
```

New high-fit restaurant, grocery, foodservice, menu, and cold-chain candidates:

- `restaurant.food_code_inspection_readiness_packet`
- `restaurant.employee_health_exclusion_packet`
- `restaurant.tcs_time_temperature_control_packet`
- `restaurant.cooling_reheating_log_packet`
- `restaurant.power_outage_food_safety_packet`
- `restaurant.receiving_temperature_supplier_packet`
- `grocery.recall_shelf_pull_scan_packet`
- `grocery.deli_slicer_sanitation_listeria_packet`
- `menu.allergen_matrix_cross_contact_packet`
- `menu.substitution_allergen_change_packet`
- `foodservice.catering_transport_hot_cold_holding_packet`
- `foodservice.self_service_buffet_monitoring_packet`
- `coldchain.last_mile_delivery_temperature_packet`
- `coldchain.frozen_thawing_refreeze_packet`
- `fulfillment.click_collect_substitution_cold_chain_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
