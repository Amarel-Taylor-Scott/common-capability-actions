#!/usr/bin/env python3
"""Append Batch 68 public-sector benefits, permitting, grants, inspections, civic services, and casework actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:40:24Z"
BATCH = 68
SLICE = "public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows"
NEXT_SLICE = "nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows"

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
    ("grants.applicant_s2s", "Grants.gov Applicant System-to-System", "https://www.grants.gov/system-to-system/applicant-system-to-system", "Grants.gov", "Official Grants.gov context for applicant S2S grant application submission and status workflows."),
    ("grants.grantor_s2s", "Grants.gov Grantor System-to-System", "https://www.grants.gov/system-to-system/grantor-system-to-system", "Grants.gov", "Official Grants.gov context for grantor S2S opportunity and application package workflows."),
    ("gsa.sam_entity_api", "SAM.gov Entity Management API", "https://open.gsa.gov/api/entity-api/", "GSA Open Technology", "Official GSA context for SAM entity registration and entity record lookup."),
    ("gsa.sam_opportunities_api", "SAM.gov Opportunities API", "https://open.gsa.gov/api/get-opportunities-public-api/", "GSA Open Technology", "Official GSA context for public contract opportunities and opportunity metadata."),
    ("usaspending.api", "USAspending API", "https://api.usaspending.gov/docs/", "USAspending", "Official USAspending API context for federal awards, spending, recipients, and award search."),
    ("federalregister.api", "Federal Register API", "https://www.federalregister.gov/developers/documentation/api/v1", "Federal Register", "Official Federal Register API context for documents, notices, rules, public inspection, and agency publications."),
    ("foia.gov_developer", "FOIA.gov API Developer Resources", "https://www.foia.gov/developer/", "FOIA.gov", "Official FOIA.gov developer context for agencies, request channels, and public records request metadata."),
    ("login.gov_developer", "Login.gov Developer Guide", "https://developers.login.gov/", "Login.gov", "Official Login.gov context for identity, authentication, OpenID Connect, SAML, and government sign-in integrations."),
    ("nist.800_63a", "NIST SP 800-63A Identity Proofing", "https://pages.nist.gov/800-63-4/sp800-63a.html", "NIST", "Official NIST digital identity context for identity proofing, evidence, validation, verification, and applicant binding."),
    ("uswds.form", "U.S. Web Design System Form Component", "https://designsystem.digital.gov/components/form/", "U.S. Web Design System", "Official USWDS context for government form design, labels, validation, required fields, and error handling."),
    ("access_board.ict_508", "Revised 508 Standards", "https://www.access-board.gov/ict/", "U.S. Access Board", "Official accessibility standards context for government ICT, forms, documents, and public digital services."),
    ("open311.georeport_v2", "Open311 GeoReport v2", "https://wiki.open311.org/GeoReport_v2/", "Open311", "Official Open311 context for civic service requests, service types, locations, statuses, and updates."),
    ("census.api_user_guide", "Census Data API User Guide", "https://www.census.gov/data/developers/guidance/api-user-guide.html", "U.S. Census Bureau", "Official Census API context for geography, population, demographic, and address-adjacent public data queries."),
    ("ckan.api", "CKAN API Guide", "https://docs.ckan.org/en/latest/api/", "CKAN", "Official CKAN context for open data catalogs, packages, resources, organizations, and search APIs."),
    ("esri.arcgis_feature_query", "ArcGIS REST API Feature Layer Query", "https://developers.arcgis.com/rest/services-reference/enterprise/query-feature-service-layer-.htm", "Esri", "Official ArcGIS REST API context for querying GIS feature layers used by parcels, permits, inspections, and civic maps."),
    ("cms.bluebutton_api", "CMS Blue Button API Developer Documentation", "https://bluebutton.cms.gov/developers/", "CMS", "Official CMS context for Medicare beneficiary data, claims, coverage, Explanation of Benefit, and FHIR-style access."),
    ("hl7.fhir_claim", "HL7 FHIR Claim Resource", "https://www.hl7.org/fhir/claim.html", "HL7", "Official FHIR context for claim submission, adjudication-adjacent data, payor workflows, and healthcare benefit claims."),
    ("hl7.fhir_coverage_eligibility", "HL7 FHIR CoverageEligibilityRequest Resource", "https://www.hl7.org/fhir/coverageeligibilityrequest.html", "HL7", "Official FHIR context for benefits and coverage eligibility checks."),
    ("hl7.fhir_service_request", "HL7 FHIR ServiceRequest Resource", "https://www.hl7.org/fhir/servicerequest.html", "HL7", "Official FHIR context for service orders, referrals, and requested public benefit or healthcare services."),
    ("data.gov_ckan", "Data.gov CKAN API", "https://catalog.data.gov/api/3", "Data.gov", "Official Data.gov CKAN API endpoint context for federal open data package/action API access."),
    ("regulations.api", "Regulations.gov API Documentation", "https://open.gsa.gov/api/regulationsgov/", "GSA Open Technology", "Official GSA context for Regulations.gov documents, comments, dockets, and public participation APIs."),
    ("fedramp.marketplace_api", "FedRAMP Marketplace", "https://marketplace.fedramp.gov/", "FedRAMP", "Official FedRAMP marketplace context for cloud service authorization status and public sector cloud compliance references."),
    ("section508.trusted_tester", "Section 508 Trusted Tester", "https://www.section508.gov/test/trusted-tester/", "Section508.gov", "Official context for accessibility conformance testing process and public-sector digital service review."),
    ("plainlanguage.gov_checklist", "Plain Language Checklist", "https://www.plainlanguage.gov/guidelines/checklist/", "PlainLanguage.gov", "Official U.S. government context for plain-language review of public-facing notices, forms, and instructions."),
    ("performance.gov_cx", "Performance.gov Customer Experience", "https://www.performance.gov/cx/", "Performance.gov", "Official federal customer-experience context for public-service delivery, feedback, and service improvement."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_public_records_validate_scope_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_public_sector_decision_or_record_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "applicant_case_or_record_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "jurisdiction + case_application_award_or_request_ref + normalized_record_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_public_sector_refresh_with_same_idempotency_key_and_source_hash")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_public_sector_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "approve_deny_award_permit_benefit_or_case_without_authoritative_source_and_human_approval",
                "disclose_personal_protected_or_case_data_without_privacy_and_authorized_recipient_review",
                "bypass_accessibility_identity_records_retention_or_procurement_policy",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "jurisdiction_ref", "case_or_record_ref", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "public_sector.identity_proofing_access_packet", "name": "Public Sector Identity Proofing Access Packet", "cat": "security_compliance", "score": 50, "sources": ["login.gov_developer", "nist.800_63a"], "one": "Gate government sign-in and identity proofing with applicant identity, evidence, validation, verification, authenticator, agency, and access decision.", "problem": "Agents need identity receipts before creating accounts, submitting applications, or exposing case records.", "receipts": ["applicant_ref", "agency_ref", "identity_assurance_ref", "evidence_count", "decision"], "forbidden": ["grant_public_service_access_without_identity_assurance_receipt", "store_identity_evidence_without_retention_policy", "reuse_identity_context_across_unapproved_agencies"]},
    {"id": "public_sector.accessibility_plain_language_packet", "name": "Accessibility Plain-Language Packet", "cat": "security_compliance", "score": 48, "sources": ["access_board.ict_508", "section508.trusted_tester", "plainlanguage.gov_checklist", "uswds.form"], "one": "Review public forms, notices, and instructions for accessibility, required labels, validation errors, plain language, and reviewer signoff.", "problem": "Agents need service-quality receipts before publishing public-facing government workflows.", "receipts": ["content_ref", "accessibility_result", "plain_language_result", "reviewer_ref", "decision"], "forbidden": ["publish_public_form_without_accessibility_and_plain_language_review", "hide_required_field_or_error_context", "ship_unreviewed_pdf_or_document"]},
    {"id": "benefits.eligibility_intake_evidence_packet", "name": "Benefits Eligibility Intake Evidence Packet", "cat": "data_validation", "score": 50, "sources": ["uswds.form", "hl7.fhir_coverage_eligibility", "hl7.fhir_service_request", "cms.bluebutton_api"], "one": "Capture benefit eligibility intake with applicant, household/service facts, evidence, consent, source authority, policy version, and review decision.", "problem": "Agents need eligibility receipts before screening, routing, or submitting benefit applications.", "receipts": ["applicant_ref", "benefit_program_ref", "evidence_count", "eligibility_basis", "decision"], "forbidden": ["determine_benefit_eligibility_without_policy_and_evidence_receipt", "collect_excess_sensitive_data", "submit_application_without_consent"]},
    {"id": "benefits.coverage_eligibility_verification_packet", "name": "Coverage Eligibility Verification Packet", "cat": "context_verification", "score": 49, "sources": ["hl7.fhir_coverage_eligibility", "cms.bluebutton_api", "hl7.fhir_claim"], "one": "Verify coverage eligibility with beneficiary, coverage period, payer/program, requested service, response status, caveats, and audit receipt.", "problem": "Agents need coverage receipts before advising benefits, claims, or service authorization next steps.", "receipts": ["beneficiary_ref", "coverage_ref", "service_ref", "eligibility_status", "decision"], "forbidden": ["promise_coverage_without_eligibility_response_and_caveats", "mix_beneficiary_identities", "hide_expired_or_partial_coverage"]},
    {"id": "benefits.claim_status_reconciliation_packet", "name": "Benefits Claim Status Reconciliation Packet", "cat": "context_verification", "score": 49, "sources": ["hl7.fhir_claim", "cms.bluebutton_api", "usaspending.api"], "one": "Reconcile claim or benefit payment status with claimant, claim, program, adjudication/payment state, appeal path, source timestamps, and notice status.", "problem": "Agents need claim-status receipts before answering constituent or beneficiary inquiries.", "receipts": ["claim_ref", "claimant_ref", "program_ref", "status", "decision"], "forbidden": ["answer_claim_status_without_authoritative_timestamp", "hide_denial_or_appeal_rights", "disclose_claim_to_unauthorized_contact"]},
    {"id": "benefits.beneficiary_record_reconciliation_packet", "name": "Beneficiary Record Reconciliation Packet", "cat": "context_verification", "score": 48, "sources": ["cms.bluebutton_api", "hl7.fhir_service_request", "login.gov_developer"], "one": "Reconcile beneficiary identity, program record, household/contact attributes, authorizations, duplicate records, and change audit before service actions.", "problem": "Agents need beneficiary-record receipts before updating public benefit records or casework.", "receipts": ["beneficiary_ref", "program_ref", "duplicate_check", "authorization_ref", "decision"], "forbidden": ["merge_or_update_beneficiary_without_identity_and_source_receipts", "overwrite_authorized_contact_boundary", "hide_duplicate_or_conflict"]},
    {"id": "grants.notice_of_funding_change_packet", "name": "Notice Of Funding Change Packet", "cat": "notification_alerting", "score": 49, "sources": ["grants.grantor_s2s", "grants.applicant_s2s", "federalregister.api"], "one": "Monitor grant opportunity notices, modifications, deadlines, eligibility, attachments, agency contacts, and applicant notification receipt.", "problem": "Agents need notice-change receipts before alerting grant teams or revising applications.", "receipts": ["opportunity_ref", "agency_ref", "deadline_ref", "change_hash", "decision"], "forbidden": ["notify_or_edit_grant_application_without_notice_change_receipt", "hide_deadline_or_eligibility_change", "trust_unversioned_attachment"]},
    {"id": "grants.sam_entity_registration_packet", "name": "SAM Entity Registration Packet", "cat": "data_validation", "score": 50, "sources": ["gsa.sam_entity_api", "grants.applicant_s2s"], "one": "Validate SAM entity registration with UEI, legal name, expiration, exclusions, representations, point of contact, and grant eligibility impact.", "problem": "Agents need entity receipts before grant submission, procurement response, or award setup.", "receipts": ["uei_ref", "entity_status", "expiration_date", "exclusion_status", "decision"], "forbidden": ["submit_award_or_application_with_inactive_or_excluded_entity", "ignore_expired_registration", "merge_wrong_uei_or_legal_name"]},
    {"id": "grants.subrecipient_risk_screen_packet", "name": "Subrecipient Risk Screen Packet", "cat": "security_compliance", "score": 48, "sources": ["gsa.sam_entity_api", "usaspending.api"], "one": "Screen subrecipients with entity identity, exclusions, prior awards, risk indicators, required documents, mitigation plan, and reviewer approval.", "problem": "Agents need subrecipient receipts before routing awards, payments, or monitoring plans.", "receipts": ["subrecipient_ref", "entity_status", "award_history_count", "risk_result", "decision"], "forbidden": ["approve_subrecipient_without_entity_and_risk_review", "hide_exclusion_or_suspension", "route_funds_without_monitoring_plan"]},
    {"id": "grants.award_drawdown_reimbursement_packet", "name": "Award Drawdown Reimbursement Packet", "cat": "finance_accounting", "score": 48, "sources": ["usaspending.api", "grants.applicant_s2s"], "one": "Prepare grant drawdown or reimbursement evidence with award, budget category, period, cost documentation, match, approval, and reporting status.", "problem": "Agents need reimbursement receipts before requesting or recording grant funds.", "receipts": ["award_ref", "period_ref", "cost_document_count", "amount", "decision"], "forbidden": ["request_drawdown_without_cost_evidence_and_award_terms", "hide_match_or_unallowable_cost", "reuse_cost_document_across_awards"]},
    {"id": "grants.performance_report_due_packet", "name": "Grant Performance Report Due Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["grants.grantor_s2s", "usaspending.api", "plainlanguage.gov_checklist"], "one": "Track performance report obligations with award, period, metrics, narrative, attachments, due date, agency channel, and submission receipt.", "problem": "Agents need reporting receipts before drafting, reminding, or submitting grant performance updates.", "receipts": ["award_ref", "report_period", "metric_count", "due_date", "decision"], "forbidden": ["submit_report_without_metric_evidence_and_approval", "hide_overdue_or_missing_attachment", "invent_impact_metric_without_source"]},
    {"id": "procurement.vendor_responsibility_packet", "name": "Vendor Responsibility Packet", "cat": "security_compliance", "score": 49, "sources": ["gsa.sam_entity_api", "fedramp.marketplace_api", "usaspending.api"], "one": "Review vendor responsibility with SAM status, exclusions, past awards, cloud authorization when relevant, conflicts, and contracting officer signoff.", "problem": "Agents need vendor receipts before procurement recommendations or award routing.", "receipts": ["vendor_ref", "sam_status", "award_history_count", "compliance_ref", "decision"], "forbidden": ["recommend_award_without_vendor_responsibility_review", "ignore_exclusion_or_expired_authorization", "substitute_unapproved_cloud_service"]},
    {"id": "procurement.solicitation_opportunity_packet", "name": "Solicitation Opportunity Packet", "cat": "search_retrieval", "score": 48, "sources": ["gsa.sam_opportunities_api", "federalregister.api"], "one": "Normalize public solicitation opportunities with notice type, agency, NAICS/PSC, set-aside, deadlines, contacts, attachments, amendments, and fit tags.", "problem": "Agents need solicitation receipts before screening vendors or preparing responses.", "receipts": ["opportunity_ref", "agency_ref", "deadline_ref", "attachment_count", "decision"], "forbidden": ["prepare_response_from_stale_or_unversioned_notice", "hide_amendment_or_set_aside", "contact_unapproved_official"]},
    {"id": "permitting.address_parcel_validation_packet", "name": "Address Parcel Validation Packet", "cat": "data_validation", "score": 49, "sources": ["census.api_user_guide", "esri.arcgis_feature_query", "uswds.form"], "one": "Validate addresses, parcels, jurisdiction, census/geographic context, feature-layer records, owner/applicant links, and geospatial caveats.", "problem": "Agents need address and parcel receipts before permits, inspections, or civic routing.", "receipts": ["address_ref", "parcel_ref", "jurisdiction_ref", "feature_layer_ref", "decision"], "forbidden": ["route_permit_or_inspection_without_address_parcel_validation", "hide_boundary_or_geocode_uncertainty", "merge_distinct_parcels"]},
    {"id": "permitting.application_completeness_packet", "name": "Permit Application Completeness Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["uswds.form", "esri.arcgis_feature_query", "access_board.ict_508"], "one": "Check permit applications with applicant, property, project type, required fields, attachments, fees, accessibility, zoning/GIS context, and reviewer gate.", "problem": "Agents need completeness receipts before accepting, routing, or requesting permit corrections.", "receipts": ["permit_application_ref", "parcel_ref", "attachment_count", "missing_item_count", "decision"], "forbidden": ["accept_or_route_permit_without_completeness_and_jurisdiction_review", "hide_missing_attachment_or_fee", "skip_accessibility_or_required_field_review"]},
    {"id": "permitting.plan_review_routing_packet", "name": "Plan Review Routing Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["esri.arcgis_feature_query", "uswds.form", "plainlanguage.gov_checklist"], "one": "Route plan reviews with permit type, discipline reviewers, parcel constraints, comments, due dates, resubmittal state, and decision receipts.", "problem": "Agents need routing receipts before assigning reviewers or requesting applicant revisions.", "receipts": ["plan_review_ref", "permit_ref", "discipline_count", "due_date", "decision"], "forbidden": ["approve_or_reject_plan_without_required_discipline_reviews", "hide_resubmittal_or_comment_thread", "route_to_wrong_jurisdiction"]},
    {"id": "inspections.inspection_result_packet", "name": "Inspection Result Packet", "cat": "data_validation", "score": 49, "sources": ["esri.arcgis_feature_query", "open311.georeport_v2"], "one": "Record inspection results with permit/service request, location, inspector, checklist items, photos/evidence, pass/fail, corrections, and reinspection trigger.", "problem": "Agents need inspection receipts before closing permits or notifying residents/businesses.", "receipts": ["inspection_ref", "permit_or_request_ref", "inspector_ref", "result", "decision"], "forbidden": ["close_inspection_without_checklist_evidence_and_inspector_receipt", "hide_failed_item_or_reinspection_need", "record_result_for_wrong_location"]},
    {"id": "inspections.violation_notice_packet", "name": "Violation Notice Packet", "cat": "legal_ops", "score": 49, "sources": ["open311.georeport_v2", "esri.arcgis_feature_query", "plainlanguage.gov_checklist"], "one": "Prepare violation notices with location, code reference, evidence, responsible party, cure period, appeal path, plain-language notice, and service receipt.", "problem": "Agents need violation receipts before issuing notices or escalating enforcement.", "receipts": ["violation_ref", "location_ref", "evidence_count", "cure_deadline", "decision"], "forbidden": ["issue_violation_without_evidence_code_and_service_review", "hide_appeal_or_cure_path", "notify_wrong_responsible_party"]},
    {"id": "civic.open311_duplicate_cluster_packet", "name": "Open311 Duplicate Cluster Packet", "cat": "context_verification", "score": 48, "sources": ["open311.georeport_v2", "esri.arcgis_feature_query"], "one": "Cluster duplicate civic requests by service type, location, status, reporter-safe metadata, timestamp, crew assignment, and merge/keep decision.", "problem": "Agents need duplicate receipts before merging requests or suppressing resident updates.", "receipts": ["cluster_ref", "service_code", "location_ref", "request_count", "decision"], "forbidden": ["merge_civic_requests_without_location_service_and_status_receipts", "expose_reporter_identity", "suppress_unique_or_safety_critical_request"]},
    {"id": "civic.service_request_sla_packet", "name": "Civic Service Request SLA Packet", "cat": "notification_alerting", "score": 49, "sources": ["open311.georeport_v2", "performance.gov_cx"], "one": "Track service request SLAs with service type, location, status, crew/agency owner, target time, status updates, escalation, and resident notice.", "problem": "Agents need SLA receipts before escalating public works or resident-service tickets.", "receipts": ["service_request_ref", "agency_ref", "sla_target", "status", "decision"], "forbidden": ["close_or_escalate_request_without_status_and_owner_receipt", "send_unapproved_resident_update", "hide_overdue_or_blocked_reason"]},
    {"id": "civic.public_comment_docket_packet", "name": "Public Comment Docket Packet", "cat": "search_retrieval", "score": 48, "sources": ["regulations.api", "federalregister.api"], "one": "Track dockets and public comments with agency, rule/notice, comment window, document versions, submission channel, deadline, and summary caveats.", "problem": "Agents need docket receipts before drafting comments, alerts, or regulatory summaries.", "receipts": ["docket_ref", "agency_ref", "comment_deadline", "document_count", "decision"], "forbidden": ["draft_or_file_public_comment_from_stale_docket", "hide_comment_deadline_or_document_version", "misrepresent_public_comment_as_agency_view"]},
    {"id": "foia.redaction_review_packet", "name": "FOIA Redaction Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["foia.gov_developer", "plainlanguage.gov_checklist"], "one": "Prepare FOIA release packets with request, responsive records, exemptions, redactions, reviewer, requester communication, deadline, and appeal notice.", "problem": "Agents need FOIA receipts before releasing, withholding, or summarizing public records.", "receipts": ["foia_request_ref", "record_count", "exemption_count", "reviewer_ref", "decision"], "forbidden": ["release_or_withhold_records_without_redaction_and_exemption_review", "expose_private_or_sensitive_record", "hide_deadline_or_appeal_rights"]},
    {"id": "casework.constituent_case_intake_packet", "name": "Constituent Case Intake Packet", "cat": "customer_support", "score": 49, "sources": ["uswds.form", "login.gov_developer", "performance.gov_cx"], "one": "Intake constituent cases with requester identity, consent, agency/program, issue type, documents, urgency, privacy boundary, and triage decision.", "problem": "Agents need casework receipts before routing or responding to constituent service requests.", "receipts": ["case_ref", "requester_ref", "agency_ref", "issue_type", "decision"], "forbidden": ["route_case_without_identity_consent_and_privacy_scope", "promise_agency_action_without_authority", "expose_sensitive_case_document"]},
    {"id": "casework.agency_referral_packet", "name": "Agency Referral Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["foia.gov_developer", "performance.gov_cx", "plainlanguage.gov_checklist"], "one": "Refer cases to agencies with requester consent, issue summary, jurisdiction fit, attachments, contact channel, expected response, and status update rules.", "problem": "Agents need referral receipts before transferring constituent or records requests across agencies.", "receipts": ["referral_ref", "source_case_ref", "target_agency_ref", "consent_ref", "decision"], "forbidden": ["refer_case_without_consent_and_jurisdiction_receipt", "share_excess_documents", "fail_to_record_referral_status"]},
    {"id": "public_sector.open_data_release_packet", "name": "Open Data Release Packet", "cat": "data_validation", "score": 48, "sources": ["ckan.api", "data.gov_ckan", "access_board.ict_508"], "one": "Prepare public datasets with package metadata, resources, licenses, update cadence, privacy screen, accessibility, agency owner, and publication receipt.", "problem": "Agents need open-data receipts before publishing or refreshing public datasets.", "receipts": ["dataset_ref", "resource_count", "license_ref", "privacy_review", "decision"], "forbidden": ["publish_open_data_without_metadata_privacy_and_license_review", "expose_sensitive_rows", "hide_stale_or_broken_resource"]},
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

QUARANTINE = [
    {"item": "public-sector identity, sign-in, or account access granted without identity proofing, authentication, agency scope, retention, and privacy receipts", "url": URLS["login.gov_developer"], "reason": "Government services often expose benefits, case, payment, or records data after sign-in.", "risk": "privacy", "safe_alternative": "Use identity proofing and beneficiary/case intake packets with policy gates."},
    {"item": "benefits eligibility, coverage, beneficiary, or claim decisions automated without source evidence, consent, program policy, appeal caveats, and authorized recipient review", "url": URLS["hl7.fhir_coverage_eligibility"], "reason": "Benefit and claim errors can affect access to services or disclose protected records.", "risk": "unsafe", "safe_alternative": "Use eligibility intake, coverage verification, claim status, and beneficiary reconciliation packets."},
    {"item": "grant or procurement actions taken from stale opportunities, inactive SAM entities, unreviewed subrecipient risk, or unsupported award evidence", "url": URLS["gsa.sam_entity_api"], "reason": "Public funds require entity status, eligibility, compliance, and audit receipts.", "risk": "unsafe", "safe_alternative": "Use SAM entity, subrecipient risk, award drawdown, performance report, vendor responsibility, and solicitation packets."},
    {"item": "permit, inspection, violation, or civic service action closed or escalated without address/parcel, location, evidence, code/SLA, owner, and resident notice receipts", "url": URLS["open311.georeport_v2"], "reason": "Civic operations affect public safety, property, enforcement, and resident trust.", "risk": "unsafe", "safe_alternative": "Use address/parcel validation, permit completeness, plan review, inspection result, violation notice, Open311 duplicate, and SLA packets."},
    {"item": "FOIA, public comment, casework referral, or open-data release completed without privacy, redaction, deadline, jurisdiction, accessibility, license, and publication review", "url": URLS["foia.gov_developer"], "reason": "Public records and civic participation workflows can disclose sensitive information or misstate public process.", "risk": "privacy", "safe_alternative": "Use FOIA redaction/deadline, public comment docket, casework intake/referral, and open-data release packets."},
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
    marker = "## Batch 68 - Public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for government identity, benefits, grants, procurement, permitting, inspections, civic services, public comments, FOIA, casework, and open-data workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["public-sector identity proofing workflow", "benefits eligibility and claim workflow", "grant compliance workflow", "permit inspection workflow", "FOIA and casework workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["SAM entity validation endpoint", "benefit eligibility receipt endpoint", "permit completeness endpoint", "Open311 SLA endpoint", "FOIA deadline endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["grant opportunity monitor worker", "benefits claim reconciliation worker", "permit GIS validation worker", "civic request duplicate clustering worker", "open-data release validation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["public-benefits policy explainer", "grant compliance reviewer", "permit deficiency summarizer", "FOIA redaction caveat writer", "plain-language notice reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["SAM entity MCP tool", "Open311 MCP tool", "FOIA MCP tool", "grant opportunity MCP tool", "public open-data MCP tool"])
    write_json(ROOT / "catalog" / "public-sector-benefits-permitting-grants-civic-patterns.json", {"schema": "common-capability-actions.public_sector_benefits_permitting_grants_civic_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "public-sector-benefits-permitting-grants-civic-worker-actions.md").write_text(f"""# Public Sector, Benefits, Permitting, Grants, Civic Services, And Casework Worker Actions

