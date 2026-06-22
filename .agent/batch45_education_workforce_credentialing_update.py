#!/usr/bin/env python3
"""Append Batch 45 education, workforce, credentialing, admissions, and learning-ops actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:55:40Z"
BATCH = 45
SLICE = "education, workforce development, credentialing, admissions, student services, and learning operations workflows"
NEXT_SLICE = "scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows"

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
    ("edfi.data_standard", "Ed-Fi Data Standard", "https://docs.ed-fi.org/reference/data-exchange/data-standard/", "Ed-Fi Alliance", "Official Ed-Fi Data Standard context for the CEDS-aligned Unifying Data Model, REST API bindings, bulk/XML bindings, descriptors, sample data, and K-12 interoperability."),
    ("ceds.data_model", "CEDS Data Model", "https://ceds.ed.gov/dataModel.aspx", "Common Education Data Standards", "Official CEDS context for P-20W ontology, integrated data store, warehouse, parquet model, longitudinal storage, reporting, and open-source community assets."),
    ("ceds.connect", "CEDS Connect", "https://ceds.ed.gov/connect.aspx", "Common Education Data Standards", "Official CEDS Connect context for defining metrics and indicators such as graduation rates, program enrollment, academic outcomes, and federal reporting questions."),
    ("onedtech.oneroster", "1EdTech OneRoster", "https://www.1edtech.org/standards/oneroster", "1EdTech", "Official OneRoster context for secure roster, course, enrollment, resource, gradebook, REST, CSV, and assessment result exchange between SIS, LMS, and learning tools."),
    ("onedtech.lti", "1EdTech Learning Tools Interoperability", "https://www.1edtech.org/standards/lti", "1EdTech", "Official LTI context for secure learning-platform and external-tool launches, LTI Advantage, OIDC/OAuth/JWT integration, roles, context, and tool interoperability."),
    ("onedtech.open_badges", "1EdTech Open Badges", "https://www.1edtech.org/standards/open-badges", "1EdTech", "Official Open Badges context for verifiable achievements, badge metadata, issuers, earners, criteria, evidence, endorsements, Badge Connect API, JSON-LD, and verifiable credentials."),
    ("onedtech.clr", "1EdTech Comprehensive Learner Record", "https://www.1edtech.org/standards/clr", "1EdTech", "Official CLR context for longitudinal learner records, achievements, credentials, assertions, transcript-like records, and signed learner achievement bundles."),
    ("onedtech.caliper", "1EdTech Caliper Analytics", "https://www.1edtech.org/standards/caliper", "1EdTech", "Official Caliper Analytics context for learning event instrumentation, click-stream data, learning activities, analytics profiles, and event data exchange."),
    ("onedtech.case", "1EdTech CASE", "https://www.1edtech.org/standards/case", "1EdTech", "Official Competencies and Academic Standards Exchange context for digitally transmitting learning standards, competencies, frameworks, and content alignment."),
    ("google.classroom_api", "Google Classroom API", "https://developers.google.com/workspace/classroom", "Google for Developers", "Official Google Classroom API context for courses, users, guardians, coursework, grades, add-ons, Share to Classroom, and Pub/Sub notifications."),
    ("microsoft.graph_education", "Microsoft Graph Education APIs", "https://learn.microsoft.com/en-us/graph/api/resources/education-overview", "Microsoft Learn", "Official Microsoft Graph education context for schools, classes, terms, teachers, students, rosters, assignments, submissions, resources, grades, permissions, and admin consent."),
    ("canvas.rest_api", "Canvas LMS REST API", "https://canvas.instructure.com/doc/api/", "Instructure Canvas", "Official Canvas LMS API context for REST endpoints, GraphQL, SIS IDs, pagination, throttling, file uploads, OAuth2, developer keys, permissions, assignments, courses, and gradebook workflows."),
    ("moodle.external_services", "Moodle External Services", "https://moodledev.io/docs/5.0/apis/subsystems/external", "Moodle Developer Resources", "Official Moodle External Services context for web-service framework, external API, endpoints, authentication/protocol workflow, file handling, plugins, and mobile-app APIs."),
    ("nces.ipeds_use_data", "IPEDS Use The Data", "https://nces.ed.gov/ipeds/use-the-data", "National Center for Education Statistics", "Official IPEDS context for postsecondary institution data tools, custom files, complete files, institution lookup, admissions, enrollment, financial aid, completions, costs, and graduation rates."),
    ("college_scorecard.data", "College Scorecard Data", "https://collegescorecard.ed.gov/data/", "U.S. Department of Education", "Official College Scorecard data context for institution-level and field-of-study files, student completion, debt, repayment, earnings, costs, aid, and OPEID/IPEDS crosswalks."),
    ("studentprivacy.ferpa", "Student Privacy FERPA Guidance", "https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa", "U.S. Department of Education Student Privacy Policy Office", "Official FERPA context for education records, eligible student rights, parent rights, transfer of rights, postsecondary records, and privacy guidance."),
    ("studentprivacy.data_security", "Student Privacy Data Security Checklist", "https://studentprivacy.ed.gov/resources/data-security-checklist", "U.S. Department of Education Student Privacy Policy Office", "Official student data security context for education agency data security programs, operational safeguards, security procedures, and privacy-supporting controls."),
    ("credentialengine.ctdl", "Credential Engine CTDL Handbook", "https://credreg.net/ctdl/handbook", "Credential Engine", "Official Credential Transparency Description Language context for credentials, organizations, assessments, learning opportunities, competencies, CTIDs, JSON-LD, RDF, graphs, controlled vocabularies, and registry resources."),
    ("onet.web_services", "O*NET Web Services", "https://services.onetcenter.org/", "O*NET Resource Center", "Official O*NET Web Services context for occupations, tasks, skills, tools, technology, work activities, job zones, related occupations, and workforce APIs."),
    ("careeronestop.web_api", "CareerOneStop Web API", "https://www.careeronestop.org/Developers/WebAPI/web-api.aspx", "CareerOneStop", "Official CareerOneStop developer context for career, training, job, occupation, salary, certification, and workforce-development API patterns."),
    ("adl.xapi", "ADL Experience API Standard", "https://www.adlnet.gov/projects/xapi/", "Advanced Distributed Learning", "Official xAPI context for learning experience statements, LRS endpoints, actor/verb/object data, profiles, interoperability, conformance, security, privacy, and learning analytics."),
    ("studentaid.fafsa_data", "Federal Student Aid FAFSA School-State Data", "https://studentaid.gov/data-center/student/application-volume/fafsa-school-state", "Federal Student Aid", "Official Federal Student Aid data-center context for FAFSA application volume by school and state, student aid data releases, and financial-aid trend monitoring."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_education_workforce_source_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_student_data_credential_admissions_or_learning_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "student_or_program_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + learner_program_course_or_credential_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_education_workforce_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["mutate_student_record_without_authority", "issue_credential_without_evidence", "disclose_education_record_without_ferpa_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "learner_program_course_or_credential_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "education.edfi_student_roster_sync_gate", "name": "Ed-Fi Student Roster Sync Gate", "cat": "data_validation", "score": 50, "sources": ["edfi.data_standard", "ceds.data_model", "studentprivacy.ferpa"], "one": "Gate Ed-Fi student roster synchronization by school year, student, section, enrollment, descriptors, API binding version, CEDS alignment, and FERPA review.", "problem": "Agents need education-data standard and privacy receipts before changing K-12 roster data.", "receipts": ["school_year", "student_count", "section_count", "descriptor_version", "decision"], "forbidden": ["sync_student_roster_without_ferpa_and_tenant_authority", "map_local_descriptors_without_version_receipt", "leak_education_records"]},
    {"id": "education.oneroster_roster_gradebook_reconcile", "name": "OneRoster Roster Gradebook Reconcile", "cat": "context_verification", "score": 50, "sources": ["onedtech.oneroster", "edfi.data_standard"], "one": "Reconcile OneRoster users, orgs, courses, classes, enrollments, resources, line items, results, and score scales across SIS/LMS/tool boundaries.", "problem": "Agents need roster and gradebook truth before provisioning tools or analytics.", "receipts": ["academic_session_ref", "class_count", "enrollment_count", "gradebook_diff_hash", "decision"], "forbidden": ["provision_learning_tool_from_unverified_roster", "overwrite_gradebook_without_diff_review", "mix_rest_and_csv_exports_without_contract"]},
    {"id": "education.lti_tool_launch_registration_gate", "name": "LTI Tool Launch Registration Gate", "cat": "security_compliance", "score": 50, "sources": ["onedtech.lti", "canvas.rest_api", "studentprivacy.data_security"], "one": "Gate LTI tool registration and launch by issuer, client ID, deployment, JWKS, redirect URIs, scopes, roles, context claims, privacy, and admin approval.", "problem": "Agents must not connect external learning tools without launch, consent, and data-sharing receipts.", "receipts": ["tool_ref", "issuer", "client_id", "scope_diff_hash", "decision"], "forbidden": ["register_lti_tool_without_admin_approval", "expand_scopes_without_privacy_review", "log_launch_tokens_or_student_claims"]},
    {"id": "education.classroom_coursework_publish_gate", "name": "Google Classroom Coursework Publish Gate", "cat": "human_approval_review", "score": 49, "sources": ["google.classroom_api", "studentprivacy.ferpa"], "one": "Gate Google Classroom coursework publication by course, teachers, students, guardians, assignment materials, grade category, due date, turn-in state, and Pub/Sub freshness.", "problem": "Agents need classroom and assignment evidence before publishing or updating student-facing coursework.", "receipts": ["course_ref", "coursework_ref", "due_at", "material_count", "decision"], "forbidden": ["publish_coursework_without_teacher_or_admin_authority", "expose_guardian_or_student_data", "reuse_stale_pubsub_event"]},
    {"id": "education.microsoft_teams_assignment_lifecycle_receipt", "name": "Microsoft Teams Assignment Lifecycle Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["microsoft.graph_education", "studentprivacy.ferpa"], "one": "Track Microsoft Graph education assignments, submissions, resources, grades, feedback, school roster, teacher/student roles, permissions, and admin consent.", "problem": "Agents need assignment lifecycle receipts before creating, submitting, returning, or analyzing Teams assignments.", "receipts": ["class_ref", "assignment_ref", "submission_count", "permission_scope", "decision"], "forbidden": ["create_or_return_assignment_without_class_permission", "ignore_admin_consent_or_rbac", "leak_submission_resources"]},
    {"id": "education.canvas_assignment_gradebook_sync_packet", "name": "Canvas Assignment Gradebook Sync Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["canvas.rest_api", "onedtech.lti", "studentprivacy.ferpa"], "one": "Prepare Canvas assignment and gradebook sync packets with course, section, assignment, submissions, SIS IDs, pagination, throttling, OAuth, permissions, and grade-posting state.", "problem": "Agents need Canvas API receipts before gradebook sync, assignment updates, or analytics extraction.", "receipts": ["course_ref", "assignment_ref", "sis_id_status", "submission_page_count", "decision"], "forbidden": ["post_or_change_grades_without_instructor_review", "ignore_canvas_pagination_or_throttling", "misuse_masquerading_or_developer_keys"]},
    {"id": "education.moodle_external_service_function_gate", "name": "Moodle External Service Function Gate", "cat": "security_compliance", "score": 48, "sources": ["moodle.external_services", "studentprivacy.data_security"], "one": "Gate Moodle external service functions by function declaration, web-service token, protocol, file handling, plugin scope, permissions, mobile-app exposure, and security review.", "problem": "Agents need function-level Moodle receipts before exposing or invoking external services.", "receipts": ["function_name", "service_ref", "protocol", "permission_scope", "decision"], "forbidden": ["enable_external_service_without_security_review", "expose_file_endpoint_without_access_policy", "invoke_user_data_function_without_token_scope"]},
    {"id": "education.ferpa_directory_information_review_gate", "name": "FERPA Directory Information Review Gate", "cat": "legal_ops", "score": 50, "sources": ["studentprivacy.ferpa", "studentprivacy.data_security"], "one": "Gate directory-information disclosure by eligible student/parent rights, education-record status, notice, opt-out, purpose, requester, redaction, and retention evidence.", "problem": "Agents need FERPA boundary receipts before using or disclosing student data.", "receipts": ["record_ref", "requester_ref", "directory_info_status", "opt_out_status", "decision"], "forbidden": ["disclose_education_record_without_ferpa_basis", "ignore_parent_to_eligible_student_rights_transfer", "skip_notice_opt_out_or_redaction_review"]},
    {"id": "education.student_data_security_checklist_packet", "name": "Student Data Security Checklist Packet", "cat": "security_compliance", "score": 49, "sources": ["studentprivacy.data_security", "studentprivacy.ferpa"], "one": "Prepare student data security packets with system inventory, access controls, data minimization, vendor boundaries, incident handling, encryption, audit logging, and education agency procedures.", "problem": "Agents need security-control evidence before new student-data integrations or exports.", "receipts": ["system_ref", "data_category", "control_check_count", "vendor_boundary_status", "decision"], "forbidden": ["export_student_data_without_security_controls", "skip_vendor_or_data_minimization_review", "store_unnecessary_sensitive_fields"]},
    {"id": "education.ceds_mapping_connection_packet", "name": "CEDS Mapping Connection Packet", "cat": "data_validation", "score": 49, "sources": ["ceds.data_model", "ceds.connect", "edfi.data_standard"], "one": "Prepare CEDS mapping packets for P-20W data elements, ontology classes, IDS/warehouse structures, Connect metrics, reporting definitions, and source-system fields.", "problem": "Agents need common education-data semantics before mapping metrics or reports.", "receipts": ["connection_ref", "domain_scope", "element_count", "metric_definition_hash", "source_hash"], "forbidden": ["map_reporting_metric_without_ceds_or_local_definition", "merge_k12_postsecondary_workforce_fields_without_semantic_review", "drop_longitudinal_context"], "secrets": False},
    {"id": "education.learning_analytics_caliper_event_packet", "name": "Caliper Learning Analytics Event Packet", "cat": "embeddings_indexing", "score": 48, "sources": ["onedtech.caliper", "studentprivacy.data_security"], "one": "Normalize Caliper learning analytics events by profile, actor, action, object, event time, session, generated data, tool, course, consent, and privacy scope.", "problem": "Agents need analytics-event receipts before aggregating learner behavior.", "receipts": ["event_profile", "actor_scope", "object_ref", "event_time", "privacy_status"], "forbidden": ["collect_learning_clickstream_without_privacy_basis", "mix_identified_and_deidentified_events_without_policy", "use_analytics_for_high_stakes_action_without_review"]},
    {"id": "education.xapi_statement_lrs_conformance_packet", "name": "xAPI Statement LRS Conformance Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["adl.xapi", "studentprivacy.data_security"], "one": "Validate xAPI statements and LRS behavior by actor, verb, object, context, result, timestamp, profile, endpoint, conformance, authorization, and privacy controls.", "problem": "Agents need learning-record-store evidence before accepting training or simulation analytics.", "receipts": ["statement_ref", "lrs_endpoint", "profile_ref", "conformance_status", "decision"], "forbidden": ["accept_xapi_statement_without_profile_or_lrs_validation", "overcollect_actor_identity", "ignore_authorization_or_anonymization_scope"]},
    {"id": "education.case_competency_alignment_packet", "name": "CASE Competency Alignment Packet", "cat": "data_validation", "score": 48, "sources": ["onedtech.case", "credentialengine.ctdl"], "one": "Align content, assessments, courses, and credentials to academic standards or competencies with framework IDs, competency text, hierarchy, alignment type, evidence, and review status.", "problem": "Agents need standards-alignment receipts before claiming skill or competency coverage.", "receipts": ["framework_ref", "competency_count", "alignment_type", "evidence_hash", "decision"], "forbidden": ["claim_competency_alignment_without_framework_source", "auto_align_high_stakes_assessments_without_review", "drop_hierarchy_or_version_context"], "secrets": False},
    {"id": "credentialing.open_badge_issuance_verification_gate", "name": "Open Badge Issuance Verification Gate", "cat": "human_approval_review", "score": 50, "sources": ["onedtech.open_badges", "credentialengine.ctdl"], "one": "Gate Open Badge issuance by issuer, earner, achievement, criteria, evidence, alignment, endorsement, expiration, signature, wallet/API transfer, and verification status.", "problem": "Agents must not issue verifiable credentials without achievement evidence and issuer authority.", "receipts": ["issuer_ref", "earner_ref", "achievement_ref", "proof_status", "decision"], "forbidden": ["issue_badge_without_issuer_authority", "omit_criteria_or_evidence", "forge_or_reuse_credential_proof"]},
    {"id": "credentialing.clr_transcript_packet", "name": "Comprehensive Learner Record Transcript Packet", "cat": "document_decomposition", "score": 49, "sources": ["onedtech.clr", "onedtech.open_badges", "studentprivacy.ferpa"], "one": "Prepare CLR transcript packets with learner identity, achievements, assertions, credentials, evidence, issuer metadata, signatures, endorsements, privacy basis, and release approval.", "problem": "Agents need transcript-like learner-record evidence before sharing achievement bundles.", "receipts": ["learner_ref", "credential_count", "issuer_count", "proof_status", "decision"], "forbidden": ["release_clr_without_learner_or_institution_authority", "mix_unverified_badges_into_transcript", "ignore_ferpa_release_basis"]},
    {"id": "credentialing.ctdl_credential_registry_publish_gate", "name": "CTDL Credential Registry Publish Gate", "cat": "data_validation", "score": 49, "sources": ["credentialengine.ctdl", "onedtech.open_badges", "onedtech.case"], "one": "Gate credential registry publication by CTID, credential type, organization, learning opportunity, assessment, competency, quality assurance, JSON-LD graph, language map, and profile constraints.", "problem": "Agents need credential graph evidence before publishing structured credential metadata.", "receipts": ["ctid", "credential_type", "organization_ref", "graph_hash", "decision"], "forbidden": ["publish_credential_without_ctid_and_owner_review", "break_jsonld_context_or_namespace_rules", "claim_quality_assurance_without_source"]},
    {"id": "workforce.onet_occupation_skill_match_packet", "name": "O*NET Occupation Skill Match Packet", "cat": "search_retrieval", "score": 49, "sources": ["onet.web_services", "credentialengine.ctdl"], "one": "Match occupations, tasks, skills, tools, technologies, work activities, job zones, and related occupations to learner credentials, courses, or experience evidence.", "problem": "Agents need occupational source evidence before recommending training, credentials, or career pathways.", "receipts": ["occupation_ref", "skill_count", "task_count", "credential_ref", "source_hash"], "forbidden": ["recommend_career_path_without_occupation_source", "infer_skill_match_without_evidence", "make_employment_guarantee"], "secrets": False},
    {"id": "workforce.careeronestop_program_job_match_packet", "name": "CareerOneStop Program Job Match Packet", "cat": "search_retrieval", "score": 48, "sources": ["careeronestop.web_api", "onet.web_services", "college_scorecard.data"], "one": "Prepare workforce match packets with training programs, occupations, jobs, salaries, certifications, locations, demand signals, and program outcome context.", "problem": "Agents need workforce-source receipts before matching learners to programs or jobs.", "receipts": ["program_ref", "occupation_ref", "location_scope", "salary_or_demand_status", "source_hash"], "forbidden": ["promise_job_outcome_without_source", "recommend_program_without_location_and_cost_context", "ignore_certification_or_training_requirements"], "secrets": False},
    {"id": "admissions.college_scorecard_program_fit_packet", "name": "College Scorecard Program Fit Packet", "cat": "search_retrieval", "score": 49, "sources": ["college_scorecard.data", "nces.ipeds_use_data"], "one": "Summarize college or field-of-study fit by institution, program, costs, aid, completion, debt, repayment, earnings, OPEID/IPEDS crosswalk, and data update status.", "problem": "Agents need official postsecondary outcome evidence before advising students on program fit.", "receipts": ["institution_ref", "program_ref", "data_updated_at", "metric_set_hash", "source_hash"], "forbidden": ["rank_or_recommend_college_without_metric_source", "hide_cost_debt_or_completion_context", "treat_aggregate_outcomes_as_individual_prediction"], "secrets": False},
    {"id": "admissions.ipeds_institution_profile_packet", "name": "IPEDS Institution Profile Packet", "cat": "context_verification", "score": 48, "sources": ["nces.ipeds_use_data", "college_scorecard.data"], "one": "Prepare institution profile packets with UNITID, admissions, enrollment, tuition, financial aid, completions, graduation rates, peer comparisons, and survey-year context.", "problem": "Agents need IPEDS source receipts before admissions analysis or institutional benchmarking.", "receipts": ["unitid", "survey_year", "metric_count", "download_file_ref", "source_hash"], "forbidden": ["compare_institutions_without_survey_year_and_variable_context", "mix_ipeds_and_scorecard_metrics_without_crosswalk", "publish_stale_profile_without_update_notice"], "secrets": False},
    {"id": "admissions.application_material_completeness_gate", "name": "Admissions Application Material Completeness Gate", "cat": "human_approval_review", "score": 48, "sources": ["studentprivacy.ferpa", "nces.ipeds_use_data", "college_scorecard.data"], "one": "Gate admissions application material checks by applicant, program, transcript, test or waiver status, recommendations, essays, deadlines, residency, privacy basis, and reviewer decision.", "problem": "Agents need admissions checklist receipts before notifying applicants or routing files.", "receipts": ["applicant_ref", "program_ref", "material_set_hash", "deadline_status", "decision"], "forbidden": ["deny_or_advance_application_without_admissions_authority", "expose_applicant_records", "invent_missing_material_status"]},
    {"id": "studentservices.accommodation_request_review_packet", "name": "Student Accommodation Request Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["studentprivacy.ferpa", "onedtech.lti", "google.classroom_api", "microsoft.graph_education"], "one": "Prepare accommodation request review packets with learner request, course/tool context, disability-service review, accessibility needs, affected assignments, privacy basis, and implementation status.", "problem": "Agents need privacy and accessibility evidence before changing learning access or deadlines.", "receipts": ["learner_ref", "course_ref", "accommodation_scope", "privacy_status", "decision"], "forbidden": ["apply_or_disclose_accommodation_without_authorized_review", "share_disability_context_with_unapproved_tool", "skip_assignment_or_platform_impact_check"]},
    {"id": "studentservices.advising_degree_progress_packet", "name": "Advising Degree Progress Packet", "cat": "context_verification", "score": 49, "sources": ["ceds.connect", "onedtech.clr", "nces.ipeds_use_data", "studentprivacy.ferpa"], "one": "Prepare advising packets with program requirements, completed credentials, course history, transfer credit, competencies, degree progress, risk flags, and student consent context.", "problem": "Agents need degree-progress evidence before advising, nudging, or escalating students.", "receipts": ["student_ref", "program_ref", "requirement_count", "completion_status", "decision"], "forbidden": ["advise_from_incomplete_or_unverified_records", "share_progress_without_student_or_institution_basis", "treat_risk_flag_as_deterministic_outcome"]},
    {"id": "studentservices.financial_aid_fafsa_status_packet", "name": "Financial Aid FAFSA Status Packet", "cat": "finance_accounting", "score": 48, "sources": ["studentaid.fafsa_data", "college_scorecard.data", "studentprivacy.ferpa"], "one": "Prepare financial-aid status packets with FAFSA application-volume context, student aid deadlines, school/state trends, cost/aid outcome context, privacy basis, and counselor review.", "problem": "Agents need aid-source receipts before financial-aid reminders or enrollment-support actions.", "receipts": ["school_ref", "state_ref", "aid_year", "trend_source_hash", "decision"], "forbidden": ["infer_individual_fafsa_status_from_aggregate_data", "share_financial_aid_record_without_privacy_basis", "send_deadline_notice_without_source_check"]},
    {"id": "learningops.curriculum_resource_accessibility_packet", "name": "Curriculum Resource Accessibility Packet", "cat": "data_validation", "score": 49, "sources": ["onedtech.lti", "onedtech.case", "google.classroom_api", "canvas.rest_api", "studentprivacy.data_security"], "one": "Validate curriculum resources by course, standard/competency alignment, platform link, file/resource metadata, accessibility checks, permissions, student-data boundary, and publication state.", "problem": "Agents need curriculum-resource receipts before publishing content into LMS/Classroom environments.", "receipts": ["resource_ref", "course_ref", "alignment_status", "accessibility_status", "decision"], "forbidden": ["publish_resource_without_accessibility_and_permission_review", "claim_standard_alignment_without_framework_source", "embed_student_data_in_curriculum_asset"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "student roster, gradebook, assignment, accommodation, or advising record changed without authorized institution role, source-system receipt, FERPA/privacy basis, and rollback or audit trail", "url": URLS["studentprivacy.ferpa"], "reason": "Education records are sensitive and often regulated; automated mutation can affect access, grades, services, and rights.", "risk": "privacy", "safe_alternative": "Use roster sync gates, assignment lifecycle receipts, FERPA review gates, and accommodation/advising review packets."},
    {"item": "external LTI, Classroom, Canvas, Moodle, or Microsoft Graph education integration registered or invoked with expanded scopes, launch claims, tokens, or learner data without admin consent and security review", "url": URLS["onedtech.lti"], "reason": "Learning-platform integrations can expose student data and provide write access to classes, assignments, grades, and tools.", "risk": "unsafe", "safe_alternative": "Use LTI registration gates, Moodle external service gates, Classroom coursework gates, Canvas sync packets, and Microsoft assignment receipts."},
    {"item": "Open Badge, CLR, CTDL credential, transcript, or competency alignment issued or published without issuer authority, learner release basis, proof validation, criteria/evidence, and framework version", "url": URLS["onedtech.open_badges"], "reason": "Credentials and learner records can affect employment, admissions, transfer, and professional trust.", "risk": "destructive", "safe_alternative": "Use badge issuance verification gates, CLR transcript packets, CTDL registry publish gates, and CASE competency alignment packets."},
    {"item": "college, workforce, career, admissions, or financial-aid recommendation generated as a deterministic outcome promise without official data context, metric limits, school/program update date, privacy boundary, and human review", "url": URLS["college_scorecard.data"], "reason": "Aggregate education and workforce data cannot predict individual outcomes and can mislead learners.", "risk": "unsafe", "safe_alternative": "Use College Scorecard fit packets, IPEDS profile packets, O*NET skill match packets, CareerOneStop program/job packets, and FAFSA status packets."},
    {"item": "learning analytics, xAPI, Caliper, or clickstream data collected, joined, embedded, or acted on without learner privacy basis, minimization, profile validation, deidentification controls, and high-stakes-use review", "url": URLS["adl.xapi"], "reason": "Learning analytics can reveal sensitive behavior and should not drive high-stakes actions without governance.", "risk": "privacy", "safe_alternative": "Use Caliper event packets, xAPI LRS conformance packets, student data security packets, and explicit policy receipts."},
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
    marker = "## Batch 45 - Education, workforce development, credentialing, admissions, student services, and learning operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for K-12 and postsecondary data standards, roster/gradebook exchange, LMS and classroom APIs, LTI tool launches, learning analytics, xAPI, digital credentials, credential registries, institution/program data, student privacy, workforce APIs, admissions, advising, accommodations, financial aid, and learning operations workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["education roster sync workflow", "learning tool launch approval workflow", "digital credential issuance workflow", "admissions application completeness workflow", "student accommodation review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["education roster validation endpoint", "classroom assignment publish endpoint", "credential verification endpoint", "college scorecard fit endpoint", "xAPI statement validation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["roster and gradebook reconciliation worker", "learning analytics event worker", "credential registry publishing worker", "student services review worker", "workforce occupation match worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["FERPA boundary summarizer", "credential evidence reviewer", "admissions checklist drafter", "course competency alignment explainer", "student advising evidence summarizer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["education source receipt MCP tool", "roster reconciliation MCP tool", "credential verification MCP tool", "student privacy review MCP tool", "workforce skill match MCP tool"])
    write_json(ROOT / "catalog" / "education-workforce-credentialing-patterns.json", {"schema": "common-capability-actions.education_workforce_credentialing_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "education-workforce-credentialing-worker-actions.md").write_text(f"""# Education, Workforce, Credentialing, Admissions, Student Services, And Learning Ops Worker Actions

