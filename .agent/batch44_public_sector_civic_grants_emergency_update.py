#!/usr/bin/env python3
"""Append Batch 44 public-sector, civic, grants, elections, and emergency actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:51:55Z"
BATCH = 44
SLICE = "public sector, civic services, permitting, elections, emergency management, and grants administration workflows"
NEXT_SLICE = "education, workforce development, credentialing, admissions, student services, and learning operations workflows"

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
    ("grants.search", "Search Grants", "https://www.grants.gov/search-grants", "Grants.gov", "Official Grants.gov search context for opportunity number, assistance listing, agency, eligibility, funding instrument, category, status, close date, and detailed export workflows."),
    ("grants.reporting", "Grant Reporting", "https://www.grants.gov/learn-grants/grant-reporting", "Grants.gov", "Official Grants.gov reporting context for FFATA, FSRS, progress reports, site visits, audits, SF forms, and USAspending publication workflows."),
    ("sam.entity_api", "SAM.gov Entity Management API", "https://open.gsa.gov/api/entity-api/", "GSA Open Technology", "Official SAM.gov entity API context for UEI, registration details, public entity data, CUI access classes, API keys, paging, extract mode, and system-account permissions."),
    ("sam.exclusions_api", "SAM.gov Exclusions API", "https://open.gsa.gov/api/exclusions-api/", "GSA Open Technology", "Official SAM.gov exclusions API context for active exclusion records, exclusion type/program, entity identifiers, paging, extract mode, and API key limits."),
    ("sam.get_opportunities_api", "SAM.gov Get Opportunities Public API", "https://open.gsa.gov/api/get-opportunities-public-api/", "GSA Open Technology", "Official SAM.gov opportunities API context for active/archived notices, solicitation numbers, set-asides, NAICS, deadlines, award data, contacts, and attachments."),
    ("usaspending.api", "USAspending API", "https://api.usaspending.gov/docs/", "USAspending.gov", "Official USAspending API documentation context for federal award search, filters, autocompletes, spending records, recipients, and award summaries."),
    ("regulations.api", "Regulations.gov API", "https://open.gsa.gov/api/regulationsgov/", "GSA Open Technology", "Official Regulations.gov API context for documents, comments, dockets, public fields, agency-configurable fields, private fields, pagination, and API keys."),
    ("federalregister.api", "Federal Register API Documentation", "https://www.federalregister.gov/developers/documentation/api/v1", "FederalRegister.gov", "Official FederalRegister.gov API context for public endpoints, agency search, document search, public inspection, sections, dates, and non-authoritative legal status warning."),
    ("login.gov.developer_guide", "Login.gov Developer Guide", "https://developers.login.gov/", "Login.gov", "Official Login.gov developer context for sandbox registration, application configuration, SAML/OIDC, assurance levels, attributes, testing, production approval, and inter-agency agreements."),
    ("vote.gov", "Vote.gov", "https://vote.gov/", "Vote.gov", "Official Vote.gov context for voter registration, state/territory routing, voting guides, registration status, absentee voting, voter ID, accessibility, and language access."),
    ("eac.election_management_guidelines", "EAC Election Management Guidelines", "https://www.eac.gov/election-officials/election-management-guidelines", "U.S. Election Assistance Commission", "Official EAC guidance context for election office administration, contingency planning, accessibility, communications, security, ballot building, voting location management, audits, canvassing, and certification."),
    ("eac.vvsg", "EAC Voluntary Voting System Guidelines", "https://www.eac.gov/voting-equipment/voluntary-voting-system-guidelines", "U.S. Election Assistance Commission", "Official EAC VVSG context for voting system specifications, testing, accessibility, security capabilities, VSTL testing, migration, lifecycle policy, and certified systems."),
    ("cisa.election_security", "CISA Election Security", "https://www.cisa.gov/topics/election-security", "Cybersecurity and Infrastructure Security Agency", "Official CISA context for election infrastructure security, cybersecurity, physical security, resilience, incident coordination, and critical infrastructure risk reduction."),
    ("nws.api", "NWS API Web Service", "https://www.weather.gov/documentation/services-web-api", "National Weather Service", "Official NWS API context for forecasts, alerts, observations, GeoJSON, JSON-LD, CAP, user-agent requirements, cache behavior, and free public data rate limits."),
    ("open311.georeport_v2", "Open311 GeoReport v2", "https://wiki.open311.org/GeoReport_v2/", "Open311", "Open311 GeoReport v2 civic-service context for service discovery, service requests, request status, lat/long addresses, media, attributes, and service codes."),
    ("census.geocoding_api", "Census Geocoding Services API", "https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html", "U.S. Census Bureau", "Official Census geocoder context for single-record and batch geocoding, return types, benchmarks, vintages, JSON responses, and geographic lookup workflows."),
    ("datagov.catalog", "Data.gov Catalog", "https://catalog.data.gov/", "Data.gov", "Official Data.gov catalog context for federal, state, city, county, university, tribal, and nonprofit datasets, metadata, geospatial filters, publishers, formats, and freshness checks."),
    ("fedramp.marketplace", "FedRAMP Marketplace", "https://www.fedramp.gov/", "FedRAMP", "Official FedRAMP context for certified cloud services, authorizing agencies, recognized assessors, public notices, documents, templates, and continuous authorization evidence."),
    ("fema.openfema_api", "OpenFEMA API", "https://www.fema.gov/about/openfema/api", "Federal Emergency Management Agency", "Official OpenFEMA API context for FEMA public datasets, disaster declarations, assistance records, funded projects, metadata, and open data access patterns."),
    ("fema.ipaws", "Integrated Public Alert and Warning System", "https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system", "Federal Emergency Management Agency", "Official FEMA IPAWS context for public alert and warning workflows, alerting authorities, emergency messages, WEA/EAS/NOAA channels, and operational approval controls."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_public_sector_source_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_civic_legal_election_emergency_or_funding_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "jurisdiction_or_program_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "jurisdiction + program_or_case_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_public_sector_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["submit_public_record_or_civic_mutation_without_authority", "alter_election_emergency_or_grant_state_without_review", "collect_or_disclose_sensitive_personal_data_without_policy"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "jurisdiction_or_program_ref", "case_or_record_ref", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "grants.opportunity_fit_packet", "name": "Grant Opportunity Fit Packet", "cat": "search_retrieval", "score": 50, "sources": ["grants.search"], "one": "Summarize grant opportunity fit by opportunity number, agency, assistance listing, eligibility, instrument, category, status, dates, and required attachments.", "problem": "Agents need grant-opportunity evidence before drafting proposals or alerting teams.", "receipts": ["opportunity_number", "agency_ref", "eligibility_scope", "close_date", "decision"], "forbidden": ["draft_application_without_current_opportunity_receipt", "ignore_eligibility_or_close_date", "scrape_private_applicant_workspace"], "secrets": False},
    {"id": "grants.application_package_readiness_gate", "name": "Grant Application Package Readiness Gate", "cat": "human_approval_review", "score": 50, "sources": ["grants.search", "sam.entity_api"], "one": "Gate grant application packages by applicant registration, UEI/SAM state, forms, attachments, authorized representative, deadlines, and submission approval.", "problem": "Agents must not submit or route grant packages without eligibility, registration, and owner approval receipts.", "receipts": ["opportunity_number", "applicant_uei", "form_set_hash", "deadline", "decision"], "forbidden": ["submit_grant_application_without_aor_approval", "ignore_sam_or_uei_status", "invent_missing_attachments"]},
    {"id": "grants.award_reporting_receipt", "name": "Grant Award Reporting Receipt", "cat": "finance_accounting", "score": 49, "sources": ["grants.reporting", "usaspending.api"], "one": "Prepare grant award reporting receipts for FFATA, FSRS, progress reports, financial forms, audits, subawards, and USAspending publication checks.", "problem": "Agents need reporting-period and award evidence before drafting compliance reports.", "receipts": ["award_ref", "period_ref", "report_type", "subaward_status", "decision"], "forbidden": ["submit_grant_report_without_award_owner_review", "omit_subaward_or_audit_context", "publish_nonpublic_recipient_data"]},
    {"id": "procurement.sam_entity_registration_status_packet", "name": "SAM Entity Registration Status Packet", "cat": "context_verification", "score": 50, "sources": ["sam.entity_api"], "one": "Verify SAM entity registration status with UEI, legal name, public registration details, business type, NAICS/PSC, CAGE, and expiration context.", "problem": "Agents need vendor/entity evidence before procurement, grants, or award workflows.", "receipts": ["uei", "entity_name", "registration_status", "expiration_date", "source_hash"], "forbidden": ["use_sensitive_cui_entity_sections_without_authority", "treat_stale_sam_status_as_current", "store_banking_or_tax_identifiers"], "secrets": False},
    {"id": "procurement.sam_exclusion_screen", "name": "SAM Exclusion Screen", "cat": "security_compliance", "score": 50, "sources": ["sam.exclusions_api"], "one": "Screen entities against SAM exclusions by name, UEI/CAGE, exclusion type, program, agency, activation/termination dates, and active record status.", "problem": "Agents need exclusion evidence before vendor selection, grants, contracts, or payments.", "receipts": ["entity_ref", "screened_at", "record_status", "exclusion_match_count", "decision"], "forbidden": ["approve_vendor_without_exclusion_screen", "ignore_active_exclusion_record", "log_unnecessary_personal_identifiers"], "secrets": False},
    {"id": "procurement.usaspending_award_reconcile", "name": "USAspending Award Reconcile", "cat": "context_verification", "score": 49, "sources": ["usaspending.api", "grants.reporting", "sam.entity_api"], "one": "Reconcile federal award records by recipient, agency, award ID, obligation, outlay, period, place of performance, and assistance or contract metadata.", "problem": "Agents need public award truth before analytics, reporting, due diligence, or grant-compliance claims.", "receipts": ["award_ref", "recipient_ref", "obligation_summary", "period_ref", "source_hash"], "forbidden": ["make_award_claim_without_source_link", "merge_recipients_without_uei_or_name_evidence", "treat_api_summary_as_audit_authority"], "secrets": False},
    {"id": "procurement.contract_opportunity_capture_packet", "name": "Contract Opportunity Capture Packet", "cat": "search_retrieval", "score": 49, "sources": ["sam.get_opportunities_api", "sam.entity_api"], "one": "Capture contract opportunities by notice ID, solicitation number, agency path, type, set-aside, NAICS, classification, deadlines, contacts, attachments, and archive status.", "problem": "Agents need solicitation evidence before bid/no-bid decisions or capture plans.", "receipts": ["notice_id", "solicitation_number", "agency_path", "response_deadline", "decision"], "forbidden": ["draft_bid_plan_from_incomplete_notice", "ignore_archive_or_cancelled_status", "misuse_contact_information"], "secrets": False},
    {"id": "regulatory.regulations_docket_comment_packet", "name": "Regulations.gov Docket Comment Packet", "cat": "legal_ops", "score": 50, "sources": ["regulations.api", "federalregister.api"], "one": "Prepare docket and comment packets with agency, docket ID, document ID, comment window, attachments, public/private fields, pagination, and submission or review status.", "problem": "Agents need docket evidence and privacy boundaries before summarizing or drafting regulatory comments.", "receipts": ["docket_id", "document_id", "comment_window", "field_visibility_status", "decision"], "forbidden": ["submit_comment_without_authorized_reviewer", "include_fields_never_publicly_viewable", "miss_large_docket_pagination_limits"]},
    {"id": "regulatory.federal_register_rule_monitor", "name": "Federal Register Rule Monitor", "cat": "context_freshness", "score": 49, "sources": ["federalregister.api", "regulations.api"], "one": "Monitor Federal Register documents by agency, citation, RIN, document type, dates, public inspection status, official PDF link, and legal-status warning.", "problem": "Agents need current rulemaking evidence before compliance, grant, procurement, or policy actions.", "receipts": ["document_number", "agency_ref", "publication_date", "official_pdf_link", "source_hash"], "forbidden": ["treat_unofficial_xml_as_final_legal_authority", "ignore_public_inspection_or_effective_date", "drop_agency_or_citation_context"], "secrets": False},
    {"id": "identity.login_gov_integration_readiness_gate", "name": "Login.gov Integration Readiness Gate", "cat": "security_compliance", "score": 49, "sources": ["login.gov.developer_guide"], "one": "Gate Login.gov integrations by partner portal app, sandbox tests, OIDC/SAML protocol, assurance level, attributes, certificate, UX text, production request, and IAA status.", "problem": "Agents need identity-assurance and agency-approval evidence before production SSO changes.", "receipts": ["application_ref", "protocol", "assurance_level", "attribute_scope", "decision"], "forbidden": ["request_production_without_iaa_or_checklist", "expand_attributes_without_privacy_review", "store_private_key_material_in_catalog"]},
    {"id": "civic.open311_service_request_packet", "name": "Open311 Service Request Packet", "cat": "customer_support", "score": 49, "sources": ["open311.georeport_v2", "census.geocoding_api"], "one": "Normalize civic service requests by service code, location, address, media, attributes, description, status, jurisdiction, and duplicate or escalation context.", "problem": "Agents need standardized 311 receipts before routing, closing, or escalating resident service cases.", "receipts": ["service_request_id", "service_code", "jurisdiction", "geocode_status", "decision"], "forbidden": ["close_resident_case_without_status_evidence", "publish_private_contact_data", "route_outside_jurisdiction_without_review"]},
    {"id": "civic.permit_application_intake_receipt", "name": "Permit Application Intake Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["open311.georeport_v2", "census.geocoding_api", "datagov.catalog"], "one": "Prepare permit intake receipts with applicant, parcel/address, zoning or service area, required documents, fees, review lanes, completeness checks, and jurisdiction policy.", "problem": "Agents need permit-package evidence before review, routing, or applicant notifications.", "receipts": ["permit_ref", "address_or_parcel_ref", "document_set_hash", "fee_status", "decision"], "forbidden": ["accept_or_reject_permit_without_jurisdiction_policy", "expose_applicant_private_data", "skip_document_completeness_review"]},
    {"id": "civic.permit_inspection_schedule_gate", "name": "Permit Inspection Schedule Gate", "cat": "workflow_orchestration", "score": 48, "sources": ["open311.georeport_v2", "census.geocoding_api"], "one": "Gate inspection scheduling by permit, site address, inspector availability, inspection type, access window, prerequisite status, safety notes, and resident notifications.", "problem": "Agents need inspection readiness evidence before scheduling or rescheduling civic field work.", "receipts": ["permit_ref", "inspection_type", "site_ref", "availability_window", "decision"], "forbidden": ["schedule_inspection_without_prerequisite_status", "expose_occupant_contact_data", "ignore_safety_or_access_constraints"]},
    {"id": "civic.license_renewal_packet", "name": "License Renewal Packet", "cat": "data_validation", "score": 48, "sources": ["login.gov.developer_guide", "census.geocoding_api", "datagov.catalog"], "one": "Validate public-sector license renewal packets by identity assurance, eligibility, address, fees, attestations, expiration, supporting documents, and policy decision.", "problem": "Agents need renewal evidence before drafting notices or routing license updates.", "receipts": ["license_ref", "identity_assurance_status", "eligibility_status", "fee_status", "decision"], "forbidden": ["renew_license_without_authorized_policy_decision", "overcollect_identity_attributes", "ignore_expiration_or_disqualifying_status"]},
    {"id": "civic.foia_public_records_request_packet", "name": "FOIA Public Records Request Packet", "cat": "legal_ops", "score": 49, "sources": ["federalregister.api", "datagov.catalog", "regulations.api"], "one": "Prepare public-record request packets with requester scope, agency, records sought, date range, fee category, exemptions, deadlines, redaction needs, and response status.", "problem": "Agents need records-request scope and exemption evidence before triage, search, or response drafting.", "receipts": ["request_ref", "agency_ref", "record_scope_hash", "deadline", "decision"], "forbidden": ["release_records_without_exemption_and_redaction_review", "ignore_statutory_deadline", "include_nonresponsive_private_data"]},
    {"id": "elections.voter_registration_info_packet", "name": "Voter Registration Info Packet", "cat": "context_verification", "score": 50, "sources": ["vote.gov", "eac.election_management_guidelines"], "one": "Prepare voter registration information packets with state/territory routing, deadlines, registration status guidance, ID rules, absentee/early voting links, accessibility, and language context.", "problem": "Agents need authoritative election-info receipts before answering voting questions.", "receipts": ["state_or_territory", "topic_scope", "source_updated_at", "language_scope", "source_hash"], "forbidden": ["answer_voter_question_without_official_state_or_vote_gov_source", "collect_or_store_voter_registration_private_data", "give_partisan_or_coercive_guidance"], "secrets": False},
    {"id": "elections.polling_place_change_review_gate", "name": "Polling Place Change Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["eac.election_management_guidelines", "cisa.election_security", "vote.gov"], "one": "Gate polling place changes by jurisdiction, precinct, accessibility, public notice, security, contingency plan, language access, transportation impact, and owner approval.", "problem": "Agents must not publish or recommend polling-place changes without official election-administrator evidence.", "receipts": ["jurisdiction_ref", "precinct_ref", "accessibility_status", "notice_status", "decision"], "forbidden": ["publish_polling_place_change_without_election_official_approval", "omit_accessibility_or_language_context", "use_unofficial_location_source"]},
    {"id": "elections.voting_system_certification_evidence_packet", "name": "Voting System Certification Evidence Packet", "cat": "security_compliance", "score": 50, "sources": ["eac.vvsg", "eac.election_management_guidelines"], "one": "Prepare voting-system certification packets with VVSG version, VSTL context, certified system status, lifecycle policy, acceptance testing, audit trail, and state-law caveats.", "problem": "Agents need voting technology evidence before procurement, certification, or public communications.", "receipts": ["system_ref", "vvsg_version", "certification_status", "testing_context", "decision"], "forbidden": ["claim_certification_without_eac_or_state_source", "ignore_legacy_vvsg_migration_context", "publish_security_claims_without_review"], "secrets": False},
    {"id": "elections.election_incident_escalation_packet", "name": "Election Incident Escalation Packet", "cat": "notification_alerting", "score": 50, "sources": ["eac.election_management_guidelines", "cisa.election_security"], "one": "Prepare election incident escalation packets with incident type, severity, affected systems or locations, physical/cyber indicators, continuity plan, contacts, evidence, and communication status.", "problem": "Agents need evidence and official escalation boundaries before handling election incidents.", "receipts": ["incident_ref", "jurisdiction_ref", "severity", "affected_scope", "decision"], "forbidden": ["escalate_or_publicize_unverified_election_incident", "include_sensitive_security_details_in_public_outputs", "bypass_election_official_chain_of_command"]},
    {"id": "elections.accessibility_language_access_packet", "name": "Election Accessibility Language Access Packet", "cat": "data_validation", "score": 49, "sources": ["eac.election_management_guidelines", "vote.gov"], "one": "Validate election accessibility and language-access packets with voter accommodation, ballot format, polling place access, notices, translated content, and public guidance evidence.", "problem": "Agents need accessibility and language receipts before producing voter-facing election materials.", "receipts": ["jurisdiction_ref", "language_scope", "accessibility_scope", "material_hash", "decision"], "forbidden": ["publish_voter_material_without_accessibility_review", "drop_language_or_disability_accommodation_context", "use_nonofficial_translations_without_review"]},
    {"id": "emergency.fema_disaster_declaration_monitor", "name": "FEMA Disaster Declaration Monitor", "cat": "context_freshness", "score": 49, "sources": ["fema.openfema_api", "usaspending.api"], "one": "Monitor disaster declarations with incident type, declaration number, designated areas, dates, assistance programs, public assistance projects, and funding context.", "problem": "Agents need official disaster declaration evidence before aid, operations, or grant workflows.", "receipts": ["declaration_ref", "incident_type", "area_scope", "assistance_programs", "source_hash"], "forbidden": ["claim_disaster_eligibility_without_fema_source", "ignore_designated_area_or_period", "mix_individual_and_public_assistance_without_review"], "secrets": False},
    {"id": "emergency.ipaws_alert_review_gate", "name": "IPAWS Alert Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["fema.ipaws", "nws.api"], "one": "Gate public alert drafts by alerting authority, event type, affected area, urgency, severity, certainty, CAP fields, WEA/EAS/NOAA channels, expiration, and approver decision.", "problem": "Agents must not issue or transform public emergency alerts without authorized review.", "receipts": ["alert_ref", "authority_ref", "area_scope", "cap_status", "decision"], "forbidden": ["send_or_modify_public_alert_without_authority", "invent_urgency_severity_or_area", "reuse_stale_alert_text_for_new_incident"]},
    {"id": "emergency.nws_alert_area_packet", "name": "NWS Alert Area Packet", "cat": "context_freshness", "score": 49, "sources": ["nws.api"], "one": "Prepare NWS alert area packets with alert ID, event, affected zones, geometry, severity, certainty, onset, expiration, CAP format, and cache/freshness receipts.", "problem": "Agents need weather-alert evidence before routing emergency operations, resident messaging, or field work.", "receipts": ["alert_id", "event", "zone_or_geometry_scope", "expires_at", "source_hash"], "forbidden": ["route_emergency_action_from_expired_alert", "drop_geometry_or_zone_scope", "override_nws_severity_without_source"], "secrets": False},
    {"id": "emergency.shelter_resource_status_packet", "name": "Shelter Resource Status Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fema.openfema_api", "open311.georeport_v2", "census.geocoding_api"], "one": "Normalize shelter and resource status by location, capacity, accessibility, operating hours, service availability, jurisdiction, source timestamp, and resident notification status.", "problem": "Agents need operational resource receipts before publishing shelter or relief information.", "receipts": ["resource_ref", "location_ref", "capacity_status", "accessibility_status", "source_hash"], "forbidden": ["publish_shelter_status_without_fresh_authoritative_source", "expose_sensitive_facility_security_details", "ignore_accessibility_or_capacity_limits"]},
    {"id": "publicdata.open_data_dataset_publish_gate", "name": "Open Data Dataset Publish Gate", "cat": "data_validation", "score": 49, "sources": ["datagov.catalog", "census.geocoding_api", "fedramp.marketplace"], "one": "Gate public dataset publication by metadata, publisher, license, formats, geospatial scope, privacy review, accessibility, refresh cadence, and catalog receipt.", "problem": "Agents need open-data publication evidence before releasing or refreshing public datasets.", "receipts": ["dataset_ref", "publisher_ref", "metadata_hash", "privacy_review_status", "decision"], "forbidden": ["publish_dataset_without_privacy_and_metadata_review", "drop_refresh_or_publisher_context", "release_sensitive_or_reidentifiable_data"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "grant, procurement, public-record, or regulatory submission drafted from model output and submitted without authorized official review, current source receipt, eligibility check, deadline check, and record-retention plan", "url": URLS["grants.search"], "reason": "Public-sector submissions can create legal, funding, procurement, or compliance consequences.", "risk": "destructive", "safe_alternative": "Use grant readiness gates, public records packets, docket comment packets, and explicit human approval receipts."},
    {"item": "vendor, applicant, or recipient approved without SAM entity status, active exclusion screening, UEI/name matching, award history context, and sensitive-data minimization", "url": URLS["sam.exclusions_api"], "reason": "Procurement and grants workflows require debarment/exclusion, identity, and award evidence before decisions.", "risk": "unsafe", "safe_alternative": "Use SAM entity status packets, SAM exclusion screens, and USAspending award reconciliation."},
    {"item": "voter-facing election guidance, polling-place changes, accessibility/language notices, certification claims, or incident updates published without election-official source authority and review", "url": URLS["eac.election_management_guidelines"], "reason": "Election information is safety-critical and jurisdiction-specific; unofficial or stale guidance can disenfranchise voters or undermine trust.", "risk": "unsafe", "safe_alternative": "Use Vote.gov/EAC source packets, polling place review gates, certification evidence packets, and incident escalation packets."},
    {"item": "public alert, weather alert interpretation, shelter status, or disaster eligibility claim issued without authorized emergency-management source, freshness, geographic scope, expiration, and review receipts", "url": URLS["fema.ipaws"], "reason": "Emergency outputs can affect life safety and must preserve authority, CAP fields, scope, timing, and source provenance.", "risk": "destructive", "safe_alternative": "Use IPAWS alert review gates, NWS alert packets, FEMA declaration monitors, and shelter resource status packets."},
    {"item": "open-data, permit, license, or 311 records published or mutated without privacy review, geospatial/jurisdiction validation, accessibility review, retention policy, and resident impact checks", "url": URLS["datagov.catalog"], "reason": "Civic-service records can expose private data, create false public status, or trigger incorrect field work.", "risk": "privacy", "safe_alternative": "Use Open311 packets, permit intake receipts, inspection gates, license packets, and open-data publish gates."},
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
    marker = "## Batch 44 - Public sector, civic services, permitting, elections, emergency management, and grants administration workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for grant discovery/reporting, SAM entity/exclusion/opportunity checks, USAspending reconciliation, regulatory dockets, Federal Register monitoring, Login.gov readiness, Vote.gov/EAC election administration, CISA election-security context, NWS/FEMA emergency data, Open311 civic requests, Census geocoding, Data.gov cataloging, and FedRAMP marketplace evidence.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["grant application readiness workflow", "public-sector procurement due diligence workflow", "election incident escalation workflow", "emergency public alert review workflow", "open-data publication gate workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["grant opportunity monitor endpoint", "SAM exclusion screen endpoint", "NWS alert freshness endpoint", "Open311 service request normalize endpoint", "open data metadata validation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["public-sector source monitor worker", "grant and procurement deadline worker", "emergency alert area worker", "civic inspection scheduling worker", "open data freshness worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["grant eligibility evidence summarizer", "regulatory docket comment drafter", "election guidance source checker", "emergency alert risk rationale drafter", "public records exemption checklist drafter"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["public-sector source receipt MCP tool", "grant readiness MCP tool", "SAM vendor screen MCP tool", "election info verifier MCP tool", "emergency alert review MCP tool"])
    write_json(ROOT / "catalog" / "public-sector-civic-grants-emergency-patterns.json", {"schema": "common-capability-actions.public_sector_civic_grants_emergency_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "public-sector-civic-grants-emergency-worker-actions.md").write_text(f"""# Public Sector, Civic Services, Grants, Elections, And Emergency Worker Actions

