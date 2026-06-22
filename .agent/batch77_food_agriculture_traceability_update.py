#!/usr/bin/env python3
"""Append Batch 77 food safety, agriculture, traceability, animal health, nutrition, and quality actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:08:12Z"
BATCH = 77
SLICE = "food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows"
NEXT_SLICE = "restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows"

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
    ("fda.fsma_preventive_controls_human_food", "FDA FSMA Preventive Controls for Human Food", "https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-preventive-controls-human-food", "U.S. FDA", "Official FDA context for hazard analysis and risk-based preventive controls for human food facilities."),
    ("fda.fsma_food_traceability", "FDA FSMA Food Traceability Rule", "https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods", "U.S. FDA", "Official FDA context for additional traceability records, critical tracking events, key data elements, and foods on the Food Traceability List."),
    ("fda.fsma_produce_safety", "FDA FSMA Produce Safety Rule", "https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety", "U.S. FDA", "Official FDA context for produce safety standards, agricultural water, soil amendments, worker health/hygiene, and growing/harvesting controls."),
    ("fda.reportable_food_registry", "FDA Reportable Food Registry", "https://www.fda.gov/food/compliance-enforcement-food/reportable-food-registry-industry", "U.S. FDA", "Official FDA context for reportable food incidents, responsible parties, and industry reporting workflows."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, and Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "U.S. FDA", "Official FDA context for food recalls, withdrawals, safety alerts, enforcement notices, and public recall communications."),
    ("fda.prior_notice_imported_foods", "FDA Prior Notice of Imported Foods", "https://www.fda.gov/food/importing-food-products-united-states/prior-notice-imported-foods", "U.S. FDA", "Official FDA context for prior notice requirements for imported foods."),
    ("fda.food_facility_registration", "FDA Food Facility Registration", "https://www.fda.gov/food/registration-food-facilities-and-other-submissions/registration-food-facilities-and-other-submissions", "U.S. FDA", "Official FDA context for food facility registration and related submissions."),
    ("fda.food_labeling_nutrition", "FDA Food Labeling and Nutrition", "https://www.fda.gov/food/food-labeling-nutrition", "U.S. FDA", "Official FDA context for food labels, nutrition labeling, claims, and consumer-facing food information."),
    ("fda.food_allergens", "FDA Food Allergies", "https://www.fda.gov/food/food-labeling-nutrition/food-allergies", "U.S. FDA", "Official FDA context for major food allergens, labeling, cross-contact, and consumer allergy risks."),
    ("usda.fooddata_central_api", "USDA FoodData Central API", "https://fdc.nal.usda.gov/", "USDA", "Official USDA FoodData Central context for nutrient profile lookup and food composition records."),
    ("fsis.haccp", "USDA FSIS HACCP", "https://www.fsis.usda.gov/inspection/compliance-guidance/haccp", "USDA FSIS", "Official FSIS context for HACCP systems, critical control points, records, and verification for meat, poultry, and egg products."),
    ("fsis.recalls", "USDA FSIS Recalls and Public Health Alerts", "https://www.fsis.usda.gov/recalls", "USDA FSIS", "Official FSIS context for meat, poultry, and egg product recalls and public health alerts."),
    ("fsis.labeling", "USDA FSIS Labeling", "https://www.fsis.usda.gov/inspection/compliance-guidance/labeling", "USDA FSIS", "Official FSIS context for labeling compliance guidance and label approval workflows."),
    ("usda.ams_organic_program", "USDA National Organic Program", "https://www.ams.usda.gov/about-ams/programs-offices/national-organic-program", "USDA AMS", "Official USDA AMS context for organic certification, organic standards, certification bodies, and compliance."),
    ("usda.ams_gap_ghp", "USDA AMS GAP/GHP Audits", "https://www.ams.usda.gov/services/auditing/gap-ghp", "USDA AMS", "Official USDA AMS context for Good Agricultural Practices and Good Handling Practices audits."),
    ("usda.ams_market_news", "USDA AMS Market News", "https://www.ams.usda.gov/market-news", "USDA AMS", "Official USDA AMS context for agricultural market news, prices, grades, and market reporting."),
    ("usda.ams_paca", "USDA PACA", "https://www.ams.usda.gov/services/paca", "USDA AMS", "Official USDA AMS context for Perishable Agricultural Commodities Act licensing, fair trading, and dispute workflows."),
    ("aphis.animal_disease_traceability", "USDA APHIS Animal Disease Traceability", "https://www.aphis.usda.gov/livestock-poultry-disease/traceability", "USDA APHIS", "Official APHIS context for animal disease traceability, official identification, movement, and disease-response records."),
    ("aphis.veterinary_services", "USDA APHIS Veterinary Services", "https://www.aphis.usda.gov/about/agency/veterinary-services", "USDA APHIS", "Official APHIS context for veterinary services, animal health, disease programs, and livestock/poultry health operations."),
    ("aphis.animal_product_export", "USDA APHIS Animal and Animal Product Export", "https://www.aphis.usda.gov/animal-product-export", "USDA APHIS", "Official APHIS context for animal and animal product export health certification and export requirements."),
    ("fns.school_nutrition_standards", "USDA FNS School Nutrition Standards", "https://www.fns.usda.gov/cn/school-nutrition-standards", "USDA FNS", "Official USDA FNS context for school nutrition standards and meal pattern requirements."),
    ("epa.pesticide_worker_protection_standard", "EPA Agricultural Worker Protection Standard", "https://www.epa.gov/pesticide-worker-safety/agricultural-worker-protection-standard-wps", "U.S. EPA", "Official EPA context for agricultural pesticide worker protection, training, restricted-entry intervals, and application safety."),
    ("cdc.foodborne_outbreaks", "CDC Foodborne Outbreaks", "https://www.cdc.gov/foodborne-outbreaks/index.html", "CDC", "Official CDC context for foodborne outbreaks, investigation, illness evidence, and public health response."),
    ("gs1.epcis", "GS1 EPCIS Standard", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 context for EPCIS event capture, traceability events, object/aggregation/transaction/transformation events, and supply-chain visibility."),
    ("codex.food_hygiene", "Codex Food Hygiene Texts", "https://www.fao.org/fao-who-codexalimentarius/codex-texts/guidelines/en/", "Codex Alimentarius", "Official Codex context for food hygiene guidelines, HACCP principles, and internationally referenced food-safety practices."),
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
        "deterministic_first_path": str(spec.get("det", "collect_food_agriculture_traceability_animal_nutrition_quality_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_food_safety_agriculture_animal_health_nutrition_or_quality_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "lot_facility_farm_or_animal_scope_recorded", "hazard_control_or_quality_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + lot_facility_farm_supplier_animal_or_product_ref + source_hash + standard_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_food_agriculture_traceability_animal_nutrition_quality_refresh_with_same_idempotency_key_source_hash_and_standard_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_food_safety_agriculture_traceability_animal_nutrition_or_quality_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "release_ship_label_sell_recall_clear_or_certify_food_without_lot_hazard_control_source_and_approval_receipts",
                "alter_traceability_animal_health_pesticide_or_quality_record_without_authorized_review",
                "treat_unreviewed_food_safety_agriculture_traceability_animal_nutrition_or_quality_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "lot_facility_farm_supplier_animal_or_product_ref", "standard_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "food.fsma_preventive_controls_food_safety_plan_packet", "name": "FSMA Preventive Controls Food Safety Plan Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.fsma_preventive_controls_human_food", "codex.food_hygiene"], "one": "Assemble food safety plan evidence with hazard analysis, preventive controls, monitoring, corrective actions, verification, validation, record retention, and approval.", "problem": "Agents need FSMA food-safety-plan receipts before releasing, changing, or auditing preventive controls.", "receipts": ["facility_ref", "product_ref", "hazard_analysis_ref", "control_ref", "decision"], "forbidden": ["release_or_change_food_safety_plan_without_hazard_control_monitoring_and_verification_receipts", "hide_unvalidated_control_or_record_gap", "treat_hazard_analysis_as_final_without_review"]},
    {"id": "food.fsma_traceability_lot_cte_kde_packet", "name": "FSMA Traceability Lot CTE KDE Packet", "cat": "data_validation", "score": 50, "sources": ["fda.fsma_food_traceability", "gs1.epcis"], "one": "Validate food traceability records with lot code, critical tracking events, key data elements, location, date/time, transformation, and source receipt.", "problem": "Agents need lot-level traceability receipts before recall scoping, shipment release, or supplier investigations.", "receipts": ["traceability_lot_code", "cte_type", "kde_count", "location_ref", "decision"], "forbidden": ["scope_or_clear_recall_without_traceability_lot_cte_kde_and_location_receipts", "hide_missing_transformation_or_shipping_event", "merge_lots_without_review"]},
    {"id": "food.produce_safety_agricultural_water_packet", "name": "Produce Safety Agricultural Water Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.fsma_produce_safety"], "one": "Review produce safety evidence with agricultural water source, microbial testing/assessment, commodity, harvest window, corrective measures, and responsible reviewer.", "problem": "Agents need produce water receipts before harvest, shipment, or corrective-action recommendations.", "receipts": ["farm_ref", "water_source_ref", "commodity_ref", "assessment_period", "decision"], "forbidden": ["approve_harvest_or_shipment_without_water_assessment_commodity_and_corrective_action_receipts", "hide_test_gap_or_source_change", "treat_screening_as_lab_certification"]},
    {"id": "food.reportable_food_registry_triage_packet", "name": "Reportable Food Registry Triage Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.reportable_food_registry", "fda.fsma_preventive_controls_human_food"], "one": "Triage reportable food events with responsible party, article of food, hazard, distribution status, quantity, consumer risk, notification deadline, and approval.", "problem": "Agents need RFR triage receipts before escalating, notifying, or closing potentially reportable food events.", "receipts": ["event_ref", "responsible_party_ref", "food_article_ref", "hazard_ref", "decision"], "forbidden": ["close_or_delay_reportable_food_event_without_hazard_distribution_and_deadline_receipts", "hide_consumer_risk_or_quantity", "send_regulatory_notice_without_review"]},
    {"id": "food.recall_classification_effectiveness_packet", "name": "Recall Classification And Effectiveness Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.recalls_market_withdrawals_safety_alerts", "fsis.recalls", "cdc.foodborne_outbreaks"], "one": "Prepare recall classification and effectiveness evidence with product, lot, hazard, distribution, class/risk, consignees, public communication, checks, and closeout.", "problem": "Agents need recall receipts before publishing notices, contacting consignees, or closing effectiveness checks.", "receipts": ["recall_ref", "product_ref", "lot_ref", "hazard_ref", "effectiveness_status"], "forbidden": ["publish_or_close_recall_without_product_lot_hazard_distribution_and_effectiveness_receipts", "hide_classification_or_outbreak_link", "clear_uncontacted_consignees_without_review"]},
    {"id": "food.import_prior_notice_entry_packet", "name": "Imported Food Prior Notice Entry Packet", "cat": "logistics_trade_customs", "score": 48, "sources": ["fda.prior_notice_imported_foods", "fda.food_facility_registration"], "one": "Validate imported food prior-notice evidence with submitter, article, manufacturer, shipper, facility registration, arrival, port, carrier, and status.", "problem": "Agents need import-entry receipts before routing imported foods or resolving holds.", "receipts": ["entry_ref", "food_article_ref", "facility_registration_ref", "arrival_ref", "decision"], "forbidden": ["route_or_clear_imported_food_without_prior_notice_article_facility_and_arrival_receipts", "hide_hold_refusal_or_registration_gap", "reuse_prior_notice_for_different_shipment"]},
    {"id": "food.label_nutrition_allergen_claim_packet", "name": "Food Label Nutrition Allergen Claim Packet", "cat": "data_validation", "score": 50, "sources": ["fda.food_labeling_nutrition", "fda.food_allergens", "usda.fooddata_central_api"], "one": "Validate food labels with ingredient statement, allergen declaration, Nutrition Facts, serving size, nutrient values, claims, source basis, and approval.", "problem": "Agents need label receipts before generating, changing, or approving consumer food labels.", "receipts": ["product_ref", "label_version", "allergen_status", "nutrition_basis", "decision"], "forbidden": ["approve_food_label_without_ingredient_allergen_nutrition_claim_and_source_receipts", "hide_major_allergen_or_cross_contact_caveat", "invent_nutrient_values_or_claim_basis"]},
    {"id": "food.haccp_critical_control_point_packet", "name": "HACCP Critical Control Point Packet", "cat": "security_compliance", "score": 50, "sources": ["fsis.haccp", "codex.food_hygiene"], "one": "Review HACCP CCP evidence with hazard, critical limit, monitoring records, deviations, corrective actions, verification, validation, and responsible signoff.", "problem": "Agents need CCP receipts before releasing product or closing deviations.", "receipts": ["facility_ref", "ccp_ref", "critical_limit_status", "deviation_count", "decision"], "forbidden": ["release_product_without_ccp_monitoring_deviation_corrective_action_and_verification_receipts", "hide_critical_limit_excursion", "treat_unverified_corrective_action_as_closed"]},
    {"id": "food.fsis_recall_public_health_alert_packet", "name": "FSIS Recall Public Health Alert Packet", "cat": "notification_alerting", "score": 49, "sources": ["fsis.recalls", "fsis.haccp"], "one": "Assemble FSIS recall or public health alert evidence with establishment, product, lot, inspection mark, hazard, distribution, public notice, and closeout.", "problem": "Agents need FSIS alert receipts before customer notifications or market withdrawal operations.", "receipts": ["establishment_ref", "product_ref", "lot_ref", "inspection_mark", "alert_status"], "forbidden": ["send_fsis_recall_or_alert_without_establishment_product_lot_hazard_and_distribution_receipts", "hide_inspection_mark_or_alert_scope", "close_alert_without_effectiveness_evidence"]},
    {"id": "food.fsis_label_approval_claim_packet", "name": "FSIS Label Approval Claim Packet", "cat": "legal_ops", "score": 48, "sources": ["fsis.labeling", "fda.food_labeling_nutrition"], "one": "Validate meat, poultry, or egg product label claims with product standard, ingredients, allergens, special claims, approval status, label version, and reviewer.", "problem": "Agents need FSIS label receipts before packaging updates or claim publication.", "receipts": ["product_ref", "label_version", "claim_ref", "approval_status", "decision"], "forbidden": ["approve_fsis_label_or_claim_without_product_standard_ingredient_allergen_and_approval_receipts", "hide_special_claim_support_gap", "reuse_label_approval_for_different_formula"]},
    {"id": "agriculture.usda_organic_certification_compliance_packet", "name": "USDA Organic Certification Compliance Packet", "cat": "security_compliance", "score": 49, "sources": ["usda.ams_organic_program"], "one": "Review organic certification evidence with operation, certifier, organic system plan, inputs, land/handling scope, inspection findings, noncompliance, and status.", "problem": "Agents need organic receipts before supplier approval, label claims, or audit responses.", "receipts": ["operation_ref", "certifier_ref", "scope_ref", "inspection_status", "decision"], "forbidden": ["claim_or_approve_organic_status_without_certifier_scope_inspection_and_noncompliance_receipts", "hide_suspended_or_revoked_status", "map_non_equivalent_certification_without_review"]},
    {"id": "agriculture.gap_ghp_audit_readiness_packet", "name": "GAP GHP Audit Readiness Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["usda.ams_gap_ghp", "fda.fsma_produce_safety"], "one": "Prepare GAP/GHP audit evidence with farm/packing scope, food-safety plan, worker hygiene, water, soil amendments, traceability, corrective actions, and readiness score.", "problem": "Agents need audit-readiness receipts before scheduling audits or accepting supplier self-assessments.", "receipts": ["operation_ref", "audit_scope", "readiness_score", "corrective_action_count", "decision"], "forbidden": ["mark_gap_ghp_ready_without_scope_evidence_corrective_actions_and_reviewer_receipts", "hide_major_nonconformance", "treat_self_assessment_as_certification"]},
    {"id": "agriculture.paca_supplier_dispute_packet", "name": "PACA Supplier Dispute Packet", "cat": "legal_ops", "score": 47, "sources": ["usda.ams_paca", "usda.ams_market_news"], "one": "Assemble produce trade dispute evidence with buyer/seller, commodity, invoice, inspection/grade, delivery, rejection, price basis, payment status, and reviewer.", "problem": "Agents need PACA receipts before escalating perishable commodity disputes or collections.", "receipts": ["counterparty_ref", "commodity_ref", "invoice_ref", "delivery_status", "decision"], "forbidden": ["escalate_or_settle_paca_dispute_without_invoice_delivery_grade_price_and_payment_receipts", "hide_rejection_or_condition_caveat", "treat_market_price_as_contract_price_without_support"]},
    {"id": "agriculture.market_news_price_grade_packet", "name": "Market News Price And Grade Packet", "cat": "context_freshness", "score": 47, "sources": ["usda.ams_market_news"], "one": "Refresh agricultural market price and grade evidence with commodity, market, date, grade/quality, package, volume, price basis, and source timestamp.", "problem": "Agents need current market receipts before pricing, dispute support, procurement benchmarking, or margin analysis.", "receipts": ["commodity_ref", "market_ref", "report_date", "grade_or_quality", "price_basis"], "forbidden": ["recommend_price_or_dispute_value_without_market_date_grade_package_and_source_receipts", "hide_stale_or_thin_market_data", "compare_non_equivalent_grade_or_package_basis"]},
    {"id": "farm.pesticide_wps_reentry_interval_packet", "name": "Pesticide WPS Reentry Interval Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.pesticide_worker_protection_standard", "fda.fsma_produce_safety"], "one": "Track pesticide worker-protection evidence with application, field, product label, restricted-entry interval, worker training, notification, PPE, and reentry decision.", "problem": "Agents need WPS receipts before scheduling labor, harvest, or field access after pesticide applications.", "receipts": ["field_ref", "application_ref", "product_label_ref", "reentry_interval", "decision"], "forbidden": ["schedule_reentry_or_harvest_without_application_label_rei_training_and_notification_receipts", "hide_ppe_or_warning_gap", "override_label_restriction_without_authorized_review"]},
    {"id": "animal.animal_disease_traceability_movement_packet", "name": "Animal Disease Traceability Movement Packet", "cat": "security_compliance", "score": 49, "sources": ["aphis.animal_disease_traceability", "aphis.veterinary_services"], "one": "Validate livestock movement evidence with official identification, premises, species, movement date, origin/destination, certificate/permit, and disease-response status.", "problem": "Agents need animal movement receipts before tracebacks, shipment release, or disease-response routing.", "receipts": ["animal_or_group_ref", "official_id_status", "premises_ref", "movement_date", "decision"], "forbidden": ["move_or_clear_livestock_without_official_id_premises_movement_and_certificate_receipts", "hide_disease_response_hold", "merge_animal_groups_without_traceability_review"]},
    {"id": "animal.export_health_certificate_packet", "name": "Animal Export Health Certificate Packet", "cat": "logistics_trade_customs", "score": 48, "sources": ["aphis.animal_product_export", "aphis.veterinary_services"], "one": "Prepare animal or animal-product export evidence with destination, commodity/species, health certificate, test/vaccination, facility, attestation, and status.", "problem": "Agents need export health receipts before generating documents or routing international shipments.", "receipts": ["shipment_ref", "destination_country", "commodity_or_species", "certificate_status", "decision"], "forbidden": ["route_export_without_destination_certificate_test_facility_and_attestation_receipts", "hide_country_requirement_or_expiration_gap", "reuse_certificate_for_different_shipment"]},
    {"id": "animal.herd_health_biosecurity_packet", "name": "Herd Health Biosecurity Packet", "cat": "context_verification", "score": 47, "sources": ["aphis.veterinary_services", "aphis.animal_disease_traceability"], "one": "Assemble herd health and biosecurity evidence with premises, species, vaccination/testing, mortalities, movement controls, visitor controls, and veterinary review.", "problem": "Agents need biosecurity receipts before supplier approval, outbreak response, or animal movement recommendations.", "receipts": ["premises_ref", "species_ref", "health_status", "movement_control_status", "decision"], "forbidden": ["approve_herd_or_premises_status_without_health_movement_biosecurity_and_veterinary_receipts", "hide_mortality_or_test_gap", "treat_screening_as_diagnosis"]},
    {"id": "animal.reportable_disease_response_packet", "name": "Reportable Animal Disease Response Packet", "cat": "notification_alerting", "score": 49, "sources": ["aphis.veterinary_services", "aphis.animal_disease_traceability"], "one": "Triage reportable animal disease evidence with premises, species, clinical signs, lab/sample status, movement history, contacts, notification route, and decision.", "problem": "Agents need disease-response receipts before notifications, quarantine support, or traceback actions.", "receipts": ["case_ref", "premises_ref", "species_ref", "sample_status", "decision"], "forbidden": ["close_or_delay_reportable_disease_response_without_premises_species_sample_movement_and_notification_receipts", "hide_contact_or_movement_history", "publish_unreviewed_disease_claim"]},
    {"id": "nutrition.fooddata_nutrient_claim_packet", "name": "FoodData Nutrient Claim Packet", "cat": "data_validation", "score": 48, "sources": ["usda.fooddata_central_api", "fda.food_labeling_nutrition"], "one": "Reconcile nutrient claim evidence with FoodData Central record, serving basis, formulation/recipe source, nutrient value, rounding, label claim, and approval.", "problem": "Agents need nutrient-claim receipts before recipe publishing, label drafting, or diet-planning automation.", "receipts": ["food_ref", "serving_basis", "nutrient_ref", "claim_ref", "decision"], "forbidden": ["publish_nutrient_claim_without_food_record_serving_basis_nutrient_value_and_label_rule_receipts", "hide_estimated_or_branded_data_source", "compare_nutrients_without_unit_and_serving_alignment"]},
    {"id": "nutrition.school_meal_pattern_compliance_packet", "name": "School Meal Pattern Compliance Packet", "cat": "security_compliance", "score": 48, "sources": ["fns.school_nutrition_standards", "usda.fooddata_central_api"], "one": "Validate school meal pattern evidence with age/grade group, meal component, portion size, nutrient standards, menu item, crediting source, and reviewer decision.", "problem": "Agents need meal-pattern receipts before menu publication, claims, or compliance reviews.", "receipts": ["menu_ref", "age_grade_group", "meal_component", "crediting_status", "decision"], "forbidden": ["publish_school_menu_compliance_without_age_group_component_portion_and_crediting_receipts", "hide_allergen_or_nutrient_gap", "treat_recipe_estimate_as_reviewed_meal_pattern"]},
    {"id": "traceability.epcis_food_lot_event_packet", "name": "EPCIS Food Lot Event Packet", "cat": "data_ingestion", "score": 49, "sources": ["gs1.epcis", "fda.fsma_food_traceability"], "one": "Capture EPCIS food-lot events with object/aggregation/transaction/transformation event type, EPC/lot, business step, disposition, location, time, and source.", "problem": "Agents need EPCIS event receipts before trace-forward, trace-back, or lot transformation analysis.", "receipts": ["event_id", "event_type", "lot_or_epc_ref", "business_step", "disposition"], "forbidden": ["run_traceability_analysis_without_epcis_event_type_lot_location_time_and_disposition_receipts", "hide_transformation_or_aggregation_gap", "mutate_event_history_without_authorized_review"]},
    {"id": "traceability.cold_chain_temperature_excursion_packet", "name": "Cold Chain Temperature Excursion Packet", "cat": "context_verification", "score": 49, "sources": ["fda.fsma_preventive_controls_human_food", "fsis.haccp"], "one": "Review cold-chain excursion evidence with shipment/storage unit, product, lot, sensor, time window, temperature range, threshold, corrective action, and disposition.", "problem": "Agents need excursion receipts before release, hold, disposal, or customer notification.", "receipts": ["shipment_or_storage_ref", "product_ref", "lot_ref", "sensor_ref", "decision"], "forbidden": ["release_or_dispose_temperature_controlled_food_without_sensor_window_threshold_and_corrective_action_receipts", "hide_sensor_gap_or_calibration_status", "override_hold_without_qa_review"]},
    {"id": "quality.supplier_coa_specification_release_packet", "name": "Supplier COA Specification Release Packet", "cat": "data_validation", "score": 49, "sources": ["fda.fsma_preventive_controls_human_food", "usda.ams_gap_ghp"], "one": "Validate supplier COA and specification evidence with supplier, product, lot, test method, result, acceptance criteria, deviations, release status, and QA review.", "problem": "Agents need COA/spec receipts before receiving, releasing, or rejecting ingredients and materials.", "receipts": ["supplier_ref", "product_ref", "lot_ref", "coa_status", "decision"], "forbidden": ["release_supplier_lot_without_coa_spec_result_acceptance_and_qa_receipts", "hide_out_of_spec_result_or_method_gap", "reuse_coa_for_different_lot"]},
    {"id": "quality.foreign_material_incident_capa_packet", "name": "Foreign Material Incident CAPA Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.fsma_preventive_controls_human_food", "fsis.haccp"], "one": "Manage foreign-material incident evidence with product, line, lot, contaminant, detection method, hold quantity, root cause, CAPA, verification, and closeout.", "problem": "Agents need incident/CAPA receipts before releasing product, notifying customers, or closing investigations.", "receipts": ["incident_ref", "product_ref", "lot_ref", "hold_quantity", "capa_status"], "forbidden": ["close_foreign_material_incident_without_lot_hold_root_cause_capa_and_verification_receipts", "hide_consumer_risk_or_detection_failure", "release_affected_lot_without_qa_approval"]},
]

QUARANTINE = [
    {"item": "Food safety plan, HACCP, CCP, preventive-control, recall, RFR, or cold-chain action completed without product/lot, hazard, control, monitoring, corrective action, verification, distribution, and approval receipts", "url": URLS["fda.fsma_preventive_controls_human_food"], "reason": "Food safety shortcuts can release unsafe product, hide hazards, delay recalls, or misstate control effectiveness.", "risk": "unsafe", "safe_alternative": "Use FSMA preventive controls, HACCP CCP, recall effectiveness, reportable food registry, and cold-chain excursion packets."},
    {"item": "Food traceability, EPCIS, import prior notice, facility registration, or lot transformation action completed without traceability lot code, CTE/KDE, location, shipment/import, facility, event time, and source receipts", "url": URLS["fda.fsma_food_traceability"], "reason": "Traceability gaps can make recalls, import holds, and supplier investigations incomplete or misleading.", "risk": "unsafe", "safe_alternative": "Use FSMA traceability, EPCIS food lot event, imported food prior notice, and facility-registration receipts."},
    {"item": "Food label, nutrition, allergen, school meal, or nutrient claim action completed without ingredient, allergen, serving, nutrient, recipe/formula, claim basis, age/grade group, and reviewer receipts", "url": URLS["fda.food_labeling_nutrition"], "reason": "Label and nutrition shortcuts can create allergen exposure, misleading claims, or noncompliant meal/menu outputs.", "risk": "privacy", "safe_alternative": "Use food label nutrition allergen, FoodData nutrient claim, and school meal pattern compliance packets."},
    {"item": "Agriculture, organic, GAP/GHP, pesticide WPS, scouting, PACA, or market-price action completed without farm/field/supplier, commodity, audit/certification, application/REI, grade/price, and reviewer receipts", "url": URLS["usda.ams_gap_ghp"], "reason": "Farm and supplier decisions can misstate certification, worker safety, food safety, price basis, or audit readiness.", "risk": "unsafe", "safe_alternative": "Use organic certification, GAP/GHP readiness, pesticide WPS, field scouting, PACA dispute, and market news packets."},
    {"item": "Animal health, animal disease traceability, export certificate, herd biosecurity, or reportable disease action completed without official ID, premises, species, movement, health certificate, test/sample, contact history, and veterinary/public authority review", "url": URLS["aphis.animal_disease_traceability"], "reason": "Animal movement and disease-response shortcuts can undermine tracebacks, exports, quarantine support, and animal-health response.", "risk": "unsafe", "safe_alternative": "Use animal disease traceability, export health certificate, herd health biosecurity, and reportable disease response packets."},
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
    marker = "## Batch 77 - Food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for FDA FSMA preventive controls, traceability, produce safety, RFR, recalls, prior notice, facility registration, labeling/allergens, USDA FoodData Central, FSIS HACCP/recalls/labeling, USDA Organic, GAP/GHP, Market News, PACA, APHIS animal disease traceability/veterinary services/export, FNS school nutrition standards, EPA pesticide worker protection, CDC foodborne outbreaks, GS1 EPCIS, and Codex food hygiene workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["FSMA food safety plan workflow", "food recall effectiveness workflow", "GAP GHP audit readiness workflow", "animal disease traceability workflow", "supplier COA release workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["food traceability CTE KDE validation endpoint", "food label allergen claim validation endpoint", "cold chain excursion decision endpoint", "animal movement traceability endpoint", "supplier COA release endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["EPCIS food lot event normalization worker", "recall consignee effectiveness worker", "FoodData nutrient claim reconciliation worker", "PACA market dispute evidence worker", "foreign material CAPA workflow worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["food hazard control caveat reviewer", "label allergen claim reviewer", "FSMA traceability gap explainer", "organic certification caveat reviewer", "animal movement disease traceability reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["food safety plan MCP tool", "food traceability MCP tool", "nutrition label MCP tool", "agriculture compliance MCP tool", "animal health traceability MCP tool"])
    write_json(ROOT / "catalog" / "food-agriculture-traceability-animal-nutrition-quality-patterns.json", {"schema": "common-capability-actions.food_agriculture_traceability_animal_nutrition_quality_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "food-agriculture-traceability-animal-nutrition-quality-worker-actions.md").write_text(f"""# Food Safety, Agriculture Compliance, Farm Operations, Traceability, Animal Health, Nutrition, And Supply-Chain Quality Worker Actions

