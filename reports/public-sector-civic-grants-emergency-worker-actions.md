# Public Sector, Civic Services, Grants, Elections, And Emergency Worker Actions

Batch completed: `2026-06-09T23:51:55Z`

This slice adds grant opportunity fit packets, application readiness gates,
award reporting receipts, SAM entity and exclusion screens, USAspending
reconciliation, contract opportunity capture, regulatory docket packets,
Federal Register monitoring, Login.gov readiness gates, Open311 civic request
packets, permit and license workflow packets, FOIA/public-record packets,
voter registration information packets, polling-place review gates, voting
system certification evidence packets, election incident escalation,
accessibility/language access packets, FEMA disaster declaration monitoring,
IPAWS alert review, NWS alert area packets, shelter resource status packets,
and open-data publication gates.

## Sources

- Search Grants: https://www.grants.gov/search-grants
- Grant Reporting: https://www.grants.gov/learn-grants/grant-reporting
- SAM.gov Entity Management API: https://open.gsa.gov/api/entity-api/
- SAM.gov Exclusions API: https://open.gsa.gov/api/exclusions-api/
- SAM.gov Get Opportunities Public API: https://open.gsa.gov/api/get-opportunities-public-api/
- USAspending API: https://api.usaspending.gov/docs/
- Regulations.gov API: https://open.gsa.gov/api/regulationsgov/
- Federal Register API Documentation: https://www.federalregister.gov/developers/documentation/api/v1
- Login.gov Developer Guide: https://developers.login.gov/
- Vote.gov: https://vote.gov/
- EAC Election Management Guidelines: https://www.eac.gov/election-officials/election-management-guidelines
- EAC Voluntary Voting System Guidelines: https://www.eac.gov/voting-equipment/voluntary-voting-system-guidelines
- CISA Election Security: https://www.cisa.gov/topics/election-security
- NWS API Web Service: https://www.weather.gov/documentation/services-web-api
- Open311 GeoReport v2: https://wiki.open311.org/GeoReport_v2/
- Census Geocoding Services API: https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html
- Data.gov Catalog: https://catalog.data.gov/
- FedRAMP Marketplace: https://www.fedramp.gov/
- OpenFEMA API: https://www.fema.gov/about/openfema/api
- Integrated Public Alert and Warning System: https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system

## New Actions