Batch completed: `{NOW}`

This slice adds Ed-Fi roster gates, OneRoster reconciliation, LTI launch gates,
Classroom coursework publishing gates, Microsoft Graph education assignment
receipts, Canvas gradebook sync packets, Moodle external service gates, FERPA
review gates, student-data security packets, CEDS mapping packets, Caliper and
xAPI learning analytics packets, CASE competency alignment, Open Badge
issuance gates, CLR transcript packets, CTDL registry publication gates, O*NET
and CareerOneStop workforce match packets, College Scorecard and IPEDS
admissions packets, application material completeness gates, accommodations,
advising, financial-aid, and curriculum accessibility packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Education workflows are student-record workflows first: roster, assignment,
  gradebook, advising, accommodations, and financial aid need FERPA/privacy,
  role, consent, source-system, and audit receipts.
- Edtech integrations should be modeled as governed capability adapters with
  launch scopes, admin consent, tenant context, permissions, pagination,
  throttling, token boundaries, and rollback paths.
- Digital credentials and learner records need issuer authority, evidence,
  criteria, verifiable proofs, framework alignment, release basis, and graph
  validation before publication or sharing.
- Workforce and admissions recommendations must preserve metric provenance,
  update dates, aggregate-data limits, program/occupation context, and human
  review before learner-facing advice.

