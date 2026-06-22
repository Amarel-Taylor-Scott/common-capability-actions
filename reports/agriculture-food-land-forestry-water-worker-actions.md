# Agriculture, Food, Land, Forestry, Water, And Natural-Resource Worker Actions

Batch completed: `2026-06-09T23:16:00Z`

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

- USDA NASS QuickStats API: https://quickstats.nass.usda.gov/api
- USDA NASS Cropland Data Layer: https://www.nass.usda.gov/Research_and_Science/Cropland/SARS1a.php
- USDA NRCS Soil Data Access: https://sdmdataaccess.sc.egov.usda.gov/
- USDA ERS Developer: https://www.ers.usda.gov/developer/
- USDA ERS Data APIs: https://www.ers.usda.gov/developer/data-apis/
- USDA ERS Geospatial APIs: https://www.ers.usda.gov/developer/geospatial-apis/
- USDA AMS MyMarketNews API: https://mymarketnews.ams.usda.gov/mymarketnews-api
- USDA FoodData Central API: https://fdc.nal.usda.gov/api-guide.html
- openFDA Food Enforcement API: https://open.fda.gov/apis/food/enforcement/
- USFS FIA DataMart: https://apps.fs.usda.gov/fia/datamart/datamart.html
- USFS Research Data Archive: https://www.fs.usda.gov/rds/archive/
- USGS National Land Cover Database: https://www.usgs.gov/centers/eros/science/national-land-cover-database
- USGS LandsatLook STAC API: https://landsatlook.usgs.gov/stac-server/
- NASA FIRMS API: https://firms.modaps.eosdis.nasa.gov/api/
- LANDFIRE: https://www.landfire.gov/
- GBIF API Reference: https://techdocs.gbif.org/en/openapi/
- USGS Water Services: https://waterservices.usgs.gov/
- Water Quality Portal Web Services: https://www.waterqualitydata.us/webservices_documentation/
- EPA WATERS Web Services: https://www.epa.gov/waterdata/waters-web-services
- FAOSTAT: https://www.fao.org/faostat/en/#data

## New Actions