- `grants.opportunity_fit_packet` (50/50): Summarize grant opportunity fit by opportunity number, agency, assistance listing, eligibility, instrument, category, status, dates, and required attachments.
- `grants.application_package_readiness_gate` (50/50): Gate grant application packages by applicant registration, UEI/SAM state, forms, attachments, authorized representative, deadlines, and submission approval.
- `grants.award_reporting_receipt` (49/50): Prepare grant award reporting receipts for FFATA, FSRS, progress reports, financial forms, audits, subawards, and USAspending publication checks.
- `procurement.sam_entity_registration_status_packet` (50/50): Verify SAM entity registration status with UEI, legal name, public registration details, business type, NAICS/PSC, CAGE, and expiration context.
- `procurement.sam_exclusion_screen` (50/50): Screen entities against SAM exclusions by name, UEI/CAGE, exclusion type, program, agency, activation/termination dates, and active record status.
- `procurement.usaspending_award_reconcile` (49/50): Reconcile federal award records by recipient, agency, award ID, obligation, outlay, period, place of performance, and assistance or contract metadata.
- `procurement.contract_opportunity_capture_packet` (49/50): Capture contract opportunities by notice ID, solicitation number, agency path, type, set-aside, NAICS, classification, deadlines, contacts, attachments, and archive status.
- `regulatory.regulations_docket_comment_packet` (50/50): Prepare docket and comment packets with agency, docket ID, document ID, comment window, attachments, public/private fields, pagination, and submission or review status.
- `regulatory.federal_register_rule_monitor` (49/50): Monitor Federal Register documents by agency, citation, RIN, document type, dates, public inspection status, official PDF link, and legal-status warning.
- `identity.login_gov_integration_readiness_gate` (49/50): Gate Login.gov integrations by partner portal app, sandbox tests, OIDC/SAML protocol, assurance level, attributes, certificate, UX text, production request, and IAA status.
- `civic.open311_service_request_packet` (49/50): Normalize civic service requests by service code, location, address, media, attributes, description, status, jurisdiction, and duplicate or escalation context.
- `civic.permit_application_intake_receipt` (48/50): Prepare permit intake receipts with applicant, parcel/address, zoning or service area, required documents, fees, review lanes, completeness checks, and jurisdiction policy.
- `civic.permit_inspection_schedule_gate` (48/50): Gate inspection scheduling by permit, site address, inspector availability, inspection type, access window, prerequisite status, safety notes, and resident notifications.
- `civic.license_renewal_packet` (48/50): Validate public-sector license renewal packets by identity assurance, eligibility, address, fees, attestations, expiration, supporting documents, and policy decision.
- `civic.foia_public_records_request_packet` (49/50): Prepare public-record request packets with requester scope, agency, records sought, date range, fee category, exemptions, deadlines, redaction needs, and response status.
- `elections.voter_registration_info_packet` (50/50): Prepare voter registration information packets with state/territory routing, deadlines, registration status guidance, ID rules, absentee/early voting links, accessibility, and language context.
- `elections.polling_place_change_review_gate` (50/50): Gate polling place changes by jurisdiction, precinct, accessibility, public notice, security, contingency plan, language access, transportation impact, and owner approval.
- `elections.voting_system_certification_evidence_packet` (50/50): Prepare voting-system certification packets with VVSG version, VSTL context, certified system status, lifecycle policy, acceptance testing, audit trail, and state-law caveats.
- `elections.election_incident_escalation_packet` (50/50): Prepare election incident escalation packets with incident type, severity, affected systems or locations, physical/cyber indicators, continuity plan, contacts, evidence, and communication status.
- `elections.accessibility_language_access_packet` (49/50): Validate election accessibility and language-access packets with voter accommodation, ballot format, polling place access, notices, translated content, and public guidance evidence.
- `emergency.fema_disaster_declaration_monitor` (49/50): Monitor disaster declarations with incident type, declaration number, designated areas, dates, assistance programs, public assistance projects, and funding context.
- `emergency.ipaws_alert_review_gate` (50/50): Gate public alert drafts by alerting authority, event type, affected area, urgency, severity, certainty, CAP fields, WEA/EAS/NOAA channels, expiration, and approver decision.
- `emergency.nws_alert_area_packet` (49/50): Prepare NWS alert area packets with alert ID, event, affected zones, geometry, severity, certainty, onset, expiration, CAP format, and cache/freshness receipts.
- `emergency.shelter_resource_status_packet` (48/50): Normalize shelter and resource status by location, capacity, accessibility, operating hours, service availability, jurisdiction, source timestamp, and resident notification status.
- `publicdata.open_data_dataset_publish_gate` (49/50): Gate public dataset publication by metadata, publisher, license, formats, geospatial scope, privacy review, accessibility, refresh cadence, and catalog receipt.

## Highest-Fit Candidates

- `elections.election_incident_escalation_packet` - Election Incident Escalation Packet
- `elections.polling_place_change_review_gate` - Polling Place Change Review Gate
- `elections.voter_registration_info_packet` - Voter Registration Info Packet
- `elections.voting_system_certification_evidence_packet` - Voting System Certification Evidence Packet
- `emergency.ipaws_alert_review_gate` - IPAWS Alert Review Gate
- `grants.application_package_readiness_gate` - Grant Application Package Readiness Gate
- `grants.opportunity_fit_packet` - Grant Opportunity Fit Packet
- `procurement.sam_entity_registration_status_packet` - SAM Entity Registration Status Packet
- `procurement.sam_exclusion_screen` - SAM Exclusion Screen
- `regulatory.regulations_docket_comment_packet` - Regulations.gov Docket Comment Packet
- `civic.foia_public_records_request_packet` - FOIA Public Records Request Packet
- `civic.open311_service_request_packet` - Open311 Service Request Packet

## Teleon Takeaways

- Public-sector agents need hard source boundaries: official source URL,
  jurisdiction/program scope, timestamp, legal status, and reviewer decision.
- Grants and procurement workflows are recurring, contract-shaped, and
  automation-friendly, but they require eligibility, SAM, exclusion, deadline,
  award, and reporting receipts before mutation.
- Election and emergency workflows are high-risk: source authority, freshness,
  geography, accessibility, language access, incident severity, and approval
  chains must be preserved.
- Civic services, permits, licenses, 311, public records, and open-data
  publication need privacy, geocoding, jurisdiction, retention, and resident
  impact checks before external updates.

## Honest Gaps

- No package was installed and no Grants.gov, SAM.gov, USAspending,
  Regulations.gov, Federal Register, Login.gov, Vote.gov, EAC, CISA, NWS,
  Open311, Census, Data.gov, FedRAMP, FEMA, election system, emergency alert,
  civic case, permit system, grant system, procurement system, cloud resource,
  paid API, secret, browser, container, or production public-sector system was
  executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local public-sector integration is configured
  or healthy.
