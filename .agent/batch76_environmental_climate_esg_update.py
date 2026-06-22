#!/usr/bin/env python3
"""Append Batch 76 environmental, climate, carbon, water, waste, and ESG actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:59:12Z"
BATCH = 76
SLICE = "environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows"
NEXT_SLICE = "food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows"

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
    ("ghg.corporate_standard", "GHG Protocol Corporate Standard", "https://ghgprotocol.org/corporate-standard", "GHG Protocol", "Official GHG Protocol context for corporate greenhouse gas inventories, organizational boundaries, operational boundaries, and scope 1/scope 2 emissions accounting."),
    ("ghg.scope2_guidance", "GHG Protocol Scope 2 Guidance", "https://ghgprotocol.org/scope-2-guidance", "GHG Protocol", "Official GHG Protocol context for scope 2 location-based and market-based accounting, contractual instruments, quality criteria, and electricity emissions reporting."),
    ("ghg.scope3_standard", "GHG Protocol Scope 3 Standard", "https://ghgprotocol.org/standards/scope-3-standard", "GHG Protocol", "Official GHG Protocol context for scope 3 categories, value-chain activity data, supplier evidence, emission factors, and reporting boundaries."),
    ("epa.ghgrp", "EPA Greenhouse Gas Reporting Program", "https://www.epa.gov/ghgreporting", "U.S. EPA", "Official EPA context for Greenhouse Gas Reporting Program requirements and facility greenhouse gas reporting."),
    ("epa.flight", "EPA FLIGHT GHGRP Facility Data", "https://ghgdata.epa.gov/ghgp/main.do", "U.S. EPA", "Official EPA FLIGHT context for facility-level greenhouse gas data and GHGRP public evidence."),
    ("epa.egrid", "EPA eGRID", "https://www.epa.gov/egrid", "U.S. EPA", "Official EPA context for Emissions & Generation Resource Integrated Database grid emissions factors."),
    ("epa.warm", "EPA Waste Reduction Model", "https://www.epa.gov/warm", "U.S. EPA", "Official EPA WARM context for waste material management, diversion, recycling, composting, landfilling, and GHG impact estimates."),
    ("epa.tri", "EPA Toxics Release Inventory", "https://www.epa.gov/toxics-release-inventory-tri-program", "U.S. EPA", "Official EPA context for TRI toxic chemical release and waste management information."),
    ("epa.rcrainfo", "EPA RCRAInfo", "https://www.epa.gov/enviro/rcrainfo", "U.S. EPA", "Official EPA context for RCRA hazardous waste handler, permit, corrective action, and manifest-related data."),
    ("epa.echo", "EPA Enforcement and Compliance History Online", "https://echo.epa.gov/", "U.S. EPA", "Official EPA context for enforcement and compliance history across regulated facilities."),
    ("epa.envirofacts", "EPA Envirofacts", "https://www.epa.gov/enviro", "U.S. EPA", "Official EPA context for integrated environmental information and facility/program data access."),
    ("usgs.waterdata", "USGS Water Data", "https://waterdata.usgs.gov/", "USGS", "Official USGS context for water data, streamgage observations, groundwater, water quality, and site evidence."),
    ("waterquality.data_portal", "Water Quality Portal", "https://www.waterqualitydata.us/", "Water Quality Portal", "Official Water Quality Portal context for water-quality monitoring data from USGS, EPA, and other partners."),
    ("epa.sdwis", "EPA SDWIS Federal Reporting", "https://www.epa.gov/ground-water-and-drinking-water/safe-drinking-water-information-system-sdwis-federal-reporting", "U.S. EPA", "Official EPA context for Safe Drinking Water Information System federal reporting and public water system compliance data."),
    ("energystar.portfolio_manager", "ENERGY STAR Portfolio Manager", "https://portfoliomanager.energystar.gov/pm/", "ENERGY STAR", "Official ENERGY STAR context for building energy, water, waste, and emissions benchmarking workflows."),
    ("ifrs.s1", "IFRS S1 General Requirements", "https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s1-general-requirements/", "IFRS Foundation", "Official ISSB context for general sustainability-related financial disclosure requirements."),
    ("ifrs.s2", "IFRS S2 Climate-related Disclosures", "https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s2-climate-related-disclosures/", "IFRS Foundation", "Official ISSB context for climate-related disclosure requirements, governance, strategy, risk management, metrics, and targets."),
    ("gri.standards", "GRI Standards", "https://www.globalreporting.org/standards/", "Global Reporting Initiative", "Official GRI context for sustainability reporting standards, topic standards, materiality, and impact reporting."),
    ("efrag.esrs", "EFRAG ESRS", "https://www.efrag.org/en/sustainability-reporting/esrs", "EFRAG", "Official EFRAG context for European Sustainability Reporting Standards under CSRD reporting."),
    ("tcfd.recommendations", "TCFD Recommendations", "https://www.fsb-tcfd.org/recommendations/", "Financial Stability Board TCFD", "Official TCFD context for climate-related financial disclosure recommendations around governance, strategy, risk management, metrics, and targets."),
    ("sbti.standards", "SBTi Standards", "https://sciencebasedtargets.org/standards", "Science Based Targets initiative", "Official SBTi context for science-based target standards and target-setting guidance."),
    ("pcaf.standard", "PCAF Global GHG Accounting and Reporting Standard", "https://carbonaccountingfinancials.com/standard", "PCAF", "Official PCAF context for financed emissions accounting and reporting for financial institutions."),
    ("fema.nri", "FEMA National Risk Index", "https://hazards.fema.gov/nri/", "FEMA", "Official FEMA context for natural hazard risk, expected annual loss, social vulnerability, and community resilience."),
    ("noaa.cdo", "NOAA Climate Data Online", "https://www.ncei.noaa.gov/cdo-web/", "NOAA NCEI", "Official NOAA context for climate data search and access, observations, stations, and climate evidence."),
    ("epa.ejscreen", "EPA EJScreen", "https://www.epa.gov/ejscreen", "U.S. EPA", "Official EPA context for environmental justice screening, demographic indicators, and environmental indicators."),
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
        "deterministic_first_path": str(spec.get("det", "collect_environmental_climate_carbon_water_waste_esg_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_environmental_climate_carbon_water_waste_or_esg_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "entity_asset_facility_or_period_scope_recorded", "methodology_and_approval_status_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + entity_facility_asset_or_reporting_period + source_hash + methodology_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_environmental_climate_carbon_water_waste_esg_refresh_with_same_idempotency_key_source_hash_and_methodology_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_environmental_climate_carbon_water_waste_or_esg_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "publish_carbon_esg_environmental_or_climate_claim_without_boundary_method_factor_source_and_approval_receipts",
                "alter_disclosure_permit_manifest_water_or_waste_record_without_authorized_review",
                "treat_unreviewed_environmental_climate_esg_or_carbon_output_as_assured_or_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "entity_facility_asset_or_reporting_period", "methodology_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "carbon.ghg_inventory_boundary_packet", "name": "GHG Inventory Boundary Packet", "cat": "security_compliance", "score": 50, "sources": ["ghg.corporate_standard", "epa.ghgrp"], "one": "Assemble corporate GHG inventory boundaries with entities, facilities, scope 1/scope 2 categories, consolidation approach, period, exclusions, and approval.", "problem": "Agents need inventory-boundary receipts before reporting corporate emissions or comparing periods.", "receipts": ["entity_ref", "reporting_period", "consolidation_approach", "scope_status", "decision"], "forbidden": ["publish_ghg_inventory_without_boundary_scope_period_and_exclusion_receipts", "hide_organizational_boundary_change", "treat_estimate_as_assured_emissions"]},
    {"id": "carbon.scope2_market_location_reconciliation_packet", "name": "Scope 2 Market Location Reconciliation Packet", "cat": "data_validation", "score": 50, "sources": ["ghg.scope2_guidance", "epa.egrid"], "one": "Reconcile scope 2 location-based and market-based electricity emissions with meter data, grid factors, contractual instruments, vintage, quality criteria, and reviewer decision.", "problem": "Agents need scope 2 reconciliation receipts before publishing market-based or location-based claims.", "receipts": ["facility_ref", "reporting_period", "meter_kwh", "factor_source", "instrument_status"], "forbidden": ["claim_market_based_scope2_without_contractual_instrument_quality_receipts", "mix_location_and_market_basis_without_label", "reuse_outdated_grid_factor_without_caveat"]},
    {"id": "carbon.scope3_supplier_activity_data_packet", "name": "Scope 3 Supplier Activity Data Packet", "cat": "data_ingestion", "score": 49, "sources": ["ghg.scope3_standard", "ghg.corporate_standard"], "one": "Collect scope 3 supplier activity data with category, supplier, quantity, spend/activity basis, emission factor, allocation method, data quality, and assurance flag.", "problem": "Agents need supplier activity receipts before estimating or comparing value-chain emissions.", "receipts": ["supplier_ref", "scope3_category", "activity_quantity", "factor_source", "quality_score"], "forbidden": ["publish_supplier_scope3_estimate_without_category_activity_factor_and_quality_receipts", "hide_spend_based_or_estimated_basis", "double_count_value_chain_category"]},
    {"id": "carbon.financed_emissions_pcaf_packet", "name": "Financed Emissions PCAF Packet", "cat": "finance_accounting", "score": 49, "sources": ["pcaf.standard", "ghg.scope3_standard"], "one": "Prepare financed-emissions evidence with asset class, exposure, attribution factor, borrower/emissions source, data-quality score, reporting period, and review.", "problem": "Agents need PCAF receipts before reporting portfolio financed emissions or climate-finance metrics.", "receipts": ["portfolio_ref", "asset_class", "exposure_amount", "attribution_factor", "quality_score"], "forbidden": ["publish_financed_emissions_without_asset_class_attribution_and_data_quality_receipts", "hide_borrower_emissions_source_gap", "mix_portfolio_dates_or_currencies_without_caveat"]},
    {"id": "carbon.offset_rec_retirement_claim_packet", "name": "Offset And REC Retirement Claim Packet", "cat": "human_approval_review", "score": 48, "sources": ["ghg.scope2_guidance", "ghg.corporate_standard"], "one": "Review offset, REC, and EAC claims with registry, serial number, vintage, retirement/cancellation, ownership, geography, claim type, and approver.", "problem": "Agents need retirement and ownership receipts before making carbon-neutral, renewable, or market-based electricity claims.", "receipts": ["instrument_ref", "registry_ref", "serial_or_batch_id", "vintage", "retirement_status"], "forbidden": ["claim_offset_rec_or_eac_without_retirement_ownership_and_vintage_receipts", "double_claim_instrument", "use_instrument_outside_claim_scope_without_review"]},
    {"id": "climate.physical_risk_asset_screening_packet", "name": "Physical Climate Risk Asset Screening Packet", "cat": "context_verification", "score": 49, "sources": ["fema.nri", "noaa.cdo", "tcfd.recommendations"], "one": "Screen assets for physical climate hazards with geocode, hazard source, historical climate evidence, time horizon, vulnerability, uncertainty, and reviewer decision.", "problem": "Agents need hazard-source receipts before prioritizing adaptation, resilience, insurance, or site decisions.", "receipts": ["asset_ref", "geocode_precision", "hazard_type", "time_horizon", "decision"], "forbidden": ["rank_asset_climate_risk_without_geocode_hazard_source_and_time_horizon_receipts", "hide_uncertainty_or_data_resolution", "treat_screening_as_engineering_design"]},
    {"id": "climate.transition_risk_scenario_packet", "name": "Transition Risk Scenario Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["tcfd.recommendations", "ifrs.s2", "sbti.standards"], "one": "Build transition-risk scenario evidence with business unit, pathway, policy/market assumptions, emissions trajectory, target alignment, sensitivity, and decision.", "problem": "Agents need scenario receipts before strategy, target, impairment, or portfolio transition-risk conclusions.", "receipts": ["entity_ref", "scenario_ref", "time_horizon", "assumption_set", "decision"], "forbidden": ["publish_transition_risk_conclusion_without_scenario_assumption_and_sensitivity_receipts", "hide_target_alignment_gap", "treat_scenario_as_forecast"]},
    {"id": "sustainability.issb_ifrs_s2_disclosure_packet", "name": "ISSB IFRS S2 Disclosure Packet", "cat": "security_compliance", "score": 50, "sources": ["ifrs.s1", "ifrs.s2", "tcfd.recommendations"], "one": "Prepare IFRS S2 disclosure evidence with governance, strategy, risk management, metrics, targets, climate risk/opportunity, period, and approval.", "problem": "Agents need ISSB disclosure receipts before drafting or publishing climate-related financial disclosures.", "receipts": ["entity_ref", "reporting_period", "disclosure_topic", "metric_or_target_ref", "decision"], "forbidden": ["publish_ifrs_s2_disclosure_without_governance_strategy_risk_metric_and_target_receipts", "hide_material_climate_risk_gap", "claim_assurance_without_assurance_receipt"]},
    {"id": "sustainability.gri_topic_materiality_packet", "name": "GRI Topic Materiality Packet", "cat": "human_approval_review", "score": 48, "sources": ["gri.standards"], "one": "Assemble GRI material topic evidence with impacts, stakeholders, topic standard, boundary, management approach, metric availability, and approval.", "problem": "Agents need materiality receipts before selecting, omitting, or describing GRI sustainability topics.", "receipts": ["entity_ref", "topic_ref", "stakeholder_source", "impact_scope", "decision"], "forbidden": ["publish_gri_topic_selection_without_impact_stakeholder_and_boundary_receipts", "hide_omitted_material_topic", "treat_unapproved_materiality_as_final"]},
    {"id": "sustainability.esrs_csrd_datapoint_packet", "name": "ESRS CSRD Datapoint Packet", "cat": "data_validation", "score": 49, "sources": ["efrag.esrs"], "one": "Validate ESRS/CSRD datapoints with disclosure requirement, entity scope, period, metric, policy/action/target source, data owner, and assurance status.", "problem": "Agents need datapoint receipts before populating CSRD/ESRS disclosure tables or assurance workpapers.", "receipts": ["entity_ref", "esrs_datapoint_ref", "reporting_period", "data_owner", "assurance_status"], "forbidden": ["submit_esrs_datapoint_without_requirement_source_owner_and_assurance_status", "hide_metric_estimation_or_gap", "map_non_equivalent_metric_without_review"]},
    {"id": "sustainability.sbti_target_progress_packet", "name": "SBTi Target Progress Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["sbti.standards", "ghg.corporate_standard", "ghg.scope3_standard"], "one": "Track science-based target progress with baseline, target boundary, scopes/categories, annual emissions, recalculation triggers, method version, and reviewer decision.", "problem": "Agents need target-progress receipts before reporting decarbonization performance or target alignment.", "receipts": ["target_ref", "baseline_year", "reporting_year", "scope_status", "progress_status"], "forbidden": ["claim_sbti_progress_without_baseline_boundary_scope_and_method_receipts", "hide_recalculation_trigger", "mix_absolute_and_intensity_target_basis"]},
    {"id": "environmental.epa_facility_compliance_echo_packet", "name": "EPA Facility Compliance ECHO Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.echo", "epa.envirofacts", "epa.ejscreen"], "one": "Collect EPA facility compliance evidence with facility identifier, program, permits, inspections, violations, enforcement actions, EJ context, and review status.", "problem": "Agents need ECHO/Envirofacts receipts before compliance summaries, vendor reviews, or risk screens.", "receipts": ["facility_ref", "program_ref", "inspection_count", "violation_status", "decision"], "forbidden": ["publish_facility_compliance_summary_without_facility_program_and_source_receipts", "hide_enforcement_or_violation_status", "treat_screening_as_legal_determination"]},
    {"id": "environmental.tri_release_inventory_packet", "name": "TRI Release Inventory Packet", "cat": "data_ingestion", "score": 48, "sources": ["epa.tri", "epa.envirofacts"], "one": "Ingest TRI release and waste-management evidence with facility, chemical, reporting year, media, quantity, management method, and source receipt.", "problem": "Agents need TRI receipts before supplier risk, community impact, or environmental disclosure summaries.", "receipts": ["facility_ref", "chemical_ref", "reporting_year", "media", "quantity"], "forbidden": ["summarize_tri_release_without_facility_chemical_year_media_and_quantity_receipts", "hide_revision_or_withdrawal_status", "compare_quantities_across_units_without_conversion_receipt"]},
    {"id": "environmental.rcra_waste_manifest_packet", "name": "RCRA Waste Manifest Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.rcrainfo", "epa.envirofacts"], "one": "Validate hazardous-waste manifest evidence with generator, transporter, receiving facility, waste code, quantity, shipment date, status, and exception review.", "problem": "Agents need manifest receipts before compliance reporting, vendor payment, or waste shipment reconciliation.", "receipts": ["generator_ref", "manifest_ref", "waste_code", "quantity", "shipment_status"], "forbidden": ["close_hazardous_waste_manifest_without_generator_transporter_facility_waste_and_status_receipts", "hide_exception_or_discrepancy", "alter_manifest_data_without_authorized_review"]},
    {"id": "waste.warm_material_diversion_packet", "name": "WARM Material Diversion Packet", "cat": "benchmark_eval_harness", "score": 47, "sources": ["epa.warm"], "one": "Estimate waste diversion impacts with material, baseline management path, alternative path, quantity, units, factor version, uncertainty, and approval.", "problem": "Agents need WARM receipts before claiming waste diversion GHG benefits or ranking circularity options.", "receipts": ["site_ref", "material_ref", "quantity", "baseline_path", "alternative_path"], "forbidden": ["claim_waste_diversion_impact_without_material_quantity_path_and_factor_receipts", "hide_unit_conversion_or_uncertainty", "treat_estimate_as_measured_reduction"]},
    {"id": "waste.hazardous_waste_generator_status_packet", "name": "Hazardous Waste Generator Status Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.rcrainfo", "epa.echo"], "one": "Review hazardous-waste generator status with EPA ID, site, reporting period, waste quantities, generator category, permit/compliance flags, and reviewer decision.", "problem": "Agents need generator-status receipts before compliance calendars, disposal plans, or audit responses.", "receipts": ["site_ref", "epa_id", "reporting_period", "generator_category", "decision"], "forbidden": ["assign_generator_status_without_epa_id_period_quantity_and_category_receipts", "hide_status_change_or_violation", "reuse_prior_period_status_without_refresh"]},
    {"id": "water.usgs_withdrawal_streamflow_risk_packet", "name": "USGS Withdrawal Streamflow Risk Packet", "cat": "context_verification", "score": 48, "sources": ["usgs.waterdata", "noaa.cdo"], "one": "Screen water withdrawal and streamflow risk with site, watershed, gage/station, observation period, flow metrics, drought/climate evidence, and decision.", "problem": "Agents need streamflow receipts before water-risk screening or operational curtailment recommendations.", "receipts": ["site_ref", "station_ref", "observation_period", "flow_metric", "decision"], "forbidden": ["recommend_water_withdrawal_action_without_site_station_period_and_metric_receipts", "hide_drought_or_data_gap", "treat_screening_as_permit_authority"]},
    {"id": "water.water_quality_permit_monitoring_packet", "name": "Water Quality Permit Monitoring Packet", "cat": "data_ingestion", "score": 48, "sources": ["waterquality.data_portal", "epa.echo"], "one": "Collect water-quality monitoring evidence with facility/site, permit, parameter, sample date, method, result, limit/caveat, and review.", "problem": "Agents need monitoring receipts before permit compliance summaries or anomaly routing.", "receipts": ["facility_or_site_ref", "permit_ref", "parameter", "sample_date", "result"], "forbidden": ["summarize_water_quality_compliance_without_site_permit_parameter_result_and_limit_receipts", "hide_method_or_qualifier", "compare_results_without_unit_and_method_alignment"]},
    {"id": "water.drinking_water_sdwis_compliance_packet", "name": "Drinking Water SDWIS Compliance Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.sdwis", "epa.echo"], "one": "Review drinking-water compliance evidence with public water system, contaminant/rule, sample period, violation/enforcement status, notice, and decision.", "problem": "Agents need SDWIS receipts before public-water compliance summaries or customer notification support.", "receipts": ["pws_ref", "rule_or_contaminant", "sample_period", "violation_status", "decision"], "forbidden": ["publish_drinking_water_compliance_summary_without_pws_rule_period_and_status_receipts", "hide_public_notice_or_enforcement_status", "treat_summary_as_regulatory_notice_without_review"]},
    {"id": "water.facility_water_efficiency_benchmark_packet", "name": "Facility Water Efficiency Benchmark Packet", "cat": "benchmark_eval_harness", "score": 47, "sources": ["energystar.portfolio_manager", "usgs.waterdata"], "one": "Benchmark facility water use with meter data, building/use type, occupancy, period, weather/context, normalization, target, and reviewer decision.", "problem": "Agents need water-efficiency receipts before ranking facilities or recommending conservation investments.", "receipts": ["facility_ref", "meter_ref", "benchmark_period", "normalized_metric", "decision"], "forbidden": ["rank_facility_water_efficiency_without_meter_period_use_type_and_normalization_receipts", "hide_occupancy_or_weather_caveat", "treat_benchmark_as_audit_result"]},
    {"id": "energy.portfolio_manager_energy_water_packet", "name": "Portfolio Manager Energy Water Packet", "cat": "context_freshness", "score": 48, "sources": ["energystar.portfolio_manager", "epa.egrid"], "one": "Refresh building Portfolio Manager evidence with property, meters, energy/water/waste metrics, emissions factors, reporting period, score/status, and source hash.", "problem": "Agents need building benchmark receipts before ESG reports, tenant disclosures, or facility improvement recommendations.", "receipts": ["property_ref", "reporting_period", "meter_count", "score_or_metric_status", "source_hash"], "forbidden": ["publish_building_benchmark_without_property_meter_period_and_source_receipts", "hide_missing_meter_or_factor_status", "compare_properties_without_use_type_caveat"]},
    {"id": "emissions.egrid_location_factor_packet", "name": "eGRID Location Factor Packet", "cat": "data_validation", "score": 48, "sources": ["epa.egrid", "ghg.scope2_guidance"], "one": "Map electricity consumption to eGRID location factors with facility location, grid region/subregion, reporting year, factor version, kWh, and reviewer decision.", "problem": "Agents need grid-factor receipts before computing location-based electricity emissions.", "receipts": ["facility_ref", "grid_region", "reporting_year", "factor_version", "decision"], "forbidden": ["calculate_location_based_emissions_without_grid_region_year_factor_and_kwh_receipts", "hide_factor_version_or_subregion_gap", "reuse_factor_across_wrong_location"]},
    {"id": "emissions.facility_ghgrp_flight_packet", "name": "Facility GHGRP FLIGHT Packet", "cat": "data_ingestion", "score": 48, "sources": ["epa.flight", "epa.ghgrp"], "one": "Ingest facility GHGRP/FLIGHT evidence with facility, reporting year, source category, gas, emissions quantity, ownership caveat, and source receipt.", "problem": "Agents need facility-emissions receipts before benchmarking suppliers, assets, or regulated facilities.", "receipts": ["facility_ref", "reporting_year", "source_category", "gas", "quantity"], "forbidden": ["summarize_facility_ghgrp_data_without_facility_year_category_gas_and_quantity_receipts", "hide_reporting_threshold_or_ownership_caveat", "treat_reported_facility_emissions_as_full_corporate_inventory"]},
    {"id": "esg.data_lineage_assurance_packet", "name": "ESG Data Lineage Assurance Packet", "cat": "context_verification", "score": 49, "sources": ["ifrs.s1", "ifrs.s2", "gri.standards", "efrag.esrs"], "one": "Create ESG datapoint lineage with source system, owner, transformation, evidence hash, control, assurance status, reporting period, and approval trail.", "problem": "Agents need lineage receipts before assurance, audit response, or cross-framework ESG disclosure reuse.", "receipts": ["datapoint_ref", "source_system", "transformation_ref", "control_status", "assurance_status"], "forbidden": ["reuse_esg_datapoint_without_lineage_owner_control_and_assurance_status_receipts", "hide_transformation_or_estimation", "claim_cross_framework_equivalence_without_mapping_review"]},
    {"id": "esg.double_materiality_stakeholder_packet", "name": "Double Materiality Stakeholder Packet", "cat": "human_approval_review", "score": 48, "sources": ["efrag.esrs", "gri.standards", "ifrs.s1"], "one": "Document double-materiality evidence with impact/risk/opportunity, financial materiality, stakeholder input, value-chain boundary, scoring, and governance approval.", "problem": "Agents need materiality receipts before selecting sustainability topics, disclosures, or board agenda items.", "receipts": ["entity_ref", "topic_ref", "stakeholder_source", "materiality_score", "decision"], "forbidden": ["publish_double_materiality_conclusion_without_stakeholder_boundary_score_and_governance_receipts", "hide_dissent_or_low_confidence_evidence", "treat_unapproved_screening_as_final"]},
]

QUARANTINE = [
    {"item": "GHG, carbon, SBTi, offset, REC, or financed-emissions claim completed without boundary, scope/category, activity data, factor source, ownership/retirement, target, and reviewer receipts", "url": URLS["ghg.corporate_standard"], "reason": "Carbon claims can misstate emissions, double count instruments, omit boundaries, or imply assurance without evidence.", "risk": "unsafe", "safe_alternative": "Use GHG inventory, scope 2 reconciliation, scope 3 supplier, financed-emissions, offset/REC retirement, and target-progress packets."},
    {"item": "ISSB, GRI, ESRS, TCFD, ESG, or sustainability disclosure completed without entity/period, topic/materiality, datapoint, source system, methodology, assurance status, and approval receipts", "url": URLS["ifrs.s2"], "reason": "Sustainability disclosure shortcuts can create unsupported investor, regulatory, or stakeholder claims.", "risk": "unsafe", "safe_alternative": "Use IFRS S2, GRI materiality, ESRS datapoint, ESG data lineage, and double-materiality packets."},
    {"item": "EPA facility compliance, TRI, RCRA, waste, ECHO, Envirofacts, or environmental justice action completed without facility identifier, reporting year, permit/program source, manifest/release/compliance status, and authorized reviewer receipts", "url": URLS["epa.echo"], "reason": "Environmental facility summaries can affect compliance posture, vendor decisions, and community risk conclusions.", "risk": "privacy", "safe_alternative": "Use ECHO compliance, TRI release inventory, RCRA manifest, hazardous-waste generator status, and EJ-screening receipts."},
    {"item": "Water withdrawal, drinking-water, water-quality, permit monitoring, or facility efficiency action completed without station/facility/system ID, parameter, timestamp/period, method, permit/standard, quantity/result, and source receipts", "url": URLS["waterquality.data_portal"], "reason": "Water workflows need traceable station, parameter, method, period, permit, and result evidence before compliance or operational use.", "risk": "unsafe", "safe_alternative": "Use USGS withdrawal/streamflow, water quality permit monitoring, SDWIS compliance, and facility water benchmark packets."},
    {"item": "Climate physical/transition risk, FEMA/NOAA scenario, hazard, asset screening, or adaptation action completed without asset geocode, time horizon, scenario, hazard source, uncertainty, and decision receipts", "url": URLS["fema.nri"], "reason": "Climate-risk outputs can be mistaken for engineering design, forecast, insurance determination, or financial conclusion.", "risk": "unsafe", "safe_alternative": "Use physical climate risk, transition-risk scenario, FEMA/NOAA hazard, and TCFD/ISSB decision packets."},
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
    marker = "## Batch 76 - Environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for GHG Protocol corporate/scope accounting, EPA GHGRP/FLIGHT/eGRID/WARM/TRI/RCRAInfo/ECHO/Envirofacts/EJScreen, USGS and Water Quality Portal water data, EPA SDWIS, ENERGY STAR Portfolio Manager, IFRS S1/S2, GRI, EFRAG ESRS, TCFD, SBTi, PCAF, FEMA NRI, and NOAA climate evidence workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["carbon inventory boundary workflow", "ESG disclosure assurance workflow", "EPA facility compliance workflow", "water quality permit monitoring workflow", "climate risk scenario screening workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["GHG factor refresh endpoint", "ECHO compliance snapshot endpoint", "TRI release inventory endpoint", "SDWIS compliance snapshot endpoint", "Portfolio Manager benchmark refresh endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["scope 3 supplier data validation worker", "ESRS datapoint assurance worker", "RCRA manifest reconciliation worker", "water quality result normalization worker", "climate asset risk screening worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["carbon boundary caveat reviewer", "scope 2 market location basis reviewer", "ESG disclosure datapoint reviewer", "environmental compliance caveat explainer", "climate scenario uncertainty reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["carbon accounting MCP tool", "ESG disclosure lineage MCP tool", "EPA facility compliance MCP tool", "water quality evidence MCP tool", "climate risk screening MCP tool"])
    write_json(ROOT / "catalog" / "environmental-climate-carbon-water-waste-esg-patterns.json", {"schema": "common-capability-actions.environmental_climate_carbon_water_waste_esg_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "environmental-climate-carbon-water-waste-esg-worker-actions.md").write_text(f"""# Environmental, Climate Risk, Carbon Accounting, Sustainability Reporting, Water, Waste, And ESG Operations Worker Actions

