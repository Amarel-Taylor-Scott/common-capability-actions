# HR / Payroll Use Cases

- `function.database_change_handler`: employee or payroll state changes.
- `function.report_generator`: scheduled payroll/HR reports.
- `k8s.human_approval_router`: approvals for sensitive employee-impacting
  workflows.

Any real HR integration must be gated by policy and audited separately.

## Batch 32 Expansion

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
