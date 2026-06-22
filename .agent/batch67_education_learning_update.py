#!/usr/bin/env python3
"""Append Batch 67 education, learning operations, admissions, student support, credentialing, and academic administration actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:28:22Z"
BATCH = 67
SLICE = "education, learning operations, admissions, student support, credentialing, and academic administration workflows"
NEXT_SLICE = "public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows"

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
    ("canvas.courses", "Canvas LMS Courses API", "https://canvas.instructure.com/doc/api/courses.html", "Instructure Canvas", "Official Canvas context for courses, course settings, sections, term linkage, and course lifecycle operations."),
    ("canvas.assignments", "Canvas LMS Assignments API", "https://canvas.instructure.com/doc/api/assignments.html", "Instructure Canvas", "Official Canvas context for assignments, grading types, due dates, points, submission types, and publication state."),
    ("canvas.enrollments", "Canvas LMS Enrollments API", "https://canvas.instructure.com/doc/api/enrollments.html", "Instructure Canvas", "Official Canvas context for enrollments, enrollment roles, states, users, courses, and section membership."),
    ("canvas.submissions", "Canvas LMS Submissions API", "https://canvas.instructure.com/doc/api/submissions.html", "Instructure Canvas", "Official Canvas context for submissions, grades, attempts, late/missing state, comments, and gradebook-like operations."),
    ("canvas.outcomes", "Canvas LMS Outcomes API", "https://canvas.instructure.com/doc/api/outcomes.html", "Instructure Canvas", "Official Canvas context for outcomes, mastery paths, learning outcomes, alignments, and assessment reporting."),
    ("canvas.sis_imports", "Canvas LMS SIS Imports API", "https://canvas.instructure.com/doc/api/sis_imports.html", "Instructure Canvas", "Official Canvas context for SIS imports, batch mode, CSV import state, and SIS-to-LMS synchronization."),
    ("moodle.external_api", "Moodle External API", "https://moodledev.io/docs/apis/subsystems/external", "Moodle", "Official Moodle developer context for external functions, web services, parameters, return structures, and LMS integrations."),
    ("moodle.enrol", "Moodle Enrolment API", "https://moodledev.io/docs/apis/subsystems/enrol", "Moodle", "Official Moodle context for enrolment plugins, course enrolment lifecycle, users, roles, and enrolment methods."),
    ("moodle.gradebook", "Moodle Gradebook API", "https://moodledev.io/docs/apis/subsystems/grade", "Moodle", "Official Moodle context for grades, grade items, grade categories, and gradebook integration."),
    ("google.classroom.courses", "Google Classroom Courses API", "https://developers.google.com/classroom/reference/rest/v1/courses", "Google Classroom", "Official Google Classroom context for courses, course state, sections, owners, aliases, and academic course records."),
    ("google.classroom.coursework", "Google Classroom CourseWork API", "https://developers.google.com/classroom/reference/rest/v1/courses.courseWork", "Google Classroom", "Official Google Classroom context for assignments/coursework, materials, due dates, max points, states, and course work lifecycle."),
    ("google.classroom.submissions", "Google Classroom StudentSubmissions API", "https://developers.google.com/classroom/reference/rest/v1/courses.courseWork.studentSubmissions", "Google Classroom", "Official Google Classroom context for student submissions, grades, draft/assigned/turned-in states, and return/reclaim operations."),
    ("google.classroom.guardians", "Google Classroom Guardians API", "https://developers.google.com/classroom/reference/rest/v1/userProfiles.guardians", "Google Classroom", "Official Google Classroom context for guardian relationships, invitations, and student guardian communication boundaries."),
    ("microsoft.education_class", "Microsoft Graph educationClass Resource", "https://learn.microsoft.com/en-us/graph/api/resources/educationclass?view=graph-rest-1.0", "Microsoft Graph Education", "Official Microsoft Graph context for education classes, schools, sections, assignments, members, and class metadata."),
    ("microsoft.education_assignment", "Microsoft Graph educationAssignment Resource", "https://learn.microsoft.com/en-us/graph/api/resources/educationassignment?view=graph-rest-1.0", "Microsoft Graph Education", "Official Microsoft Graph context for assignments, due dates, rubrics, submissions, and class assignment workflows."),
    ("microsoft.education_submission", "Microsoft Graph educationSubmission Resource", "https://learn.microsoft.com/en-us/graph/api/resources/educationsubmission?view=graph-rest-1.0", "Microsoft Graph Education", "Official Microsoft Graph context for assignment submissions, submitted resources, outcomes, and grading status."),
    ("microsoft.education_user", "Microsoft Graph educationUser Resource", "https://learn.microsoft.com/en-us/graph/api/resources/educationuser?view=graph-rest-1.0", "Microsoft Graph Education", "Official Microsoft Graph context for students, teachers, identities, roles, schools, and education user data."),
    ("1edtech.oneroster", "1EdTech OneRoster", "https://www.imsglobal.org/activity/onerosterlis", "1EdTech", "Official 1EdTech context for roster exchange, users, courses, classes, enrollments, academic sessions, and gradebook/result data."),
    ("1edtech.lti", "1EdTech Learning Tools Interoperability", "https://www.imsglobal.org/activity/learning-tools-interoperability", "1EdTech", "Official 1EdTech context for LTI launches, tools, platforms, claims, security model, and learning tool interoperability."),
    ("1edtech.caliper", "1EdTech Caliper Analytics", "https://www.imsglobal.org/activity/caliper", "1EdTech", "Official 1EdTech context for learning analytics events, sensor API, metric profiles, and learner activity event exchange."),
    ("1edtech.open_badges", "1EdTech Open Badges 3.0", "https://www.imsglobal.org/spec/ob/v3p0/", "1EdTech", "Official Open Badges context for badge assertions, achievements, issuers, evidence, verification, and learner credentials."),
    ("w3c.verifiable_credentials", "W3C Verifiable Credentials Data Model 2.0", "https://www.w3.org/TR/vc-data-model-2.0/", "W3C", "Official W3C context for verifiable credential data model, issuers, holders, verifiers, proofs, status, and credential lifecycle."),
    ("edfi.api_guidelines", "Ed-Fi API Guidelines", "https://docs.ed-fi.org/reference/data-exchange/api-guidelines/", "Ed-Fi Alliance", "Official Ed-Fi context for education data exchange, API conventions, student information exchange, and school data interoperability."),
    ("clever.api_reference", "Clever API Reference", "https://dev.clever.com/reference/", "Clever", "Official Clever context for district/school/course/section/student/teacher data, rostering, and education app integrations."),
    ("ferpa.student_privacy", "FERPA Student Privacy", "https://studentprivacy.ed.gov/ferpa", "U.S. Department of Education", "Official FERPA context for student education records, privacy rights, consent, disclosure, and education data protection."),
    ("servicenow.student_experience", "ServiceNow Student Experience", "https://www.servicenow.com/docs/bundle/yokohama-student-experience/page/product/student-experience/concept/student-experience.html", "ServiceNow", "Official ServiceNow context for student experience, service requests, cases, student services, and academic administration workflows."),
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
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_education_learning_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_education_admissions_support_or_credential_action_to_human_review_before_student_record_or_credential_mutation")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "student_course_or_credential_scope_recorded", "privacy_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + student_course_application_or_credential_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_education_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_education_learning_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "mutate_student_record_grade_enrollment_or_credential_without_authoritative_source_and_approval",
                "disclose_student_education_record_without_ferpa_privacy_and_consent_review",
                "launch_tool_or_sync_learning_event_without_platform_security_and_privacy_receipts",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "student_course_application_or_credential_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "education.course_catalog_section_packet", "name": "Course Catalog Section Packet", "cat": "data_validation", "score": 49, "sources": ["canvas.courses", "google.classroom.courses", "microsoft.education_class", "1edtech.oneroster"], "one": "Normalize courses, sections, terms, instructors, meeting metadata, source IDs, capacity, publication state, and catalog owner review.", "problem": "Agents need course/section receipts before scheduling, enrollment, LMS shell creation, or catalog publication.", "receipts": ["course_ref", "section_ref", "term_ref", "owner_ref", "decision"], "forbidden": ["publish_or_sync_course_without_authoritative_catalog_and_term", "hide_duplicate_or_cancelled_section", "assign_wrong_instructor_or_capacity"]},
    {"id": "education.roster_sync_packet", "name": "Roster Sync Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["canvas.sis_imports", "canvas.enrollments", "1edtech.oneroster", "clever.api_reference"], "one": "Sync rosters with SIS batch, users, courses, sections, enrollment roles/states, deletes, term scope, and reconciliation receipt.", "problem": "Agents need roster receipts before mutating LMS, app, or classroom memberships.", "receipts": ["sync_ref", "student_count", "section_count", "enrollment_delta_count", "decision"], "forbidden": ["sync_roster_without_sis_authority_and_term_scope", "drop_students_from_wrong_section", "hide_failed_or_partial_import"]},
    {"id": "education.enrollment_status_packet", "name": "Enrollment Status Packet", "cat": "context_verification", "score": 49, "sources": ["canvas.enrollments", "moodle.enrol", "microsoft.education_user", "edfi.api_guidelines"], "one": "Verify enrollment state with student identity, role, course/section, start/end dates, status, holds, source authority, and audit receipt.", "problem": "Agents need enrollment receipts before granting access or reporting student participation.", "receipts": ["student_ref", "course_ref", "section_ref", "enrollment_status", "decision"], "forbidden": ["grant_or_remove_access_without_enrollment_source", "hide_hold_drop_or_waitlist_state", "merge_distinct_student_identities"]},
    {"id": "education.lms_course_shell_packet", "name": "LMS Course Shell Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["canvas.courses", "moodle.external_api", "google.classroom.courses"], "one": "Prepare LMS course shells with term, template, instructors, content copy source, visibility, tool links, roster readiness, and launch checklist.", "problem": "Agents need shell receipts before creating or publishing LMS course spaces.", "receipts": ["course_shell_ref", "template_ref", "roster_status", "visibility", "decision"], "forbidden": ["publish_shell_without_template_roster_and_instructor_review", "copy_wrong_course_content", "expose_course_before_visibility_policy"]},
    {"id": "education.assignment_publication_packet", "name": "Assignment Publication Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["canvas.assignments", "google.classroom.coursework", "microsoft.education_assignment"], "one": "Publish assignments with title, instructions, due dates, points, rubric/outcomes, submission type, accommodations, visibility, and instructor approval.", "problem": "Agents need assignment receipts before making coursework visible to learners.", "receipts": ["assignment_ref", "course_ref", "due_date", "points", "decision"], "forbidden": ["publish_assignment_without_due_date_points_and_instructor_review", "hide_accommodation_or_visibility_exception", "attach_wrong_rubric_or_outcome"]},
    {"id": "education.submission_gradebook_packet", "name": "Submission Gradebook Packet", "cat": "data_validation", "score": 50, "sources": ["canvas.submissions", "moodle.gradebook", "google.classroom.submissions", "microsoft.education_submission"], "one": "Validate submissions and gradebook updates with assignment, student, attempt, score, feedback, late/missing status, grader, timestamp, and audit.", "problem": "Agents need gradebook receipts before changing academic records.", "receipts": ["submission_ref", "student_ref", "assignment_ref", "grade_status", "decision"], "forbidden": ["change_grade_without_submission_grader_and_audit_receipt", "hide_late_missing_or_regrade_state", "publish_score_to_wrong_student"]},
    {"id": "education.grade_passback_packet", "name": "Grade Passback Packet", "cat": "context_verification", "score": 49, "sources": ["1edtech.oneroster", "canvas.submissions", "moodle.gradebook"], "one": "Reconcile grade passback with LMS assignment, SIS grade item, score scale, student identity, course section, status, and error report.", "problem": "Agents need passback receipts before syncing grades between LMS and SIS.", "receipts": ["grade_sync_ref", "student_ref", "assignment_ref", "sis_result_ref", "decision"], "forbidden": ["passback_grade_without_student_assignment_and_scale_mapping", "overwrite_newer_or_locked_grade", "hide_sync_error_or_partial_batch"]},
    {"id": "education.learning_outcome_alignment_packet", "name": "Learning Outcome Alignment Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["canvas.outcomes", "1edtech.caliper", "microsoft.education_assignment"], "one": "Map learning outcomes to courses, assignments, rubrics, assessment evidence, mastery thresholds, reporting groups, and review status.", "problem": "Agents need outcome receipts before reporting mastery or program assessment.", "receipts": ["outcome_ref", "course_ref", "assessment_count", "mastery_threshold", "decision"], "forbidden": ["claim_mastery_without_outcome_and_assessment_mapping", "hide_unassessed_or_unaligned_outcome", "change_threshold_without_academic_review"]},
    {"id": "education.lti_tool_launch_packet", "name": "LTI Tool Launch Packet", "cat": "security_compliance", "score": 50, "sources": ["1edtech.lti", "canvas.courses", "moodle.external_api"], "one": "Gate LTI launches with platform/tool, deployment, claims, roles, course context, user privacy, scopes, deep links, and security review.", "problem": "Agents need tool-launch receipts before enabling third-party learning tools.", "receipts": ["tool_ref", "deployment_ref", "course_ref", "scope_count", "decision"], "forbidden": ["enable_tool_without_platform_security_and_privacy_review", "share_excessive_claims_or_roles", "launch_tool_for_wrong_course_context"]},
    {"id": "education.caliper_learning_event_packet", "name": "Caliper Learning Event Packet", "cat": "data_ingestion", "score": 48, "sources": ["1edtech.caliper", "google.classroom.coursework", "canvas.submissions"], "one": "Ingest learning analytics events with actor, action, object, event time, course context, sensor/source, privacy handling, and validation status.", "problem": "Agents need learning-event receipts before analytics, intervention, or outcome reporting.", "receipts": ["learning_event_ref", "actor_ref", "event_type", "course_ref", "decision"], "forbidden": ["use_learning_event_without_schema_source_and_privacy_review", "identify_student_from_unapproved_analytics", "mix_events_across_course_or_term"]},
    {"id": "education.attendance_participation_packet", "name": "Attendance Participation Packet", "cat": "data_validation", "score": 48, "sources": ["google.classroom.submissions", "microsoft.education_submission", "1edtech.caliper"], "one": "Summarize attendance/participation signals with submissions, activity events, check-ins, absence codes, course policy, and advisor visibility.", "problem": "Agents need participation receipts before alerts, interventions, or attendance reporting.", "receipts": ["participation_ref", "student_ref", "course_ref", "signal_count", "decision"], "forbidden": ["trigger_attendance_action_without_policy_and_signal_receipts", "hide_excused_or_accommodation_context", "overstate_activity_as_attendance"]},
    {"id": "education.student_accommodation_packet", "name": "Student Accommodation Packet", "cat": "security_compliance", "score": 50, "sources": ["ferpa.student_privacy", "canvas.assignments", "google.classroom.coursework"], "one": "Apply accommodations with student, course, assignment/exam scope, accommodation type, effective dates, privacy boundary, instructor notice, and approver.", "problem": "Agents need accommodation receipts before modifying academic deadlines, access, or assessment conditions.", "receipts": ["accommodation_ref", "student_ref", "course_ref", "effective_window", "decision"], "forbidden": ["apply_or_disclose_accommodation_without_privacy_and_approval", "hide_expired_or_scope_limited_accommodation", "notify_unapproved_recipient"]},
    {"id": "education.academic_integrity_case_packet", "name": "Academic Integrity Case Packet", "cat": "human_approval_review", "score": 49, "sources": ["canvas.submissions", "microsoft.education_submission", "ferpa.student_privacy"], "one": "Assemble academic integrity cases with submission, evidence, policy, student/course context, privacy scope, faculty review, and outcome/appeal status.", "problem": "Agents need case receipts before escalating or recording academic misconduct decisions.", "receipts": ["case_ref", "submission_ref", "student_ref", "evidence_count", "decision"], "forbidden": ["accuse_or_sanction_without_evidence_policy_and_faculty_review", "share_case_without_privacy_scope", "hide_appeal_or outcome_state"]},
    {"id": "education.student_support_case_packet", "name": "Student Support Case Packet", "cat": "customer_support", "score": 48, "sources": ["servicenow.student_experience", "ferpa.student_privacy", "microsoft.education_user"], "one": "Route student support cases with student identity, issue type, privacy category, service owner, SLA, supporting records, and resolution criteria.", "problem": "Agents need support-case receipts before routing student services or academic admin work.", "receipts": ["case_ref", "student_ref", "issue_type", "owner_ref", "decision"], "forbidden": ["route_student_record_issue_without_privacy_and_owner_review", "expose_sensitive_education_record", "close_case_without_resolution_evidence"]},
    {"id": "education.advising_early_alert_packet", "name": "Advising Early Alert Packet", "cat": "notification_alerting", "score": 49, "sources": ["canvas.submissions", "1edtech.caliper", "servicenow.student_experience"], "one": "Generate advising alerts with academic signals, participation, missing work, risk threshold, support context, outreach policy, and advisor owner.", "problem": "Agents need early-alert receipts before contacting students or advisors.", "receipts": ["alert_ref", "student_ref", "signal_count", "advisor_ref", "decision"], "forbidden": ["send_student_risk_alert_without_signal_policy_and_privacy_review", "hide_accommodation_or_support_context", "notify_wrong_advisor_or_guardian"]},
    {"id": "education.degree_audit_progress_packet", "name": "Degree Audit Progress Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["edfi.api_guidelines", "canvas.outcomes", "ferpa.student_privacy"], "one": "Review degree/program progress with requirements, completed courses, transfer credits, GPA/standing caveats, exceptions, advisor notes, and audit date.", "problem": "Agents need audit receipts before advising graduation, registration, or completion decisions.", "receipts": ["audit_ref", "student_ref", "program_ref", "requirement_status", "decision"], "forbidden": ["declare_completion_without_requirement_and_exception_review", "hide_transfer_or_substitution_caveat", "share_degree_audit_without_privacy_scope"]},
    {"id": "admissions.application_intake_packet", "name": "Admissions Application Intake Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["servicenow.student_experience", "edfi.api_guidelines", "ferpa.student_privacy"], "one": "Intake admissions applications with applicant identity, program/term, checklist, residency/citizenship flags, fees, source documents, and privacy scope.", "problem": "Agents need application-intake receipts before routing review or requesting documents.", "receipts": ["application_ref", "applicant_ref", "program_ref", "checklist_status", "decision"], "forbidden": ["route_application_without_identity_program_term_and_checklist", "hide_missing_fee_or_document", "expose_applicant_record_without_privacy_scope"]},
    {"id": "admissions.document_checklist_packet", "name": "Admissions Document Checklist Packet", "cat": "data_validation", "score": 48, "sources": ["servicenow.student_experience", "ferpa.student_privacy", "edfi.api_guidelines"], "one": "Track required documents with applicant, program, document type, receipt status, authenticity review, deadline, exception, and reviewer decision.", "problem": "Agents need document checklist receipts before moving applications forward.", "receipts": ["checklist_ref", "application_ref", "document_count", "missing_count", "decision"], "forbidden": ["mark_application_complete_without_required_documents", "hide_unverified_or_expired_document", "skip_deadline_or_exception_review"]},
    {"id": "admissions.transcript_evaluation_packet", "name": "Transcript Evaluation Packet", "cat": "human_approval_review", "score": 49, "sources": ["edfi.api_guidelines", "ferpa.student_privacy", "servicenow.student_experience"], "one": "Evaluate transcripts with institution, coursework, grades/credits, authenticity, equivalency rules, evaluator, exceptions, and transfer-credit decision.", "problem": "Agents need transcript-evaluation receipts before awarding credit or making admissions decisions.", "receipts": ["transcript_ref", "applicant_ref", "institution_ref", "credit_decision_count", "decision"], "forbidden": ["award_transfer_credit_without_transcript_and_evaluator_review", "hide_unverified_institution_or_course", "convert_grades_without_rule_version"]},
    {"id": "admissions.decision_release_packet", "name": "Admissions Decision Release Packet", "cat": "human_approval_review", "score": 50, "sources": ["servicenow.student_experience", "ferpa.student_privacy"], "one": "Gate admissions decisions with application state, reviewer approvals, checklist completeness, program capacity, conditions, communication copy, and release authorization.", "problem": "Agents need decision-release receipts before notifying applicants.", "receipts": ["decision_ref", "application_ref", "reviewer_count", "release_status", "decision"], "forbidden": ["release_admissions_decision_without_reviewer_and_checklist_receipts", "send_wrong_decision_or_program", "hide_conditions_or_appeal_process"]},
    {"id": "admissions.offer_acceptance_enrollment_packet", "name": "Offer Acceptance Enrollment Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["servicenow.student_experience", "edfi.api_guidelines", "1edtech.oneroster"], "one": "Process offer acceptance with applicant, program/term, deposit/intent status, conditions, identity match, enrollment handoff, and onboarding checklist.", "problem": "Agents need acceptance receipts before creating student records or onboarding enrollments.", "receipts": ["offer_ref", "applicant_ref", "program_ref", "handoff_status", "decision"], "forbidden": ["create_student_record_without_acceptance_and_identity_match", "ignore_conditions_or_deposit_policy", "handoff_to_wrong_program_or_term"]},
    {"id": "credentialing.open_badge_issuance_packet", "name": "Open Badge Issuance Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["1edtech.open_badges", "canvas.outcomes"], "one": "Issue badges with achievement, issuer, recipient, evidence, criteria, expiration, verification method, revocation support, and approval.", "problem": "Agents need badge issuance receipts before awarding portable learner credentials.", "receipts": ["badge_ref", "recipient_ref", "achievement_ref", "evidence_count", "decision"], "forbidden": ["issue_badge_without_achievement_criteria_and_evidence", "identify_wrong_recipient", "omit_expiration_or_revocation_policy"]},
    {"id": "credentialing.verifiable_credential_packet", "name": "Verifiable Credential Packet", "cat": "security_compliance", "score": 49, "sources": ["w3c.verifiable_credentials", "1edtech.open_badges"], "one": "Prepare verifiable credentials with issuer, holder, claims, evidence, proof, status method, privacy disclosure, and verifier use case.", "problem": "Agents need credential receipts before issuing or verifying learner claims.", "receipts": ["credential_ref", "issuer_ref", "holder_ref", "proof_status", "decision"], "forbidden": ["issue_or_verify_credential_without_issuer_holder_proof_and_status", "overdisclose_claims_without_privacy_review", "trust_unverifiable_or_expired_credential"]},
    {"id": "credentialing.credential_revocation_packet", "name": "Credential Revocation Packet", "cat": "security_compliance", "score": 48, "sources": ["w3c.verifiable_credentials", "1edtech.open_badges"], "one": "Manage credential revocation with credential ID, issuer, holder notice, reason, status-list update, evidence, appeal/exception path, and approver.", "problem": "Agents need revocation receipts before invalidating learner credentials.", "receipts": ["credential_ref", "issuer_ref", "revocation_reason", "status_update", "decision"], "forbidden": ["revoke_credential_without_reason_evidence_and_issuer_approval", "hide_holder_notice_or_appeal_path", "fail_to_update_status_method"]},
    {"id": "education.ferpa_privacy_consent_packet", "name": "FERPA Privacy Consent Packet", "cat": "legal_ops", "score": 50, "sources": ["ferpa.student_privacy", "microsoft.education_user", "google.classroom.guardians"], "one": "Gate education-record disclosure with student, record type, recipient, purpose, consent/legal basis, guardian boundary, retention, and audit decision.", "problem": "Agents need privacy receipts before disclosing student education records.", "receipts": ["privacy_ref", "student_ref", "recipient_ref", "record_type", "decision"], "forbidden": ["disclose_student_record_without_ferpa_basis_or_consent", "notify_wrong_guardian_or_recipient", "hide_retention_or_disclosure_log"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "course, section, roster, enrollment, LMS shell, or SIS import changed without authoritative term/source, identity mapping, role/state reconciliation, privacy scope, and owner receipts", "url": URLS["canvas.sis_imports"], "reason": "Roster and enrollment mistakes can expose course access or remove learners from instruction.", "risk": "privacy", "safe_alternative": "Use course catalog, roster sync, enrollment status, and LMS course shell packets."},
    {"item": "assignment, submission, gradebook, grade passback, outcome, attendance, or learning-analytics action made without source records, grading policy, identity mapping, FERPA review, and academic owner approval", "url": URLS["canvas.submissions"], "reason": "Academic record mutations affect grades, progress, and student privacy.", "risk": "unsafe", "safe_alternative": "Use assignment publication, submission gradebook, grade passback, outcome alignment, Caliper event, and attendance packets."},
    {"item": "student accommodation, academic integrity case, advising alert, support case, or degree audit handled without privacy scope, evidence, authorized recipients, reviewer decision, and appeal/exception path", "url": URLS["ferpa.student_privacy"], "reason": "Student support and academic decisions often involve sensitive education records.", "risk": "privacy", "safe_alternative": "Use accommodation, integrity case, support case, advising alert, degree audit, and FERPA consent packets."},
    {"item": "admissions application, document checklist, transcript evaluation, decision release, or offer acceptance advanced without identity, program/term, checklist, evaluator/reviewer, conditions, and release authorization receipts", "url": URLS["servicenow.student_experience"], "reason": "Admissions automation can create incorrect offers, missed documents, or unfair decisions.", "risk": "unsafe", "safe_alternative": "Use application intake, document checklist, transcript evaluation, decision release, and offer acceptance packets."},
    {"item": "badge, verifiable credential, certificate, or revocation issued/trusted without issuer, holder, achievement criteria, evidence, proof/status, expiration, privacy, and appeal/revocation receipts", "url": URLS["w3c.verifiable_credentials"], "reason": "Credentials must remain verifiable, privacy-bounded, and revocable when appropriate.", "risk": "unsafe", "safe_alternative": "Use Open Badge issuance, verifiable credential, and credential revocation packets."},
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
    marker = "## Batch 67 - Education, learning operations, admissions, student support, credentialing, and academic administration workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Canvas, Moodle, Google Classroom, Microsoft Graph Education, 1EdTech OneRoster/LTI/Caliper/Open Badges, W3C Verifiable Credentials, Ed-Fi, Clever, FERPA, and ServiceNow Student Experience workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["education roster sync workflow", "LMS assignment gradebook workflow", "admissions decision release workflow", "student support case workflow", "credential issuance workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["roster sync validator endpoint", "grade passback endpoint", "FERPA disclosure gate endpoint", "admissions checklist endpoint", "credential issuance endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["SIS LMS reconciliation worker", "learning analytics event worker", "advising alert worker", "transcript evaluation worker", "credential status monitor worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["academic policy reviewer", "student support case summarizer", "admissions checklist reviewer", "transcript caveat writer", "credential evidence reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["roster sync MCP tool", "gradebook MCP tool", "FERPA consent MCP tool", "admissions review MCP tool", "credential verification MCP tool"])
    write_json(ROOT / "catalog" / "education-learning-patterns.json", {"schema": "common-capability-actions.education_learning_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "education-learning-worker-actions.md").write_text(f"""# Education, Learning Operations, Admissions, Student Support, Credentialing, And Academic Administration Worker Actions