Batch 76 completed: `{NOW}`

This slice adds GHG inventory boundaries, scope 2 market/location reconciliation,
scope 3 supplier data, financed emissions, offset/REC retirement claims,
physical climate risk screening, transition-risk scenarios, IFRS S2 disclosure,
GRI materiality, ESRS datapoints, SBTi target progress, EPA facility compliance,
TRI release inventory, RCRA hazardous-waste manifests, WARM material diversion,
hazardous-waste generator status, USGS water withdrawal/streamflow risk,
water-quality permit monitoring, SDWIS drinking-water compliance, Portfolio
Manager energy/water/waste evidence, eGRID location factors, GHGRP/FLIGHT
facility emissions, ESG data lineage, and double materiality.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Carbon workflows need boundary, scope/category, activity data, factor source,
  instrument ownership/retirement, method version, target, and approval
  receipts.
- ESG and sustainability disclosures need entity, period, topic, materiality,
  datapoint, source system, lineage, assurance status, and governance receipts.
- Environmental compliance and waste workflows need facility IDs, program/permit
  source, reporting year, chemical/waste code, manifest/release/compliance
  status, quantity/unit, and authorized reviewer receipts.
- Water and climate-risk workflows need station/facility/system IDs, parameter,
  timestamp/period, method, geocode, hazard/scenario source, time horizon,
  uncertainty, and decision receipts.

