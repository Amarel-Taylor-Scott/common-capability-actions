# Energy, Utilities, Climate, Grid, Sustainability, And Environmental Worker Actions

Batch completed: `2026-06-09T23:09:00Z`

This slice adds utility meter ingestion, customer energy data authorization,
building benchmarking, EIA public grid snapshots, load-forecast feature
packets, OpenADR demand response gates, Elexon public grid-market snapshots,
NERC reliability evidence, climate/weather features, GHG inventories, Scope 2
reconciliation, eGRID factor refresh, REC and green-power claim review, ECHO
facility compliance snapshots, AQS/AirNow air quality packets, GHGRP facility
emissions snapshots, USGS water measurements, and environmental exceedance
review gates.

## Sources

- EIA Open Data API: https://www.eia.gov/opendata/
- NOAA Climate Data Online API: https://www.ncei.noaa.gov/cdo-web/webservices/v2
- NASA POWER API: https://power.larc.nasa.gov/docs/services/api/
- NREL Developer Network APIs: https://developer.nrel.gov/docs/
- EPA Air Quality System API: https://aqs.epa.gov/aqsweb/documents/data_api.html
- AirNow API Documentation: https://docs.airnowapi.org/
- EPA ECHO Web Services: https://echo.epa.gov/tools/web-services
- EPA GHGRP Reported Data: https://www.epa.gov/ghgreporting/ghgrp-reported-data
- ENERGY STAR Portfolio Manager Web Services: https://portfoliomanager.energystar.gov/webservices/home
- Green Button Data: https://www.greenbuttondata.org/
- OpenADR Alliance: https://www.openadr.org/
- NERC Reliability Standards: https://www.nerc.com/standards/reliability-standards
- Elexon Insights Solution API: https://developer.data.elexon.co.uk/
- USGS Water Services: https://waterservices.usgs.gov/
- GHG Protocol Corporate Standard: https://ghgprotocol.org/corporate-standard
- GHG Protocol Scope 2 Guidance: https://ghgprotocol.org/scope-2-guidance
- EPA eGRID: https://www.epa.gov/egrid
- EPA Scope 1 and Scope 2 Inventory Guidance: https://www.epa.gov/climateleadership/scope-1-and-scope-2-inventory-guidance
- EPA Renewable Energy Certificates: https://www.epa.gov/green-power-markets/renewable-energy-certificates-recs
- EPA U.S. Renewable Electricity Market: https://www.epa.gov/green-power-markets/us-renewable-electricity-market
- EPA Greenhouse Gas Equivalencies Calculator: https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator

## New Actions

