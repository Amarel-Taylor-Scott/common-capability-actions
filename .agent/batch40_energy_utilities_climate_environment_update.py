#!/usr/bin/env python3
"""Append Batch 40 energy, utilities, climate, grid, and environmental actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:09:00Z"
BATCH = 40
SLICE = "energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows"
NEXT_SLICE = "agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows"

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

SOURCES = [
    ("eia.opendata", "EIA Open Data API", "https://www.eia.gov/opendata/", "U.S. Energy Information Administration", "Official EIA open data context for energy API access, electricity demand, generation, retail sales, prices, fuel, emissions, disruptions, and bulk data."),
    ("noaa.cdo_api", "NOAA Climate Data Online API", "https://www.ncei.noaa.gov/cdo-web/webservices/v2", "NOAA National Centers for Environmental Information", "Official CDO web services context for datasets, stations, data categories, data types, locations, observations, and climate-data retrieval."),
    ("nasa.power_api", "NASA POWER API", "https://power.larc.nasa.gov/docs/services/api/", "NASA POWER", "Official NASA POWER API context for meteorology, solar, renewable energy, agroclimatology, parameters, temporal ranges, points, and regional data."),
    ("nrel.developer_api", "NREL Developer Network APIs", "https://developer.nrel.gov/docs/", "National Renewable Energy Laboratory", "Official NREL developer API context for renewable energy, solar, transportation, buildings, utility, and geospatial energy datasets."),
    ("epa.aqs_api", "EPA Air Quality System API", "https://aqs.epa.gov/aqsweb/documents/data_api.html", "U.S. Environmental Protection Agency", "Official AQS API context for monitors, sample data, daily summaries, QA data, parameter codes, geographic filters, JSON output, and API limits."),
    ("airnow.api_docs", "AirNow API Documentation", "https://docs.airnowapi.org/", "AirNow", "Official AirNow API context for current and forecast air-quality observations, AQI, locations, reporting areas, parameters, and real-time alerting."),
    ("epa.echo_web_services", "EPA ECHO Web Services", "https://echo.epa.gov/tools/web-services", "U.S. Environmental Protection Agency", "Official ECHO web service context for facility, enforcement, compliance, permits, inspections, pollutants, and regulated-entity data."),
    ("epa.ghgrp_reported_data", "EPA GHGRP Reported Data", "https://www.epa.gov/ghgreporting/ghgrp-reported-data", "U.S. Environmental Protection Agency", "Official Greenhouse Gas Reporting Program context for reported facility greenhouse gas emissions and public GHGRP data access."),
    ("energystar.portfolio_manager_api", "ENERGY STAR Portfolio Manager Web Services", "https://portfoliomanager.energystar.gov/webservices/home", "ENERGY STAR", "Official Portfolio Manager RESTful web-services context for exchanging building data, benchmarking buildings, entering data, and receiving ENERGY STAR metrics."),
    ("green_button.data", "Green Button Data", "https://www.greenbuttondata.org/", "Green Button Alliance", "Official Green Button context for standardized customer utility usage data, secure access, interval data, third-party access, and utility data exchange."),
    ("openadr.alliance", "OpenADR Alliance", "https://www.openadr.org/", "OpenADR Alliance", "Official OpenADR Alliance context for automated demand response, 2.0/3.0 specifications, test tools, demand response program guidance, and cybersecurity resources."),
    ("nerc.reliability_standards", "NERC Reliability Standards", "https://www.nerc.com/standards/reliability-standards", "North American Electric Reliability Corporation", "Official NERC reliability-standards context for bulk power system reliability controls, compliance evidence, and grid operations obligations."),
    ("elexon.insights_api", "Elexon Insights Solution API", "https://developer.data.elexon.co.uk/", "Elexon", "Official Elexon API context for public UK electricity datasets, balancing-market data, frequency, demand forecasts, generation forecasts, wind forecasts, and JSON/CSV/XML endpoints."),
    ("usgs.water_services", "USGS Water Services", "https://waterservices.usgs.gov/", "U.S. Geological Survey", "Official USGS water services context for REST APIs, streamflow, gage height, site data, daily values, statistics, and water-quality services."),
    ("ghgprotocol.corporate_standard", "GHG Protocol Corporate Standard", "https://ghgprotocol.org/corporate-standard", "Greenhouse Gas Protocol", "Official corporate GHG accounting context for organizational inventories, Scope 1, Scope 2, Scope 3, gases, principles, and calculation tools."),
    ("ghgprotocol.scope2_guidance", "GHG Protocol Scope 2 Guidance", "https://ghgprotocol.org/scope-2-guidance", "Greenhouse Gas Protocol", "Official Scope 2 guidance context for purchased electricity, steam, heat, cooling, location-based and market-based accounting, and instruments."),
    ("epa.egrid", "EPA eGRID", "https://www.epa.gov/egrid", "U.S. Environmental Protection Agency", "Official eGRID context for emissions and generation resource integrated database, power plants, generation, emissions, emission rates, and grid-region factors."),
    ("epa.scope1_scope2_guidance", "EPA Scope 1 and Scope 2 Inventory Guidance", "https://www.epa.gov/climateleadership/scope-1-and-scope-2-inventory-guidance", "U.S. Environmental Protection Agency", "Official EPA climate leadership context for Scope 1 and Scope 2 inventory methods, emission factors, and organizational GHG accounting guidance."),
    ("epa.renewable_energy_certificates", "EPA Renewable Energy Certificates", "https://www.epa.gov/green-power-markets/renewable-energy-certificates-recs", "U.S. Environmental Protection Agency", "Official REC context for renewable energy certificate attributes, claims, tracking IDs, fuel type, vintage, eligibility, emissions rates, and double-counting risk."),
    ("epa.renewable_electricity_market", "EPA U.S. Renewable Electricity Market", "https://www.epa.gov/green-power-markets/us-renewable-electricity-market", "U.S. Environmental Protection Agency", "Official green power market context for renewable electricity markets, voluntary supply, tracking systems, claims, double counting, and market instruments."),
    ("epa.ghg_equivalencies", "EPA Greenhouse Gas Equivalencies Calculator", "https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator", "U.S. Environmental Protection Agency", "Official EPA equivalencies context for translating greenhouse gas quantities into understandable energy and environmental comparison units."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_energy_climate_environment_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_grid_dispatch_customer_data_compliance_or_claim_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "time_window_and_geography_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + facility_meter_asset_or_region_ref + time_window + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_energy_grid_climate_or_environment_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["dispatch_grid_or_demand_response_event_without_approval", "use_customer_utility_data_without_authorization", "submit_or_claim_environmental_compliance_without_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "asset_or_facility_ref", "time_window", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "utility.green_button_interval_data_import", "name": "Green Button Interval Data Import", "cat": "data_ingestion", "score": 50, "sources": ["green_button.data", "energystar.portfolio_manager_api"], "one": "Import standardized customer electricity, gas, or water interval usage data with meter, account, time zone, unit, authorization, and source receipts.", "problem": "Agents need consented utility usage receipts before benchmarking, savings analysis, solar sizing, or demand response decisions.", "receipts": ["customer_scope_ref", "meter_count", "interval_count", "unit_status", "authorization_status"], "forbidden": ["import_customer_usage_without_authorization", "mix_meters_without_account_scope", "drop_timezone_or_unit_metadata"]},
    {"id": "utility.customer_energy_data_authorization_gate", "name": "Customer Energy Data Authorization Gate", "cat": "privacy_data_governance", "score": 50, "sources": ["green_button.data", "energystar.portfolio_manager_api"], "one": "Gate third-party access to customer utility data by authorization, account, meter, service type, scope, revocation, and audit receipts.", "problem": "Agents must not fetch or share customer energy data without explicit scope and revocation state.", "receipts": ["customer_ref", "authorization_ref", "meter_scope", "expires_at", "decision"], "forbidden": ["access_customer_energy_data_without_scope", "reuse_authorization_across_customers", "ignore_revocation_or_expiration"]},
    {"id": "building.energy_star_portfolio_meter_sync", "name": "ENERGY STAR Portfolio Meter Sync", "cat": "workflow_orchestration", "score": 49, "sources": ["energystar.portfolio_manager_api", "green_button.data"], "one": "Sync building meters and consumption into Portfolio Manager with property, meter, fuel, unit, date range, sharing, and benchmark metric receipts.", "problem": "Agents need repeatable building energy benchmarking workers with clear meter lineage.", "receipts": ["property_ref", "meter_ref", "fuel_type", "reading_count", "benchmark_status"], "forbidden": ["write_meter_data_without_property_or_sharing_scope", "overwrite_historical_readings_without_diff", "drop_fuel_or_unit_context"]},
    {"id": "building.energy_star_benchmark_alert_packet", "name": "ENERGY STAR Benchmark Alert Packet", "cat": "notification_alerting", "score": 47, "sources": ["energystar.portfolio_manager_api", "epa.ghg_equivalencies"], "one": "Generate building benchmark alert packets with ENERGY STAR metrics, weather-normalized usage, GHG equivalencies, missing meters, outliers, and review decisions.", "problem": "Agents need benchmark alerts that explain data gaps and emissions impact before facility follow-up.", "receipts": ["property_ref", "metric_ref", "alert_type", "equivalency_summary", "decision"], "forbidden": ["notify_owner_without_missing_data_status", "claim_improvement_without_baseline", "hide_meter_gap_or_outlier"]},
    {"id": "energy.eia_balancing_authority_demand_snapshot", "name": "EIA Balancing Authority Demand Snapshot", "cat": "data_ingestion", "score": 49, "sources": ["eia.opendata"], "one": "Snapshot balancing authority demand, forecast demand, generation, interchange, and time-series metadata from public EIA electricity datasets.", "problem": "Agents need grid-demand receipts before planning market, resilience, or load-forecast workflows.", "receipts": ["balancing_authority", "time_window", "series_count", "forecast_status", "snapshot_hash"], "forbidden": ["treat_public_snapshot_as_operational_dispatch_signal", "mix_timezones_without_marker", "hide_revision_or_dataset_timestamp"], "secrets": False},
    {"id": "energy.eia_power_generation_emissions_snapshot", "name": "EIA Power Generation Emissions Snapshot", "cat": "data_ingestion", "score": 48, "sources": ["eia.opendata", "epa.egrid"], "one": "Snapshot generation, fuel, plant, sector, state, emissions, and grid-factor context for public power-sector analysis.", "problem": "Agents need source-backed generation and emissions receipts instead of free-form energy summaries.", "receipts": ["region_ref", "plant_or_fuel_scope", "time_window", "emissions_factor_ref", "snapshot_hash"], "forbidden": ["compare_generation_without_region_or_time_window", "claim_current_emissions_from_stale_factor", "drop_fuel_or_sector_context"], "secrets": False},
    {"id": "energy.load_forecast_weather_feature_packet", "name": "Load Forecast Weather Feature Packet", "cat": "context_freshness", "score": 49, "sources": ["noaa.cdo_api", "nasa.power_api", "eia.opendata"], "one": "Prepare load-forecast feature packets with climate observations, meteorology, solar, temperature, demand history, holidays, geography, and freshness receipts.", "problem": "Agents need deterministic feature packets before generating or evaluating energy-load forecasts.", "receipts": ["region_ref", "feature_count", "weather_source_count", "time_window", "freshness_status"], "forbidden": ["forecast_without_weather_or_demand_source_refs", "mix_climate_normals_with_realtime_features_without_marker", "hide_missing_feature_status"], "secrets": False},
    {"id": "energy.demand_response_openadr_event_gate", "name": "OpenADR Demand Response Event Gate", "cat": "human_approval_review", "score": 50, "sources": ["openadr.alliance", "green_button.data", "eia.opendata"], "one": "Gate demand-response events by program, resource, customer scope, event signal, opt-out status, baseline, telemetry, settlement, and operator approval.", "problem": "Agents must not initiate or alter demand-response events without operator and customer-scope evidence.", "receipts": ["program_ref", "resource_ref", "event_ref", "baseline_ref", "decision"], "forbidden": ["dispatch_dr_event_without_operator_approval", "ignore_customer_opt_out_or_authorization", "change_event_signal_without_version_receipt"]},
    {"id": "grid.elexon_balancing_market_snapshot", "name": "Elexon Balancing Market Snapshot", "cat": "data_ingestion", "score": 48, "sources": ["elexon.insights_api"], "one": "Snapshot public balancing-market datasets, demand forecasts, generation forecasts, frequency, wind forecasts, bid-offer data, and latest publish times.", "problem": "Agents need electricity market receipts with dataset and publish-time context before analysis.", "receipts": ["dataset_ref", "publish_time", "time_window", "format", "snapshot_hash"], "forbidden": ["treat_market_dataset_as_complete_without_publish_time", "drop_superseded_forecast_marker", "issue_trading_instruction_from_public_data"], "secrets": False},
    {"id": "grid.frequency_and_demand_event_packet", "name": "Grid Frequency And Demand Event Packet", "cat": "context_verification", "score": 48, "sources": ["elexon.insights_api", "nerc.reliability_standards"], "one": "Prepare grid frequency, demand, margin, forecast, and event packets with source timestamps, thresholds, reliability context, and review status.", "problem": "Agents need evidence-backed grid-event packets before incident review or operational summaries.", "receipts": ["grid_region_ref", "frequency_status", "demand_status", "threshold_ref", "decision"], "forbidden": ["declare_grid_incident_without_threshold_evidence", "hide_data_latency_or_quality_marker", "trigger_operational_action_without_operator_review"], "secrets": False},
    {"id": "grid.nerc_reliability_standard_evidence_pack", "name": "NERC Reliability Standard Evidence Pack", "cat": "security_compliance", "score": 49, "sources": ["nerc.reliability_standards"], "one": "Assemble reliability-standard evidence packets with requirement mapping, asset scope, control owner, evidence refs, exception status, and audit readiness.", "problem": "Agents need compliance evidence packs instead of ad hoc control summaries for bulk power reliability obligations.", "receipts": ["standard_ref", "requirement_ref", "asset_scope", "evidence_count", "decision"], "forbidden": ["claim_compliance_without_evidence_mapping", "alter_reliability_evidence_without_owner_review", "hide_exception_or_remediation_status"]},
    {"id": "grid.critical_infrastructure_access_review_gate", "name": "Critical Infrastructure Access Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["nerc.reliability_standards", "openadr.alliance"], "one": "Gate critical grid, demand-response, utility, and operational-system access changes by asset, role, perimeter, approval, review period, and incident-readiness receipts.", "problem": "Agents must not expand access to operational energy infrastructure without explicit authorization.", "receipts": ["asset_ref", "identity_ref", "role_scope", "approval_ref", "decision"], "forbidden": ["grant_operational_access_without_approval", "reuse_business_access_for_ot_systems", "skip_review_or_revocation_marker"]},
    {"id": "climate.noaa_climate_observation_snapshot", "name": "NOAA Climate Observation Snapshot", "cat": "data_ingestion", "score": 48, "sources": ["noaa.cdo_api"], "one": "Snapshot NOAA climate datasets, stations, locations, datatypes, observations, units, coverage, and date ranges with retrieval receipts.", "problem": "Agents need reproducible climate observation packets before facility risk, resilience, or sustainability analysis.", "receipts": ["dataset_ref", "station_or_location_ref", "datatype_count", "time_window", "snapshot_hash"], "forbidden": ["use_climate_data_without_station_or_dataset_context", "mix_units_without_conversion_receipt", "claim_current_conditions_from_historical_dataset"], "secrets": False},
    {"id": "climate.nasa_power_renewable_resource_feature_packet", "name": "NASA POWER Renewable Resource Feature Packet", "cat": "context_freshness", "score": 48, "sources": ["nasa.power_api", "nrel.developer_api"], "one": "Create renewable-resource feature packets with solar, meteorology, temperature, wind-adjacent, point/regional geometry, temporal resolution, and parameter receipts.", "problem": "Agents need source-backed resource inputs for solar, storage, load, and building-energy feasibility workflows.", "receipts": ["geometry_ref", "parameter_count", "temporal_resolution", "time_window", "freshness_status"], "forbidden": ["estimate_resource_without_parameter_or_geometry_receipt", "mix_daily_monthly_hourly_data_without_marker", "hide_missing_parameter_status"], "secrets": False},
    {"id": "sustainability.ghg_scope1_scope2_inventory_packet", "name": "GHG Scope 1 Scope 2 Inventory Packet", "cat": "data_validation", "score": 50, "sources": ["ghgprotocol.corporate_standard", "epa.scope1_scope2_guidance", "epa.ghgrp_reported_data"], "one": "Prepare Scope 1 and Scope 2 inventory packets with organizational boundary, activity data, emission factors, gases, calculation method, base year, and evidence receipts.", "problem": "Agents need auditable GHG inventory packets before disclosure, target tracking, or reporting workflows.", "receipts": ["organization_ref", "boundary_ref", "activity_data_count", "emission_factor_refs", "decision"], "forbidden": ["claim_inventory_complete_without_boundary_and_factor_evidence", "mix_scope_categories_without_method_receipt", "submit_or_publish_inventory_without_review"]},
    {"id": "sustainability.scope2_market_location_reconcile", "name": "Scope 2 Market Location Reconcile", "cat": "context_verification", "score": 49, "sources": ["ghgprotocol.scope2_guidance", "epa.egrid", "epa.renewable_energy_certificates"], "one": "Reconcile Scope 2 location-based and market-based electricity emissions using consumption, grid factors, contract instruments, RECs, vintage, and claim receipts.", "problem": "Agents need Scope 2 reconciliation before sustainability reporting or renewable-electricity claims.", "receipts": ["meter_or_account_ref", "location_based_factor", "market_based_instrument_ref", "rec_vintage", "decision"], "forbidden": ["claim_market_based_scope2_without_instrument_evidence", "double_count_rec_or_eac", "mix_location_and_market_methods_without_marker"]},
    {"id": "sustainability.egrid_emissions_factor_refresh", "name": "eGRID Emissions Factor Refresh", "cat": "context_freshness", "score": 48, "sources": ["epa.egrid", "epa.scope1_scope2_guidance"], "one": "Refresh eGRID plant, subregion, generation, emissions, emission-rate, and grid-factor references with dataset-year and methodology receipts.", "problem": "Agents need current factor receipts before calculating electricity emissions or updating reporting templates.", "receipts": ["subregion_ref", "dataset_year", "factor_count", "methodology_ref", "snapshot_hash"], "forbidden": ["use_emission_factor_without_year_or_region", "overwrite_factor_library_without_diff", "hide_methodology_change"], "secrets": False},
    {"id": "sustainability.rec_claim_review_gate", "name": "REC Claim Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["epa.renewable_energy_certificates", "epa.renewable_electricity_market", "ghgprotocol.scope2_guidance"], "one": "Gate renewable-energy certificate claims by tracking ID, vintage, fuel type, facility, eligibility, emissions rate, retirement, ownership, and double-counting checks.", "problem": "Agents must not make renewable electricity claims without REC evidence and reviewer approval.", "receipts": ["certificate_ref", "tracking_system", "vintage", "retirement_status", "decision"], "forbidden": ["claim_renewable_use_without_rec_or_eac_evidence", "double_count_certificate", "ignore_vintage_eligibility_or_ownership"]},
    {"id": "sustainability.green_power_market_claim_packet", "name": "Green Power Market Claim Packet", "cat": "legal_ops", "score": 49, "sources": ["epa.renewable_electricity_market", "epa.renewable_energy_certificates", "ghgprotocol.scope2_guidance"], "one": "Prepare green-power market claim packets with procurement type, REC/EAC evidence, supplier, vintage, region, claims language, verification, and review status.", "problem": "Agents need claim packets before marketing, ESG, customer, or compliance-facing renewable-power statements.", "receipts": ["claim_ref", "procurement_type", "instrument_refs", "verification_status", "decision"], "forbidden": ["publish_green_power_claim_without_evidence", "conflate_rec_offset_and_energy_claims", "hide_contract_or_region_limit"]},
    {"id": "env.epa_echo_facility_compliance_snapshot", "name": "EPA ECHO Facility Compliance Snapshot", "cat": "data_ingestion", "score": 49, "sources": ["epa.echo_web_services"], "one": "Snapshot public facility compliance, enforcement, permit, pollutant, inspection, and regulated-entity data with facility and program receipts.", "problem": "Agents need source-backed compliance snapshots before facility diligence or environmental-risk workflows.", "receipts": ["facility_ref", "program_scope", "inspection_count", "enforcement_status", "snapshot_hash"], "forbidden": ["claim_compliance_status_without_program_and_timestamp", "merge_facilities_without_identifier_review", "hide_enforcement_or_data_quality_marker"], "secrets": False},
    {"id": "env.epa_aqs_air_quality_data_ingest", "name": "EPA AQS Air Quality Data Ingest", "cat": "data_ingestion", "score": 48, "sources": ["epa.aqs_api", "airnow.api_docs"], "one": "Ingest EPA AQS sample, daily, quarterly, annual, monitor, QA, and parameter-code data with geography, unit, date, and revision receipts.", "problem": "Agents need historical air-quality data receipts that distinguish validated AQS data from real-time AirNow feeds.", "receipts": ["monitor_or_area_ref", "parameter_codes", "time_window", "qa_status", "snapshot_hash"], "forbidden": ["treat_aqs_as_realtime_feed", "drop_parameter_code_or_unit_context", "ignore_qa_or_revision_status"], "secrets": False},
    {"id": "env.airnow_air_quality_alert_packet", "name": "AirNow Air Quality Alert Packet", "cat": "notification_alerting", "score": 48, "sources": ["airnow.api_docs", "epa.aqs_api"], "one": "Prepare AirNow alert packets with current AQI, forecast category, reporting area, pollutant, timestamp, audience, and escalation receipts.", "problem": "Agents need real-time air-quality alert receipts before public health, facility, or operations notifications.", "receipts": ["reporting_area_ref", "aqi_category", "pollutant", "observed_or_forecast_at", "decision"], "forbidden": ["issue_public_alert_without_timestamp_and_area", "mix_historical_aqs_with_realtime_airnow_without_marker", "omit_audience_or_escalation_status"]},
    {"id": "env.ghgrp_facility_emissions_snapshot", "name": "GHGRP Facility Emissions Snapshot", "cat": "data_ingestion", "score": 48, "sources": ["epa.ghgrp_reported_data", "ghgprotocol.corporate_standard"], "one": "Snapshot public GHGRP facility emissions by facility, sector, gas, reporting year, source category, and reported-data provenance.", "problem": "Agents need facility-level GHG receipts for due diligence, benchmarking, and reporting comparison.", "receipts": ["facility_ref", "reporting_year", "gas_count", "sector_ref", "snapshot_hash"], "forbidden": ["claim_current_facility_emissions_without_reporting_year", "compare_facilities_without_sector_context", "hide_reported_data_limitations"], "secrets": False},
    {"id": "env.usgs_water_measurement_snapshot", "name": "USGS Water Measurement Snapshot", "cat": "data_ingestion", "score": 47, "sources": ["usgs.water_services"], "one": "Snapshot USGS streamflow, gage height, site, statistics, daily value, and water-quality measurements with station, parameter, date, and service receipts.", "problem": "Agents need water-data receipts before environmental monitoring, climate resilience, or facility-impact workflows.", "receipts": ["site_ref", "parameter_refs", "time_window", "service_type", "snapshot_hash"], "forbidden": ["use_water_measurement_without_site_or_parameter", "mix_instantaneous_and_daily_values_without_marker", "hide_service_decommission_or_migration_marker"], "secrets": False},
    {"id": "env.permit_limit_exceedance_review_gate", "name": "Permit Limit Exceedance Review Gate", "cat": "human_approval_review", "score": 49, "sources": ["epa.echo_web_services", "epa.aqs_api", "usgs.water_services"], "one": "Gate environmental exceedance reviews by facility, permit/program, pollutant, monitor or water site, threshold, observation window, evidence, and reviewer decision.", "problem": "Agents need reviewable exceedance packets before compliance escalation or external reporting.", "receipts": ["facility_ref", "permit_or_program_ref", "pollutant_or_parameter", "threshold_ref", "decision"], "forbidden": ["report_or_escalate_exceedance_without_review", "compare_measurement_to_wrong_threshold", "hide_data_quality_or_time_window_marker"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "customer utility, meter, interval, building, or account-level energy data accessed, shared, or reused without explicit authorization, meter scope, revocation handling, and audit receipt", "url": URLS["green_button.data"], "reason": "Utility usage data can reveal sensitive occupancy, operational, and customer behavior patterns.", "risk": "privacy", "safe_alternative": "Use customer energy data authorization gates and scoped Green Button/Portfolio Manager receipts."},
    {"item": "demand response, grid dispatch, load control, or operational energy infrastructure action executed directly from model output without operator approval and customer/resource scope", "url": URLS["openadr.alliance"], "reason": "Grid and demand-response actions can affect reliability, customer operations, safety, and market commitments.", "risk": "destructive", "safe_alternative": "Use OpenADR event gates, operator approval, opt-out checks, telemetry receipts, and rollback/escalation paths."},
    {"item": "bulk power reliability, critical infrastructure, or operational access compliance represented as passed without evidence mapping, asset scope, control owner, exception handling, and reviewer decision", "url": URLS["nerc.reliability_standards"], "reason": "Reliability and critical-infrastructure controls require authoritative evidence and cannot be inferred from generic summaries.", "risk": "unsafe", "safe_alternative": "Use NERC evidence packs and critical infrastructure access review gates."},
    {"item": "renewable, REC, green power, Scope 2, or emissions-reduction claim published without certificate/instrument evidence, vintage, ownership, region, calculation method, and double-counting checks", "url": URLS["epa.renewable_energy_certificates"], "reason": "Sustainability claims can be misleading if instruments, factors, method boundaries, and ownership are not preserved.", "risk": "license_unclear", "safe_alternative": "Use Scope 2 reconciliation, REC claim gates, green power claim packets, and GHG inventory evidence receipts."},
    {"item": "environmental compliance, permit, exceedance, air quality, water quality, or facility emissions action submitted or escalated without source timestamp, parameter, threshold, quality flag, and human review", "url": URLS["epa.echo_web_services"], "reason": "Environmental compliance actions carry regulatory, public health, legal, and reputational consequences.", "risk": "destructive", "safe_alternative": "Use ECHO/AQS/AirNow/GHGRP/USGS evidence packets and permit exceedance review gates."},
]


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
    marker = "## Batch 40 - Energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for utility usage data, building benchmarking, grid demand and market data, demand response, reliability evidence, climate/weather features, GHG accounting, renewable claims, air quality, water data, and facility environmental compliance workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["utility meter authorization workflow", "OpenADR demand response approval workflow", "GHG inventory evidence workflow", "REC claim review workflow", "environmental exceedance review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["EIA energy snapshot endpoint", "NOAA climate data refresh endpoint", "eGRID factor refresh endpoint", "AirNow alert endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["Green Button interval ingestion worker", "Portfolio Manager meter sync worker", "GHGRP facility snapshot worker", "USGS water measurement worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["GHG inventory evidence summarizer", "REC claim risk explainer", "grid event evidence summarizer", "environmental exceedance rationale drafter"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["utility meter evidence MCP tool", "GHG inventory packet MCP tool", "environmental compliance snapshot MCP tool", "climate resource feature MCP tool"])
    write_json(ROOT / "catalog" / "energy-utilities-climate-environment-patterns.json", {"schema": "common-capability-actions.energy_utilities_climate_environment_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "energy-utilities-climate-environment-worker-actions.md").write_text(f"""# Energy, Utilities, Climate, Grid, Sustainability, And Environmental Worker Actions

