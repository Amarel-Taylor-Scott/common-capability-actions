#!/usr/bin/env python3
"""Append Batch 41 agriculture, food, land, forestry, water, and natural-resource actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:16:00Z"
BATCH = 41
SLICE = "agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows"
NEXT_SLICE = "telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows"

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
    ("usda.nass_quickstats", "USDA NASS QuickStats API", "https://quickstats.nass.usda.gov/api", "USDA National Agricultural Statistics Service", "Official QuickStats API context for agricultural production estimates, census and survey data, commodity, geography, year, frequency, counts, formats, and API limits."),
    ("usda.nass_cropland_data_layer", "USDA NASS Cropland Data Layer", "https://www.nass.usda.gov/Research_and_Science/Cropland/SARS1a.php", "USDA National Agricultural Statistics Service", "Official Cropland Data Layer and CropScape context for crop-specific land-cover mapping and agricultural raster products."),
    ("usda.nrcs_soil_data_access", "USDA NRCS Soil Data Access", "https://sdmdataaccess.sc.egov.usda.gov/", "USDA Natural Resources Conservation Service", "Official Soil Data Access context for soil survey data, queryable soil map units, components, interpretations, properties, and spatial soil information."),
    ("usda.ers_developer", "USDA ERS Developer", "https://www.ers.usda.gov/developer/", "USDA Economic Research Service", "Official ERS developer context for machine-readable data, web services, REST APIs, widgets, and geospatial resources."),
    ("usda.ers_data_apis", "USDA ERS Data APIs", "https://www.ers.usda.gov/developer/data-apis/", "USDA Economic Research Service", "Official ERS data API context for ARMS and other ERS machine-readable agricultural economics datasets."),
    ("usda.ers_geospatial_apis", "USDA ERS Geospatial APIs", "https://www.ers.usda.gov/developer/geospatial-apis/", "USDA Economic Research Service", "Official ERS geospatial API context for food environment, food access, rural atlas, ArcGIS REST services, map layers, and county/tract measures."),
    ("usda.ams_market_news_api", "USDA AMS MyMarketNews API", "https://mymarketnews.ams.usda.gov/mymarketnews-api", "USDA Agricultural Marketing Service", "Official MyMarketNews API context for commodity market reports, livestock, dairy, cotton, specialty crops, tobacco, authentication, and market-news data."),
    ("usda.fooddata_central_api", "USDA FoodData Central API", "https://fdc.nal.usda.gov/api-guide.html", "USDA Agricultural Research Service", "Official FoodData Central API context for food search, nutrient profiles, food details, branded foods, foundation foods, and API requests."),
    ("openfda.food_enforcement_api", "openFDA Food Enforcement API", "https://open.fda.gov/apis/food/enforcement/", "U.S. Food and Drug Administration", "Official openFDA food enforcement context for food recall reports, Recall Enterprise System data, weekly updates, classifications, recalls, and responsible-use limits."),
    ("usfs.fia_datamart", "USFS FIA DataMart", "https://apps.fs.usda.gov/fia/datamart/datamart.html", "USDA Forest Service", "Official Forest Inventory and Analysis DataMart context for forest inventory downloads, plots, trees, conditions, population estimates, and forest resource data."),
    ("usfs.research_data_archive", "USFS Research Data Archive", "https://www.fs.usda.gov/rds/archive/", "USDA Forest Service", "Official Forest Service Research Data Archive context for long-term forestry, fire, range, watershed, WUI, wildfire, and natural-resource datasets with metadata and citations."),
    ("usgs.nlcd", "USGS National Land Cover Database", "https://www.usgs.gov/centers/eros/science/national-land-cover-database", "U.S. Geological Survey", "Official NLCD context for land-cover, land-cover change, impervious surface, tree canopy, products, classes, years, and EROS data."),
    ("usgs.landsat_stac", "USGS LandsatLook STAC API", "https://landsatlook.usgs.gov/stac-server/", "U.S. Geological Survey", "Official LandsatLook STAC endpoint context for satellite scene catalogs, collections, items, assets, geometry, datetime, and remote-sensing discovery."),
    ("nasa.firms_api", "NASA FIRMS API", "https://firms.modaps.eosdis.nasa.gov/api/", "NASA LANCE FIRMS", "Official FIRMS API context for fire detection hotspots by area, country, date, sensor, data availability, KML fire footprints, map keys, and missing satellite data."),
    ("landfire.home", "LANDFIRE", "https://www.landfire.gov/", "LANDFIRE", "Official LANDFIRE context for wildland fire and natural resource management, vegetation, disturbance, fuels, historic fire regime, topographic products, WMS/WCS services, and data releases."),
    ("gbif.api_reference", "GBIF API Reference", "https://techdocs.gbif.org/en/openapi/", "Global Biodiversity Information Facility", "Official GBIF API context for occurrence, species, registry, maps, validator, downloads, paging, filters, licenses, attribution, and rate-limit guidance."),
    ("usgs.water_services", "USGS Water Services", "https://waterservices.usgs.gov/", "U.S. Geological Survey", "Official USGS water services context for REST APIs, instantaneous values, streamflow, gage height, sites, daily values, statistics, and water-quality services."),
    ("waterquality.portal_web_services", "Water Quality Portal Web Services", "https://www.waterqualitydata.us/webservices_documentation/", "National Water Quality Monitoring Council", "Official WQP web-services context for project, station, result, activity, biological metric, bBox/HUC/location filters, WQX/NWIS data, output formats, and large water-quality downloads."),
    ("epa.waters_web_services", "EPA WATERS Web Services", "https://www.epa.gov/waterdata/waters-web-services", "U.S. Environmental Protection Agency", "Official WATERS web-services context for waterbody, watershed, reach, feature, hydrologic, and environmental water-data services."),
    ("fao.faostat", "FAOSTAT", "https://www.fao.org/faostat/en/#data", "Food and Agriculture Organization of the United Nations", "Official FAOSTAT context for global food, agriculture, production, trade, land use, inputs, emissions, and food-security data domains."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_agriculture_food_land_water_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_crop_food_safety_land_water_or_resource_action_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "geography_and_time_window_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + farm_field_facility_site_or_region_ref + time_window + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_agriculture_food_land_water_or_resource_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["issue_food_safety_public_alert_without_review", "make_land_or_water_management_change_without_approval", "claim_crop_food_or_resource_status_without_source_receipt"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "site_or_region_ref", "time_window", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "agriculture.nass_quickstats_estimate_snapshot", "name": "NASS QuickStats Estimate Snapshot", "cat": "data_ingestion", "score": 49, "sources": ["usda.nass_quickstats", "fao.faostat"], "one": "Snapshot official agricultural estimates by commodity, statistic, geography, source, frequency, reference period, year, unit, and load time.", "problem": "Agents need reproducible crop and livestock estimate receipts before market, planning, or policy analysis.", "receipts": ["commodity_ref", "geography_ref", "year_or_period", "unit", "snapshot_hash"], "forbidden": ["compare_estimates_without_source_frequency_or_unit", "exceed_api_limit_without_count_preflight", "claim_farm_level_truth_from_aggregate_estimate"], "secrets": False},
    {"id": "agriculture.crop_progress_yield_forecast_packet", "name": "Crop Progress Yield Forecast Packet", "cat": "context_freshness", "score": 48, "sources": ["usda.nass_quickstats", "usda.nass_cropland_data_layer", "nasa.firms_api"], "one": "Prepare crop progress and yield feature packets with official estimates, crop cover, date window, geography, fire/weather disruption signals, and freshness receipts.", "problem": "Agents need source-backed crop status inputs before forecasting, procurement, or advisory workflows.", "receipts": ["crop_ref", "region_ref", "estimate_count", "landcover_ref", "freshness_status"], "forbidden": ["forecast_yield_without_source_and_period_refs", "mix_crop_cover_years_without_marker", "hide_disruption_or_missing_status"], "secrets": False},
    {"id": "agriculture.cropland_data_layer_area_extract", "name": "Cropland Data Layer Area Extract", "cat": "web_extraction", "score": 48, "sources": ["usda.nass_cropland_data_layer", "usgs.landsat_stac"], "one": "Extract crop-specific land-cover areas from CDL/CropScape and remote-sensing scene context with class, year, geometry, and raster receipt.", "problem": "Agents need deterministic crop-area evidence before acreage comparison or field portfolio analysis.", "receipts": ["geometry_ref", "cdl_year", "crop_class_count", "area_summary", "decision"], "forbidden": ["infer_field_boundaries_without_geometry_receipt", "mix_raster_years_without_marker", "treat_classification_as_ground_truth_without_confidence"]},
    {"id": "agriculture.soil_survey_field_capability_packet", "name": "Soil Survey Field Capability Packet", "cat": "context_verification", "score": 49, "sources": ["usda.nrcs_soil_data_access", "usda.nass_quickstats"], "one": "Prepare field soil packets with map units, components, slopes, drainage, hydrologic group, interpretations, crop suitability, and data-source receipts.", "problem": "Agents need soil evidence before agronomic recommendations, land valuation, or conservation planning.", "receipts": ["field_geometry_ref", "map_unit_count", "component_count", "interpretation_refs", "decision"], "forbidden": ["recommend_land_use_without_soil_component_context", "drop_map_unit_or_slope_limits", "treat_soil_survey_as_recent_field_measurement"]},
    {"id": "agriculture.irrigation_water_demand_feature_packet", "name": "Irrigation Water Demand Feature Packet", "cat": "context_freshness", "score": 49, "sources": ["usda.nrcs_soil_data_access", "usgs.water_services", "waterquality.portal_web_services", "usda.nass_quickstats"], "one": "Create irrigation water-demand feature packets from crop, soil, streamgage, watershed, water-quality, season, and management context.", "problem": "Agents need water-source and soil/crop receipts before irrigation scheduling or risk analysis.", "receipts": ["field_ref", "crop_ref", "water_site_refs", "soil_refs", "freshness_status"], "forbidden": ["schedule_irrigation_without_water_rights_or_source_review", "ignore_streamflow_or_water_quality_context", "mix_crop_stage_and_soil_data_without_marker"]},
    {"id": "agriculture.farm_economics_arms_snapshot", "name": "Farm Economics ARMS Snapshot", "cat": "data_ingestion", "score": 47, "sources": ["usda.ers_developer", "usda.ers_data_apis", "usda.nass_quickstats"], "one": "Snapshot ERS/ARMS farm economics and management indicators with commodity, region, farm type, year, method, and API receipt.", "problem": "Agents need agricultural economics receipts before farm planning, benchmarking, and policy analysis.", "receipts": ["dataset_ref", "commodity_or_farm_type", "region_ref", "year", "snapshot_hash"], "forbidden": ["claim_current_farm_economics_without_dataset_year", "merge_farm_types_without_method_context", "hide_sample_or_aggregate_limits"]},
    {"id": "agriculture.commodity_market_news_price_snapshot", "name": "Commodity Market News Price Snapshot", "cat": "search_retrieval", "score": 48, "sources": ["usda.ams_market_news_api", "usda.nass_quickstats"], "one": "Snapshot commodity market-news reports, prices, volumes, grade/quality, location, report date, and market channel receipts.", "problem": "Agents need market-price evidence before procurement, pricing, hedging-adjacent analysis, or alerts.", "receipts": ["commodity_ref", "market_location", "report_date", "price_unit", "snapshot_hash"], "forbidden": ["issue_trade_instruction_from_market_news", "compare_prices_without_grade_location_or_unit", "hide_stale_report_status"]},
    {"id": "food.fooddata_nutrient_profile_normalize", "name": "FoodData Nutrient Profile Normalize", "cat": "structured_extraction", "score": 49, "sources": ["usda.fooddata_central_api"], "one": "Normalize food nutrient profiles by FDC ID, food type, brand/foundation/source, serving, nutrient, unit, derivation, and update receipts.", "problem": "Agents need stable food-nutrition records instead of re-parsing labels or free-form nutrition text.", "receipts": ["fdc_id", "food_type", "nutrient_count", "unit_status", "normalization_hash"], "forbidden": ["claim_nutrition_without_source_record", "mix_serving_and_100g_units_without_marker", "drop_branded_or_foundation_food_type"], "secrets": False},
    {"id": "food.fda_food_recall_enforcement_snapshot", "name": "FDA Food Recall Enforcement Snapshot", "cat": "data_ingestion", "score": 49, "sources": ["openfda.food_enforcement_api"], "one": "Snapshot openFDA food recall enforcement reports with recall number, status, classification, product, reason, distribution, dates, and weekly update marker.", "problem": "Agents need recall evidence receipts before supplier, inventory, or food-safety triage.", "receipts": ["recall_ref", "classification", "product_hash", "distribution_scope", "snapshot_hash"], "forbidden": ["issue_public_recall_alert_from_openfda_alone", "treat_recall_status_as_lifecycle_current", "drop_classification_or_distribution_context"], "secrets": False},
    {"id": "food.recall_lot_trace_review_gate", "name": "Recall Lot Trace Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["openfda.food_enforcement_api", "usda.ams_market_news_api"], "one": "Gate food recall lot-trace reviews by product, lot, supplier, distribution area, classification, inventory match, risk, and reviewer decision.", "problem": "Agents must not remove inventory or notify customers without recall and lot-match evidence.", "receipts": ["recall_ref", "lot_ref", "supplier_ref", "match_status", "decision"], "forbidden": ["notify_or_remove_inventory_without_lot_match_review", "ignore_recall_classification_or_distribution", "treat_openfda_as_complete_alert_lifecycle"]},
    {"id": "food.price_supply_chain_alert_packet", "name": "Food Price Supply Chain Alert Packet", "cat": "notification_alerting", "score": 48, "sources": ["usda.ams_market_news_api", "usda.ers_geospatial_apis", "fao.faostat"], "one": "Prepare food supply-chain alert packets from market prices, food access, commodity production/trade, geography, volatility, and source freshness receipts.", "problem": "Agents need explainable food-market alerts before procurement, policy, or retail planning decisions.", "receipts": ["commodity_ref", "region_ref", "indicator_count", "freshness_status", "decision"], "forbidden": ["issue_supply_alert_without_source_window", "mix_local_market_and_global_stats_without_marker", "omit_food_access_or_distribution_context"], "secrets": False},
    {"id": "land.nlcd_land_cover_change_packet", "name": "NLCD Land Cover Change Packet", "cat": "context_verification", "score": 48, "sources": ["usgs.nlcd", "usda.ers_geospatial_apis"], "one": "Prepare land-cover change packets with NLCD class, year, geometry, impervious/tree canopy markers, area differences, and source-year receipts.", "problem": "Agents need land-change receipts before zoning, habitat, watershed, or natural-resource analysis.", "receipts": ["geometry_ref", "nlcd_years", "class_change_count", "area_delta", "decision"], "forbidden": ["claim_land_use_change_without_year_and_class", "mix_geometries_without_projection_marker", "treat_classified_cover_as_permit_status"], "secrets": False},
    {"id": "land.landsat_stac_scene_selection_packet", "name": "Landsat STAC Scene Selection Packet", "cat": "search_retrieval", "score": 48, "sources": ["usgs.landsat_stac", "usgs.nlcd"], "one": "Select Landsat scenes using STAC collection, item, geometry, datetime, cloud/quality metadata, asset links, and analysis-readiness receipts.", "problem": "Agents need reproducible remote-sensing scene selection before land, crop, forest, or water analysis.", "receipts": ["collection_ref", "item_count", "geometry_ref", "datetime_window", "asset_manifest"], "forbidden": ["run_land_analysis_without_scene_manifest", "ignore_cloud_or_quality_filters", "mix_sensors_or_products_without_marker"], "secrets": False},
    {"id": "land.landfire_fuel_vegetation_packet", "name": "LANDFIRE Fuel Vegetation Packet", "cat": "context_verification", "score": 48, "sources": ["landfire.home", "usfs.research_data_archive"], "one": "Prepare LANDFIRE fuel, vegetation, disturbance, historic fire regime, topographic, version, and data-release packets for landscape planning.", "problem": "Agents need wildland fuel and vegetation receipts before fire-risk, restoration, or resource-prioritization workflows.", "receipts": ["landscape_ref", "product_refs", "release_date", "fuel_status", "decision"], "forbidden": ["prioritize_treatment_without_versioned_fuel_data", "mix_landfire_releases_without_marker", "treat_landscape_model_as_field_inspection"]},
    {"id": "land.firms_fire_hotspot_alert_packet", "name": "FIRMS Fire Hotspot Alert Packet", "cat": "notification_alerting", "score": 49, "sources": ["nasa.firms_api", "landfire.home"], "one": "Prepare fire-hotspot alert packets with area/country, sensor, date, data availability, missing-data, KML footprint, confidence, and escalation receipts.", "problem": "Agents need satellite fire-detection receipts before alerting, field triage, or resource planning.", "receipts": ["area_ref", "sensor_ref", "date_window", "hotspot_count", "decision"], "forbidden": ["dispatch_fire_resources_from_hotspot_alone", "ignore_missing_satellite_data", "hide_sensor_or_confidence_context"]},
    {"id": "land.wildfire_hazard_prioritization_packet", "name": "Wildfire Hazard Prioritization Packet", "cat": "context_verification", "score": 49, "sources": ["landfire.home", "usfs.research_data_archive", "nasa.firms_api"], "one": "Build wildfire hazard prioritization packets from fuels, vegetation, disturbance, fire occurrence, WUI, hotspots, hazard class, and review status.", "problem": "Agents need multi-source wildfire evidence before recommendations for mitigation or inspections.", "receipts": ["area_ref", "hazard_inputs", "fire_history_refs", "wui_status", "decision"], "forbidden": ["recommend_mitigation_without_owner_or_field_review", "ignore_wui_or_fuel_version", "treat_hotspot_as_confirmed_fire"]},
    {"id": "forestry.fia_inventory_summary_snapshot", "name": "FIA Inventory Summary Snapshot", "cat": "data_ingestion", "score": 48, "sources": ["usfs.fia_datamart", "usfs.research_data_archive"], "one": "Snapshot forest inventory summaries with plots, trees, conditions, population/evaluation context, species, biomass, carbon, and region receipts.", "problem": "Agents need authoritative forest inventory receipts before forestry, carbon, or timber-adjacent analysis.", "receipts": ["region_ref", "evaluation_ref", "plot_count", "species_count", "snapshot_hash"], "forbidden": ["claim_stand_level_inventory_from_aggregate_fia_data", "mix_evaluations_without_marker", "drop_sampling_or_population_context"], "secrets": False},
    {"id": "forestry.research_archive_dataset_receipt", "name": "Forest Research Archive Dataset Receipt", "cat": "context_verification", "score": 47, "sources": ["usfs.research_data_archive"], "one": "Create research dataset receipts with citation, metadata, DOI/source link, topic, geography, temporal range, download/query interface, and conditions of use.", "problem": "Agents need dataset citation and metadata receipts before reusing Forest Service research data.", "receipts": ["dataset_ref", "citation_ref", "metadata_status", "temporal_range", "usage_terms"], "forbidden": ["reuse_dataset_without_citation_or_terms", "drop_metadata_or_geography_context", "treat_research_data_as_operational_current_status"], "secrets": False},
    {"id": "biodiversity.gbif_occurrence_download_packet", "name": "GBIF Occurrence Download Packet", "cat": "search_retrieval", "score": 48, "sources": ["gbif.api_reference"], "one": "Prepare GBIF occurrence packets with species/taxon filters, country/geometry, date ranges, license, citation, paging/download path, and rate-limit receipts.", "problem": "Agents need biodiversity occurrence evidence that preserves attribution and query reproducibility.", "receipts": ["taxon_ref", "filter_hash", "occurrence_count", "license_summary", "decision"], "forbidden": ["bulk_query_occurrences_without_download_or_rate_strategy", "drop_license_or_citation", "claim_species_absence_from_sparse_occurrence_data"], "secrets": False},
    {"id": "biodiversity.habitat_species_occurrence_review_packet", "name": "Habitat Species Occurrence Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["gbif.api_reference", "usgs.nlcd", "landfire.home", "waterquality.portal_web_services"], "one": "Gate habitat/species review by occurrence records, habitat cover, water-quality context, date confidence, license, observation uncertainty, and reviewer decision.", "problem": "Agents need human-reviewed biodiversity packets before conservation, land-use, or impact claims.", "receipts": ["species_ref", "habitat_geometry_ref", "occurrence_count", "uncertainty_status", "decision"], "forbidden": ["make_species_impact_claim_without_review", "ignore_observation_uncertainty_or_license", "treat_occurrence_points_as_population_estimate"]},
    {"id": "water.usgs_streamgage_measurement_snapshot", "name": "USGS Streamgage Measurement Snapshot", "cat": "data_ingestion", "score": 48, "sources": ["usgs.water_services"], "one": "Snapshot USGS streamflow, gage height, site, daily values, statistics, and parameter measurements with service and migration receipts.", "problem": "Agents need water measurement receipts before flood, irrigation, drought, or watershed workflows.", "receipts": ["site_ref", "parameter_refs", "time_window", "service_type", "snapshot_hash"], "forbidden": ["mix_instantaneous_daily_and_statistics_without_marker", "use_station_without_site_metadata", "ignore_service_migration_notice"], "secrets": False},
    {"id": "water.wqp_quality_result_ingest", "name": "Water Quality Portal Result Ingest", "cat": "data_ingestion", "score": 49, "sources": ["waterquality.portal_web_services", "usgs.water_services"], "one": "Ingest WQP station, result, activity, biological metric, project, characteristic, sample media, provider, HUC, and output-format receipts.", "problem": "Agents need clean water-quality ingestion contracts for watershed and facility-context analysis.", "receipts": ["station_count", "result_count", "characteristic_refs", "provider_refs", "normalization_hash"], "forbidden": ["compare_water_quality_without_characteristic_or_unit", "ignore_provider_or_profile_version", "run_large_download_without_format_and_retry_plan"], "secrets": False},
    {"id": "water.watershed_quality_station_index_packet", "name": "Watershed Quality Station Index Packet", "cat": "context_verification", "score": 48, "sources": ["waterquality.portal_web_services", "epa.waters_web_services", "usgs.water_services"], "one": "Build watershed station index packets with HUC, bBox, station, characteristic, project, activity, site type, and hydrologic feature receipts.", "problem": "Agents need watershed evidence packets before monitoring-plan, watershed-health, or compliance-adjacent analysis.", "receipts": ["huc_ref", "station_count", "characteristic_count", "feature_refs", "decision"], "forbidden": ["claim_watershed_status_without_station_coverage", "mix_huc_and_bbox_without_geometry_marker", "ignore_provider_or_site_type"]},
    {"id": "water.irrigation_drought_risk_packet", "name": "Irrigation Drought Risk Packet", "cat": "context_verification", "score": 48, "sources": ["usgs.water_services", "usda.nrcs_soil_data_access", "usda.nass_quickstats", "nasa.firms_api"], "one": "Prepare irrigation and drought risk packets from crop, soil, streamflow, water-quality, fire, season, region, and management constraints.", "problem": "Agents need multi-source drought-risk evidence before irrigation, crop, or operations recommendations.", "receipts": ["field_or_region_ref", "crop_ref", "water_refs", "risk_inputs", "decision"], "forbidden": ["recommend_irrigation_action_without_rights_or_operator_review", "ignore_water_quality_or_streamflow", "hide_conflicting_crop_soil_or_fire_signals"]},
    {"id": "natural_resource.protected_land_cover_resource_packet", "name": "Protected Land Cover Resource Packet", "cat": "context_verification", "score": 47, "sources": ["usgs.nlcd", "usfs.research_data_archive", "gbif.api_reference", "landfire.home"], "one": "Prepare natural-resource packets with protected area context, land-cover class, habitat/species records, forest/fire datasets, and source uncertainty receipts.", "problem": "Agents need careful natural-resource evidence before land-use, conservation, or restoration planning claims.", "receipts": ["area_ref", "landcover_refs", "species_refs", "resource_dataset_refs", "decision"], "forbidden": ["recommend_land_management_change_without_authority_review", "ignore_species_license_or_uncertainty", "treat_public_dataset_as_site_inspection"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "farm, field, soil, crop, irrigation, or water-management recommendation issued as operational instruction without grower/operator review, rights/scope, local conditions, and source receipts", "url": URLS["usda.nrcs_soil_data_access"], "reason": "Agronomic and water-management actions can affect yield, cost, safety, water rights, and environmental outcomes.", "risk": "destructive", "safe_alternative": "Use crop, soil, water, and irrigation evidence packets with human review gates before operational action."},
    {"item": "food recall, lot trace, supplier, inventory, or customer notification action executed from openFDA or market data alone without lot-match evidence and food-safety review", "url": URLS["openfda.food_enforcement_api"], "reason": "Food safety actions affect public health, inventory, suppliers, customers, and regulatory exposure.", "risk": "destructive", "safe_alternative": "Use recall lot-trace review gates, classification receipts, distribution scope, and reviewer decisions."},
    {"item": "wildfire, fire hotspot, fuel, land-cover, or remote-sensing result treated as confirmed field condition or dispatch instruction without confidence, date, sensor, field validation, and authority review", "url": URLS["nasa.firms_api"], "reason": "Remote-sensing and modeled fire/land products are evidence signals, not autonomous operational authority.", "risk": "unsafe", "safe_alternative": "Use FIRMS, LANDFIRE, Landsat, NLCD, and field-review packets with confidence and version receipts."},
    {"item": "species, biodiversity, habitat, protected-land, or conservation impact claim made from occurrence records or land-cover data without license, uncertainty, survey effort, date, and expert review", "url": URLS["gbif.api_reference"], "reason": "Occurrence data and habitat layers can be sparse, biased, licensed, or unsuitable for absence/population claims.", "risk": "privacy", "safe_alternative": "Use habitat/species occurrence review packets with attribution, uncertainty, and reviewer gates."},
    {"item": "water quality, watershed, streamgage, or environmental health conclusion asserted without station coverage, parameter/unit, provider, quality flag, HUC/geometry, and time-window receipts", "url": URLS["waterquality.portal_web_services"], "reason": "Water and watershed data are sensitive to station coverage, parameter definitions, providers, time windows, and quality controls.", "risk": "unsafe", "safe_alternative": "Use WQP/USGS/WATERS evidence packets and permit or watershed review gates."},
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
    marker = "## Batch 41 - Agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for agriculture statistics, crop cover, soil survey, farm economics, market news, food nutrients, food recall enforcement, forestry inventory, research datasets, land cover, Landsat scene selection, FIRMS fire hotspots, LANDFIRE fuels/vegetation, biodiversity occurrence data, water services, water quality, WATERS hydrology, and FAOSTAT food/agriculture data.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["crop and soil evidence workflow", "food recall lot trace workflow", "remote sensing land cover workflow", "water quality station index workflow", "biodiversity habitat review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["NASS QuickStats snapshot endpoint", "FoodData Central nutrient normalize endpoint", "FIRMS fire hotspot alert endpoint", "GBIF occurrence packet endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["Cropland Data Layer area extract worker", "WQP water quality ingestion worker", "FIA inventory summary worker", "Landsat STAC scene selection worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["crop evidence packet summarizer", "food recall risk rationale drafter", "water quality station coverage explainer", "habitat occurrence uncertainty explainer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["agriculture estimate snapshot MCP tool", "food recall review MCP tool", "land cover evidence MCP tool", "water quality packet MCP tool"])
    write_json(ROOT / "catalog" / "agriculture-food-land-forestry-water-patterns.json", {"schema": "common-capability-actions.agriculture_food_land_forestry_water_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "agriculture-food-land-forestry-water-worker-actions.md").write_text(f"""# Agriculture, Food, Land, Forestry, Water, And Natural-Resource Worker Actions