## Honest Gaps

- No package was installed and no EPA, GHG Protocol, USGS, Water Quality Portal,
  ENERGY STAR, IFRS, GRI, EFRAG, TCFD, SBTi, PCAF, FEMA, NOAA, cloud resource,
  paid API, secret, browser, container, or production ESG/environmental system
  was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local carbon, ESG, disclosure,
  environmental compliance, water, waste, climate-risk, or assurance integration
  is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "environmental-climate-carbon-water-waste-esg.md"
    marker = "## Batch 76 Expansion"
    text = path.read_text() if path.exists() else "# Environmental / Climate / Carbon / Water / Waste / ESG Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Carbon accounting: GHG inventory boundaries, scope 2 market/location
  reconciliation, scope 3 supplier activity data, financed emissions, offsets,
  RECs, eGRID factors, and GHGRP/FLIGHT facility emissions.
- Sustainability reporting: IFRS S1/S2, TCFD, GRI topic materiality, ESRS/CSRD
  datapoints, SBTi target progress, ESG lineage, assurance status, and double
  materiality.
- Environmental compliance and waste: EPA ECHO/Envirofacts, TRI, RCRAInfo,
  hazardous-waste manifests, generator status, WARM diversion estimates, and
  EJScreen context.
- Water and climate risk: USGS water data, Water Quality Portal monitoring,
  SDWIS drinking-water compliance, Portfolio Manager benchmarking, FEMA NRI,
  NOAA climate data, physical risk, and transition-risk scenarios.

