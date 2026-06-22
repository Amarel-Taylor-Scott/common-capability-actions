# Tax / Payroll / Statutory / Equity / Close / Audit Use Cases

## Batch 74 Expansion

High-fit CapabilityAction families:

- Tax operations: deadline monitoring, payroll deposits, Form 941, W-2/W-3,
  1099, TIN matching, backup withholding, sales/VAT exemption support.
- Payroll compliance: FLSA overtime, withholding setup, I-9/E-Verify,
  garnishments, work locations, tax jurisdiction mapping, and privacy controls.
- Statutory and equity reporting: EDGAR, XBRL, ESEF, IFRS taxonomy, Form
  3921/3922, Rule 701, and Section 16 ownership filing workflows.
- Close and audit: close tasks, intercompany, accruals, SOX control evidence,
  audit evidence requests, reviewer signoff, and chain of custody.

Representative Batch 74 action IDs:

- `tax.calendar_deadline_monitor_packet`
- `tax.payroll_deposit_schedule_packet`
- `tax.form_941_reconciliation_packet`
- `tax.w2_w3_wage_file_validation_packet`
- `tax.form_1099_nec_misc_packet`
- `tax.vendor_tin_backup_withholding_packet`
- `tax.sales_vat_exemption_certificate_packet`
- `payroll.flsa_overtime_minimum_wage_packet`
- `payroll.employee_withholding_onboarding_packet`
- `payroll.i9_everify_work_authorization_packet`
- `payroll.garnishment_deduction_limit_packet`
- `payroll.state_local_tax_mapping_packet`
- `statutory.sec_edgar_filing_intake_packet`
- `statutory.xbrl_tagging_validation_packet`
- `statutory.esef_annual_report_package_packet`
- `statutory.ifrs_taxonomy_disclosure_packet`
- `equity.form3921_iso_reporting_packet`
- `equity.form3922_espp_reporting_packet`
- `equity.rule701_disclosure_threshold_packet`
- `equity.section16_ownership_filing_packet`
- `close.month_end_close_task_evidence_packet`
- `close.intercompany_reconciliation_packet`
- `close.accrual_estimate_review_packet`
- `audit.sox_control_evidence_packet`
- `audit.yellow_book_evidence_request_packet`

Primary Batch 74 report:

```text
/home/username/code_projects/common-capability-actions/reports/tax-payroll-statutory-equity-close-audit-worker-actions.md
```