Batch completed: `{NOW}`

This slice adds course catalog/sections, roster sync, enrollment status, LMS
course shells, assignment publication, submissions/gradebook, grade passback,
learning outcomes, LTI launch, Caliper learning events, attendance and
participation, accommodations, academic integrity cases, student support,
advising alerts, degree audits, admissions intake/checklists/transcript
evaluation/decision release/offer acceptance, Open Badge issuance, verifiable
credentials, credential revocation, and FERPA privacy consent.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Education automation needs authoritative SIS/LMS/course/section identity,
  enrollment state, role mapping, term scope, and reconciliation receipts.
- Gradebook, advising, support, accommodations, and integrity workflows are
  privacy-sensitive education-record workflows that need FERPA-aware gating.
- Admissions decisions and transcript evaluations need checklist,
  evaluator/reviewer, program/term, conditions, and release receipts.
- Credentials need issuer, holder, achievement criteria, evidence, proof,
  status, revocation, and privacy receipts.

## Honest Gaps

- No package was installed and no Canvas, Moodle, Google Classroom, Microsoft
  Graph Education, 1EdTech, W3C, Ed-Fi, Clever, FERPA service, ServiceNow,
  cloud resource, paid API, secret, browser, container, or production education
  system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local education integration is configured or
  healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "education-learning.md"
    marker = "## Batch 67 Expansion"
    text = path.read_text() if path.exists() else "# Education / Learning Operations / Admissions / Student Support / Credentialing Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Learning operations: course catalog, roster sync, enrollment, LMS course
  shells, assignment publication, submissions, gradebook, passback, outcomes,
  LTI, and learning analytics events.
