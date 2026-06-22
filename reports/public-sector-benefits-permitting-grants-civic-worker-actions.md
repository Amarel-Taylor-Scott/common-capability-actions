# Public Sector, Benefits, Permitting, Grants, Civic Services, And Casework Worker Actions

Batch completed: `2026-06-10T03:40:24Z`

This slice adds government identity/access, accessibility/plain-language review,
benefits eligibility and claims, grant and procurement compliance, permitting,
inspections, violations, Open311 civic requests, public comments, FOIA,
constituent casework, agency referrals, and open-data release workflows.

## Sources

- Grants.gov Applicant System-to-System: https://www.grants.gov/system-to-system/applicant-system-to-system
- Grants.gov Grantor System-to-System: https://www.grants.gov/system-to-system/grantor-system-to-system
- SAM.gov Entity Management API: https://open.gsa.gov/api/entity-api/
- SAM.gov Opportunities API: https://open.gsa.gov/api/get-opportunities-public-api/
- USAspending API: https://api.usaspending.gov/docs/
- Federal Register API: https://www.federalregister.gov/developers/documentation/api/v1
- FOIA.gov API Developer Resources: https://www.foia.gov/developer/
- Login.gov Developer Guide: https://developers.login.gov/
- NIST SP 800-63A Identity Proofing: https://pages.nist.gov/800-63-4/sp800-63a.html
- U.S. Web Design System Form Component: https://designsystem.digital.gov/components/form/
- Revised 508 Standards: https://www.access-board.gov/ict/
- Open311 GeoReport v2: https://wiki.open311.org/GeoReport_v2/
- Census Data API User Guide: https://www.census.gov/data/developers/guidance/api-user-guide.html
- CKAN API Guide: https://docs.ckan.org/en/latest/api/
- ArcGIS REST API Feature Layer Query: https://developers.arcgis.com/rest/services-reference/enterprise/query-feature-service-layer-.htm
- CMS Blue Button API Developer Documentation: https://bluebutton.cms.gov/developers/
- HL7 FHIR Claim Resource: https://www.hl7.org/fhir/claim.html
- HL7 FHIR CoverageEligibilityRequest Resource: https://www.hl7.org/fhir/coverageeligibilityrequest.html
- HL7 FHIR ServiceRequest Resource: https://www.hl7.org/fhir/servicerequest.html
- Data.gov CKAN API: https://catalog.data.gov/api/3
- Regulations.gov API Documentation: https://open.gsa.gov/api/regulationsgov/
- FedRAMP Marketplace: https://marketplace.fedramp.gov/
- Section 508 Trusted Tester: https://www.section508.gov/test/trusted-tester/
- Plain Language Checklist: https://www.plainlanguage.gov/guidelines/checklist/
- Performance.gov Customer Experience: https://www.performance.gov/cx/

## New Actions

