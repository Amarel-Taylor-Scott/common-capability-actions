# Tax, Payroll Compliance, Statutory Reporting, Equity Compensation, Close Management, And Audit Worker Actions

Batch 74 completed: `2026-06-10T04:40:05Z`

This slice adds tax deadline monitoring, payroll deposit schedules, Form 941
reconciliation, W-2/W-3 validation, 1099 reporting, vendor TIN/backup
withholding, exemption/VAT evidence, FLSA overtime and minimum wage review,
employee withholding setup, I-9/E-Verify verification, garnishment limits,
payroll tax jurisdiction mapping, SEC EDGAR intake, XBRL tagging, ESEF package
validation, IFRS taxonomy disclosure mapping, Form 3921/3922 equity reporting,
Rule 701 threshold review, Section 16 ownership filing, month-end close tasks,
intercompany reconciliation, accrual estimates, SOX control evidence, and
Yellow Book audit evidence requests.

## Sources

- IRS Publication 15 Employer's Tax Guide: https://www.irs.gov/publications/p15
- IRS Form 941: https://www.irs.gov/forms-pubs/about-form-941
- IRS Tax Calendar: https://www.irs.gov/businesses/small-businesses-self-employed/tax-calendar
- Electronic Federal Tax Payment System: https://www.eftps.gov/eftps/
- SSA Business Services Online: https://www.ssa.gov/employer/
- IRS Form 1099-NEC: https://www.irs.gov/forms-pubs/about-form-1099-nec
- IRS TIN Matching: https://www.irs.gov/tax-professionals/taxpayer-identification-number-tin-matching
- IRS Backup Withholding: https://www.irs.gov/businesses/small-businesses-self-employed/backup-withholding
- HMRC Making Tax Digital for VAT: https://www.gov.uk/guidance/use-software-to-submit-your-vat-returns
- Streamlined Sales Tax Exemption Certificate: https://www.streamlinedsalestax.org/for-businesses/exemption-certificate
- DOL Fair Labor Standards Act: https://www.dol.gov/agencies/whd/flsa
- DOL Overtime: https://www.dol.gov/agencies/whd/overtime
- DOL Wage Garnishment Fact Sheet: https://www.dol.gov/agencies/whd/fact-sheets/30-cppa
- USCIS Form I-9: https://www.uscis.gov/i-9
- E-Verify Employer Resources: https://www.e-verify.gov/employers
- SEC EDGAR Filer Manual: https://www.sec.gov/info/edgar/edmanuals.htm
- SEC EDGAR APIs: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- SEC Management's Reports on Internal Control Over Financial Reporting: https://www.sec.gov/rules/final/33-8238.htm
- IFRS Accounting Taxonomy: https://www.ifrs.org/issued-standards/ifrs-taxonomy/
- European Single Electronic Format: https://www.esma.europa.eu/issuer-disclosure/european-single-electronic-format
- IRS Form 3921: https://www.irs.gov/forms-pubs/about-form-3921
- IRS Form 3922: https://www.irs.gov/forms-pubs/about-form-3922
- 17 CFR 230.701: https://www.ecfr.gov/current/title-17/chapter-II/part-230/section-230.701
- PCAOB Standards: https://pcaobus.org/oversight/standards
- GAO Yellow Book: https://www.gao.gov/yellowbook

## New Actions

