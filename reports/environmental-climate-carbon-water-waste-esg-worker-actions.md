# Environmental, Climate Risk, Carbon Accounting, Sustainability Reporting, Water, Waste, And ESG Operations Worker Actions

Batch 76 completed: `2026-06-10T04:59:12Z`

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

- GHG Protocol Corporate Standard: https://ghgprotocol.org/corporate-standard
- GHG Protocol Scope 2 Guidance: https://ghgprotocol.org/scope-2-guidance
- GHG Protocol Scope 3 Standard: https://ghgprotocol.org/standards/scope-3-standard
- EPA Greenhouse Gas Reporting Program: https://www.epa.gov/ghgreporting
- EPA FLIGHT GHGRP Facility Data: https://ghgdata.epa.gov/ghgp/main.do
- EPA eGRID: https://www.epa.gov/egrid
- EPA Waste Reduction Model: https://www.epa.gov/warm
- EPA Toxics Release Inventory: https://www.epa.gov/toxics-release-inventory-tri-program
- EPA RCRAInfo: https://www.epa.gov/enviro/rcrainfo
- EPA Enforcement and Compliance History Online: https://echo.epa.gov/
- EPA Envirofacts: https://www.epa.gov/enviro
- USGS Water Data: https://waterdata.usgs.gov/
- Water Quality Portal: https://www.waterqualitydata.us/
- EPA SDWIS Federal Reporting: https://www.epa.gov/ground-water-and-drinking-water/safe-drinking-water-information-system-sdwis-federal-reporting
- ENERGY STAR Portfolio Manager: https://portfoliomanager.energystar.gov/pm/
- IFRS S1 General Requirements: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s1-general-requirements/
- IFRS S2 Climate-related Disclosures: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s2-climate-related-disclosures/
- GRI Standards: https://www.globalreporting.org/standards/
- EFRAG ESRS: https://www.efrag.org/en/sustainability-reporting/esrs
- TCFD Recommendations: https://www.fsb-tcfd.org/recommendations/
- SBTi Standards: https://sciencebasedtargets.org/standards
- PCAF Global GHG Accounting and Reporting Standard: https://carbonaccountingfinancials.com/standard
- FEMA National Risk Index: https://hazards.fema.gov/nri/
- NOAA Climate Data Online: https://www.ncei.noaa.gov/cdo-web/
- EPA EJScreen: https://www.epa.gov/ejscreen

## New Actions