- `public_sector.identity_proofing_access_packet` (50/50): Gate government sign-in and identity proofing with applicant identity, evidence, validation, verification, authenticator, agency, and access decision.
- `public_sector.accessibility_plain_language_packet` (48/50): Review public forms, notices, and instructions for accessibility, required labels, validation errors, plain language, and reviewer signoff.
- `benefits.eligibility_intake_evidence_packet` (50/50): Capture benefit eligibility intake with applicant, household/service facts, evidence, consent, source authority, policy version, and review decision.
- `benefits.coverage_eligibility_verification_packet` (49/50): Verify coverage eligibility with beneficiary, coverage period, payer/program, requested service, response status, caveats, and audit receipt.
- `benefits.claim_status_reconciliation_packet` (49/50): Reconcile claim or benefit payment status with claimant, claim, program, adjudication/payment state, appeal path, source timestamps, and notice status.
- `benefits.beneficiary_record_reconciliation_packet` (48/50): Reconcile beneficiary identity, program record, household/contact attributes, authorizations, duplicate records, and change audit before service actions.
- `grants.notice_of_funding_change_packet` (49/50): Monitor grant opportunity notices, modifications, deadlines, eligibility, attachments, agency contacts, and applicant notification receipt.
- `grants.sam_entity_registration_packet` (50/50): Validate SAM entity registration with UEI, legal name, expiration, exclusions, representations, point of contact, and grant eligibility impact.
- `grants.subrecipient_risk_screen_packet` (48/50): Screen subrecipients with entity identity, exclusions, prior awards, risk indicators, required documents, mitigation plan, and reviewer approval.
- `grants.award_drawdown_reimbursement_packet` (48/50): Prepare grant drawdown or reimbursement evidence with award, budget category, period, cost documentation, match, approval, and reporting status.
- `grants.performance_report_due_packet` (48/50): Track performance report obligations with award, period, metrics, narrative, attachments, due date, agency channel, and submission receipt.
- `procurement.vendor_responsibility_packet` (49/50): Review vendor responsibility with SAM status, exclusions, past awards, cloud authorization when relevant, conflicts, and contracting officer signoff.
- `procurement.solicitation_opportunity_packet` (48/50): Normalize public solicitation opportunities with notice type, agency, NAICS/PSC, set-aside, deadlines, contacts, attachments, amendments, and fit tags.
- `permitting.address_parcel_validation_packet` (49/50): Validate addresses, parcels, jurisdiction, census/geographic context, feature-layer records, owner/applicant links, and geospatial caveats.
- `permitting.application_completeness_packet` (50/50): Check permit applications with applicant, property, project type, required fields, attachments, fees, accessibility, zoning/GIS context, and reviewer gate.
- `permitting.plan_review_routing_packet` (48/50): Route plan reviews with permit type, discipline reviewers, parcel constraints, comments, due dates, resubmittal state, and decision receipts.
- `inspections.inspection_result_packet` (49/50): Record inspection results with permit/service request, location, inspector, checklist items, photos/evidence, pass/fail, corrections, and reinspection trigger.
- `inspections.violation_notice_packet` (49/50): Prepare violation notices with location, code reference, evidence, responsible party, cure period, appeal path, plain-language notice, and service receipt.
- `civic.open311_duplicate_cluster_packet` (48/50): Cluster duplicate civic requests by service type, location, status, reporter-safe metadata, timestamp, crew assignment, and merge/keep decision.
- `civic.service_request_sla_packet` (49/50): Track service request SLAs with service type, location, status, crew/agency owner, target time, status updates, escalation, and resident notice.
- `civic.public_comment_docket_packet` (48/50): Track dockets and public comments with agency, rule/notice, comment window, document versions, submission channel, deadline, and summary caveats.
- `foia.redaction_review_packet` (50/50): Prepare FOIA release packets with request, responsive records, exemptions, redactions, reviewer, requester communication, deadline, and appeal notice.
- `casework.constituent_case_intake_packet` (49/50): Intake constituent cases with requester identity, consent, agency/program, issue type, documents, urgency, privacy boundary, and triage decision.
- `casework.agency_referral_packet` (48/50): Refer cases to agencies with requester consent, issue summary, jurisdiction fit, attachments, contact channel, expected response, and status update rules.
- `public_sector.open_data_release_packet` (48/50): Prepare public datasets with package metadata, resources, licenses, update cadence, privacy screen, accessibility, agency owner, and publication receipt.

## Highest-Fit Candidates

- `benefits.eligibility_intake_evidence_packet` - Benefits Eligibility Intake Evidence Packet
- `foia.redaction_review_packet` - FOIA Redaction Review Packet
- `grants.sam_entity_registration_packet` - SAM Entity Registration Packet
- `permitting.application_completeness_packet` - Permit Application Completeness Packet
- `public_sector.identity_proofing_access_packet` - Public Sector Identity Proofing Access Packet
- `benefits.claim_status_reconciliation_packet` - Benefits Claim Status Reconciliation Packet
- `benefits.coverage_eligibility_verification_packet` - Coverage Eligibility Verification Packet
- `casework.constituent_case_intake_packet` - Constituent Case Intake Packet
- `civic.service_request_sla_packet` - Civic Service Request SLA Packet
- `grants.notice_of_funding_change_packet` - Notice Of Funding Change Packet
- `inspections.inspection_result_packet` - Inspection Result Packet
- `inspections.violation_notice_packet` - Violation Notice Packet

## Teleon Takeaways

- Public-sector workflows frequently turn on authority: identity, agency,
  jurisdiction, program, award, parcel, docket, request, or case authority.
- Benefits, FOIA, casework, and identity workflows need privacy, consent,
  authorized-recipient, retention, appeal, and source-timestamp receipts.
- Grants and procurement need SAM entity state, opportunity versions, award
  terms, subrecipient risk, allowed-cost evidence, and reporting receipts.
- Permitting, inspections, violations, and civic requests need address/parcel,
  GIS, code/SLA, evidence, owner, reinspection, and resident-notice receipts.

## Honest Gaps

- No package was installed and no Grants.gov, SAM.gov, USAspending,
  Federal Register, FOIA.gov, Login.gov, NIST, USWDS, 508, Open311, Census,
  CKAN, Data.gov, ArcGIS, CMS, HL7, Regulations.gov, FedRAMP, cloud resource,
  paid API, secret, browser, container, or production public-sector system was
  executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local government integration is configured or
  healthy.