Representative Batch 76 action IDs:

{action_ids}

Primary Batch 76 report:

```text
/home/username/code_projects/common-capability-actions/reports/environmental-climate-carbon-water-waste-esg-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 76 added environmental, climate risk, carbon accounting, sustainability
reporting, water, waste, and ESG operations workflow actions. High-fit additions
include GHG inventory boundaries, scope 2 reconciliation, scope 3 supplier
activity, financed emissions, offset/REC retirement claims, physical climate
risk screening, transition-risk scenarios, IFRS S2 disclosure, GRI materiality,
ESRS datapoints, SBTi target progress, EPA facility compliance, TRI, RCRA
manifests, WARM diversion, hazardous-waste generator status, USGS water risk,
water-quality monitoring, SDWIS drinking-water compliance, ENERGY STAR
benchmarking, eGRID factors, GHGRP/FLIGHT facility emissions, ESG data lineage,
and double materiality.

Strategic finding:

Teleon should treat environmental and sustainability automation as
claim-sensitive evidence work. Agents need boundary, period, source, factor,
method, facility/station/geocode, datapoint lineage, materiality, uncertainty,
review, and assurance receipts before publishing or acting on carbon, ESG,
water, waste, compliance, or climate-risk conclusions.

No packages were installed. No EPA, GHG Protocol, USGS, Water Quality Portal,
ENERGY STAR, IFRS, GRI, EFRAG, TCFD, SBTi, PCAF, FEMA, NOAA, cloud, paid API,
secret, browser, container, or production ESG/environmental system was used by
this batch.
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
        "GHG Protocol, EPA GHGRP/FLIGHT/eGRID/WARM/TRI/RCRAInfo/ECHO/Envirofacts/EJScreen, USGS, Water Quality Portal, SDWIS, ENERGY STAR, IFRS S1/S2, GRI, EFRAG ESRS, TCFD, SBTi, PCAF, FEMA NRI, and NOAA official sources",
        "Carbon workflows covering corporate inventory boundaries, scope 2 market/location reconciliation, scope 3 supplier evidence, financed emissions, offsets/RECs, eGRID factors, and GHGRP/FLIGHT facility emissions",
        "Environmental, water, waste, climate, and ESG workflows covering EPA compliance, TRI/RCRA, WARM diversion, USGS/WQP/SDWIS water evidence, Portfolio Manager benchmarking, climate risk, ISSB/GRI/ESRS disclosures, SBTi progress, ESG lineage, and materiality",
    ]
    state["batch_76"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/environmental-climate-carbon-water-waste-esg-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_76"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 76 - Environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows"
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
- Added `catalog/environmental-climate-carbon-water-waste-esg-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/environmental-climate-carbon-water-waste-esg-worker-actions.md`.
- Added `use-cases/environmental-climate-carbon-water-waste-esg.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Carbon workflows need boundary, scope/category, activity data, factor source,
  method version, instrument ownership/retirement, target, and approval
  receipts.
