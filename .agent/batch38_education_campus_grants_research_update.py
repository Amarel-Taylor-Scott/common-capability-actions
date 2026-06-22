#!/usr/bin/env python3
"""Append Batch 38 education, campus, grants, and research-admin actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T06:52:00Z"
BATCH = 38
SLICE = "education, campus operations, student services, grants, research administration, and academic workflows"
NEXT_SLICE = "media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows"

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
    ("1edtech.oneroster", "1EdTech OneRoster", "https://www.1edtech.org/standards/oneroster", "1EdTech", "Official OneRoster context for roster, enrollment, course, organization, gradebook, resource, REST, and CSV exchanges."),
    ("1edtech.lti", "1EdTech Learning Tools Interoperability", "https://www.1edtech.org/standards/lti", "1EdTech", "Official LTI and LTI Advantage context for launch security, AGS grade services, NRPS roster services, deep linking, and optional services."),
    ("1edtech.caliper", "1EdTech Caliper Analytics", "https://www.1edtech.org/standards/caliper", "1EdTech", "Official Caliper context for learning activity metrics, profiles, events, analytics, early warning, and cross-tool learning data."),
    ("google.classroom_api", "Google Classroom API", "https://developers.google.com/workspace/classroom/reference/rest", "Google Workspace", "Official Classroom API context for courses, announcements, coursework, submissions, rubrics, rosters, guardians, invitations, and add-ons."),
    ("microsoft.graph_education", "Microsoft Graph Education APIs", "https://learn.microsoft.com/en-us/graph/api/resources/education-overview?view=graph-rest-1.0", "Microsoft Learn", "Official Microsoft Graph education API context for school rosters, classes, teachers, students, assignments, submissions, grades, feedback, and admin consent."),
    ("canvas.api", "Canvas LMS REST API", "https://canvas.instructure.com/doc/api/", "Instructure Canvas", "Official Canvas API context for courses, assignments, submissions, SIS imports, live events, OAuth2, JSON resources, and OpenAPI documentation."),
    ("moodle.web_services", "Moodle Web Service API Functions", "https://docs.moodle.org/dev/Web_service_API_functions", "Moodle", "Moodle web service context for REST/JSON, core functions, courses, users, backup/copy progress, and web-service naming conventions."),
    ("edfi.api_guidelines", "Ed-Fi API Design Guidelines", "https://docs.ed-fi.org/reference/data-exchange/api-guidelines/design-and-implementation-guidelines/api-design-guidelines/", "Ed-Fi Alliance", "Official Ed-Fi API design context for education data resources, descriptors, discovery API, validation, and REST conventions."),
    ("google.admin_directory", "Google Workspace Admin SDK Directory API", "https://developers.google.com/workspace/admin/directory/reference/rest", "Google Workspace", "Official Admin SDK context for users, aliases, groups, org units, roles, role assignments, tokens, usage reports, and audit activities."),
    ("google.calendar_events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google Workspace", "Calendar event context for campus events, resource attendees, room scheduling, free/busy, attachments, conference data, privacy, and attendee status."),
    ("grants.gov.applicant_s2s", "Grants.gov Applicant System-to-System", "https://www.grants.gov/system-to-system/applicant-system-to-system", "Grants.gov", "Official Grants.gov S2S context for opportunity lists, application information, application ZIPs, submission lists, submit application, WSDLs, hashing, certificates, and testing."),
    ("nih.reporter_api", "NIH RePORTER API", "https://api.reporter.nih.gov/", "National Institutes of Health", "Official NIH RePORTER API context for award/project search, project details, funded organization, funding, publications, include/exclude fields, offsets, limits, and rate guidance."),
    ("orcid.record_api", "ORCID API Tutorial: Read Data on a Record", "https://info.orcid.org/documentation/api-tutorials/api-tutorial-read-data-on-a-record/", "ORCID", "Official ORCID API context for public/member API access, read-public/read-limited scopes, record sections, works, fundings, affiliations, and visibility rules."),
    ("crossref.rest_api", "Crossref REST API", "https://www.crossref.org/documentation/retrieve-metadata/rest-api/", "Crossref", "Official Crossref REST API context for scholarly metadata, works, funders, grants, ORCID/ROR IDs, funding data, licenses, updates, filters, and JSON responses."),
    ("datacite.rest_api", "DataCite REST API", "https://support.datacite.org/docs/api", "DataCite", "Official DataCite REST API context for DOI retrieval, DOI creation/update, provenance, metadata schema, related identifiers, usage reports, and research outputs."),
    ("ror.rest_api", "ROR REST API", "https://ror.readme.io/docs/rest-api", "Research Organization Registry", "Official ROR API context for organization records, searching, filtering, affiliation matching, record status, rate limits, heartbeat, and data dumps."),
    ("ed.ferpa", "Family Educational Rights and Privacy Act Regulations", "https://studentprivacy.ed.gov/ferpa", "U.S. Department of Education", "Official FERPA regulation context for education records, student/parent rights, consent, directory information, disclosure, redisclosure, and recordkeeping."),
    ("w3c.wcag22", "Web Content Accessibility Guidelines 2.2", "https://www.w3.org/TR/WCAG22/", "W3C", "Official WCAG 2.2 recommendation context for accessibility success criteria, conformance, testability, privacy, security, and accessible educational content."),
    ("nces.ipeds_data", "IPEDS Use The Data", "https://nces.ed.gov/ipeds/use-the-data", "National Center for Education Statistics", "Official IPEDS context for U.S. higher-education data tools, data downloads, institution lookup, trend analysis, reporting resources, and feedback reports."),
    ("ed.college_scorecard_api", "College Scorecard API Documentation", "https://collegescorecard.ed.gov/data/api-documentation/", "U.S. Department of Education", "Official College Scorecard API context for institution, program, cost, admissions, graduation, earnings, field selection, pagination, and rate limits."),
    ("openalex.api_overview", "OpenAlex API Overview", "https://developers.openalex.org/", "OpenAlex", "Official OpenAlex API context for works, authors, sources, institutions, topics, publishers, funders, REST API access, snapshots, and research graph discovery."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def action(spec: dict[str, object]) -> dict[str, object]:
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_education_research_admin_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_student_record_grade_grant_research_or_campus_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "student_or_research_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + institution_ref + student_course_grant_or_research_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_step_with_same_scope_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_student_record_grade_grant_research_or_campus_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["mutate_student_record_grade_roster_grant_submission_or_research_profile_without_approval", "expose_student_or_researcher_data_without_scope", "bypass_accessibility_privacy_or_funder_policy"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "education.roster_sync_oneroster_packet", "name": "Roster Sync OneRoster Packet", "cat": "data_ingestion", "score": 50, "sources": ["1edtech.oneroster", "microsoft.graph_education", "google.classroom_api"], "one": "Normalize class, course, user, enrollment, organization, teacher, student, and term roster records with OneRoster and platform source receipts.", "problem": "Agents need roster receipts before provisioning courses, learning tools, assignments, or analytics.", "receipts": ["sis_ref", "course_count", "enrollment_count", "role_count", "normalization_hash"], "forbidden": ["enroll_or_remove_student_without_source_receipt", "merge_people_without_identity_review", "drop_role_or_term_context"]},
    {"id": "education.course_section_membership_delta_receipt", "name": "Course Section Membership Delta Receipt", "cat": "context_freshness", "score": 49, "sources": ["1edtech.oneroster", "microsoft.graph_education", "canvas.api", "edfi.api_guidelines"], "one": "Detect course-section membership adds, drops, teacher changes, cross-listing, role changes, and stale enrollment deltas with policy receipts.", "problem": "Agents need membership-change evidence before creating access, removing access, or notifying faculty and students.", "receipts": ["section_ref", "delta_count", "role_change_count", "effective_date", "decision"], "forbidden": ["remove_access_without_drop_source", "grant_teacher_access_without_authority", "ignore_effective_date_or_crosslist_context"]},
    {"id": "education.lti_tool_launch_security_packet", "name": "LTI Tool Launch Security Packet", "cat": "security_compliance", "score": 50, "sources": ["1edtech.lti", "canvas.api", "w3c.wcag22"], "one": "Verify LTI launch claims, issuer, audience, deployment, context, roles, nonce, redirect, tool placement, accessibility, and user-scope boundaries.", "problem": "Agents need launch-security receipts before enabling learning-tool actions.", "receipts": ["issuer", "deployment_id", "context_ref", "role_scope", "decision"], "forbidden": ["accept_unsigned_or_replayed_launch", "expand_role_scope_without_admin_review", "skip_accessibility_or_redirect_validation"]},
    {"id": "education.lti_grade_passback_approval_gate", "name": "LTI Grade Passback Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["1edtech.lti", "1edtech.oneroster", "google.classroom_api"], "one": "Gate LTI grade passback by line item, learner, score, max score, activity progress, grading progress, due date, teacher policy, and audit receipt.", "problem": "Agents must not write grades without gradebook source and approval receipts.", "receipts": ["line_item_ref", "learner_ref", "score_hash", "grading_policy_ref", "decision"], "forbidden": ["write_grade_without_teacher_or_policy_approval", "overwrite_manual_grade_without_receipt", "hide_late_or_resubmission_context"]},
    {"id": "education.classroom_assignment_material_publish_gate", "name": "Classroom Assignment Material Publish Gate", "cat": "workflow_orchestration", "score": 49, "sources": ["google.classroom_api", "microsoft.graph_education", "canvas.api", "w3c.wcag22"], "one": "Gate assignment or material publishing by course, assignees, due date, rubric, attachments, drive/resource scope, accessibility check, and publish timing.", "problem": "Agents need publication receipts before changing student-visible coursework.", "receipts": ["course_ref", "assignment_ref", "assignee_scope", "attachment_count", "decision"], "forbidden": ["publish_student_visible_work_without_teacher_approval", "attach_private_file_without_scope", "publish_inaccessible_required_content"]},
    {"id": "education.student_submission_return_feedback_gate", "name": "Student Submission Return Feedback Gate", "cat": "human_approval_review", "score": 49, "sources": ["google.classroom_api", "microsoft.graph_education", "canvas.api"], "one": "Gate submission return actions by student, attempt, attachments, grade, rubric, feedback, plagiarism/similarity marker, release timing, and reviewer decision.", "problem": "Agents must separate feedback drafting from official grade release.", "receipts": ["submission_ref", "attempt_ref", "grade_hash", "feedback_hash", "decision"], "forbidden": ["return_grade_without_teacher_review", "expose_another_student_submission", "ignore_resubmission_or_accommodation_marker"]},
    {"id": "education.gradebook_result_reconciliation_packet", "name": "Gradebook Result Reconciliation Packet", "cat": "context_verification", "score": 50, "sources": ["1edtech.oneroster", "1edtech.lti", "google.classroom_api", "canvas.api"], "one": "Reconcile gradebook line items, results, categories, score scales, missing submissions, late policies, and platform discrepancies across SIS/LMS/tool sources.", "problem": "Agents need grade reconciliation receipts before summaries, nudges, exports, or grade passback.", "receipts": ["course_ref", "line_item_count", "result_count", "discrepancy_count", "decision"], "forbidden": ["average_or_export_grades_with_unresolved_discrepancies", "hide_missing_or_late_status", "mix_scales_without_mapping"]},
    {"id": "education.guardian_invitation_scope_gate", "name": "Guardian Invitation Scope Gate", "cat": "privacy_data_governance", "score": 48, "sources": ["google.classroom_api", "ed.ferpa"], "one": "Gate guardian invitation and guardian visibility changes by student, guardian contact, institution policy, consent, directory-information status, and audit trail.", "problem": "Agents need FERPA-aware receipts before inviting guardians or exposing student summaries.", "receipts": ["student_ref", "guardian_ref", "consent_status", "directory_status", "decision"], "forbidden": ["invite_guardian_without_consent_or_authority", "expose_non_directory_records", "reuse_guardian_contact_without_scope"]},
    {"id": "education.learning_analytics_caliper_event_normalize", "name": "Learning Analytics Caliper Event Normalize", "cat": "data_ingestion", "score": 49, "sources": ["1edtech.caliper", "canvas.api", "ed.ferpa"], "one": "Normalize learning activity events by actor, action, object, generated data, profile, session, timestamp, context, and privacy scope.", "problem": "Agents need analytics receipts instead of raw clickstream dumps.", "receipts": ["event_count", "profile_count", "actor_scope_hash", "time_window", "normalization_hash"], "forbidden": ["expose_raw_clickstream_without_minimization", "infer_sensitive_status_without_policy", "drop_context_or_timestamp"]},
    {"id": "education.early_warning_learning_activity_signal", "name": "Early Warning Learning Activity Signal", "cat": "context_verification", "score": 49, "sources": ["1edtech.caliper", "google.classroom_api", "microsoft.graph_education", "ed.ferpa"], "one": "Prepare early-warning packets from activity, submissions, grades, attendance-adjacent signals, missing work, trend windows, intervention history, and review status.", "problem": "Agents need cautious, evidence-backed academic risk signals before advising interventions.", "receipts": ["student_scope_hash", "signal_count", "confidence_band", "intervention_history_ref", "decision"], "forbidden": ["label_student_risk_without_human_review", "use_hidden_sensitive_features", "notify_guardian_or_advisor_without_policy"]},
    {"id": "education.lms_course_copy_backup_progress_receipt", "name": "LMS Course Copy Backup Progress Receipt", "cat": "workflow_orchestration", "score": 47, "sources": ["moodle.web_services", "canvas.api"], "one": "Track LMS course copy, backup, restore, migration, module import, file copy, and async progress with source status and retry receipts.", "problem": "Agents need deterministic status packets for course migration and semester rollover jobs.", "receipts": ["source_course_ref", "target_course_ref", "job_ref", "progress_status", "decision"], "forbidden": ["mark_course_ready_before_copy_complete", "overwrite_live_course_without_approval", "drop_files_or_modules_without_diff_receipt"], "runtimes": ["queue_worker", "k8s_job", "cloud_function", "human_review"]},
    {"id": "campus.student_account_lifecycle_gate", "name": "Student Account Lifecycle Gate", "cat": "identity_access_governance", "score": 50, "sources": ["google.admin_directory", "microsoft.graph_education", "1edtech.oneroster", "ed.ferpa"], "one": "Gate student account create, suspend, rename, alias, group, org-unit, license, role, and sign-out actions using roster and policy receipts.", "problem": "Agents must not mutate student identity or access without authoritative enrollment and privacy evidence.", "receipts": ["student_ref", "account_ref", "roster_status", "role_scope", "decision"], "forbidden": ["create_suspend_or_rename_account_without_roster_receipt", "grant_admin_or_group_access_without_review", "leak_alias_or_external_id"]},
    {"id": "campus.room_resource_calendar_reservation_guard", "name": "Room Resource Calendar Reservation Guard", "cat": "workflow_orchestration", "score": 48, "sources": ["google.calendar_events", "google.admin_directory", "w3c.wcag22"], "one": "Guard campus room/resource reservations with calendar free/busy, resource attendee, accessibility, capacity, attachments, conference data, guest visibility, and conflict receipts.", "problem": "Agents need campus scheduling receipts before booking rooms or editing event calendars.", "receipts": ["room_ref", "event_ref", "freebusy_status", "capacity_accessibility_status", "decision"], "forbidden": ["book_room_without_freebusy_or_resource_receipt", "reuse_meeting_link_across_events", "hide_guest_visibility_or_accessibility_issue"]},
    {"id": "campus.digital_accessibility_course_content_audit", "name": "Digital Accessibility Course Content Audit", "cat": "data_validation", "score": 48, "sources": ["w3c.wcag22", "google.classroom_api", "canvas.api"], "one": "Audit course pages, assignments, attachments, media, captions, headings, labels, contrast, focus order, timing, and error-prevention markers against WCAG criteria.", "problem": "Agents need structured accessibility receipts before required learning content is published or migrated.", "receipts": ["content_ref", "wcag_level", "issue_count", "human_review_needed", "decision"], "forbidden": ["claim_accessible_without_test_evidence", "publish_required_content_with_critical_blockers", "auto_rewrite_accommodation_content_without_review"]},
    {"id": "student_services.ferpa_disclosure_consent_review_gate", "name": "FERPA Disclosure Consent Review Gate", "cat": "privacy_data_governance", "score": 50, "sources": ["ed.ferpa", "google.admin_directory", "microsoft.graph_education"], "one": "Gate student-record disclosures by requester, student/parent/eligible-student status, consent, exception, directory-information policy, redisclosure limit, and recordkeeping.", "problem": "Agents need FERPA receipts before sharing education records or PII.", "receipts": ["student_ref", "requester_ref", "consent_or_exception_ref", "redisclosure_status", "decision"], "forbidden": ["disclose_pii_without_consent_or_exception", "ignore_eligible_student_rights", "skip_disclosure_recordkeeping"]},
    {"id": "student_services.education_record_access_amendment_packet", "name": "Education Record Access Amendment Packet", "cat": "legal_ops", "score": 48, "sources": ["ed.ferpa", "google.admin_directory"], "one": "Prepare education-record access, inspection, copy-fee, amendment, hearing, evidence, decision, and response packets with deadlines and scope limits.", "problem": "Agents need legally scoped packets for student/parent record access or amendment requests.", "receipts": ["request_ref", "record_scope_hash", "deadline", "amendment_status", "decision"], "forbidden": ["deny_or_amend_record_without_policy_review", "expose_records_outside_scope", "miss_deadline_or_hearing_marker"]},
    {"id": "student_services.institution_program_outcome_snapshot", "name": "Institution Program Outcome Snapshot", "cat": "data_ingestion", "score": 47, "sources": ["ed.college_scorecard_api", "nces.ipeds_data"], "one": "Snapshot institution and program cost, admissions, enrollment, completion, earnings, location, field-of-study, and cohort metadata with source-year markers.", "problem": "Agents need public outcome data receipts for advising, benchmarking, and market analysis.", "receipts": ["institution_ref", "program_ref", "field_count", "source_years", "snapshot_hash"], "forbidden": ["compare_programs_without_cohort_or_year_marker", "claim_current_outcomes_from_mixed_year_data", "hide_missing_metric_status"], "secrets": False},
    {"id": "student_services.ipeds_peer_benchmark_packet", "name": "IPEDS Peer Benchmark Packet", "cat": "data_validation", "score": 47, "sources": ["nces.ipeds_data", "ed.college_scorecard_api"], "one": "Build IPEDS peer benchmark packets for enrollment, completions, graduation rates, employees, revenue, tuition, aid, admissions, and institutional peer groups.", "problem": "Agents need reproducible institutional benchmark receipts instead of ad hoc public-data summaries.", "receipts": ["institution_set_hash", "variable_count", "collection_year", "peer_group_ref", "decision"], "forbidden": ["benchmark_without_peer_definition", "mix_collection_years_without_marker", "hide_suppressed_or_missing_values"], "secrets": False},
    {"id": "grants.opportunity_discovery_normalize_receipt", "name": "Grant Opportunity Discovery Normalize Receipt", "cat": "search_retrieval", "score": 49, "sources": ["grants.gov.applicant_s2s", "nih.reporter_api"], "one": "Normalize grant opportunities by agency, opportunity number, eligibility, dates, package, forms, funding mechanism, CFDA/assistance listing, and source status.", "problem": "Agents need opportunity receipts before drafting proposals or alerts.", "receipts": ["opportunity_ref", "agency_ref", "deadline", "eligibility_status", "normalization_hash"], "forbidden": ["recommend_opportunity_without_eligibility_or_deadline", "hide_required_forms_or_package_status", "treat_award_search_as_open_opportunity"], "secrets": False},
    {"id": "grants.application_package_intake_hash", "name": "Grant Application Package Intake Hash", "cat": "document_decomposition", "score": 49, "sources": ["grants.gov.applicant_s2s", "ed.ferpa", "w3c.wcag22"], "one": "Hash and inventory grant application packages, forms, attachments, certifications, budget files, narratives, page limits, accessibility flags, and submission readiness.", "problem": "Agents need package receipts before proposal assembly or institutional review.", "receipts": ["package_ref", "form_count", "attachment_count", "hash_manifest", "readiness_status"], "forbidden": ["submit_package_without_hash_manifest", "drop_required_form_or_certification", "include_sensitive_student_data_without_scope"]},
    {"id": "grants.submission_approval_gate", "name": "Grant Submission Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["grants.gov.applicant_s2s", "orcid.record_api", "ror.rest_api"], "one": "Gate grant submissions by applicant organization, PI identity, ORCID, ROR/UEI-like organization evidence, forms, certificates, hashes, deadline, and authorized representative.", "problem": "Agents must not submit institutional grant applications without authority and evidence receipts.", "receipts": ["application_ref", "organization_ref", "pi_ref", "authorized_rep_ref", "decision"], "forbidden": ["submit_grant_without_aor_approval", "reuse_certificate_or_signature_outside_scope", "hide_deadline_hash_or_form_errors"]},
    {"id": "research.nih_award_portfolio_monitor", "name": "NIH Award Portfolio Monitor", "cat": "search_retrieval", "score": 48, "sources": ["nih.reporter_api", "openalex.api_overview", "crossref.rest_api"], "one": "Monitor NIH award portfolios by organization, PI, project number, opportunity, fiscal year, funding, publications, active status, and reporting fields.", "problem": "Agents need source-backed award portfolio receipts for research intelligence and admin reporting.", "receipts": ["portfolio_ref", "project_count", "publication_count", "fiscal_years", "snapshot_hash"], "forbidden": ["claim_current_funding_without_api_timestamp", "merge_pi_or_org_without_identifier_review", "ignore_rate_or_large_job_guidance"], "secrets": False},
    {"id": "research.orcid_profile_public_record_verify", "name": "ORCID Profile Public Record Verify", "cat": "context_verification", "score": 48, "sources": ["orcid.record_api", "crossref.rest_api", "datacite.rest_api"], "one": "Verify public ORCID summaries, works, fundings, employments, educations, affiliations, visibility, put codes, DOI links, and source provenance.", "problem": "Agents need researcher-profile receipts before expert finding, proposal biosketch support, or publication attribution.", "receipts": ["orcid_ref", "section_count", "visibility_scope", "identifier_link_count", "decision"], "forbidden": ["read_limited_or_private_data_without_authorization", "assert_affiliation_without_source", "overwrite_researcher_record_without_scope"]},
    {"id": "research.doi_metadata_publication_resolve", "name": "DOI Metadata Publication Resolve", "cat": "context_verification", "score": 48, "sources": ["crossref.rest_api", "datacite.rest_api", "openalex.api_overview"], "one": "Resolve DOI metadata across Crossref/DataCite/OpenAlex with title, authors, funders, license, updates, retractions/corrections, references, related identifiers, and source agency.", "problem": "Agents need DOI receipts before citation, repository, grant-reporting, or publication-list automation.", "receipts": ["doi", "registration_agency", "metadata_source_count", "update_status", "decision"], "forbidden": ["cite_or_report_publication_without_metadata_source", "ignore_correction_retraction_or_license", "mix_versions_without_relation_marker"], "secrets": False},
    {"id": "research.organization_affiliation_ror_reconcile", "name": "Organization Affiliation ROR Reconcile", "cat": "context_verification", "score": 48, "sources": ["ror.rest_api", "orcid.record_api", "crossref.rest_api", "datacite.rest_api"], "one": "Reconcile organization and affiliation names to ROR records with status, aliases, relationships, domains, locations, external IDs, and confidence receipts.", "problem": "Agents need organization identity receipts before grant, publication, affiliation, and benchmarking joins.", "receipts": ["organization_input_hash", "ror_ref", "match_method", "confidence_band", "decision"], "forbidden": ["merge_organizations_without_identifier_confidence", "ignore_inactive_or_withdrawn_ror_status", "drop_department_or_subunit_context"], "secrets": False},
]

ACTIONS = [action(spec) for spec in SPECS]
REMOVED_DRAFT_ACTION_IDS = {"education.canvas_live_event_subscription_packet"}

QUARANTINE = [
    {"item": "student roster, grade, assignment, guardian, account, or education-record data mutated or disclosed without FERPA-aware consent, authority, policy exception, source receipt, and audit trail", "url": URLS["ed.ferpa"], "reason": "Education records and student PII are highly sensitive and governed by consent, access, redisclosure, and recordkeeping rules.", "risk": "privacy", "safe_alternative": "Use FERPA disclosure gates, roster receipts, grade passback approval gates, and scoped account lifecycle gates."},
    {"item": "grade passback, submission return, assignment publish, or early-warning intervention executed directly from model output without teacher/advisor review and source-backed gradebook or analytics evidence", "url": URLS["1edtech.lti"], "reason": "Educational actions can affect student records, grading, equity, accommodations, and official communication.", "risk": "destructive", "safe_alternative": "Use draft-only workers plus human review gates and evidence receipts before official LMS/SIS writes."},
    {"item": "learning analytics, Caliper events, clickstream, activity logs, or early-warning signals used to profile students without minimization, bias review, intervention policy, and human-readable evidence", "url": URLS["1edtech.caliper"], "reason": "Analytics data can reveal sensitive behavioral patterns and can be misused for automated decisions.", "risk": "privacy", "safe_alternative": "Use minimized analytics packets, confidence bands, feature ledgers, and advisor review before interventions."},
    {"item": "grant application, certification, institutional signature, authorized representative submission, or certificate-backed Grants.gov S2S action performed without institutional approval and hash manifest", "url": URLS["grants.gov.applicant_s2s"], "reason": "Grant submissions create institutional commitments and require authoritative applicant controls.", "risk": "destructive", "safe_alternative": "Use application package hash manifests and grant submission approval gates."},
    {"item": "researcher, DOI, funding, or organization metadata merged into research administration systems without identifier reconciliation, visibility/scope checks, provenance, and correction/retraction handling", "url": URLS["orcid.record_api"], "reason": "Research admin joins can misattribute works, fundings, affiliations, or awards.", "risk": "unsafe", "safe_alternative": "Use ORCID, DOI, ROR, and award reconciliation packets with source, visibility, and confidence receipts."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({
                "action_id": a["action_id"],
                "display_name": a["display_name"],
                "category": a["category"],
                "teleon_fit_score": a["teleon_fit_score"],
                "primary_runtime": (a.get("runtime_classes") or [""])[0],
                "source_count": len(a.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 38 - Education, campus operations, grants, research administration, and academic workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for student rosters, LMS/LTI/gradebook flows, learning analytics, campus scheduling, student account lifecycle, FERPA/accessibility gates, grant submissions, awards, researcher profiles, scholarly metadata, and organization reconciliation.\n\n{rows}\n")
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


def remove_patterns(path: Path, key: str, values: set[str]) -> None:
    data = read_json(path, None)
    if not isinstance(data, dict) or key not in data:
        return
    data[key] = [value for value in data.get(key, []) if value not in values]
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(a["display_name"]) for a in ACTIONS]
    remove_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "patterns", {"Canvas Live Event Subscription Packet"})
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["semester roster sync workflow", "LTI grade passback workflow", "FERPA disclosure review workflow", "grant submission approval workflow", "research identifier reconciliation workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["course membership delta endpoint", "student submission status endpoint", "College Scorecard snapshot endpoint", "ROR affiliation lookup endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["LMS course rollover worker", "learning analytics normalization worker", "grant package hash worker", "DOI metadata reconciliation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["FERPA-safe student record summary", "gradebook discrepancy explanation", "grant opportunity eligibility summary", "research profile provenance summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["roster sync MCP tool", "LTI launch verification MCP tool", "grant package verifier MCP tool", "ORCID DOI ROR reconciliation MCP tool"])
    write_json(ROOT / "catalog" / "education-campus-grants-research-patterns.json", {"schema": "common-capability-actions.education_campus_grants_research_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "education-campus-grants-research-worker-actions.md").write_text(f"""# Education, Campus, Grants, And Research-Admin Worker Actions

