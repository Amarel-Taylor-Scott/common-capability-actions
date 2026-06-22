# HR, Recruiting, Payroll, Workforce, Learning, And People-Ops Worker Actions

Batch completed: `2026-06-10T03:08:44Z`

This slice adds people-operations capabilities around ATS workflows, candidate
privacy, requisitions, interview scheduling, offer approvals, HRIS changes,
onboarding/offboarding, SCIM provisioning, payroll preflight, timecards, leave,
benefits, compensation, performance reviews, and learning compliance.

## Sources

- Greenhouse Harvest API: https://developers.greenhouse.io/harvest.html
- Greenhouse Harvest v3: https://harvestdocs.greenhouse.io/
- Lever API Documentation: https://hire.lever.co/developer/documentation
- Ashby API Introduction: https://developers.ashbyhq.com/reference/introduction
- BambooHR API Reference: https://documentation.bamboohr.com/reference
- Gusto Embedded Payroll API: https://docs.gusto.com/embedded-payroll/docs/introduction
- SCIM Core Schema RFC 7643: https://www.rfc-editor.org/rfc/rfc7643
- SCIM Protocol RFC 7644: https://www.rfc-editor.org/rfc/rfc7644
- Microsoft Graph User Resource: https://learn.microsoft.com/en-us/graph/api/resources/user?view=graph-rest-1.0
- Okta User Lifecycle API: https://developer.okta.com/docs/api/openapi/okta-management/management/tags/userlifecycle
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Canvas LMS REST API: https://canvas.instructure.com/doc/api/
- Microsoft Graph Education APIs: https://learn.microsoft.com/en-us/graph/api/resources/education-overview?view=graph-rest-1.0
- IRS Form W-4: https://www.irs.gov/forms-pubs/about-form-w-4
- USCIS Form I-9: https://www.uscis.gov/i-9
- DOL Fair Labor Standards Act: https://www.dol.gov/agencies/whd/flsa
- DOL Family and Medical Leave Act: https://www.dol.gov/agencies/whd/fmla
- GitHub Organization Members API: https://docs.github.com/en/rest/orgs/members

## New Actions

