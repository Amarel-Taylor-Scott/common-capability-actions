# Insurance, Risk, Real Estate, Facilities, And Asset Worker Actions

Batch completed: `2026-06-10T04:18:00Z`

This slice adds insurance policy, underwriting, claims, hazard/risk,
catastrophe event, real estate, mortgage, facilities, safety, environmental
compliance, and asset-lifecycle capability candidates.

## Sources

- NAIC About: https://content.naic.org/about
- ACORD Data Standards: https://www.acord.org/standards-architecture/acord-data-standards
- FEMA National Risk Index / RAPT Transition: https://hazards.fema.gov/nri/
- National Weather Service API: https://www.weather.gov/documentation/services-web-api
- NOAA Storm Events Database: https://www.ncei.noaa.gov/stormevents/
- USGS Earthquake Catalog API: https://earthquake.usgs.gov/fdsnws/event/1/
- RESO Web API: https://www.reso.org/reso-web-api/
- RESO Data Dictionary: https://www.reso.org/data-dictionary/
- MISMO Residential Specifications: https://www.mismo.org/standards-and-resources/residential-specifications
- ENERGY STAR Portfolio Manager Web Services: https://portfoliomanager.energystar.gov/webservices/home
- EPA ECHO Web Services: https://echo.epa.gov/tools/web-services
- OSHA Establishment Search: https://www.osha.gov/ords/imis/establishment.html
- Open311: https://www.open311.org/
- Snipe-IT API Overview: https://snipe-it.readme.io/reference/api-overview

## New Actions

- `insurance.policy_intake_coverage_snapshot` (49/50): Snapshot policy intake fields, insured, location, coverage, limits, deductibles, endorsements, exclusions, effective dates, and authority status.
- `insurance.acord_policy_schema_validate` (48/50): Validate insurance policy or submission payloads against ACORD-style identifiers, parties, coverage, location, loss, producer, carrier, and transaction metadata.
- `insurance.underwriting_submission_completeness_gate` (49/50): Gate underwriting submissions by applicant, risk location, exposures, prior loss, limits, attachments, hazard overlays, missing fields, and reviewer decision.
- `insurance.exposure_geocode_hazard_overlay` (49/50): Overlay exposure locations with hazard, flood, weather-alert, earthquake, geocode precision, time window, and source-freshness receipts.
- `insurance.catastrophe_event_alert_packet` (49/50): Prepare catastrophe event packets with affected locations, active alerts, observed events, source windows, likely exposure count, escalation route, and stale markers.
- `claims.first_notice_loss_intake_packet` (50/50): Create FNOL packets with policy, claimant, loss date, loss location, cause, description, media, weather context, duplicate check, and triage decision.
- `claims.coverage_deductible_preflight` (49/50): Preflight claim coverage using policy source, loss date, peril, location, limits, deductibles, exclusions, endorsements, and review-required markers.
- `claims.damage_photo_document_evidence_pack` (48/50): Package claim photos, repair estimates, invoices, receipts, metadata, redactions, source hashes, chain-of-custody, and reviewer notes.
- `claims.adjuster_assignment_sla_receipt` (48/50): Assign claim work by severity, geography, peril, workload, license/specialty, service-level target, escalation status, and reviewer override.
- `claims.reserve_change_approval_gate` (50/50): Gate claim reserve changes by claim, policy, coverage, estimate, payment history, authority level, reason code, approver, and audit trail.
- `claims.subrogation_recovery_opportunity_packet` (47/50): Detect subrogation opportunities with loss cause, third party, police/report evidence, payment amount, liability marker, statute window, and review decision.
- `claims.fraud_indicator_review_packet` (49/50): Create fraud-indicator review packets with source-backed inconsistency checks, duplicate signals, timing, media metadata, weather/event context, and reviewer decision.
- `risk.property_hazard_risk_score_snapshot` (49/50): Snapshot property hazard risk with location, FEMA/NRI context, weather-event history, earthquake proximity, geocode quality, source date, and stale marker.
- `risk.weather_event_source_diff_monitor` (48/50): Diff weather alerts, observations, and Storm Events records by location, event type, issue time, expiration, damage narrative, and status.
- `risk.earthquake_event_source_diff_monitor` (48/50): Diff earthquake catalog results by event id, magnitude, depth, alert level, review status, update time, product type, and source payload hash.
- `realestate.reso_listing_ingest_validate` (49/50): Ingest real estate listings through RESO-style metadata, query, replication, property, media, member, office, status, and Data Dictionary checks.
- `realestate.property_valuation_comparable_packet` (48/50): Prepare valuation comparable packets with subject property, listing/sale comps, adjustment rationale, data-source handles, date windows, and review-required markers.
- `realestate.mismo_mortgage_payload_validate` (48/50): Validate mortgage payloads for borrower, property, loan, appraisal, closing, party, document, and compliance fields against MISMO-style residential specifications.
- `facilities.work_order_triage_route` (49/50): Route work orders by asset, site, service category, priority, safety flag, requester, SLA, duplicate request, technician queue, and approval status.
- `facilities.preventive_maintenance_schedule_receipt` (48/50): Create maintenance schedule receipts with asset, location, interval, meter/energy context, due date, parts, technician skill, completion evidence, and exception status.
- `facilities.energy_benchmark_snapshot` (48/50): Snapshot building energy benchmarking metrics, meters, property identifiers, score/metric versions, reporting period, alerts, and data-exchange receipt.
- `facilities.safety_incident_osha_packet` (49/50): Prepare safety incident packets with establishment, inspection/citation context, incident details, corrective actions, witness docs, deadlines, and reviewer decision.
- `facilities.environmental_compliance_echo_snapshot` (48/50): Snapshot EPA ECHO facility compliance signals with facility identifiers, media program, permit, enforcement, noncompliance, data-refresh time, and source links.
- `asset.hardware_asset_lifecycle_receipt` (48/50): Track hardware assets through model, serial, tag, assignee, location, status, checkout/checkin, warranty, depreciation class, audit, and custody events.
- `asset.asset_maintenance_depreciation_packet` (47/50): Prepare asset maintenance and depreciation packets with acquisition, warranty, maintenance history, useful life, book class, replacement risk, and approval decision.