Batch completed: `{NOW}`

This slice adds roster, LTI, gradebook, assignment, submission, learning
analytics, student account, campus room/resource, accessibility, FERPA, public
institution outcome, grant application, award monitoring, ORCID, DOI, ROR, and
research metadata capability candidates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Education automation needs hard boundaries between read-only evidence packets
  and official mutations such as enrollments, access changes, grades, guardian
  invitations, submissions, grant submissions, and student-record disclosures.
- LMS, SIS, LTI, and roster integrations are contract-heavy and map naturally
  to queue workers, cloud functions, K8s jobs, and human-review gates.
- Research administration benefits from identifier reconciliation around ORCID,
  DOI, ROR, Grants.gov, NIH RePORTER, Crossref, DataCite, and OpenAlex rather
  than model-only attribution.
- FERPA, WCAG, consent, accessibility, and funder/institutional authority must
  be first-class receipts.

## Honest Gaps

- No package was installed and no Google Workspace, Microsoft Graph, Canvas,
  Moodle, Ed-Fi, Grants.gov, NIH, ORCID, Crossref, DataCite, ROR, OpenAlex,
  College Scorecard, IPEDS, cloud resource, paid API, secret, browser,
  container, student, guardian, researcher, grant, LMS, SIS, or campus account
  was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local education, grant, campus, or research
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "education-campus-grants-research.md"
    marker = "## Batch 38 Expansion"
    text = path.read_text() if path.exists() else "# Education / Campus / Grants / Research Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Education data operations: roster sync, course membership deltas, LTI launch
  verification, grade passback gates, assignment publishing, submission return,
  gradebook reconciliation, guardian invitations, Caliper event normalization,
  and early-warning learning signals.