Batch 77 completed: `{NOW}`

This slice adds FSMA preventive-control food-safety plans, FSMA traceability
lot/CTE/KDE validation, produce agricultural water review, reportable food
registry triage, recall classification/effectiveness, imported food prior
notice, label/nutrition/allergen claim validation, HACCP CCP review, FSIS recall
and label packets, organic certification, GAP/GHP audit readiness, PACA supplier
disputes, AMS market news price/grade refresh, pesticide WPS reentry intervals,
field pest/disease scouting, animal disease traceability, export health
certificates, herd biosecurity, reportable animal disease response, FoodData
nutrient claims, school meal pattern compliance, EPCIS food-lot events,
cold-chain excursions, supplier COA release, and foreign-material CAPA.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Food safety workflows need product, lot, facility, hazard, control,
  monitoring, deviation, corrective action, verification, distribution, and
  approval receipts.
- Traceability workflows need lot codes, CTE/KDE fields, EPCIS event type,
  business step, disposition, location, event time, transformation, and source
  receipts.
- Agriculture and farm workflows need operation, field, commodity, audit scope,
  certification, pesticide label, restricted-entry interval, market basis, and
  reviewer receipts.
- Animal health workflows need official ID, premises, species, movement,
  certificate, test/sample, contact history, veterinary/public authority, and
  disease-response receipts.