- ESG and sustainability disclosure workflows need entity, period, topic,
  materiality, datapoint lineage, source system, assurance status, and
  governance receipts.
- Environmental compliance and waste workflows need facility IDs,
  program/permit source, reporting year, chemical/waste code, manifest/release
  status, quantity/unit, and authorized reviewer receipts.
- Water and climate-risk workflows need station/facility/system IDs, parameter,
  timestamp/period, method, geocode, hazard/scenario source, time horizon,
  uncertainty, and decision receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No EPA, GHG Protocol, USGS, Water Quality Portal, ENERGY STAR, IFRS, GRI,
  EFRAG, TCFD, SBTi, PCAF, FEMA, NOAA, cloud resource, paid API, secret,
  browser, container, or production ESG/environmental system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 76" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 76

Completed environmental, climate risk, carbon accounting, sustainability
reporting, water, waste, and ESG operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/environmental-climate-carbon-water-waste-esg-worker-actions.md
```

New high-fit environmental, climate, carbon, water, waste, and ESG candidates:

- `carbon.ghg_inventory_boundary_packet`
- `carbon.scope2_market_location_reconciliation_packet`
- `carbon.scope3_supplier_activity_data_packet`
- `carbon.financed_emissions_pcaf_packet`
- `climate.physical_risk_asset_screening_packet`
- `sustainability.issb_ifrs_s2_disclosure_packet`
- `sustainability.esrs_csrd_datapoint_packet`
- `environmental.epa_facility_compliance_echo_packet`
- `environmental.rcra_waste_manifest_packet`
- `water.drinking_water_sdwis_compliance_packet`
- `energy.portfolio_manager_energy_water_packet`
- `emissions.facility_ghgrp_flight_packet`
- `esg.data_lineage_assurance_packet`
- `esg.double_materiality_stakeholder_packet`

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