- `tax.calendar_deadline_monitor_packet` (49/50): Monitor tax due dates with entity, form, jurisdiction, deposit/filing date, holiday/weekend adjustment, owner, reminder, and completion evidence.
- `tax.payroll_deposit_schedule_packet` (49/50): Validate federal payroll-tax deposit schedules with liability period, depositor type, deposit due date, EFTPS confirmation, variance, and approver.
- `tax.form_941_reconciliation_packet` (50/50): Reconcile Form 941 wages, tips, federal withholding, Social Security, Medicare, adjustments, deposits, Schedule B caveats, and signer approval.
- `tax.w2_w3_wage_file_validation_packet` (50/50): Validate W-2/W-3 wage files with employer, employee counts, wage/tax totals, SSA submission status, corrections, and employee-copy delivery.
- `tax.form_1099_nec_misc_packet` (49/50): Prepare 1099 reporting with vendor, form type, payment totals, TIN match, backup withholding, state caveats, recipient delivery, and filing status.
- `tax.vendor_tin_backup_withholding_packet` (49/50): Gate vendor tax setup with W-9/TIN match, payee type, backup-withholding status, notices, payment hold, and remediation route.
- `tax.sales_vat_exemption_certificate_packet` (48/50): Validate exemption/VAT evidence with customer, jurisdiction, certificate, VAT record, effective dates, product/service scope, renewal, and audit caveat.
- `payroll.flsa_overtime_minimum_wage_packet` (50/50): Review time and pay with employee classification, hours, regular rate, overtime premium, minimum wage, exemption, records, and exception decision.
- `payroll.employee_withholding_onboarding_packet` (48/50): Prepare payroll onboarding with withholding setup, filing status, allowances or elections, effective date, payroll system mapping, and employee acknowledgement.
- `payroll.i9_everify_work_authorization_packet` (50/50): Gate work-authorization evidence with Form I-9 status, document review, E-Verify case, TNC handling, retention, reverification, and reviewer decision.
- `payroll.garnishment_deduction_limit_packet` (49/50): Review wage garnishment deductions with order source, disposable earnings, protected limits, priority, pay period, remittance, and employee notice.
- `payroll.state_local_tax_mapping_packet` (48/50): Map payroll tax/work locations with employee residence, worksite, remote-work dates, reciprocity caveats, local taxes, and review route.
- `statutory.sec_edgar_filing_intake_packet` (49/50): Prepare EDGAR filing intake with registrant, accession context, form type, exhibits, filing calendar, validation errors, signer, and submission route.
- `statutory.xbrl_tagging_validation_packet` (50/50): Validate XBRL/iXBRL tagging with taxonomy, concepts, contexts, units, dimensions, calculations, extensions, warnings, and reviewer decision.
- `statutory.esef_annual_report_package_packet` (49/50): Validate ESEF annual-report packages with XHTML/iXBRL files, taxonomy extension, LEI/entity, filing period, package structure, and validation errors.
- `statutory.ifrs_taxonomy_disclosure_packet` (48/50): Map IFRS disclosures to taxonomy concepts with narrative/monetary facts, dimensions, notes, extension rationale, reviewer, and source paragraph.
- `equity.form3921_iso_reporting_packet` (48/50): Prepare ISO exercise reporting with corporation, employee, grant/exercise dates, exercise price, FMV, shares transferred, recipient delivery, and filing status.
- `equity.form3922_espp_reporting_packet` (48/50): Prepare ESPP transfer reporting with employee, grant/transfer dates, FMV, purchase price, share count, recipient copy, and filing status.
- `equity.rule701_disclosure_threshold_packet` (49/50): Monitor compensatory equity issuance under Rule 701 with plan, recipients, offer/sale amounts, rolling period, threshold, disclosure packet, and counsel review.
- `equity.section16_ownership_filing_packet` (49/50): Prepare insider ownership filing evidence with reporting person, issuer, transaction, security type, date, beneficial ownership, deadline, and signer.
- `close.month_end_close_task_evidence_packet` (49/50): Track close tasks with account/process owner, checklist, supporting evidence, preparer, reviewer, variance, signoff, and close calendar status.
- `close.intercompany_reconciliation_packet` (49/50): Reconcile intercompany balances with counterparty entity, invoice/settlement details, FX, eliminations, variance, confirmations, and approval.
- `close.accrual_estimate_review_packet` (49/50): Review accruals and estimates with source evidence, method, assumptions, cutoff, reversal plan, materiality, preparer, reviewer, and approval.
- `audit.sox_control_evidence_packet` (50/50): Compile SOX control evidence with control owner, process, control frequency, population, sample, execution proof, exception, remediation, and reviewer signoff.
- `audit.yellow_book_evidence_request_packet` (48/50): Prepare audit evidence requests with objective, criteria, scope, independence caveat, evidence type, custodian, due date, chain of custody, and response status.

## Highest-Fit Candidates

- `audit.sox_control_evidence_packet` - SOX Control Evidence Packet
- `payroll.flsa_overtime_minimum_wage_packet` - FLSA Overtime Minimum Wage Packet
- `payroll.i9_everify_work_authorization_packet` - I-9 E-Verify Work Authorization Packet
- `statutory.xbrl_tagging_validation_packet` - XBRL Tagging Validation Packet
- `tax.form_941_reconciliation_packet` - Form 941 Reconciliation Packet
- `tax.w2_w3_wage_file_validation_packet` - W-2 W-3 Wage File Validation Packet
- `close.accrual_estimate_review_packet` - Accrual Estimate Review Packet
- `close.intercompany_reconciliation_packet` - Intercompany Reconciliation Packet
- `close.month_end_close_task_evidence_packet` - Month-End Close Task Evidence Packet
- `equity.rule701_disclosure_threshold_packet` - Rule 701 Disclosure Threshold Packet
- `equity.section16_ownership_filing_packet` - Section 16 Ownership Filing Packet
- `payroll.garnishment_deduction_limit_packet` - Garnishment Deduction Limit Packet

## Teleon Takeaways

- Tax workflows need form/version, period, taxpayer/entity, payment/filing,
  recipient, and reviewer receipts before filing-ready claims.
- Payroll workflows need employee scope, effective date, wage-hour,
  work-authorization, deduction-limit, location, and privacy receipts.
- Statutory and equity workflows need filer/entity, taxonomy, package,
  transaction, FMV/price, threshold, signer, deadline, and legal/tax review
  receipts.
- Close and audit workflows need period, population, source support,
  preparer/reviewer, materiality, exception, remediation, and chain-of-custody
  receipts.

## Honest Gaps

- No package was installed and no IRS, SSA, DOL, USCIS, E-Verify, HMRC, SEC,
  IFRS, ESMA, PCAOB, GAO, payroll provider, tax-filing provider, equity admin,
  statutory filing system, audit system, cloud resource, paid API, secret,
  browser, container, or production finance system was executed or called by
  this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local tax, payroll, statutory,
  equity, close, or audit integration is configured or healthy.
