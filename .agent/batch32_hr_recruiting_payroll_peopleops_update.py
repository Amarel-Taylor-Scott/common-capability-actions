#!/usr/bin/env python3
"""Append Batch 32 HR, recruiting, payroll, workforce, learning, and people-ops actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:08:44Z"
BATCH = 32
SLICE = "HR, recruiting, payroll, workforce, learning, and people-ops worker actions"
NEXT_SLICE = "legal, contracts, procurement-adjacent operations, corporate governance, and board-ops worker actions"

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
    ("greenhouse.harvest", "Greenhouse Harvest API", "https://developers.greenhouse.io/harvest.html", "Greenhouse", "ATS API reference covering candidates, applications, jobs, approvals, interviews, scorecards, offers, users, permissions, and webhooks."),
    ("greenhouse.harvest_v3", "Greenhouse Harvest v3", "https://harvestdocs.greenhouse.io/", "Greenhouse", "Current Greenhouse Harvest API documentation landing page."),
    ("lever.api", "Lever API Documentation", "https://hire.lever.co/developer/documentation", "Lever", "ATS API documentation covering opportunities, postings, applications, interviews, feedback, offers, requisitions, users, and webhooks."),
    ("ashby.api", "Ashby API Introduction", "https://developers.ashbyhq.com/reference/introduction", "Ashby", "Ashby recruiting API reference entry point."),
    ("bamboohr.reference", "BambooHR API Reference", "https://documentation.bamboohr.com/reference", "BambooHR", "BambooHR API reference for HRIS-style employee and people operations integrations."),
    ("gusto.embedded_payroll", "Gusto Embedded Payroll API", "https://docs.gusto.com/embedded-payroll/docs/introduction", "Gusto", "Embedded payroll API documentation for payroll and employee workflows."),
    ("scim.core_schema", "SCIM Core Schema RFC 7643", "https://www.rfc-editor.org/rfc/rfc7643", "IETF", "System for Cross-domain Identity Management core schema."),
    ("scim.protocol", "SCIM Protocol RFC 7644", "https://www.rfc-editor.org/rfc/rfc7644", "IETF", "System for Cross-domain Identity Management protocol."),
    ("microsoft.graph.user", "Microsoft Graph User Resource", "https://learn.microsoft.com/en-us/graph/api/resources/user?view=graph-rest-1.0", "Microsoft Learn", "Microsoft Graph user resource documentation."),
    ("okta.user_lifecycle", "Okta User Lifecycle API", "https://developer.okta.com/docs/api/openapi/okta-management/management/tags/userlifecycle", "Okta", "Okta user lifecycle API documentation."),
    ("google.calendar.events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google", "Calendar events API reference for scheduling workflows."),
    ("canvas.api", "Canvas LMS REST API", "https://canvas.instructure.com/doc/api/", "Instructure", "Canvas LMS API documentation entry point."),
    ("microsoft.graph.education", "Microsoft Graph Education APIs", "https://learn.microsoft.com/en-us/graph/api/resources/education-overview?view=graph-rest-1.0", "Microsoft Learn", "Microsoft Graph education API overview."),
    ("irs.form_w4", "IRS Form W-4", "https://www.irs.gov/forms-pubs/about-form-w-4", "IRS", "Official Form W-4 page for employee withholding certificate context."),
    ("uscis.form_i9", "USCIS Form I-9", "https://www.uscis.gov/i-9", "USCIS", "Official Form I-9 employment eligibility verification landing page."),
    ("dol.flsa", "DOL Fair Labor Standards Act", "https://www.dol.gov/agencies/whd/flsa", "U.S. Department of Labor", "Official FLSA wage and hour information."),
    ("dol.fmla", "DOL Family and Medical Leave Act", "https://www.dol.gov/agencies/whd/fmla", "U.S. Department of Labor", "Official FMLA information."),
    ("github.org_members", "GitHub Organization Members API", "https://docs.github.com/en/rest/orgs/members", "GitHub Docs", "Organization member API reference useful for access offboarding receipts."),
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


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["subject_hash", "source_count", "decision"]))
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_people_ops_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_employee_impacting_or_low_confidence_action_to_human_review")),
        "success_criteria": list(spec.get("success", [f"{receipts[0]}_recorded", "source_handles_recorded", "decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + subject_hash + policy_version + effective_date")),
        "retry_strategy": "retry_read_only_or_draft_step_with_same_scope_policy_and_effective_date",
        "dlq_strategy": "dead_letter_policy_blocked_unverifiable_or_employee_impacting_action_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["mutate_employee_or_candidate_record_without_approval", "expose_sensitive_people_data", "ignore_policy_or_compliance_boundary"])),
        },
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "recruiting.job_requisition_approval_gate", "name": "Job Requisition Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["greenhouse.harvest", "lever.api"], "one": "Gate job requisitions by headcount plan, role, department, location, budget, hiring manager, approvers, opening count, and compensation band.", "problem": "Agents need approval evidence before creating or changing hiring demand.", "receipts": ["requisition_hash", "department", "opening_count", "budget_status", "decision"], "forbidden": ["open_requisition_without_headcount_approval", "hide_compensation_or_location_change", "skip_approver_chain"], "runtimes": ["durable_workflow", "queue_worker", "cloud_function", "human_review"]},
    {"id": "recruiting.job_posting_publish_check", "name": "Job Posting Publish Check", "cat": "human_approval_review", "score": 48, "sources": ["greenhouse.harvest", "lever.api", "ashby.api"], "one": "Review job posting title, location, employment type, pay transparency, description, application questions, accessibility, approval, and publish status.", "problem": "Agents need a controlled publish packet before posting public hiring content.", "receipts": ["posting_hash", "job_ref", "location", "pay_band_status", "decision"], "forbidden": ["publish_unapproved_job_post", "omit_required_pay_transparency_context", "change_application_questions_without_review"]},
    {"id": "recruiting.candidate_intake_dedupe_receipt", "name": "Candidate Intake Dedupe Receipt", "cat": "data_ingestion", "score": 49, "sources": ["greenhouse.harvest", "lever.api"], "one": "Ingest candidate or applicant records with source, job, contact handles, resume hash, duplicate candidates, conflict fields, and routing decision.", "problem": "Agents need dedupe receipts before creating candidate records or contacting applicants.", "receipts": ["candidate_hash", "job_ref", "source", "duplicate_count", "decision"], "forbidden": ["create_duplicate_candidate_without_review", "store_raw_resume_without_scope", "ignore_candidate_privacy_request"], "runtimes": ["queue_worker", "cloud_function", "local_function", "human_review"]},
    {"id": "recruiting.resume_attachment_ingest_redaction", "name": "Resume Attachment Ingest Redaction", "cat": "document_decomposition", "score": 48, "sources": ["greenhouse.harvest", "lever.api"], "one": "Ingest resume or cover-letter attachments with document hash, temporary URL handling, extraction status, redaction status, retention class, and source receipt.", "problem": "Agents need resume content as scoped evidence, not uncontrolled personal documents in context.", "receipts": ["candidate_hash", "document_hash", "document_type", "redaction_status", "retention_class"], "forbidden": ["copy_resume_without_retention_scope", "include_unredacted_sensitive_fields_in_prompt", "reuse_document_outside_hiring_context"]},
    {"id": "recruiting.interview_panel_schedule_packet", "name": "Interview Panel Schedule Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["greenhouse.harvest", "lever.api", "google.calendar.events"], "one": "Prepare interview scheduling packets with candidate, application, panelists, availability, stage, calendar event handles, timezone, room/video link, and conflicts.", "problem": "Agents need scheduling receipts before creating or changing interview events.", "receipts": ["candidate_hash", "application_ref", "panelist_count", "event_count", "conflict_count"], "forbidden": ["schedule_interview_without_panel_policy", "expose_private_calendar_details", "ignore_timezone_or_conflict"]},
    {"id": "recruiting.scorecard_feedback_completeness_gate", "name": "Scorecard Feedback Completeness Gate", "cat": "data_validation", "score": 49, "sources": ["greenhouse.harvest", "lever.api"], "one": "Check interview scorecard completion by stage, competency, interviewer, due date, missing fields, late feedback, and hiring-decision readiness.", "problem": "Agents need structured feedback evidence before advancing, rejecting, or summarizing candidates.", "receipts": ["application_ref", "stage", "scorecard_count", "missing_count", "decision"], "forbidden": ["advance_candidate_without_required_feedback", "invent_interviewer_feedback", "hide_missing_scorecard"]},
    {"id": "recruiting.offer_approval_compensation_packet", "name": "Offer Approval Compensation Packet", "cat": "human_approval_review", "score": 50, "sources": ["greenhouse.harvest", "lever.api", "bamboohr.reference"], "one": "Prepare offer approval evidence with role, level, location, salary, bonus, equity, start date, approvers, budget, exceptions, and legal route.", "problem": "Agents must not generate or send offers without compensation and approval evidence.", "receipts": ["candidate_hash", "offer_hash", "comp_band_status", "exception_count", "decision"], "forbidden": ["send_offer_without_approval", "ignore_compensation_band_exception", "include_unapproved_terms"], "runtimes": ["durable_workflow", "queue_worker", "human_review", "cloud_function"]},
    {"id": "recruiting.candidate_disposition_reason_review", "name": "Candidate Disposition Reason Review", "cat": "security_compliance", "score": 48, "sources": ["greenhouse.harvest", "lever.api"], "one": "Review candidate rejection or archive decisions with stage, reason, evidence, communication template, adverse-impact flags, privacy constraints, and reviewer decision.", "problem": "Agents need fair, auditable candidate disposition receipts before rejection messages or compliance reports.", "receipts": ["candidate_hash", "application_ref", "stage", "reason_code", "decision"], "forbidden": ["reject_candidate_without_reason_code", "invent_disposition_evidence", "send_sensitive_or_unapproved_rejection_message"]},
    {"id": "recruiting.eeo_demographic_anonymized_report", "name": "EEO Demographic Anonymized Report", "cat": "security_compliance", "score": 48, "sources": ["greenhouse.harvest", "lever.api"], "one": "Generate anonymized recruiting demographics reports with cohort size thresholds, job, stage, protected-field isolation, aggregation policy, and suppression receipts.", "problem": "Agents need privacy-preserving recruiting analytics instead of raw demographic data exposure.", "receipts": ["cohort_hash", "job_ref", "minimum_cell_size", "suppressed_count", "report_hash"], "forbidden": ["expose_raw_demographic_response", "publish_small_cell_demographics", "join_demographics_to_named_candidate_context"]},
    {"id": "hris.employee_profile_change_review", "name": "Employee Profile Change Review", "cat": "hr_payroll", "score": 49, "sources": ["bamboohr.reference", "microsoft.graph.user"], "one": "Review employee profile changes for name, manager, department, location, job title, employment status, effective date, source system, and approval.", "problem": "Agents need profile-change receipts before propagating HRIS updates across systems.", "receipts": ["employee_hash", "changed_field_count", "effective_date", "source_system", "decision"], "forbidden": ["change_employee_record_without_authority", "hide_effective_date", "sync_sensitive_field_without_scope"]},
    {"id": "hris.worker_identity_scim_provisioning_receipt", "name": "Worker Identity SCIM Provisioning Receipt", "cat": "security_compliance", "score": 50, "sources": ["scim.core_schema", "scim.protocol", "microsoft.graph.user"], "one": "Provision or deprovision worker identities with SCIM user schema, external ID, groups, active state, entitlements, version, and receipt fields.", "problem": "Agents need identity lifecycle receipts instead of directly changing application access.", "receipts": ["employee_hash", "external_id", "active_state", "group_count", "decision"], "forbidden": ["provision_without_hr_source", "deprovision_without_effective_date_or_approval", "log_raw_credentials"], "runtimes": ["queue_worker", "cloud_function", "durable_workflow", "human_review"]},
    {"id": "hris.employee_onboarding_task_packet", "name": "Employee Onboarding Task Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["bamboohr.reference", "scim.protocol", "okta.user_lifecycle"], "one": "Create onboarding task packets with HR profile, start date, manager, equipment, access groups, forms, payroll readiness, training, and owner receipts.", "problem": "Agents need a stable onboarding contract instead of ad hoc account, payroll, and equipment setup.", "receipts": ["employee_hash", "start_date", "task_count", "owner_gap_count", "status"], "forbidden": ["grant_access_before_start_policy", "skip_required_form_or_training", "expose_sensitive_onboarding_documents"]},
    {"id": "hris.employment_eligibility_i9_packet", "name": "Employment Eligibility I-9 Packet", "cat": "security_compliance", "score": 48, "sources": ["uscis.form_i9", "bamboohr.reference"], "one": "Prepare employment eligibility verification packets with I-9 form status, section owner, document review status, due date, reverify date, retention class, and reviewer decision.", "problem": "Agents need I-9 readiness evidence without handling raw identity documents in prompt context.", "receipts": ["employee_hash", "form_i9_status", "due_date", "reverify_date", "decision"], "forbidden": ["store_raw_identity_document_in_agent_context", "mark_i9_complete_without_review", "ignore_reverification_or_retention_date"]},
    {"id": "hris.employee_offboarding_access_revoke_packet", "name": "Employee Offboarding Access Revoke Packet", "cat": "security_compliance", "score": 50, "sources": ["bamboohr.reference", "scim.protocol", "okta.user_lifecycle", "github.org_members"], "one": "Prepare offboarding evidence with termination date, HR status, app access, org memberships, tokens, handoff owners, equipment, holds, and revoke decision.", "problem": "Agents need access-revocation receipts before or after employee separation.", "receipts": ["employee_hash", "termination_date", "access_target_count", "revoked_count", "decision"], "forbidden": ["revoke_access_without_hr_status_or_approval", "miss_privileged_membership", "delete_data_without_hold_review"], "runtimes": ["durable_workflow", "queue_worker", "cloud_function", "human_review"]},
    {"id": "hris.org_chart_manager_change_receipt", "name": "Org Chart Manager Change Receipt", "cat": "context_verification", "score": 48, "sources": ["bamboohr.reference", "microsoft.graph.user"], "one": "Snapshot manager, department, role, dotted-line, cost center, effective date, downstream approvals, and org-chart impact before manager changes.", "problem": "Agents need org-context receipts before routing approvals or changing ownership.", "receipts": ["employee_hash", "old_manager_hash", "new_manager_hash", "effective_date", "impact_count"], "forbidden": ["change_manager_without_effective_date", "ignore_approval_route_impact", "publish_stale_org_chart"]},
    {"id": "payroll.employee_withholding_form_review", "name": "Employee Withholding Form Review", "cat": "hr_payroll", "score": 49, "sources": ["irs.form_w4", "gusto.embedded_payroll"], "one": "Review employee withholding form status with jurisdiction, form version, effective date, missing fields, payroll-blocking exceptions, and reviewer decision.", "problem": "Agents need payroll readiness evidence without exposing raw tax details.", "receipts": ["employee_hash", "form_type", "form_version", "effective_date", "decision"], "forbidden": ["store_raw_tax_identifier_in_agent_context", "run_payroll_with_missing_withholding_form", "invent_withholding_value"]},
    {"id": "payroll.payroll_run_preflight_register", "name": "Payroll Run Preflight Register", "cat": "hr_payroll", "score": 50, "sources": ["gusto.embedded_payroll", "irs.form_w4", "dol.flsa"], "one": "Preflight payroll runs with pay period, employee roster, hours, salary, deductions, taxes, reimbursements, terminations, approvals, and exception totals.", "problem": "Agents must not execute or summarize payroll without register evidence and approval gates.", "receipts": ["pay_period", "employee_count", "gross_total", "exception_count", "decision"], "forbidden": ["run_payroll_without_approval", "ignore_terminated_or_new_hire_state", "expose_raw_bank_or_tax_data"], "runtimes": ["durable_workflow", "queue_worker", "human_review", "local_function"]},
    {"id": "payroll.timecard_overtime_exception_review", "name": "Timecard Overtime Exception Review", "cat": "hr_payroll", "score": 49, "sources": ["gusto.embedded_payroll", "dol.flsa"], "one": "Review timecards with hours, overtime, break exceptions, job/location codes, manager approval, FLSA flags, and payroll-blocking status.", "problem": "Agents need timekeeping evidence before payroll or compliance summaries.", "receipts": ["employee_hash", "pay_period", "regular_hours", "overtime_hours", "decision"], "forbidden": ["approve_timecard_without_manager_policy", "ignore_overtime_or_break_exception", "alter_hours_without_audit"]},
    {"id": "workforce.time_off_leave_balance_reconcile", "name": "Time Off Leave Balance Reconcile", "cat": "hr_payroll", "score": 48, "sources": ["bamboohr.reference", "gusto.embedded_payroll"], "one": "Reconcile PTO, sick leave, holiday, carryover, accrual, usage, pending requests, payroll export, and balance discrepancy receipts.", "problem": "Agents need leave balance truth before approving time off or payroll adjustments.", "receipts": ["employee_hash", "leave_type", "balance", "pending_hours", "decision"], "forbidden": ["approve_leave_with_negative_or_stale_balance", "ignore_accrual_policy", "hide_payroll_export_conflict"]},
    {"id": "workforce.fmla_leave_eligibility_packet", "name": "FMLA Leave Eligibility Packet", "cat": "security_compliance", "score": 48, "sources": ["dol.fmla", "bamboohr.reference"], "one": "Prepare FMLA leave eligibility evidence with employment dates, hours, worksite, leave reason class, notices, certification status, and reviewer decision.", "problem": "Agents need compliance-sensitive leave packets instead of making legal eligibility conclusions from memory.", "receipts": ["employee_hash", "leave_request_hash", "eligibility_fields_present", "notice_status", "decision"], "forbidden": ["make_final_legal_leave_decision_without_review", "expose_medical_detail_without_scope", "ignore_notice_or_certification_status"]},
    {"id": "benefits.enrollment_change_life_event_review", "name": "Benefits Enrollment Life Event Review", "cat": "hr_payroll", "score": 47, "sources": ["bamboohr.reference", "gusto.embedded_payroll"], "one": "Review benefits enrollment changes with life event, effective date, dependent handles, plan, eligibility window, payroll deduction impact, and approval status.", "problem": "Agents need benefits-change evidence before enrollment or payroll deduction updates.", "receipts": ["employee_hash", "life_event_type", "effective_date", "plan_ref", "decision"], "forbidden": ["change_benefits_without_eligibility_window", "expose_dependent_sensitive_data", "update_deductions_without_approval"]},
    {"id": "compensation.salary_change_approval_packet", "name": "Salary Change Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["bamboohr.reference", "gusto.embedded_payroll"], "one": "Prepare salary, hourly rate, bonus, promotion, location, level, effective date, budget, comp-band, payroll-impact, and approver evidence.", "problem": "Agents must not alter compensation without controlled approval and payroll receipts.", "receipts": ["employee_hash", "old_comp_hash", "new_comp_hash", "effective_date", "decision"], "forbidden": ["change_compensation_without_approval", "hide_budget_or_band_exception", "sync_payroll_before_effective_date"]},
    {"id": "performance.review_cycle_completeness_snapshot", "name": "Performance Review Cycle Completeness Snapshot", "cat": "hr_payroll", "score": 47, "sources": ["bamboohr.reference", "microsoft.graph.user"], "one": "Snapshot performance review cycle completion by employee, manager, peer feedback, calibration state, missing reviews, due dates, and visibility policy.", "problem": "Agents need review readiness evidence before summaries, reminders, or calibration packets.", "receipts": ["cycle_ref", "employee_count", "manager_review_missing", "peer_feedback_missing", "status"], "forbidden": ["summarize_private_feedback_without_scope", "publish_review_status_without_policy", "invent_performance_feedback"]},
    {"id": "learning.training_assignment_completion_receipt", "name": "Training Assignment Completion Receipt", "cat": "hr_payroll", "score": 47, "sources": ["canvas.api", "microsoft.graph.education"], "one": "Track training assignments with course, learner, due date, enrollment, completion, score/pass state, source system, and reminder decision.", "problem": "Agents need LMS receipts before claiming required training is complete.", "receipts": ["learner_hash", "course_ref", "due_date", "completion_status", "decision"], "forbidden": ["mark_training_complete_without_lms_source", "expose_assessment_content_without_scope", "ignore_due_date_policy"]},
    {"id": "learning.compliance_training_due_escalation", "name": "Compliance Training Due Escalation", "cat": "security_compliance", "score": 48, "sources": ["canvas.api", "microsoft.graph.education"], "one": "Escalate overdue compliance training with learner, manager, course, due date, risk class, reminder history, exception state, and escalation receipt.", "problem": "Agents need bounded escalation evidence before notifying managers or compliance owners.", "receipts": ["learner_hash", "course_ref", "due_date", "days_overdue", "decision"], "forbidden": ["notify_manager_without_policy", "ignore_completion_exception", "expose_sensitive_assessment_details"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "candidate, offer, requisition, or job-posting action executed without approval, source record, disposition reason, and audit receipt", "url": URLS["greenhouse.harvest"], "reason": "Recruiting actions affect applicants, compliance, public postings, budgets, and hiring decisions.", "risk": "privacy", "safe_alternative": "Use requisition, posting, candidate dedupe, scorecard, offer, and disposition review packets."},
    {"item": "employee profile, manager, employment status, compensation, payroll, benefits, or leave mutation executed without effective date, approval, source lineage, and payroll/access impact review", "url": URLS["bamboohr.reference"], "reason": "People record changes can affect pay, benefits, access, org routing, and legal obligations.", "risk": "destructive", "safe_alternative": "Use HRIS profile, org-chart, compensation, payroll, benefits, leave, and timecard review gates."},
    {"item": "identity provisioning or offboarding performed without authoritative HR status, effective date, app inventory, privileged-access checks, legal hold review, and revoke receipt", "url": URLS["scim.protocol"], "reason": "Access lifecycle actions can lock out workers, leave stale privileged access, or delete retained data.", "risk": "unsafe", "safe_alternative": "Use SCIM provisioning receipts and offboarding access revoke packets with app/member evidence."},
    {"item": "raw resumes, demographic data, tax forms, medical leave details, dependent information, or performance feedback exposed to agent prompts without scope, minimization, redaction, and retention policy", "url": URLS["lever.api"], "reason": "HR and recruiting data contains sensitive personal, protected, tax, medical, and employment information.", "risk": "privacy", "safe_alternative": "Use redacted attachment ingestion, anonymized demographic reports, tax-form status receipts, and scoped review packets."},
    {"item": "payroll run, timecard approval, overtime classification, withholding conclusion, or FMLA/legal eligibility decision made from model memory without official source, source record, and human review", "url": URLS["dol.flsa"], "reason": "Payroll and leave decisions are compliance-sensitive and jurisdictional.", "risk": "unsafe", "safe_alternative": "Use payroll preflight, timecard exception, withholding review, FMLA packet, and reviewer receipts."},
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
    marker = "## Batch 32 - HR, recruiting, payroll, workforce, learning, and people-ops"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for ATS, HRIS, payroll, SCIM provisioning, calendar scheduling, LMS, tax-withholding, labor, leave, and offboarding worker actions.\n\n{rows}\n")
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
    patterns = [str(a["display_name"]) for a in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["recruiting approval workflow", "employee onboarding workflow", "employee offboarding workflow", "payroll preflight workflow", "training compliance workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["candidate intake webhook endpoint", "HRIS profile change endpoint", "SCIM provisioning endpoint", "timecard exception endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["payroll register preflight worker", "leave balance reconciliation worker", "training due escalation worker", "ATS scorecard completeness worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["candidate evidence summary", "offer exception summary", "payroll exception explanation", "leave eligibility evidence summary", "training compliance summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["ATS evidence MCP tool", "HRIS change-review MCP tool", "payroll preflight MCP tool", "SCIM lifecycle MCP tool", "LMS completion MCP tool"])
    write_json(ROOT / "catalog" / "hr-recruiting-payroll-peopleops-patterns.json", {"schema": "common-capability-actions.hr_recruiting_payroll_peopleops_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "hr-recruiting-payroll-peopleops-worker-actions.md").write_text(f"""# HR, Recruiting, Payroll, Workforce, Learning, And People-Ops Worker Actions