Batch completed: `{NOW}`

This slice adds NASS agricultural estimates, crop progress/yield feature
packets, Cropland Data Layer extraction, soil survey packets, irrigation water
demand features, farm economics snapshots, commodity market news, FoodData
Central nutrient normalization, openFDA recall snapshots, recall lot-trace
review, food supply alerts, NLCD land-cover change, Landsat STAC scene
selection, LANDFIRE fuels/vegetation, FIRMS fire hotspot alerts, wildfire
hazard prioritization, FIA forest inventory, Forest Service research archive
receipts, GBIF occurrence packets, habitat/species review, USGS streamgage
snapshots, WQP water-quality ingestion, watershed station indexing, drought
risk packets, and protected land/resource evidence packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Agriculture and natural-resource workflows often combine aggregate official
  statistics, remote sensing, soil survey, market reports, and site-level water
  data; every recommendation needs geography, time, unit, source, and confidence
  receipts.
- Food safety and recall actions need strict lot, supplier, classification,
  distribution, inventory, and human-review gates.
- Remote sensing, land cover, fire hotspots, and biodiversity records are
  evidence signals, not operational authority or field-confirmed truth.
- Water and watershed workflows need station coverage, HUC/geometry, provider,
  parameter, unit, quality/profile version, and download/retry receipts.