- `utility.green_button_interval_data_import` (50/50): Import standardized customer electricity, gas, or water interval usage data with meter, account, time zone, unit, authorization, and source receipts.
- `utility.customer_energy_data_authorization_gate` (50/50): Gate third-party access to customer utility data by authorization, account, meter, service type, scope, revocation, and audit receipts.
- `building.energy_star_portfolio_meter_sync` (49/50): Sync building meters and consumption into Portfolio Manager with property, meter, fuel, unit, date range, sharing, and benchmark metric receipts.
- `building.energy_star_benchmark_alert_packet` (47/50): Generate building benchmark alert packets with ENERGY STAR metrics, weather-normalized usage, GHG equivalencies, missing meters, outliers, and review decisions.
- `energy.eia_balancing_authority_demand_snapshot` (49/50): Snapshot balancing authority demand, forecast demand, generation, interchange, and time-series metadata from public EIA electricity datasets.
- `energy.eia_power_generation_emissions_snapshot` (48/50): Snapshot generation, fuel, plant, sector, state, emissions, and grid-factor context for public power-sector analysis.
- `energy.load_forecast_weather_feature_packet` (49/50): Prepare load-forecast feature packets with climate observations, meteorology, solar, temperature, demand history, holidays, geography, and freshness receipts.
- `energy.demand_response_openadr_event_gate` (50/50): Gate demand-response events by program, resource, customer scope, event signal, opt-out status, baseline, telemetry, settlement, and operator approval.
- `grid.elexon_balancing_market_snapshot` (48/50): Snapshot public balancing-market datasets, demand forecasts, generation forecasts, frequency, wind forecasts, bid-offer data, and latest publish times.
- `grid.frequency_and_demand_event_packet` (48/50): Prepare grid frequency, demand, margin, forecast, and event packets with source timestamps, thresholds, reliability context, and review status.
- `grid.nerc_reliability_standard_evidence_pack` (49/50): Assemble reliability-standard evidence packets with requirement mapping, asset scope, control owner, evidence refs, exception status, and audit readiness.
- `grid.critical_infrastructure_access_review_gate` (50/50): Gate critical grid, demand-response, utility, and operational-system access changes by asset, role, perimeter, approval, review period, and incident-readiness receipts.
- `climate.noaa_climate_observation_snapshot` (48/50): Snapshot NOAA climate datasets, stations, locations, datatypes, observations, units, coverage, and date ranges with retrieval receipts.
- `climate.nasa_power_renewable_resource_feature_packet` (48/50): Create renewable-resource feature packets with solar, meteorology, temperature, wind-adjacent, point/regional geometry, temporal resolution, and parameter receipts.
- `sustainability.ghg_scope1_scope2_inventory_packet` (50/50): Prepare Scope 1 and Scope 2 inventory packets with organizational boundary, activity data, emission factors, gases, calculation method, base year, and evidence receipts.
- `sustainability.scope2_market_location_reconcile` (49/50): Reconcile Scope 2 location-based and market-based electricity emissions using consumption, grid factors, contract instruments, RECs, vintage, and claim receipts.
- `sustainability.egrid_emissions_factor_refresh` (48/50): Refresh eGRID plant, subregion, generation, emissions, emission-rate, and grid-factor references with dataset-year and methodology receipts.
- `sustainability.rec_claim_review_gate` (50/50): Gate renewable-energy certificate claims by tracking ID, vintage, fuel type, facility, eligibility, emissions rate, retirement, ownership, and double-counting checks.
- `sustainability.green_power_market_claim_packet` (49/50): Prepare green-power market claim packets with procurement type, REC/EAC evidence, supplier, vintage, region, claims language, verification, and review status.
- `env.epa_echo_facility_compliance_snapshot` (49/50): Snapshot public facility compliance, enforcement, permit, pollutant, inspection, and regulated-entity data with facility and program receipts.
- `env.epa_aqs_air_quality_data_ingest` (48/50): Ingest EPA AQS sample, daily, quarterly, annual, monitor, QA, and parameter-code data with geography, unit, date, and revision receipts.
- `env.airnow_air_quality_alert_packet` (48/50): Prepare AirNow alert packets with current AQI, forecast category, reporting area, pollutant, timestamp, audience, and escalation receipts.
- `env.ghgrp_facility_emissions_snapshot` (48/50): Snapshot public GHGRP facility emissions by facility, sector, gas, reporting year, source category, and reported-data provenance.
- `env.usgs_water_measurement_snapshot` (47/50): Snapshot USGS streamflow, gage height, site, statistics, daily value, and water-quality measurements with station, parameter, date, and service receipts.
- `env.permit_limit_exceedance_review_gate` (49/50): Gate environmental exceedance reviews by facility, permit/program, pollutant, monitor or water site, threshold, observation window, evidence, and reviewer decision.

## Highest-Fit Candidates

- `energy.demand_response_openadr_event_gate` - OpenADR Demand Response Event Gate
- `grid.critical_infrastructure_access_review_gate` - Critical Infrastructure Access Review Gate
- `sustainability.ghg_scope1_scope2_inventory_packet` - GHG Scope 1 Scope 2 Inventory Packet
- `sustainability.rec_claim_review_gate` - REC Claim Review Gate
- `utility.customer_energy_data_authorization_gate` - Customer Energy Data Authorization Gate
- `utility.green_button_interval_data_import` - Green Button Interval Data Import
- `building.energy_star_portfolio_meter_sync` - ENERGY STAR Portfolio Meter Sync
- `energy.eia_balancing_authority_demand_snapshot` - EIA Balancing Authority Demand Snapshot
- `energy.load_forecast_weather_feature_packet` - Load Forecast Weather Feature Packet
- `env.epa_echo_facility_compliance_snapshot` - EPA ECHO Facility Compliance Snapshot
- `env.permit_limit_exceedance_review_gate` - Permit Limit Exceedance Review Gate
- `grid.nerc_reliability_standard_evidence_pack` - NERC Reliability Standard Evidence Pack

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