- Campus and student services: account lifecycle gates, room/resource calendar
  reservation guards, accessibility audits, FERPA disclosure gates, record
  access/amendment packets, IPEDS benchmarks, and College Scorecard snapshots.
- Grants and research administration: opportunity discovery, application
  package hashing, submission approval gates, NIH portfolio monitoring, ORCID
  record verification, DOI metadata resolution, and ROR affiliation
  reconciliation.

Primary Batch 38 report:

```text
/home/username/code_projects/common-capability-actions/reports/education-campus-grants-research-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 38 added education, campus operations, student services, grants, research
administration, and academic workflow actions. High-fit additions include
OneRoster sync, LTI launch security, LTI grade passback gates, gradebook
reconciliation, student account lifecycle gates, FERPA disclosure review,
grant application package hashing, grant submission approval, NIH award
portfolio monitoring, ORCID verification, DOI metadata resolution, and ROR
affiliation reconciliation.

Strategic finding:

Teleon should treat education and research administration as a governed
evidence layer over LMS, SIS, LTI, Workspace, Graph, grant, award, researcher,
publication, and organization-identifier systems. Stable CapabilityTasks can
span cloud functions, queue workers, K8s jobs, durable workflows, and
human-review gates only when student privacy, grade authority, accessibility,
funder deadlines, identity, and provenance receipts are preserved.

No packages were installed. No Google Workspace, Microsoft Graph, Canvas,
Moodle, Ed-Fi, Grants.gov, NIH, ORCID, Crossref, DataCite, ROR, OpenAlex,
College Scorecard, IPEDS, cloud resource, paid API, secret, browser, container,
student, guardian, researcher, grant, LMS, SIS, or campus account was used by
this batch.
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
        "1EdTech OneRoster, LTI, and Caliper for roster, tool launch, gradebook, and learning analytics patterns",
        "Google Classroom/Admin/Calendar, Microsoft Graph Education, Canvas, Moodle, and Ed-Fi for LMS, SIS, account, assignment, course, and campus runtime patterns",
        "FERPA and WCAG for student privacy, disclosure, record, accessibility, and content-conformance governance",
        "Grants.gov, NIH RePORTER, ORCID, Crossref, DataCite, ROR, OpenAlex, IPEDS, and College Scorecard for grant and research-administration identifier and public-data patterns",
    ]
    state["batch_38"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/education-campus-grants-research-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_38"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 38 - Education, campus operations, grants, research administration, and academic workflows"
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
- Added `catalog/education-campus-grants-research-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/education-campus-grants-research-worker-actions.md`.
- Added `use-cases/education-campus-grants-research.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Roster, gradebook, LTI, account, guardian, and student-record operations need
  explicit approval and FERPA-aware evidence gates.