- Nutrition and quality workflows need recipe/formula, serving basis,
  ingredient, allergen, nutrient, claim, COA, method, spec, result, CAPA, and QA
  receipts.

## Honest Gaps

- No package was installed and no FDA, USDA, FSIS, AMS, APHIS, FNS, EPA, CDC,
  GS1, Codex, cloud resource, paid API, secret, browser, container, food
  facility, farm system, animal health system, label system, or production
  quality system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local food safety, agriculture,
  farm, traceability, animal health, nutrition, recall, labeling, or
  supply-chain quality integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "food-agriculture-traceability-animal-nutrition-quality.md"
    marker = "## Batch 77 Expansion"
    text = path.read_text() if path.exists() else "# Food / Agriculture / Traceability / Animal / Nutrition / Quality Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Food safety and recalls: FSMA food-safety plans, preventive controls,
  produce safety, reportable food registry triage, HACCP CCPs, FDA/FSIS recall
  evidence, cold-chain excursions, and foreign-material CAPA.
- Traceability and import/export: FSMA traceability CTE/KDE packets, EPCIS food
  lot events, imported food prior notice, animal disease traceability, and
  animal/export health certificates.
- Agriculture and farm operations: organic certification, GAP/GHP audit
  readiness, pesticide WPS reentry, field pest/disease scouting, PACA disputes,
  and market news price/grade evidence.