## Honest Gaps

- No package was installed and no USDA, FDA, USFS, USGS, NASA, LANDFIRE, GBIF,
  WQP, EPA WATERS, FAOSTAT, farm, field, supplier, food safety, forest,
  water-rights, protected-land, cloud resource, paid API, secret, browser,
  container, or operational natural-resource system was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local agriculture, food, land, forestry, water,
  biodiversity, or natural-resource integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "agriculture-food-land-forestry-water.md"
    marker = "## Batch 41 Expansion"
    text = path.read_text() if path.exists() else "# Agriculture / Food / Land / Forestry / Water Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Agriculture and farm planning: NASS estimate snapshots, crop progress/yield
  feature packets, CDL area extraction, soil survey packets, irrigation water
  demand features, farm economics snapshots, and commodity market news.
- Food systems and safety: FoodData Central nutrient normalization, food recall
  enforcement snapshots, recall lot-trace review gates, and food supply-chain
  alert packets.
- Land, forestry, and biodiversity: NLCD land-cover change, Landsat STAC scene
  selection, LANDFIRE fuel/vegetation packets, FIRMS fire alerts, wildfire
  hazard packets, FIA inventory, research archive receipts, GBIF occurrence
  packets, habitat/species review, and protected land/resource packets.
- Water management: USGS streamgage snapshots, WQP water-quality ingestion,
  watershed station index packets, and irrigation drought-risk packets.