- `agriculture.nass_quickstats_estimate_snapshot` (49/50): Snapshot official agricultural estimates by commodity, statistic, geography, source, frequency, reference period, year, unit, and load time.
- `agriculture.crop_progress_yield_forecast_packet` (48/50): Prepare crop progress and yield feature packets with official estimates, crop cover, date window, geography, fire/weather disruption signals, and freshness receipts.
- `agriculture.cropland_data_layer_area_extract` (48/50): Extract crop-specific land-cover areas from CDL/CropScape and remote-sensing scene context with class, year, geometry, and raster receipt.
- `agriculture.soil_survey_field_capability_packet` (49/50): Prepare field soil packets with map units, components, slopes, drainage, hydrologic group, interpretations, crop suitability, and data-source receipts.
- `agriculture.irrigation_water_demand_feature_packet` (49/50): Create irrigation water-demand feature packets from crop, soil, streamgage, watershed, water-quality, season, and management context.
- `agriculture.farm_economics_arms_snapshot` (47/50): Snapshot ERS/ARMS farm economics and management indicators with commodity, region, farm type, year, method, and API receipt.
- `agriculture.commodity_market_news_price_snapshot` (48/50): Snapshot commodity market-news reports, prices, volumes, grade/quality, location, report date, and market channel receipts.
- `food.fooddata_nutrient_profile_normalize` (49/50): Normalize food nutrient profiles by FDC ID, food type, brand/foundation/source, serving, nutrient, unit, derivation, and update receipts.
- `food.fda_food_recall_enforcement_snapshot` (49/50): Snapshot openFDA food recall enforcement reports with recall number, status, classification, product, reason, distribution, dates, and weekly update marker.
- `food.recall_lot_trace_review_gate` (50/50): Gate food recall lot-trace reviews by product, lot, supplier, distribution area, classification, inventory match, risk, and reviewer decision.
- `food.price_supply_chain_alert_packet` (48/50): Prepare food supply-chain alert packets from market prices, food access, commodity production/trade, geography, volatility, and source freshness receipts.
- `land.nlcd_land_cover_change_packet` (48/50): Prepare land-cover change packets with NLCD class, year, geometry, impervious/tree canopy markers, area differences, and source-year receipts.
- `land.landsat_stac_scene_selection_packet` (48/50): Select Landsat scenes using STAC collection, item, geometry, datetime, cloud/quality metadata, asset links, and analysis-readiness receipts.
- `land.landfire_fuel_vegetation_packet` (48/50): Prepare LANDFIRE fuel, vegetation, disturbance, historic fire regime, topographic, version, and data-release packets for landscape planning.
- `land.firms_fire_hotspot_alert_packet` (49/50): Prepare fire-hotspot alert packets with area/country, sensor, date, data availability, missing-data, KML footprint, confidence, and escalation receipts.
- `land.wildfire_hazard_prioritization_packet` (49/50): Build wildfire hazard prioritization packets from fuels, vegetation, disturbance, fire occurrence, WUI, hotspots, hazard class, and review status.
- `forestry.fia_inventory_summary_snapshot` (48/50): Snapshot forest inventory summaries with plots, trees, conditions, population/evaluation context, species, biomass, carbon, and region receipts.
- `forestry.research_archive_dataset_receipt` (47/50): Create research dataset receipts with citation, metadata, DOI/source link, topic, geography, temporal range, download/query interface, and conditions of use.
- `biodiversity.gbif_occurrence_download_packet` (48/50): Prepare GBIF occurrence packets with species/taxon filters, country/geometry, date ranges, license, citation, paging/download path, and rate-limit receipts.
- `biodiversity.habitat_species_occurrence_review_packet` (49/50): Gate habitat/species review by occurrence records, habitat cover, water-quality context, date confidence, license, observation uncertainty, and reviewer decision.
- `water.usgs_streamgage_measurement_snapshot` (48/50): Snapshot USGS streamflow, gage height, site, daily values, statistics, and parameter measurements with service and migration receipts.
- `water.wqp_quality_result_ingest` (49/50): Ingest WQP station, result, activity, biological metric, project, characteristic, sample media, provider, HUC, and output-format receipts.
- `water.watershed_quality_station_index_packet` (48/50): Build watershed station index packets with HUC, bBox, station, characteristic, project, activity, site type, and hydrologic feature receipts.
- `water.irrigation_drought_risk_packet` (48/50): Prepare irrigation and drought risk packets from crop, soil, streamflow, water-quality, fire, season, region, and management constraints.
- `natural_resource.protected_land_cover_resource_packet` (47/50): Prepare natural-resource packets with protected area context, land-cover class, habitat/species records, forest/fire datasets, and source uncertainty receipts.

## Highest-Fit Candidates

- `food.recall_lot_trace_review_gate` - Recall Lot Trace Review Gate
- `agriculture.irrigation_water_demand_feature_packet` - Irrigation Water Demand Feature Packet
- `agriculture.nass_quickstats_estimate_snapshot` - NASS QuickStats Estimate Snapshot
- `agriculture.soil_survey_field_capability_packet` - Soil Survey Field Capability Packet
- `biodiversity.habitat_species_occurrence_review_packet` - Habitat Species Occurrence Review Packet
- `food.fda_food_recall_enforcement_snapshot` - FDA Food Recall Enforcement Snapshot
- `food.fooddata_nutrient_profile_normalize` - FoodData Nutrient Profile Normalize
- `land.firms_fire_hotspot_alert_packet` - FIRMS Fire Hotspot Alert Packet
- `land.wildfire_hazard_prioritization_packet` - Wildfire Hazard Prioritization Packet
- `water.wqp_quality_result_ingest` - Water Quality Portal Result Ingest
- `agriculture.commodity_market_news_price_snapshot` - Commodity Market News Price Snapshot
- `agriculture.crop_progress_yield_forecast_packet` - Crop Progress Yield Forecast Packet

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