- Learning analytics and early-warning signals should be minimized, explainable,
  and reviewed before student-facing or advisor-facing action.
- Grants.gov submissions and institutional certificates/signatures must be
  treated as high-risk external commitments.
- ORCID, DOI, ROR, award, and institution/public-data joins need identifier
  confidence and provenance receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Google Workspace, Microsoft Graph, Canvas, Moodle, Ed-Fi, Grants.gov, NIH,
  ORCID, Crossref, DataCite, ROR, OpenAlex, College Scorecard, IPEDS, cloud
  resource, paid API, secret, browser, container, student, guardian, researcher,
  grant, LMS, SIS, or campus account was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 38" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 38

Completed education, campus operations, student services, grants, research
administration, and academic workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/education-campus-grants-research-worker-actions.md
```

New high-fit education and research-admin candidates:

- `education.roster_sync_oneroster_packet`
- `education.lti_tool_launch_security_packet`
- `education.lti_grade_passback_approval_gate`
- `education.gradebook_result_reconciliation_packet`
- `campus.student_account_lifecycle_gate`
- `student_services.ferpa_disclosure_consent_review_gate`
- `grants.application_package_intake_hash`
- `grants.submission_approval_gate`
- `research.nih_award_portfolio_monitor`
- `research.doi_metadata_publication_resolve`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = [a for a in load_actions() if a.get("action_id") not in REMOVED_DRAFT_ACTION_IDS]
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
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