Batch completed: `{NOW}`

This slice adds government identity/access, accessibility/plain-language review,
benefits eligibility and claims, grant and procurement compliance, permitting,
inspections, violations, Open311 civic requests, public comments, FOIA,
constituent casework, agency referrals, and open-data release workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "public-sector-benefits-permitting-grants-civic.md"
    marker = "## Batch 68 Expansion"
    text = path.read_text() if path.exists() else "# Public Sector / Benefits / Permitting / Grants / Civic Services / Casework Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Government access and service quality: identity proofing, accessibility,
  plain-language review, form validation, and public-service CX receipts.
- Benefits administration: eligibility intake, coverage verification, claim
  status reconciliation, beneficiary record reconciliation, and service
  request evidence.
- Grants and procurement: opportunity changes, SAM entity validation,
  subrecipient risk, drawdown/reimbursement evidence, performance reports,
  vendor responsibility, and solicitation tracking.
- Civic operations: permit completeness, plan review, inspections, violations,
  Open311 duplicate clustering, SLA tracking, public comments, FOIA, casework,
  agency referrals, and open-data publication.

Representative Batch 68 action IDs:

{action_ids}

Primary Batch 68 report:

```text
/home/username/code_projects/common-capability-actions/reports/public-sector-benefits-permitting-grants-civic-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 68 added public sector, benefits administration, permitting, grants,
inspections, civic services, and government casework workflow actions. High-fit
additions include identity proofing/access, accessibility/plain-language
review, benefits eligibility, coverage verification, claim status,
beneficiary record reconciliation, grant opportunity changes, SAM entity
registration, subrecipient risk, award drawdown/reimbursement, performance
reports, vendor responsibility, solicitations, address/parcel validation,
permit completeness, plan review, inspection results, violation notices,
Open311 duplicates and SLAs, public comment dockets, FOIA redaction/deadline
management, constituent intake, agency referral, and open-data release.

Strategic finding:

Teleon should treat public-sector automation as authority- and receipt-heavy
workflow. Agents need identity, agency, jurisdiction, program, grant award,
SAM entity, parcel/location, docket, case, privacy, accessibility, retention,
appeal, and publication receipts before changing public records or advising
constituents.

No packages were installed. No government, healthcare, grant, procurement,
permitting, civic, FOIA, cloud, paid API, secret, browser, container, or
production system was used by this batch.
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
        "Grants.gov, SAM.gov, USAspending, Federal Register, FOIA.gov, Login.gov, NIST, USWDS, 508, Open311, Census, CKAN, Data.gov, ArcGIS, CMS, HL7, Regulations.gov, FedRAMP, PlainLanguage.gov, and Performance.gov official sources",
        "Public-sector workflows covering identity proofing, benefits eligibility and claims, grants, procurement, permitting, inspections, civic requests, public comments, FOIA, casework, referrals, and open-data release",
        "Governance constraints covering source authority, jurisdiction, privacy, consent, authorized recipients, accessibility, plain language, appeal paths, record retention, and publication receipts",
    ]
    state["batch_68"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/public-sector-benefits-permitting-grants-civic-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_68"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 68 - Public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows"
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
- Added `catalog/public-sector-benefits-permitting-grants-civic-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/public-sector-benefits-permitting-grants-civic-worker-actions.md`.
- Added `use-cases/public-sector-benefits-permitting-grants-civic.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Public-sector action needs source authority and jurisdiction receipts before
  records are changed or public communications are sent.
- Benefits, claims, FOIA, identity, and casework actions need consent,
  privacy, authorized-recipient, retention, appeal, and evidence receipts.
- Grants and procurement need opportunity, SAM entity, award, subrecipient,
  vendor, cost, and performance-report receipts.
- Permits, inspections, violations, and civic services need address/parcel,
  GIS, code/SLA, evidence, owner, reinspection, and resident-notice receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No government, healthcare, grant, procurement, permitting, civic, FOIA,
  cloud resource, paid API, secret, browser, container, or production system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 68" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 68

Completed public sector, benefits administration, permitting, grants,
inspections, civic services, and government casework workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/public-sector-benefits-permitting-grants-civic-worker-actions.md
```

New high-fit public-sector candidates:

- `public_sector.identity_proofing_access_packet`
- `benefits.eligibility_intake_evidence_packet`
- `benefits.coverage_eligibility_verification_packet`
- `grants.sam_entity_registration_packet`
- `permitting.application_completeness_packet`
- `inspections.inspection_result_packet`
- `civic.service_request_sla_packet`
- `foia.redaction_review_packet`
- `casework.constituent_case_intake_packet`
- `public_sector.open_data_release_packet`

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