- Student support and academic administration: accommodations, academic
  integrity, support cases, advising alerts, FERPA consent, degree audits, and
  attendance/participation.
- Admissions: application intake, document checklists, transcript evaluation,
  decision release, offer acceptance, and enrollment handoff.
- Credentialing: Open Badge issuance, verifiable credentials, credential
  revocation, evidence, verification, and privacy boundaries.

Representative Batch 67 action IDs:

{action_ids}

Primary Batch 67 report:

```text
/home/username/code_projects/common-capability-actions/reports/education-learning-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 67 added education, learning operations, admissions, student support,
credentialing, and academic administration workflow actions. High-fit
additions include course catalog/sections, roster sync, enrollment state, LMS
course shells, assignment publication, submissions/gradebook, grade passback,
outcome alignment, LTI launches, Caliper events, attendance/participation,
accommodations, academic integrity, student support, advising alerts, degree
audits, admissions intake/checklists/transcript evaluation/decision
release/offer acceptance, Open Badge issuance, verifiable credentials,
credential revocation, and FERPA privacy consent.

Strategic finding:

Teleon should treat education automation as governed learner-record and
credentialing work. Agents need SIS/LMS source authority, term scope, identity
mapping, grading policy, academic approval, admissions review, credential
evidence, privacy/FERPA consent, and disclosure receipts before changing or
sharing student, academic, or credential records.

No packages were installed. No Canvas, Moodle, Google Classroom, Microsoft
Graph Education, 1EdTech, W3C, Ed-Fi, Clever, FERPA service, ServiceNow, cloud
resource, paid API, secret, browser, container, or production education system
was used by this batch.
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
        "Canvas, Moodle, Google Classroom, Microsoft Graph Education, 1EdTech, W3C, Ed-Fi, Clever, FERPA, and ServiceNow docs for education, student support, admissions, and credential workflows",
        "Learning operations workflows covering course catalog, sections, roster sync, enrollment, LMS shells, assignments, gradebook, passback, outcomes, LTI, and Caliper learning events",
        "Student lifecycle workflows covering support cases, advising alerts, accommodations, academic integrity, degree audits, admissions, transcript evaluation, decisions, offer acceptance, badges, verifiable credentials, and FERPA privacy consent",
    ]
    state["batch_67"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/education-learning-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_67"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 67 - Education, learning operations, admissions, student support, credentialing, and academic administration workflows"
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
- Added `catalog/education-learning-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/education-learning-worker-actions.md`.
- Added `use-cases/education-learning.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- SIS/LMS/course automation needs authoritative source, term, identity,
  enrollment role/state, reconciliation, and privacy receipts.
- Gradebook, advising, accommodations, integrity, and support workflows need
  FERPA-aware evidence and authorized recipient review.
- Admissions workflows need identity, program/term, checklist, evaluator,
  reviewer, conditions, and release authorization.
- Credentials need issuer, holder, evidence, proof/status, expiration,
  revocation, and privacy receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No LMS, SIS, admissions, credentialing, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 67" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 67

Completed education, learning operations, admissions, student support,
credentialing, and academic administration workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/education-learning-worker-actions.md
```

New high-fit education candidates:

- `education.roster_sync_packet`
- `education.submission_gradebook_packet`
- `education.grade_passback_packet`
- `education.lti_tool_launch_packet`
- `education.student_accommodation_packet`
- `education.academic_integrity_case_packet`
- `admissions.decision_release_packet`
- `credentialing.open_badge_issuance_packet`
- `credentialing.verifiable_credential_packet`
- `education.ferpa_privacy_consent_packet`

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