## Highest-Fit Candidates

- `claims.first_notice_loss_intake_packet` - First Notice Of Loss Intake Packet
- `claims.reserve_change_approval_gate` - Reserve Change Approval Gate
- `claims.coverage_deductible_preflight` - Coverage Deductible Preflight
- `claims.fraud_indicator_review_packet` - Fraud Indicator Review Packet
- `facilities.safety_incident_osha_packet` - Facilities Safety Incident OSHA Packet
- `facilities.work_order_triage_route` - Facilities Work Order Triage Route
- `insurance.catastrophe_event_alert_packet` - Catastrophe Event Alert Packet
- `insurance.exposure_geocode_hazard_overlay` - Exposure Geocode Hazard Overlay
- `insurance.policy_intake_coverage_snapshot` - Policy Intake Coverage Snapshot
- `insurance.underwriting_submission_completeness_gate` - Underwriting Submission Completeness Gate
- `realestate.reso_listing_ingest_validate` - RESO Listing Ingest Validate
- `risk.property_hazard_risk_score_snapshot` - Property Hazard Risk Score Snapshot

## Teleon Takeaways

- Insurance and claims automation should produce policy, coverage, intake,
  reserve, fraud, recovery, and evidence packets rather than final coverage,
  denial, payout, reserve, or underwriting decisions.
- Risk workflows need source freshness, geocode precision, alert/event status,
  time windows, and stale markers because hazard feeds and event sources update
  over time.
- Real estate and mortgage workers should preserve data licensing, RESO/MISMO
  schema/version metadata, property identifiers, and review-required markers.
- Facilities and asset workflows are physical-operation workflows: work orders,
  safety constraints, environmental compliance, maintenance proof, lifecycle
  custody, and owner approvals are first-class receipts.

## Honest Gaps

- No package was installed and no insurer system, claims system, MLS, mortgage
  system, ENERGY STAR account, EPA/OSHA production workflow, Snipe-IT instance,
  cloud resource, paid API, secret, browser, container, or production property,
  claim, worker, facility, or asset data was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local integration is configured or healthy.