Batch completed: `{NOW}`

This slice adds utility meter ingestion, customer energy data authorization,
building benchmarking, EIA public grid snapshots, load-forecast feature
packets, OpenADR demand response gates, Elexon public grid-market snapshots,
NERC reliability evidence, climate/weather features, GHG inventories, Scope 2
reconciliation, eGRID factor refresh, REC and green-power claim review, ECHO
facility compliance snapshots, AQS/AirNow air quality packets, GHGRP facility
emissions snapshots, USGS water measurements, and environmental exceedance
review gates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Utility customer usage data requires consent, meter scope, revocation, and
  audit receipts before any agent uses it for savings, benchmarking, solar, or
  demand response.
- Grid and demand-response actions are high-risk external operations. Public
  data snapshots can support analysis, but dispatch, access, and event changes
  need operator approval gates.
- GHG, Scope 2, REC, and green-power claims are evidence problems: factor
  year, instrument ownership, vintage, method, boundary, and double-counting
  checks must be preserved.
- Environmental compliance workers should preserve facility IDs, programs,
  parameters, thresholds, data-quality markers, timestamps, and human review.

## Honest Gaps

- No package was installed and no EIA, NOAA, NASA, NREL, EPA, ENERGY STAR,
  Green Button, OpenADR, NERC, Elexon, USGS, GHG Protocol, utility account,
  customer meter, grid, demand-response resource, facility, permit, cloud
  resource, paid API, secret, browser, container, or compliance system was
  executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local energy, utility, grid, sustainability,
  climate, or environmental compliance integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "energy-utilities-climate-environment.md"
    marker = "## Batch 40 Expansion"
    text = path.read_text() if path.exists() else "# Energy / Utilities / Climate / Environment Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Utility and building operations: Green Button interval imports, customer
  authorization gates, ENERGY STAR meter sync, and benchmark alert packets.