Batch completed: `{NOW}`

This slice adds people-operations capabilities around ATS workflows, candidate
privacy, requisitions, interview scheduling, offer approvals, HRIS changes,
onboarding/offboarding, SCIM provisioning, payroll preflight, timecards, leave,
benefits, compensation, performance reviews, and learning compliance.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- People-impacting automation should default to source-backed review packets
  before candidate, employee, compensation, payroll, leave, benefits, or access
  state changes.
- HR systems create a natural chain of CapabilityTasks: requisition, posting,
  candidate intake, interviews, scorecards, offer, onboarding, identity
  provisioning, payroll readiness, training, and offboarding.
- SCIM and user lifecycle APIs are a key runtime boundary between HRIS truth and
  downstream application access.
- Payroll, withholding, FLSA, FMLA, I-9, demographic, resume, benefits, and
  performance data need minimization, redaction, retention, and human review.

## Honest Gaps

- No package was installed and no ATS, HRIS, payroll, identity provider, LMS,
  calendar, government service, cloud resource, paid API, secret, browser,
  container, or production people data was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local HR, recruiting, payroll, identity,
  learning, or workforce integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "hr-payroll.md"
    marker = "## Batch 32 Expansion"
    text = path.read_text() if path.exists() else "# HR / Payroll Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Recruiting: requisition approval, job posting checks, candidate intake dedupe,
  resume redaction, interview scheduling, scorecard completeness, offer
  approval, disposition review, and anonymized EEO reporting.