Primary Batch 41 report:

```text
/home/username/code_projects/common-capability-actions/reports/agriculture-food-land-forestry-water-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 41 added agriculture, food systems, land use, forestry, water management,
and natural-resource workflow actions. High-fit additions include NASS
QuickStats snapshots, crop progress/yield packets, CDL area extraction, soil
survey capability packets, irrigation water-demand features, market news
snapshots, FoodData Central nutrient normalization, FDA recall snapshots,
recall lot-trace review gates, NLCD land-cover change packets, Landsat STAC
scene selection, LANDFIRE fuel/vegetation packets, FIRMS fire alert packets,
wildfire hazard packets, FIA forest inventory snapshots, GBIF occurrence
download packets, habitat/species review packets, WQP water-quality ingestion,
and watershed/irrigation risk packets.

Strategic finding:

Teleon should treat agriculture, food, land, forestry, biodiversity, and water
workflows as multi-source evidence assembly problems. Stable CapabilityTasks
must preserve geography, time window, units, source authority, data profile,
confidence, licenses, quality flags, and human approval before operational
recommendations, public alerts, inventory moves, conservation claims, or field
actions.

No packages were installed. No USDA, FDA, USFS, USGS, NASA, LANDFIRE, GBIF,
WQP, EPA WATERS, FAOSTAT, farm, field, supplier, food safety, forest,
water-rights, protected-land, cloud resource, paid API, secret, browser,
container, or operational natural-resource system was used by this batch.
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
        "USDA NASS QuickStats, Cropland Data Layer, NRCS Soil Data Access, ERS APIs, and AMS Market News for agriculture statistics, crop cover, soils, farm economics, and market reports",
        "USDA FoodData Central and openFDA food enforcement for food nutrient profiles, recall evidence, and lot-trace review candidates",
        "USGS NLCD and Landsat STAC, NASA FIRMS, LANDFIRE, USFS FIA/Data Archive, and GBIF for land cover, fire, forestry, biodiversity, and habitat evidence packets",
        "USGS Water Services, Water Quality Portal, EPA WATERS, and FAOSTAT for water, watershed, food/agriculture, and natural-resource data workflows",
    ]
    state["batch_41"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/agriculture-food-land-forestry-water-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_41"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 41 - Agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows"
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
- Added `catalog/agriculture-food-land-forestry-water-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/agriculture-food-land-forestry-water-worker-actions.md`.
- Added `use-cases/agriculture-food-land-forestry-water.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Crop, soil, irrigation, fire, land-cover, and water-management recommendations
  need geography, time, units, confidence, rights/scope, and human review.