## Honest Gaps

- No package was installed and no Ed-Fi, CEDS, 1EdTech, Google Classroom,
  Microsoft Graph, Canvas, Moodle, NCES, College Scorecard, Student Privacy,
  Credential Engine, O*NET, CareerOneStop, ADL, Federal Student Aid, LMS,
  SIS, LRS, credential registry, admissions system, financial-aid system,
  cloud resource, paid API, secret, browser, container, or production
  education/workforce system was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local education or workforce integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "education-workforce-credentialing.md"
    marker = "## Batch 45 Expansion"
    text = path.read_text() if path.exists() else "# Education / Workforce / Credentialing / Student Services Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Student data and learning operations: Ed-Fi, CEDS, OneRoster, Classroom,
  Microsoft Graph Education, Canvas, Moodle, LTI, FERPA, and data-security
  packets.
- Learning analytics and standards: Caliper events, xAPI/LRS conformance,
  CASE competency alignment, curriculum resource accessibility, and CEDS
  metric mappings.
- Digital credentials: Open Badge issuance, CLR transcript packets, CTDL
  registry publication, credential graph validation, and issuer/learner release
  receipts.
- Admissions, advising, financial aid, and workforce: College Scorecard, IPEDS,
  O*NET, CareerOneStop, FAFSA aggregate trend context, application materials,
  advising, accommodations, and program/job fit packets.