- `recruiting.job_requisition_approval_gate` (50/50): Gate job requisitions by headcount plan, role, department, location, budget, hiring manager, approvers, opening count, and compensation band.
- `recruiting.job_posting_publish_check` (48/50): Review job posting title, location, employment type, pay transparency, description, application questions, accessibility, approval, and publish status.
- `recruiting.candidate_intake_dedupe_receipt` (49/50): Ingest candidate or applicant records with source, job, contact handles, resume hash, duplicate candidates, conflict fields, and routing decision.
- `recruiting.resume_attachment_ingest_redaction` (48/50): Ingest resume or cover-letter attachments with document hash, temporary URL handling, extraction status, redaction status, retention class, and source receipt.
- `recruiting.interview_panel_schedule_packet` (48/50): Prepare interview scheduling packets with candidate, application, panelists, availability, stage, calendar event handles, timezone, room/video link, and conflicts.
- `recruiting.scorecard_feedback_completeness_gate` (49/50): Check interview scorecard completion by stage, competency, interviewer, due date, missing fields, late feedback, and hiring-decision readiness.
- `recruiting.offer_approval_compensation_packet` (50/50): Prepare offer approval evidence with role, level, location, salary, bonus, equity, start date, approvers, budget, exceptions, and legal route.
- `recruiting.candidate_disposition_reason_review` (48/50): Review candidate rejection or archive decisions with stage, reason, evidence, communication template, adverse-impact flags, privacy constraints, and reviewer decision.
- `recruiting.eeo_demographic_anonymized_report` (48/50): Generate anonymized recruiting demographics reports with cohort size thresholds, job, stage, protected-field isolation, aggregation policy, and suppression receipts.
- `hris.employee_profile_change_review` (49/50): Review employee profile changes for name, manager, department, location, job title, employment status, effective date, source system, and approval.
- `hris.worker_identity_scim_provisioning_receipt` (50/50): Provision or deprovision worker identities with SCIM user schema, external ID, groups, active state, entitlements, version, and receipt fields.
- `hris.employee_onboarding_task_packet` (49/50): Create onboarding task packets with HR profile, start date, manager, equipment, access groups, forms, payroll readiness, training, and owner receipts.
- `hris.employment_eligibility_i9_packet` (48/50): Prepare employment eligibility verification packets with I-9 form status, section owner, document review status, due date, reverify date, retention class, and reviewer decision.
- `hris.employee_offboarding_access_revoke_packet` (50/50): Prepare offboarding evidence with termination date, HR status, app access, org memberships, tokens, handoff owners, equipment, holds, and revoke decision.
- `hris.org_chart_manager_change_receipt` (48/50): Snapshot manager, department, role, dotted-line, cost center, effective date, downstream approvals, and org-chart impact before manager changes.
- `payroll.employee_withholding_form_review` (49/50): Review employee withholding form status with jurisdiction, form version, effective date, missing fields, payroll-blocking exceptions, and reviewer decision.
- `payroll.payroll_run_preflight_register` (50/50): Preflight payroll runs with pay period, employee roster, hours, salary, deductions, taxes, reimbursements, terminations, approvals, and exception totals.
- `payroll.timecard_overtime_exception_review` (49/50): Review timecards with hours, overtime, break exceptions, job/location codes, manager approval, FLSA flags, and payroll-blocking status.
- `workforce.time_off_leave_balance_reconcile` (48/50): Reconcile PTO, sick leave, holiday, carryover, accrual, usage, pending requests, payroll export, and balance discrepancy receipts.
- `workforce.fmla_leave_eligibility_packet` (48/50): Prepare FMLA leave eligibility evidence with employment dates, hours, worksite, leave reason class, notices, certification status, and reviewer decision.
- `benefits.enrollment_change_life_event_review` (47/50): Review benefits enrollment changes with life event, effective date, dependent handles, plan, eligibility window, payroll deduction impact, and approval status.
- `compensation.salary_change_approval_packet` (50/50): Prepare salary, hourly rate, bonus, promotion, location, level, effective date, budget, comp-band, payroll-impact, and approver evidence.
- `performance.review_cycle_completeness_snapshot` (47/50): Snapshot performance review cycle completion by employee, manager, peer feedback, calibration state, missing reviews, due dates, and visibility policy.
- `learning.training_assignment_completion_receipt` (47/50): Track training assignments with course, learner, due date, enrollment, completion, score/pass state, source system, and reminder decision.
- `learning.compliance_training_due_escalation` (48/50): Escalate overdue compliance training with learner, manager, course, due date, risk class, reminder history, exception state, and escalation receipt.

## Highest-Fit Candidates

- `compensation.salary_change_approval_packet` - Salary Change Approval Packet
- `hris.employee_offboarding_access_revoke_packet` - Employee Offboarding Access Revoke Packet
- `hris.worker_identity_scim_provisioning_receipt` - Worker Identity SCIM Provisioning Receipt
- `payroll.payroll_run_preflight_register` - Payroll Run Preflight Register
- `recruiting.job_requisition_approval_gate` - Job Requisition Approval Gate
- `recruiting.offer_approval_compensation_packet` - Offer Approval Compensation Packet
- `hris.employee_onboarding_task_packet` - Employee Onboarding Task Packet
- `hris.employee_profile_change_review` - Employee Profile Change Review
- `payroll.employee_withholding_form_review` - Employee Withholding Form Review
- `payroll.timecard_overtime_exception_review` - Timecard Overtime Exception Review
- `recruiting.candidate_intake_dedupe_receipt` - Candidate Intake Dedupe Receipt
- `recruiting.scorecard_feedback_completeness_gate` - Scorecard Feedback Completeness Gate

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