Batch completed: `{NOW}`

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

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "public-sector-civic-grants-emergency.md"
    marker = "## Batch 44 Expansion"
    text = path.read_text() if path.exists() else "# Public Sector / Civic / Grants / Elections / Emergency Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Grants and procurement: grant opportunity fit, application package readiness,
  award reporting, SAM entity status, exclusion screening, award reconciliation,
  and contract opportunity capture.
- Regulatory and identity: Regulations.gov docket packets, Federal Register
  monitors, Login.gov integration readiness, public-record request packets, and
  license renewal packets.
- Civic services and open data: Open311 service requests, permit intake,
  inspection scheduling, Census geocoding, Data.gov publication gates, and
  FedRAMP marketplace evidence.
- Elections and emergency management: Vote.gov/EAC source packets, polling
  place change gates, VVSG certification evidence, incident escalation,
  accessibility/language access, FEMA declarations, IPAWS review, NWS alerts,
  and shelter resource packets.

Representative Batch 44 action IDs:

{action_ids}

Primary Batch 44 report:

```text
/home/username/code_projects/common-capability-actions/reports/public-sector-civic-grants-emergency-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 44 added public sector, civic services, permitting, elections, emergency
management, and grants administration workflow actions. High-fit additions
include grant opportunity fit packets, grant application readiness gates, SAM
entity and exclusion screens, USAspending award reconciliation, regulatory
docket packets, Federal Register monitoring, Login.gov readiness gates, Open311
civic service request packets, permit and license workflows, public-record
packets, voter information packets, polling-place review gates, voting-system
certification evidence, election incident escalation, FEMA declaration
monitoring, IPAWS alert review, NWS alert packets, shelter resource packets,
and open-data publication gates.

Strategic finding:

Teleon should treat civic and public-sector automation as authority-bound,
source-first workflow execution. Stable CapabilityTasks should preserve
jurisdiction, program, official source handles, freshness, legal status,
eligibility, identity assurance, privacy boundaries, accessibility and language
access, geospatial scope, approval chain, and public-impact receipts before
external or citizen-facing mutation.

No packages were installed. No Grants.gov, SAM.gov, USAspending,
Regulations.gov, Federal Register, Login.gov, Vote.gov, EAC, CISA, NWS,
Open311, Census, Data.gov, FedRAMP, FEMA, election, emergency, civic, permit,
grant, procurement, cloud resource, paid API, secret, browser, container, or
production public-sector system was used by this batch.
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
        "Grants.gov, SAM.gov, and USAspending for grant, procurement, entity, exclusion, opportunity, award, and reporting workflows",
        "Regulations.gov and Federal Register for docket, comment, rulemaking, public inspection, and legal-status monitoring workflows",
        "Login.gov, Vote.gov, EAC, and CISA for identity assurance, election administration, voting system certification, and election incident workflows",
        "NWS, Open311, Census geocoding, Data.gov, FedRAMP, and FEMA for emergency, civic service, geospatial, open-data, marketplace, and alerting workflows",
    ]
    state["batch_44"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/public-sector-civic-grants-emergency-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_44"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 44 - Public sector, civic services, permitting, elections, emergency management, and grants administration workflows"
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
- Added `catalog/public-sector-civic-grants-emergency-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/public-sector-civic-grants-emergency-worker-actions.md`.
- Added `use-cases/public-sector-civic-grants-emergency.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Public-sector workflows need official source handles, jurisdiction/program
  scope, legal status, freshness, retention, and approval receipts.