Representative Batch 45 action IDs:

{action_ids}

Primary Batch 45 report:

```text
/home/username/code_projects/common-capability-actions/reports/education-workforce-credentialing-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 45 added education, workforce development, credentialing, admissions,
student services, and learning operations workflow actions. High-fit additions
include Ed-Fi roster gates, OneRoster reconciliation, LTI launch gates,
Classroom coursework publishing, Microsoft Graph assignment receipts, Canvas
gradebook sync, Moodle external service gates, FERPA review, student-data
security packets, CEDS mapping, Caliper and xAPI analytics validation, CASE
competency alignment, Open Badge issuance, CLR transcripts, CTDL registry
publishing, O*NET and CareerOneStop workforce matching, College Scorecard and
IPEDS admissions packets, accommodation review, advising, financial-aid, and
curriculum accessibility packets.

Strategic finding:

Teleon should treat education and workforce automation as learner-record,
credential, and outcome-advice governance. Stable CapabilityTasks should
preserve official source handles, learner and program scope, privacy/FERPA
basis, role/tenant authority, consent, credential proofs, framework versions,
data freshness, aggregate-data limitations, and reviewer decisions before
student-facing or externally shared mutation.

No packages were installed. No Ed-Fi, CEDS, 1EdTech, Google Classroom,
Microsoft Graph, Canvas, Moodle, NCES, College Scorecard, Student Privacy,
Credential Engine, O*NET, CareerOneStop, ADL, Federal Student Aid, LMS, SIS,
LRS, credential registry, admissions, financial-aid, cloud resource, paid API,
secret, browser, container, or production education/workforce system was used
by this batch.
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
        "Ed-Fi, CEDS, OneRoster, LTI, Classroom, Microsoft Graph Education, Canvas, and Moodle for student data, roster, LMS, classroom, and tool-integration workflows",
        "Student Privacy, Caliper, xAPI, and CASE for FERPA/privacy, analytics, learning record, and competency-alignment workflows",
        "Open Badges, CLR, and CTDL for digital credential, learner-record, and credential registry workflows",
        "College Scorecard, IPEDS, O*NET, CareerOneStop, and Federal Student Aid for admissions, workforce, advising, program-fit, and financial-aid context workflows",
    ]
    state["batch_45"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/education-workforce-credentialing-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_45"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 45 - Education, workforce development, credentialing, admissions, student services, and learning operations workflows"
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
- Added `catalog/education-workforce-credentialing-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/education-workforce-credentialing-worker-actions.md`.
- Added `use-cases/education-workforce-credentialing.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Student data workflows need roster, role, tenant, consent, FERPA/privacy,
  source-system, and audit receipts.