- Grid and energy operations: EIA balancing authority snapshots, generation
  and emissions snapshots, load-forecast feature packets, OpenADR demand
  response gates, Elexon balancing-market snapshots, frequency/demand event
  packets, and NERC reliability evidence packs.
- Sustainability and climate: NOAA climate snapshots, NASA POWER renewable
  resource features, Scope 1/2 inventory packets, Scope 2 reconciliation,
  eGRID factor refresh, REC claim gates, and green-power claim packets.
- Environmental compliance: ECHO facility compliance snapshots, AQS air data
  ingestion, AirNow alert packets, GHGRP facility emissions snapshots, USGS
  water measurement snapshots, and permit-limit exceedance review gates.

Primary Batch 40 report:

```text
/home/username/code_projects/common-capability-actions/reports/energy-utilities-climate-environment-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 40 added energy, utilities, climate, grid operations, sustainability, and
environmental compliance workflow actions. High-fit additions include Green
Button interval data imports, customer energy authorization gates, ENERGY STAR
meter sync, EIA demand and generation snapshots, OpenADR demand response
gates, Elexon balancing market snapshots, NERC reliability evidence packs,
critical infrastructure access gates, NOAA and NASA climate/resource packets,
GHG Scope 1/2 inventory packets, Scope 2 reconciliation, eGRID factor refresh,
REC claim review, green-power claim packets, ECHO/AQS/AirNow/GHGRP/USGS
environmental data snapshots, and permit exceedance review gates.

Strategic finding:

Teleon should treat energy and environmental workflows as governed evidence
flows over customer utility data, grid data, climate data, GHG accounting,
renewable claims, and compliance sources. Stable CapabilityTasks must separate
read-only public or consented evidence from high-risk actions such as demand
response dispatch, operational access changes, public sustainability claims,
and regulatory escalation.

No packages were installed. No EIA, NOAA, NASA, NREL, EPA, ENERGY STAR, Green
Button, OpenADR, NERC, Elexon, USGS, GHG Protocol, utility account, customer
meter, grid, demand-response resource, facility, permit, cloud resource, paid
API, secret, browser, container, or compliance system was used by this batch.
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
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "EIA, Elexon, NERC, OpenADR, Green Button, and ENERGY STAR for utility usage, demand response, grid data, reliability, and building benchmarking patterns",
        "NOAA Climate Data Online, NASA POWER, and NREL for climate, meteorology, solar, renewable-resource, and load-forecast feature packets",
        "GHG Protocol, EPA Scope 1/2 guidance, eGRID, RECs, and green power market guidance for emissions inventories, Scope 2 accounting, and renewable claims",
        "EPA ECHO, AQS, AirNow, GHGRP, and USGS Water Services for facility compliance, air quality, greenhouse gas, water, and exceedance review packets",
    ]
    state["batch_40"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/energy-utilities-climate-environment-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_40"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 40 - Energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows"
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
- Added `catalog/energy-utilities-climate-environment-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/energy-utilities-climate-environment-worker-actions.md`.
- Added `use-cases/energy-utilities-climate-environment.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Utility usage data must be scoped by customer authorization, meter, service
  type, time window, units, revocation, and audit receipts.