- `carbon.ghg_inventory_boundary_packet` (50/50): Assemble corporate GHG inventory boundaries with entities, facilities, scope 1/scope 2 categories, consolidation approach, period, exclusions, and approval.
- `carbon.scope2_market_location_reconciliation_packet` (50/50): Reconcile scope 2 location-based and market-based electricity emissions with meter data, grid factors, contractual instruments, vintage, quality criteria, and reviewer decision.
- `carbon.scope3_supplier_activity_data_packet` (49/50): Collect scope 3 supplier activity data with category, supplier, quantity, spend/activity basis, emission factor, allocation method, data quality, and assurance flag.
- `carbon.financed_emissions_pcaf_packet` (49/50): Prepare financed-emissions evidence with asset class, exposure, attribution factor, borrower/emissions source, data-quality score, reporting period, and review.
- `carbon.offset_rec_retirement_claim_packet` (48/50): Review offset, REC, and EAC claims with registry, serial number, vintage, retirement/cancellation, ownership, geography, claim type, and approver.
- `climate.physical_risk_asset_screening_packet` (49/50): Screen assets for physical climate hazards with geocode, hazard source, historical climate evidence, time horizon, vulnerability, uncertainty, and reviewer decision.
- `climate.transition_risk_scenario_packet` (48/50): Build transition-risk scenario evidence with business unit, pathway, policy/market assumptions, emissions trajectory, target alignment, sensitivity, and decision.
- `sustainability.issb_ifrs_s2_disclosure_packet` (50/50): Prepare IFRS S2 disclosure evidence with governance, strategy, risk management, metrics, targets, climate risk/opportunity, period, and approval.
- `sustainability.gri_topic_materiality_packet` (48/50): Assemble GRI material topic evidence with impacts, stakeholders, topic standard, boundary, management approach, metric availability, and approval.
- `sustainability.esrs_csrd_datapoint_packet` (49/50): Validate ESRS/CSRD datapoints with disclosure requirement, entity scope, period, metric, policy/action/target source, data owner, and assurance status.
- `sustainability.sbti_target_progress_packet` (48/50): Track science-based target progress with baseline, target boundary, scopes/categories, annual emissions, recalculation triggers, method version, and reviewer decision.
- `environmental.epa_facility_compliance_echo_packet` (49/50): Collect EPA facility compliance evidence with facility identifier, program, permits, inspections, violations, enforcement actions, EJ context, and review status.
- `environmental.tri_release_inventory_packet` (48/50): Ingest TRI release and waste-management evidence with facility, chemical, reporting year, media, quantity, management method, and source receipt.
- `environmental.rcra_waste_manifest_packet` (49/50): Validate hazardous-waste manifest evidence with generator, transporter, receiving facility, waste code, quantity, shipment date, status, and exception review.
- `waste.warm_material_diversion_packet` (47/50): Estimate waste diversion impacts with material, baseline management path, alternative path, quantity, units, factor version, uncertainty, and approval.
- `waste.hazardous_waste_generator_status_packet` (48/50): Review hazardous-waste generator status with EPA ID, site, reporting period, waste quantities, generator category, permit/compliance flags, and reviewer decision.
- `water.usgs_withdrawal_streamflow_risk_packet` (48/50): Screen water withdrawal and streamflow risk with site, watershed, gage/station, observation period, flow metrics, drought/climate evidence, and decision.
- `water.water_quality_permit_monitoring_packet` (48/50): Collect water-quality monitoring evidence with facility/site, permit, parameter, sample date, method, result, limit/caveat, and review.
- `water.drinking_water_sdwis_compliance_packet` (49/50): Review drinking-water compliance evidence with public water system, contaminant/rule, sample period, violation/enforcement status, notice, and decision.
- `water.facility_water_efficiency_benchmark_packet` (47/50): Benchmark facility water use with meter data, building/use type, occupancy, period, weather/context, normalization, target, and reviewer decision.
- `energy.portfolio_manager_energy_water_packet` (48/50): Refresh building Portfolio Manager evidence with property, meters, energy/water/waste metrics, emissions factors, reporting period, score/status, and source hash.
- `emissions.egrid_location_factor_packet` (48/50): Map electricity consumption to eGRID location factors with facility location, grid region/subregion, reporting year, factor version, kWh, and reviewer decision.
- `emissions.facility_ghgrp_flight_packet` (48/50): Ingest facility GHGRP/FLIGHT evidence with facility, reporting year, source category, gas, emissions quantity, ownership caveat, and source receipt.
- `esg.data_lineage_assurance_packet` (49/50): Create ESG datapoint lineage with source system, owner, transformation, evidence hash, control, assurance status, reporting period, and approval trail.
- `esg.double_materiality_stakeholder_packet` (48/50): Document double-materiality evidence with impact/risk/opportunity, financial materiality, stakeholder input, value-chain boundary, scoring, and governance approval.

## Highest-Fit Candidates

- `carbon.ghg_inventory_boundary_packet` - GHG Inventory Boundary Packet
- `carbon.scope2_market_location_reconciliation_packet` - Scope 2 Market Location Reconciliation Packet
- `sustainability.issb_ifrs_s2_disclosure_packet` - ISSB IFRS S2 Disclosure Packet
- `carbon.financed_emissions_pcaf_packet` - Financed Emissions PCAF Packet
- `carbon.scope3_supplier_activity_data_packet` - Scope 3 Supplier Activity Data Packet
- `climate.physical_risk_asset_screening_packet` - Physical Climate Risk Asset Screening Packet
- `environmental.epa_facility_compliance_echo_packet` - EPA Facility Compliance ECHO Packet
- `environmental.rcra_waste_manifest_packet` - RCRA Waste Manifest Packet
- `esg.data_lineage_assurance_packet` - ESG Data Lineage Assurance Packet
- `sustainability.esrs_csrd_datapoint_packet` - ESRS CSRD Datapoint Packet
- `water.drinking_water_sdwis_compliance_packet` - Drinking Water SDWIS Compliance Packet
- `carbon.offset_rec_retirement_claim_packet` - Offset And REC Retirement Claim Packet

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