- HRIS and identity: employee profile changes, SCIM provisioning, onboarding,
  offboarding, org-chart manager changes, and app access revocation.
- Payroll and workforce: withholding form review, payroll run preflight,
  timecard/overtime exceptions, leave balance reconciliation, FMLA packets,
  benefits life-event review, compensation approvals, and review-cycle status.
- Learning: training assignment receipts and compliance-training escalations.

Primary Batch 32 report:

```text
/home/username/code_projects/common-capability-actions/reports/hr-recruiting-payroll-peopleops-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 32 added HR, recruiting, payroll, workforce, learning, and people-ops
actions. High-fit additions include requisition approval gates, candidate
dedupe, scorecard completeness, offer approval packets, employee profile change
review, SCIM provisioning receipts, onboarding/offboarding packets, payroll run
preflight registers, timecard overtime review, FMLA leave packets, compensation
approval packets, and compliance-training escalation receipts.

Strategic finding:

Teleon should treat people operations as source-backed, review-first capability
governance. A stable CapabilityTask can use different ATS, HRIS, payroll, LMS,
identity, and calendar systems only when personal-data minimization, consent or
authority, effective dates, approvals, retention, access impact, and compliance
evidence are preserved.

No packages were installed. No ATS, HRIS, payroll, identity provider, LMS,
calendar, government service, cloud resource, paid API, secret, browser,
container, or production people data was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_32"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/hr-recruiting-payroll-peopleops-worker-actions.md", "source_focus": ["Greenhouse, Lever, Ashby, BambooHR, and Gusto for ATS/HRIS/payroll patterns", "SCIM, Microsoft Graph, Okta, GitHub organization membership, and Google Calendar for identity/access/scheduling workflows", "Canvas, Microsoft Graph Education, IRS W-4, USCIS I-9, DOL FLSA, and DOL FMLA for training, tax, employment, wage/hour, and leave evidence"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_32"]["primary_report"], "source_focus": state["batch_32"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 32 - HR, recruiting, payroll, workforce, learning, and people-ops"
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
- Added `catalog/hr-recruiting-payroll-peopleops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hr-recruiting-payroll-peopleops-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `use-cases/hr-payroll.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- People-impacting actions should be source-backed, minimized, retention-aware, and review-first.
- Recruiting and ATS workflows decompose cleanly into requisition, posting, candidate, interview, scorecard, offer, and disposition capabilities.
- HRIS events should drive SCIM provisioning and offboarding receipts, not direct unreviewed access changes.
- Payroll, leave, tax, wage/hour, demographic, resume, and performance data require stricter privacy and compliance boundaries.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ATS, HRIS, payroll, identity provider, LMS, calendar, government service,
  cloud resource, paid API, secret, browser, container, or production people
  data was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 32" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 32

Completed HR, recruiting, payroll, workforce, learning, and people-ops worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/hr-recruiting-payroll-peopleops-worker-actions.md
```

New high-fit HR/recruiting/payroll candidates:

- `recruiting.job_requisition_approval_gate`
- `recruiting.offer_approval_compensation_packet`
- `hris.worker_identity_scim_provisioning_receipt`
- `hris.employee_offboarding_access_revoke_packet`
- `payroll.payroll_run_preflight_register`
- `compensation.salary_change_approval_packet`
- `recruiting.candidate_intake_dedupe_receipt`
- `recruiting.scorecard_feedback_completeness_gate`
- `payroll.timecard_overtime_exception_review`
- `workforce.fmla_leave_eligibility_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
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
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