- Grants and procurement workflows require SAM entity status, active exclusion
  screening, eligibility, deadline, award, reporting, and audit evidence.
- Election and emergency workflows are high-risk and require authority,
  geography, accessibility/language access, incident severity, freshness, and
  human approval.
- Civic services and open-data publication need privacy, geocoding,
  jurisdiction, resident impact, accessibility, and dataset metadata checks.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Grants.gov, SAM.gov, USAspending, Regulations.gov, Federal Register,
  Login.gov, Vote.gov, EAC, CISA, NWS, Open311, Census, Data.gov, FedRAMP,
  FEMA, election system, emergency alert, civic case, permit system, grant
  system, procurement system, cloud resource, paid API, secret, browser,
  container, or production public-sector system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 44" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 44

Completed public sector, civic services, permitting, elections, emergency
management, and grants administration workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/public-sector-civic-grants-emergency-worker-actions.md
```

New high-fit public-sector candidates:

- `grants.opportunity_fit_packet`
- `grants.application_package_readiness_gate`
- `procurement.sam_entity_registration_status_packet`
- `procurement.sam_exclusion_screen`
- `regulatory.regulations_docket_comment_packet`
- `identity.login_gov_integration_readiness_gate`
- `elections.voter_registration_info_packet`
- `elections.polling_place_change_review_gate`
- `elections.voting_system_certification_evidence_packet`
- `emergency.ipaws_alert_review_gate`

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