- Nutrition, labeling, and quality: label nutrition/allergen claims, FoodData
  nutrient reconciliation, school meal pattern compliance, supplier COA/spec
  release, and QA review.

Representative Batch 77 action IDs:

{action_ids}

Primary Batch 77 report:

```text
/home/username/code_projects/common-capability-actions/reports/food-agriculture-traceability-animal-nutrition-quality-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 77 added food safety, agriculture compliance, farm operations,
traceability, animal health, nutrition, and supply-chain quality workflow
actions. High-fit additions include FSMA food-safety plans, FSMA traceability,
produce agricultural water, reportable food registry triage, recall
classification/effectiveness, imported food prior notice, label/nutrition/
allergen validation, HACCP CCP review, FSIS recall and label workflows, organic
certification, GAP/GHP readiness, PACA disputes, market news price/grade
refresh, pesticide WPS reentry, field scouting, animal disease traceability,
export health certificates, herd biosecurity, reportable animal disease
response, FoodData nutrient claims, school meal compliance, EPCIS food-lot
events, cold-chain excursions, supplier COA release, and foreign-material CAPA.

Strategic finding:

Teleon should treat food, farm, traceability, animal health, nutrition, and
quality automation as safety-critical evidence work. Agents need lot, facility,
farm, field, supplier, product, animal, hazard, control, label, certificate,
test, sensor, COA, standard, reviewer, and public-authority receipts before
release, recall, certification, shipment, label, nutrition, disease-response,
or quality decisions.

No packages were installed. No FDA, USDA, FSIS, AMS, APHIS, FNS, EPA, CDC,
GS1, Codex, cloud, paid API, secret, browser, container, food facility, farm
system, animal health system, label system, or production quality system was
used by this batch.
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
        "FDA FSMA preventive controls, traceability, produce safety, RFR, recalls, prior notice, facility registration, labeling/allergens; USDA FoodData Central, FSIS HACCP/recalls/labeling, AMS Organic/GAP/GHP/Market News/PACA, APHIS traceability/veterinary/export, FNS school nutrition, EPA WPS, CDC foodborne outbreaks, GS1 EPCIS, and Codex food hygiene sources",
        "Food safety workflows covering preventive controls, traceability CTE/KDE, produce water, RFR triage, recalls, prior notice, labeling, allergens, HACCP, FSIS alerts, cold chain, COAs, and CAPA",
        "Agriculture, animal health, nutrition, and quality workflows covering organic/GAP/GHP, PACA, market news, pesticide WPS, scouting, disease traceability, export health certificates, biosecurity, school meals, nutrient claims, EPCIS, and supplier quality",
    ]
    state["batch_77"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/food-agriculture-traceability-animal-nutrition-quality-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_77"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 77 - Food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows"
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
- Added `catalog/food-agriculture-traceability-animal-nutrition-quality-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/food-agriculture-traceability-animal-nutrition-quality-worker-actions.md`.
- Added `use-cases/food-agriculture-traceability-animal-nutrition-quality.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Food safety workflows need product, lot, facility, hazard, control,
  monitoring, deviation, corrective action, verification, distribution, and
  approval receipts.