- Demand response, reliability, and critical infrastructure actions need
  operator approval and cannot be driven directly by public data snapshots or
  model reasoning.
- GHG, Scope 2, REC, and green-power claims need factor-year, method,
  instrument, ownership, vintage, retirement, and double-counting evidence.
- Environmental compliance workflows need facility IDs, program scope,
  pollutants/parameters, thresholds, quality markers, timestamps, and review.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No EIA, NOAA, NASA, NREL, EPA, ENERGY STAR, Green Button, OpenADR, NERC,
  Elexon, USGS, GHG Protocol, utility account, customer meter, grid,
  demand-response resource, facility, permit, cloud resource, paid API, secret,
  browser, container, or compliance system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 40" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 40

Completed energy, utilities, climate, grid operations, sustainability, and
environmental compliance workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/energy-utilities-climate-environment-worker-actions.md
```

New high-fit energy and environmental candidates:

- `utility.green_button_interval_data_import`
- `utility.customer_energy_data_authorization_gate`
- `building.energy_star_portfolio_meter_sync`
- `energy.demand_response_openadr_event_gate`
- `grid.nerc_reliability_standard_evidence_pack`
- `grid.critical_infrastructure_access_review_gate`
- `sustainability.ghg_scope1_scope2_inventory_packet`
- `sustainability.rec_claim_review_gate`
- `env.epa_echo_facility_compliance_snapshot`
- `env.permit_limit_exceedance_review_gate`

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
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