- Learning integrations need launch scopes, admin consent, permissions,
  pagination/throttling, token boundaries, and rollback evidence.
- Digital credentials and learner records need issuer authority, criteria,
  evidence, proofs, framework alignment, and release basis.
- Admissions, workforce, and financial-aid recommendations must preserve
  metric provenance, aggregate-data limits, update dates, and human review.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Ed-Fi, CEDS, 1EdTech, Google Classroom, Microsoft Graph, Canvas, Moodle,
  NCES, College Scorecard, Student Privacy, Credential Engine, O*NET,
  CareerOneStop, ADL, Federal Student Aid, LMS, SIS, LRS, credential registry,
  admissions system, financial-aid system, cloud resource, paid API, secret,
  browser, container, or production education/workforce system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 45" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 45

Completed education, workforce development, credentialing, admissions, student
services, and learning operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/education-workforce-credentialing-worker-actions.md
```

New high-fit education/workforce candidates:

- `education.edfi_student_roster_sync_gate`
- `education.oneroster_roster_gradebook_reconcile`
- `education.lti_tool_launch_registration_gate`
- `education.ferpa_directory_information_review_gate`
- `credentialing.open_badge_issuance_verification_gate`
- `credentialing.clr_transcript_packet`
- `studentservices.accommodation_request_review_packet`
- `workforce.onet_occupation_skill_match_packet`
- `admissions.college_scorecard_program_fit_packet`
- `learningops.curriculum_resource_accessibility_packet`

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