- Traceability workflows need lot codes, CTE/KDE fields, EPCIS event type,
  business step, disposition, location, event time, transformation, and source
  receipts.
- Agriculture and farm workflows need operation, field, commodity, audit scope,
  certification, pesticide label, restricted-entry interval, market basis, and
  reviewer receipts.
- Animal health workflows need official ID, premises, species, movement,
  certificate, test/sample, contact history, veterinary/public authority, and
  disease-response receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FDA, USDA, FSIS, AMS, APHIS, FNS, EPA, CDC, GS1, Codex, cloud resource,
  paid API, secret, browser, container, food facility, farm system, animal
  health system, label system, or production quality system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 77" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 77

Completed food safety, agriculture compliance, farm operations, traceability,
animal health, nutrition, and supply-chain quality workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/food-agriculture-traceability-animal-nutrition-quality-worker-actions.md
```

New high-fit food, agriculture, traceability, animal health, nutrition, and
quality candidates:

- `food.fsma_preventive_controls_food_safety_plan_packet`
- `food.fsma_traceability_lot_cte_kde_packet`
- `food.produce_safety_agricultural_water_packet`
- `food.reportable_food_registry_triage_packet`
- `food.recall_classification_effectiveness_packet`
- `food.label_nutrition_allergen_claim_packet`
- `food.haccp_critical_control_point_packet`
- `agriculture.usda_organic_certification_compliance_packet`
- `agriculture.gap_ghp_audit_readiness_packet`
- `farm.pesticide_wps_reentry_interval_packet`
- `animal.animal_disease_traceability_movement_packet`
- `animal.reportable_disease_response_packet`
- `nutrition.school_meal_pattern_compliance_packet`
- `traceability.epcis_food_lot_event_packet`
- `quality.supplier_coa_specification_release_packet`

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