- Food recall workflows need lot trace, supplier, distribution, classification,
  inventory match, and reviewer evidence before operational action.
- Remote-sensing and biodiversity data should feed evidence packets, not
  direct field or conservation decisions.
- Water quality and watershed workflows need station coverage, provider,
  parameter, unit, HUC/geometry, data profile, and quality receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No USDA, FDA, USFS, USGS, NASA, LANDFIRE, GBIF, WQP, EPA WATERS, FAOSTAT,
  farm, field, supplier, food safety, forest, water-rights, protected-land,
  cloud resource, paid API, secret, browser, container, or operational
  natural-resource system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 41" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 41

Completed agriculture, food systems, land use, forestry, water management, and
natural-resource operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/agriculture-food-land-forestry-water-worker-actions.md
```

New high-fit agriculture and natural-resource candidates:

- `agriculture.nass_quickstats_estimate_snapshot`
- `agriculture.soil_survey_field_capability_packet`
- `agriculture.irrigation_water_demand_feature_packet`
- `food.fooddata_nutrient_profile_normalize`
- `food.recall_lot_trace_review_gate`
- `land.firms_fire_hotspot_alert_packet`
- `land.wildfire_hazard_prioritization_packet`
- `biodiversity.habitat_species_occurrence_review_packet`
- `water.wqp_quality_result_ingest`
- `water.watershed_quality_station_index_packet`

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
