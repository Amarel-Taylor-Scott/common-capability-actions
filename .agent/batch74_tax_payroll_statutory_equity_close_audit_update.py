#!/usr/bin/env python3
"""Append Batch 74 tax, payroll compliance, statutory reporting, equity compensation, close management, and audit actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:40:05Z"
BATCH = 74
SLICE = "tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows"
NEXT_SLICE = "insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows"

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

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("irs.publication_15", "IRS Publication 15 Employer's Tax Guide", "https://www.irs.gov/publications/p15", "IRS", "Official IRS employer tax guide context for payroll tax withholding, deposits, employer responsibilities, and employment tax workflows."),
    ("irs.form_941", "IRS Form 941", "https://www.irs.gov/forms-pubs/about-form-941", "IRS", "Official IRS context for Employer's Quarterly Federal Tax Return, employment tax reporting, schedules, and reconciliation."),
    ("irs.tax_calendar", "IRS Tax Calendar", "https://www.irs.gov/businesses/small-businesses-self-employed/tax-calendar", "IRS", "Official IRS context for federal tax due dates, reminders, forms, payments, and business filing calendars."),
    ("eftps.online", "Electronic Federal Tax Payment System", "https://www.eftps.gov/eftps/", "U.S. Treasury / IRS", "Official EFTPS context for federal tax payments, scheduled deposits, payment history, and taxpayer payment evidence."),
    ("ssa.business_services_online", "SSA Business Services Online", "https://www.ssa.gov/employer/", "Social Security Administration", "Official SSA employer context for wage reporting, W-2/W-3 filing, employer services, and submission status."),
    ("irs.form_1099_nec", "IRS Form 1099-NEC", "https://www.irs.gov/forms-pubs/about-form-1099-nec", "IRS", "Official IRS context for nonemployee compensation reporting, payer/recipient records, and filing obligations."),
    ("irs.tin_matching", "IRS TIN Matching", "https://www.irs.gov/tax-professionals/taxpayer-identification-number-tin-matching", "IRS", "Official IRS context for taxpayer identification number matching and prefiling name/TIN checks."),
    ("irs.backup_withholding", "IRS Backup Withholding", "https://www.irs.gov/businesses/small-businesses-self-employed/backup-withholding", "IRS", "Official IRS context for backup withholding, missing/incorrect TINs, notices, and payer responsibilities."),
    ("hmrc.mtd_vat", "HMRC Making Tax Digital for VAT", "https://www.gov.uk/guidance/use-software-to-submit-your-vat-returns", "GOV.UK / HMRC", "Official GOV.UK context for VAT return software submission, digital records, and Making Tax Digital compliance."),
    ("sst.exemption_certificate", "Streamlined Sales Tax Exemption Certificate", "https://www.streamlinedsalestax.org/for-businesses/exemption-certificate", "Streamlined Sales Tax Governing Board", "Official SST context for exemption certificates, sales/use tax documentation, and buyer exemption evidence."),
    ("dol.flsa", "DOL Fair Labor Standards Act", "https://www.dol.gov/agencies/whd/flsa", "U.S. Department of Labor", "Official DOL context for FLSA minimum wage, overtime, child labor, recordkeeping, and wage-hour compliance."),
    ("dol.overtime", "DOL Overtime", "https://www.dol.gov/agencies/whd/overtime", "U.S. Department of Labor", "Official DOL context for overtime pay requirements, exemptions, salary thresholds, and wage-hour compliance."),
    ("dol.garnishment_ccpa", "DOL Wage Garnishment Fact Sheet", "https://www.dol.gov/agencies/whd/fact-sheets/30-cppa", "U.S. Department of Labor", "Official DOL context for Consumer Credit Protection Act wage garnishment protections and disposable earnings limits."),
    ("uscis.form_i9", "USCIS Form I-9", "https://www.uscis.gov/i-9", "USCIS", "Official USCIS context for employment eligibility verification, Form I-9 completion, retention, reverification, and documentation."),
    ("everify.employer", "E-Verify Employer Resources", "https://www.e-verify.gov/employers", "E-Verify", "Official E-Verify context for employer enrollment, verification cases, tentative nonconfirmations, and work-authorization workflows."),
    ("sec.edgar_filer_manual", "SEC EDGAR Filer Manual", "https://www.sec.gov/info/edgar/edmanuals.htm", "SEC", "Official SEC context for EDGAR filing requirements, filer manual releases, submission types, validation, and filing operations."),
    ("sec.edgar_apis", "SEC EDGAR APIs", "https://www.sec.gov/search-filings/edgar-application-programming-interfaces", "SEC", "Official SEC context for EDGAR data APIs, company facts, submissions, XBRL frames, and filing metadata access."),
    ("sec.sox_404", "SEC Management's Reports on Internal Control Over Financial Reporting", "https://www.sec.gov/rules/final/33-8238.htm", "SEC", "Official SEC context for internal control over financial reporting requirements under Section 404 of Sarbanes-Oxley."),
    ("ifrs.taxonomy", "IFRS Accounting Taxonomy", "https://www.ifrs.org/issued-standards/ifrs-taxonomy/", "IFRS Foundation", "Official IFRS Foundation context for IFRS Accounting Taxonomy, digital reporting, tags, and disclosure taxonomy releases."),
    ("esma.esef", "European Single Electronic Format", "https://www.esma.europa.eu/issuer-disclosure/european-single-electronic-format", "ESMA", "Official ESMA context for ESEF annual financial reports, XHTML/iXBRL tagging, taxonomy, and filing package expectations."),
    ("irs.form_3921", "IRS Form 3921", "https://www.irs.gov/forms-pubs/about-form-3921", "IRS", "Official IRS context for incentive stock option exercise information returns and participant reporting."),
    ("irs.form_3922", "IRS Form 3922", "https://www.irs.gov/forms-pubs/about-form-3922", "IRS", "Official IRS context for employee stock purchase plan transfer information returns and participant reporting."),
    ("ecfr.rule_701", "17 CFR 230.701", "https://www.ecfr.gov/current/title-17/chapter-II/part-230/section-230.701", "eCFR", "Official eCFR context for Securities Act Rule 701 exemptions for offers and sales under compensatory benefit plans."),
    ("pcaob.standards", "PCAOB Standards", "https://pcaobus.org/oversight/standards", "PCAOB", "Official PCAOB context for auditing standards, quality control, attestation, ethics, independence, and audit evidence expectations."),
    ("gao.yellow_book", "GAO Yellow Book", "https://www.gao.gov/yellowbook", "GAO", "Official GAO context for Government Auditing Standards, audit evidence, independence, quality control, and reporting requirements."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_tax_payroll_statutory_close_audit_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_tax_payroll_statutory_equity_close_or_audit_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "tax_payroll_statutory_close_or_audit_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + entity_employee_vendor_filing_or_period_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_tax_payroll_reporting_or_audit_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_tax_payroll_statutory_close_or_audit_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "file_pay_report_certify_or_reconcile_tax_payroll_statutory_equity_close_or_audit_state_without_source_policy_and_approval_receipts",
                "expose_employee_tax_equity_financial_or_audit_evidence_without_privacy_scope_and_authorized_recipient_review",
                "treat_unreviewed_tax_payroll_statutory_or_audit_output_as_filing_ready",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "entity_employee_vendor_filing_or_period_ref", "policy_ref", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "tax.calendar_deadline_monitor_packet", "name": "Tax Calendar Deadline Monitor Packet", "cat": "context_freshness", "score": 49, "sources": ["irs.tax_calendar", "irs.publication_15"], "one": "Monitor tax due dates with entity, form, jurisdiction, deposit/filing date, holiday/weekend adjustment, owner, reminder, and completion evidence.", "problem": "Agents need tax-calendar receipts before reminders, escalation, or deadline-status reporting.", "receipts": ["entity_ref", "form_ref", "deadline", "owner_ref", "decision"], "forbidden": ["claim_tax_deadline_complete_without_form_payment_or_filing_receipt", "hide_holiday_or_weekend_adjustment", "send_tax_advice_without_review"]},
    {"id": "tax.payroll_deposit_schedule_packet", "name": "Payroll Deposit Schedule Packet", "cat": "finance_accounting", "score": 49, "sources": ["irs.publication_15", "eftps.online"], "one": "Validate federal payroll-tax deposit schedules with liability period, depositor type, deposit due date, EFTPS confirmation, variance, and approver.", "problem": "Agents need payroll-deposit receipts before reporting tax payment status or triggering deposit workflows.", "receipts": ["entity_ref", "liability_period", "deposit_due_date", "eftps_status", "decision"], "forbidden": ["mark_payroll_tax_deposit_complete_without_eftps_or_payment_receipt", "use_wrong_depositor_schedule", "hide_liability_variance"]},
    {"id": "tax.form_941_reconciliation_packet", "name": "Form 941 Reconciliation Packet", "cat": "data_validation", "score": 50, "sources": ["irs.form_941", "irs.publication_15", "eftps.online"], "one": "Reconcile Form 941 wages, tips, federal withholding, Social Security, Medicare, adjustments, deposits, Schedule B caveats, and signer approval.", "problem": "Agents need 941 reconciliation receipts before filing, payroll close, or quarter-end tax review.", "receipts": ["entity_ref", "quarter_ref", "wage_total", "deposit_total", "decision"], "forbidden": ["file_or_mark_941_ready_without_wage_deposit_and_adjustment_receipts", "ignore_schedule_b_requirement", "hide_signer_or_amended_return_status"]},
    {"id": "tax.w2_w3_wage_file_validation_packet", "name": "W-2 W-3 Wage File Validation Packet", "cat": "data_validation", "score": 50, "sources": ["ssa.business_services_online", "irs.publication_15"], "one": "Validate W-2/W-3 wage files with employer, employee counts, wage/tax totals, SSA submission status, corrections, and employee-copy delivery.", "problem": "Agents need W-2/W-3 receipts before wage reporting, employee distribution, or year-end payroll close.", "receipts": ["employer_ref", "tax_year", "employee_count", "submission_status", "decision"], "forbidden": ["submit_or_distribute_w2_without_ssa_validation_and_total_receipts", "expose_ssn_or_wage_data_without_scope", "ignore_correction_or_duplicate_status"]},
    {"id": "tax.form_1099_nec_misc_packet", "name": "Form 1099 NEC MISC Packet", "cat": "data_validation", "score": 49, "sources": ["irs.form_1099_nec", "irs.tin_matching", "irs.backup_withholding"], "one": "Prepare 1099 reporting with vendor, form type, payment totals, TIN match, backup withholding, state caveats, recipient delivery, and filing status.", "problem": "Agents need 1099 receipts before vendor reporting, recipient notices, or year-end filing workflows.", "receipts": ["vendor_ref", "tax_year", "form_type", "tin_match_status", "decision"], "forbidden": ["file_1099_without_payment_total_tin_and_recipient_receipts", "ignore_backup_withholding_or_b_notice", "expose_tin_without_scope"]},
    {"id": "tax.vendor_tin_backup_withholding_packet", "name": "Vendor TIN Backup Withholding Packet", "cat": "security_compliance", "score": 49, "sources": ["irs.tin_matching", "irs.backup_withholding", "irs.form_1099_nec"], "one": "Gate vendor tax setup with W-9/TIN match, payee type, backup-withholding status, notices, payment hold, and remediation route.", "problem": "Agents need TIN and backup-withholding receipts before vendor payment or tax-reporting setup.", "receipts": ["vendor_ref", "tin_match_status", "withholding_status", "notice_status", "decision"], "forbidden": ["release_reportable_vendor_payment_without_tin_and_withholding_review", "hide_b_notice_or_mismatch", "store_raw_tin_outside_privacy_scope"]},
    {"id": "tax.sales_vat_exemption_certificate_packet", "name": "Sales VAT Exemption Certificate Packet", "cat": "finance_accounting", "score": 48, "sources": ["sst.exemption_certificate", "hmrc.mtd_vat"], "one": "Validate exemption/VAT evidence with customer, jurisdiction, certificate, VAT record, effective dates, product/service scope, renewal, and audit caveat.", "problem": "Agents need tax-exemption receipts before billing without tax or preparing VAT/sales-tax support.", "receipts": ["customer_ref", "jurisdiction_ref", "certificate_ref", "effective_date", "decision"], "forbidden": ["apply_tax_exemption_without_certificate_and_scope_receipts", "ignore_expiry_or_jurisdiction_mismatch", "treat_exemption_as_tax_advice_without_review"]},
    {"id": "payroll.flsa_overtime_minimum_wage_packet", "name": "FLSA Overtime Minimum Wage Packet", "cat": "hr_payroll", "score": 50, "sources": ["dol.flsa", "dol.overtime"], "one": "Review time and pay with employee classification, hours, regular rate, overtime premium, minimum wage, exemption, records, and exception decision.", "problem": "Agents need wage-hour receipts before payroll approval, exception handling, or employee pay explanations.", "receipts": ["employee_ref", "pay_period", "hours_total", "overtime_status", "decision"], "forbidden": ["approve_payroll_without_overtime_and_minimum_wage_review", "misclassify_exempt_status_without_receipt", "hide_regular_rate_or_recordkeeping_gap"]},
    {"id": "payroll.employee_withholding_onboarding_packet", "name": "Employee Withholding Onboarding Packet", "cat": "hr_payroll", "score": 48, "sources": ["irs.publication_15", "irs.form_941"], "one": "Prepare payroll onboarding with withholding setup, filing status, allowances or elections, effective date, payroll system mapping, and employee acknowledgement.", "problem": "Agents need withholding setup receipts before first payroll or tax-deposit calculations.", "receipts": ["employee_ref", "effective_date", "withholding_status", "payroll_mapping", "decision"], "forbidden": ["calculate_withholding_without_employee_election_and_effective_date_receipts", "expose_tax_form_data_without_scope", "overwrite_prior_election_without_review"]},
    {"id": "payroll.i9_everify_work_authorization_packet", "name": "I-9 E-Verify Work Authorization Packet", "cat": "legal_ops", "score": 50, "sources": ["uscis.form_i9", "everify.employer"], "one": "Gate work-authorization evidence with Form I-9 status, document review, E-Verify case, TNC handling, retention, reverification, and reviewer decision.", "problem": "Agents need work-authorization receipts before employment eligibility workflows or reverification reminders.", "receipts": ["employee_ref", "i9_status", "everify_case_status", "retention_status", "decision"], "forbidden": ["confirm_or_deny_work_authorization_without_i9_and_case_receipts", "discriminate_or_request_extra_documents", "miss_tnc_or_reverification_deadline"]},
    {"id": "payroll.garnishment_deduction_limit_packet", "name": "Garnishment Deduction Limit Packet", "cat": "hr_payroll", "score": 49, "sources": ["dol.garnishment_ccpa", "irs.publication_15"], "one": "Review wage garnishment deductions with order source, disposable earnings, protected limits, priority, pay period, remittance, and employee notice.", "problem": "Agents need garnishment receipts before payroll deductions or remittance decisions.", "receipts": ["employee_ref", "order_ref", "disposable_earnings", "limit_status", "decision"], "forbidden": ["deduct_garnishment_without_order_and_limit_receipts", "exceed_disposable_earnings_protection", "hide_priority_or_employee_notice_gap"]},
    {"id": "payroll.state_local_tax_mapping_packet", "name": "State Local Tax Mapping Packet", "cat": "data_validation", "score": 48, "sources": ["irs.publication_15", "dol.flsa"], "one": "Map payroll tax/work locations with employee residence, worksite, remote-work dates, reciprocity caveats, local taxes, and review route.", "problem": "Agents need jurisdiction receipts before payroll-tax setup, remote-work review, or correction workflows.", "receipts": ["employee_ref", "worksite_ref", "tax_jurisdiction_count", "effective_date", "decision"], "forbidden": ["assign_payroll_tax_jurisdiction_without_location_and_effective_date_receipts", "ignore_remote_work_or_reciprocity_caveat", "treat_mapping_as_state_tax_advice_without_review"]},
    {"id": "statutory.sec_edgar_filing_intake_packet", "name": "SEC EDGAR Filing Intake Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["sec.edgar_filer_manual", "sec.edgar_apis"], "one": "Prepare EDGAR filing intake with registrant, accession context, form type, exhibits, filing calendar, validation errors, signer, and submission route.", "problem": "Agents need filing-intake receipts before preparing statutory reports or EDGAR submissions.", "receipts": ["registrant_ref", "form_type", "filing_period", "exhibit_count", "decision"], "forbidden": ["submit_or_mark_edgar_ready_without_filer_manual_validation_and_signer_receipts", "hide_exhibit_or_amendment_gap", "mix_draft_and_filed_accession_status"]},
    {"id": "statutory.xbrl_tagging_validation_packet", "name": "XBRL Tagging Validation Packet", "cat": "data_validation", "score": 50, "sources": ["sec.edgar_apis", "ifrs.taxonomy", "sec.edgar_filer_manual"], "one": "Validate XBRL/iXBRL tagging with taxonomy, concepts, contexts, units, dimensions, calculations, extensions, warnings, and reviewer decision.", "problem": "Agents need tagging receipts before statutory filing, investor reporting, or downstream financial-data ingestion.", "receipts": ["filing_ref", "taxonomy_ref", "tag_count", "validation_error_count", "decision"], "forbidden": ["file_or_publish_xbrl_without_taxonomy_validation_receipts", "hide_extension_or_calculation_warning", "map_fact_to_unreviewed_concept"]},
    {"id": "statutory.esef_annual_report_package_packet", "name": "ESEF Annual Report Package Packet", "cat": "data_validation", "score": 49, "sources": ["esma.esef", "ifrs.taxonomy"], "one": "Validate ESEF annual-report packages with XHTML/iXBRL files, taxonomy extension, LEI/entity, filing period, package structure, and validation errors.", "problem": "Agents need ESEF receipts before annual-report packaging or regulator submission workflows.", "receipts": ["issuer_ref", "reporting_period", "package_hash", "validation_error_count", "decision"], "forbidden": ["submit_esef_package_without_structure_taxonomy_and_validation_receipts", "hide_blocking_ixbrl_error", "misidentify_issuer_or_reporting_period"]},
    {"id": "statutory.ifrs_taxonomy_disclosure_packet", "name": "IFRS Taxonomy Disclosure Packet", "cat": "document_decomposition", "score": 48, "sources": ["ifrs.taxonomy", "esma.esef"], "one": "Map IFRS disclosures to taxonomy concepts with narrative/monetary facts, dimensions, notes, extension rationale, reviewer, and source paragraph.", "problem": "Agents need disclosure-mapping receipts before digital reporting or statutory-report QA.", "receipts": ["disclosure_ref", "taxonomy_ref", "concept_count", "extension_count", "decision"], "forbidden": ["tag_ifrs_disclosure_without_source_paragraph_and_taxonomy_receipts", "hide_extension_rationale", "treat_mapping_as_auditor_approval"]},
    {"id": "equity.form3921_iso_reporting_packet", "name": "Form 3921 ISO Reporting Packet", "cat": "finance_accounting", "score": 48, "sources": ["irs.form_3921"], "one": "Prepare ISO exercise reporting with corporation, employee, grant/exercise dates, exercise price, FMV, shares transferred, recipient delivery, and filing status.", "problem": "Agents need ISO information-return receipts before employee equity tax reporting.", "receipts": ["participant_ref", "grant_ref", "exercise_ref", "share_count", "decision"], "forbidden": ["file_or_distribute_3921_without_exercise_fmv_and_recipient_receipts", "hide_correction_or_duplicate_status", "expose_employee_equity_data_without_scope"]},
    {"id": "equity.form3922_espp_reporting_packet", "name": "Form 3922 ESPP Reporting Packet", "cat": "finance_accounting", "score": 48, "sources": ["irs.form_3922"], "one": "Prepare ESPP transfer reporting with employee, grant/transfer dates, FMV, purchase price, share count, recipient copy, and filing status.", "problem": "Agents need ESPP information-return receipts before equity tax reporting or participant statements.", "receipts": ["participant_ref", "transfer_ref", "purchase_price", "share_count", "decision"], "forbidden": ["file_or_distribute_3922_without_transfer_price_and_fmv_receipts", "hide_plan_or_correction_status", "expose_participant_equity_data_without_scope"]},
    {"id": "equity.rule701_disclosure_threshold_packet", "name": "Rule 701 Disclosure Threshold Packet", "cat": "legal_ops", "score": 49, "sources": ["ecfr.rule_701"], "one": "Monitor compensatory equity issuance under Rule 701 with plan, recipients, offer/sale amounts, rolling period, threshold, disclosure packet, and counsel review.", "problem": "Agents need Rule 701 receipts before equity-grant communications or disclosure threshold decisions.", "receipts": ["issuer_ref", "plan_ref", "rolling_period", "threshold_status", "decision"], "forbidden": ["issue_or_message_equity_grants_without_rule701_threshold_review", "hide_required_disclosure_packet", "treat_legal_threshold_as_auto_approval"]},
    {"id": "equity.section16_ownership_filing_packet", "name": "Section 16 Ownership Filing Packet", "cat": "legal_ops", "score": 49, "sources": ["sec.edgar_filer_manual", "sec.edgar_apis"], "one": "Prepare insider ownership filing evidence with reporting person, issuer, transaction, security type, date, beneficial ownership, deadline, and signer.", "problem": "Agents need Section 16 filing receipts before drafting or tracking insider transaction filings.", "receipts": ["issuer_ref", "reporting_person_ref", "transaction_ref", "deadline", "decision"], "forbidden": ["submit_or_mark_insider_filing_ready_without_transaction_and_signer_receipts", "hide_late_filing_or_amendment_status", "invent_beneficial_ownership_context"]},
    {"id": "close.month_end_close_task_evidence_packet", "name": "Month-End Close Task Evidence Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["sec.sox_404", "pcaob.standards"], "one": "Track close tasks with account/process owner, checklist, supporting evidence, preparer, reviewer, variance, signoff, and close calendar status.", "problem": "Agents need close-task receipts before claiming month-end, quarter-end, or year-end close completion.", "receipts": ["entity_ref", "close_period", "task_ref", "review_status", "decision"], "forbidden": ["mark_close_task_complete_without_evidence_and_review_receipts", "hide_variance_or_open_exception", "reuse_prior_period_evidence_without_review"]},
    {"id": "close.intercompany_reconciliation_packet", "name": "Intercompany Reconciliation Packet", "cat": "finance_accounting", "score": 49, "sources": ["sec.sox_404", "ifrs.taxonomy"], "one": "Reconcile intercompany balances with counterparty entity, invoice/settlement details, FX, eliminations, variance, confirmations, and approval.", "problem": "Agents need intercompany receipts before consolidation, elimination, or close certification.", "receipts": ["entity_pair_ref", "period_ref", "variance_amount", "confirmation_status", "decision"], "forbidden": ["eliminate_or_certify_intercompany_without_counterparty_and_variance_receipts", "hide_fx_or_settlement_gap", "force_match_without_confirmation"]},
    {"id": "close.accrual_estimate_review_packet", "name": "Accrual Estimate Review Packet", "cat": "finance_accounting", "score": 49, "sources": ["pcaob.standards", "ifrs.taxonomy", "sec.sox_404"], "one": "Review accruals and estimates with source evidence, method, assumptions, cutoff, reversal plan, materiality, preparer, reviewer, and approval.", "problem": "Agents need accrual receipts before journal entries, close packages, or audit-support requests.", "receipts": ["accrual_ref", "period_ref", "estimate_method", "materiality_status", "decision"], "forbidden": ["book_accrual_without_source_assumption_and_review_receipts", "hide_reversal_or_cutoff_caveat", "reuse_unapproved_estimate_method"]},
    {"id": "audit.sox_control_evidence_packet", "name": "SOX Control Evidence Packet", "cat": "security_compliance", "score": 50, "sources": ["sec.sox_404", "pcaob.standards"], "one": "Compile SOX control evidence with control owner, process, control frequency, population, sample, execution proof, exception, remediation, and reviewer signoff.", "problem": "Agents need control-evidence receipts before certifying controls, responding to auditors, or closing remediation.", "receipts": ["control_ref", "period_ref", "sample_count", "exception_count", "decision"], "forbidden": ["certify_control_without_population_sample_and_execution_receipts", "hide_exception_or_remediation_gap", "alter_audit_evidence_after_review"]},
    {"id": "audit.yellow_book_evidence_request_packet", "name": "Yellow Book Evidence Request Packet", "cat": "human_approval_review", "score": 48, "sources": ["gao.yellow_book", "pcaob.standards"], "one": "Prepare audit evidence requests with objective, criteria, scope, independence caveat, evidence type, custodian, due date, chain of custody, and response status.", "problem": "Agents need audit-request receipts before collecting, sharing, or summarizing audit evidence.", "receipts": ["audit_ref", "request_ref", "criteria_ref", "custodian_ref", "decision"], "forbidden": ["share_audit_evidence_without_scope_custodian_and_chain_of_custody", "hide_independence_or_quality_issue", "summarize_unverified_evidence_as_finding"]},
]

QUARANTINE = [
    {"item": "tax calendar, deposit, 941, W-2/W-3, 1099, TIN, backup withholding, sales tax, or VAT action completed without form/version, period, taxpayer/entity, source, payment/filing, recipient, and reviewer receipts", "url": URLS["irs.publication_15"], "reason": "Tax automation can create filing, payment, employee/vendor, penalty, and privacy exposure.", "risk": "unsafe", "safe_alternative": "Use tax deadline, payroll deposit, Form 941, W-2/W-3, 1099, TIN, withholding, and exemption/VAT packets."},
    {"item": "payroll FLSA, withholding, I-9/E-Verify, garnishment, or jurisdiction mapping action completed without employee scope, effective date, source form, wage-hour, work-authorization, deduction-limit, and review receipts", "url": URLS["dol.flsa"], "reason": "Payroll compliance affects wages, employment eligibility, deductions, privacy, and employee rights.", "risk": "privacy", "safe_alternative": "Use FLSA overtime, withholding onboarding, I-9/E-Verify, garnishment, and payroll jurisdiction packets."},
    {"item": "statutory EDGAR, XBRL, ESEF, IFRS taxonomy, or annual report action completed without filer/entity, taxonomy, package, validation, signer, filing calendar, and reviewer receipts", "url": URLS["sec.edgar_filer_manual"], "reason": "Statutory reporting shortcuts can misstate public filings, regulatory reports, or investor-facing financial data.", "risk": "unsafe", "safe_alternative": "Use EDGAR filing intake, XBRL tagging, ESEF package, and IFRS taxonomy disclosure packets."},
    {"item": "equity compensation, ISO/ESPP tax reporting, Rule 701, or insider ownership filing action completed without participant, grant/transaction, FMV/price, share count, threshold, deadline, signer, and legal/tax review receipts", "url": URLS["ecfr.rule_701"], "reason": "Equity automation affects securities-law thresholds, insider filings, participant tax forms, and sensitive compensation data.", "risk": "privacy", "safe_alternative": "Use Form 3921, Form 3922, Rule 701, and Section 16 ownership filing packets."},
    {"item": "financial close, intercompany, accrual, SOX control, or audit-evidence action completed without period, population, source support, preparer/reviewer, materiality, exception, remediation, and chain-of-custody receipts", "url": URLS["pcaob.standards"], "reason": "Close and audit workflows affect financial statement reliability, internal control certifications, audit quality, and evidence integrity.", "risk": "unsafe", "safe_alternative": "Use close-task, intercompany, accrual, SOX control evidence, and Yellow Book evidence request packets."},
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
    marker = "## Batch 74 - Tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for employment taxes, payroll deposits, W-2/W-3, 1099, TIN matching, backup withholding, VAT/MTD, exemption certificates, FLSA, overtime, garnishment, I-9/E-Verify, EDGAR, XBRL/iXBRL, ESEF, IFRS taxonomy, equity information returns, Rule 701, SOX 404, PCAOB auditing standards, and GAO Yellow Book evidence workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["tax deadline deposit filing workflow", "payroll compliance authorization workflow", "statutory xbrl filing workflow", "equity compensation reporting workflow", "close and audit evidence workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["tax deadline monitor endpoint", "form 941 reconciliation endpoint", "i9 everify status endpoint", "xbrl validation endpoint", "sox control evidence endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["w2 wage file validation worker", "payroll overtime review worker", "edgar filing intake worker", "intercompany reconciliation worker", "audit evidence request worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["tax filing caveat reviewer", "payroll compliance exception reviewer", "statutory filing validation explainer", "equity disclosure threshold reviewer", "audit evidence chain-of-custody reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["tax payroll MCP tool", "statutory filing MCP tool", "equity reporting MCP tool", "close management MCP tool", "audit evidence MCP tool"])
    write_json(ROOT / "catalog" / "tax-payroll-statutory-equity-close-audit-patterns.json", {"schema": "common-capability-actions.tax_payroll_statutory_equity_close_audit_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "tax-payroll-statutory-equity-close-audit-worker-actions.md").write_text(f"""# Tax, Payroll Compliance, Statutory Reporting, Equity Compensation, Close Management, And Audit Worker Actions

Batch 74 completed: `{NOW}`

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

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "tax-payroll-statutory-equity-close-audit.md"
    marker = "## Batch 74 Expansion"
    text = path.read_text() if path.exists() else "# Tax / Payroll / Statutory / Equity / Close / Audit Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 74 report:

```text
/home/username/code_projects/common-capability-actions/reports/tax-payroll-statutory-equity-close-audit-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 74 added tax, payroll compliance, statutory reporting, equity
compensation, close management, and audit workflow actions. High-fit additions
include tax deadline monitoring, payroll deposit schedules, Form 941
reconciliation, W-2/W-3 validation, 1099 reporting, vendor TIN/backup
withholding, tax exemption/VAT support, FLSA wage-hour review, withholding
onboarding, I-9/E-Verify, garnishment limits, payroll jurisdiction mapping,
EDGAR intake, XBRL validation, ESEF package validation, IFRS disclosure mapping,
Form 3921/3922 reporting, Rule 701 threshold review, Section 16 filing, close
tasks, intercompany reconciliation, accrual review, SOX control evidence, and
Yellow Book evidence requests.

Strategic finding:

Teleon should treat tax, payroll, statutory reporting, close, equity, and audit
automation as evidence-first workflow. Agents need period, form, filer/entity,
employee/participant, source support, tax/filing/payment status, signer,
preparer/reviewer, privacy scope, materiality, exception, remediation, and chain
of custody before claiming filing readiness, payroll compliance, close
completion, equity reporting, or audit evidence sufficiency.

No packages were installed. No tax, payroll, statutory filing, equity admin,
audit, cloud, paid API, secret, browser, container, or production finance system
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
        "IRS, EFTPS, SSA, DOL, USCIS, E-Verify, HMRC, SST, SEC, IFRS, ESMA, eCFR, PCAOB, and GAO official sources",
        "Tax and payroll workflows covering deadlines, deposits, 941, W-2/W-3, 1099, TIN/backup withholding, VAT/exemptions, FLSA, I-9/E-Verify, garnishments, and work-location tax mapping",
        "Statutory, equity, close, and audit workflows covering EDGAR, XBRL, ESEF, IFRS taxonomy, 3921/3922, Rule 701, Section 16, close tasks, intercompany, accruals, SOX controls, and audit evidence",
    ]
    state["batch_74"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/tax-payroll-statutory-equity-close-audit-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_74"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 74 - Tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows"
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
- Added `catalog/tax-payroll-statutory-equity-close-audit-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/tax-payroll-statutory-equity-close-audit-worker-actions.md`.
- Added `use-cases/tax-payroll-statutory-equity-close-audit.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Tax workflows need form/version, period, taxpayer/entity, payment/filing,
  recipient, and reviewer receipts.
- Payroll workflows need employee scope, effective date, wage-hour,
  work-authorization, deduction-limit, work-location, and privacy receipts.
- Statutory and equity workflows need filer/entity, taxonomy, package,
  transaction, FMV/price, threshold, signer, deadline, and legal/tax review.
- Close and audit workflows need period, population, source support,
  preparer/reviewer, materiality, exception, remediation, and chain of custody.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No IRS, SSA, DOL, USCIS, E-Verify, HMRC, SEC, IFRS, ESMA, PCAOB, GAO,
  payroll provider, tax-filing provider, equity admin, statutory filing
  system, audit system, cloud resource, paid API, secret, browser, container,
  or production finance system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 74" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 74

Completed tax, payroll compliance, statutory reporting, equity compensation,
close management, and audit workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/tax-payroll-statutory-equity-close-audit-worker-actions.md
```

New high-fit tax/payroll/statutory/close/audit candidates:

- `tax.form_941_reconciliation_packet`
- `tax.w2_w3_wage_file_validation_packet`
- `tax.form_1099_nec_misc_packet`
- `tax.vendor_tin_backup_withholding_packet`
- `payroll.flsa_overtime_minimum_wage_packet`
- `payroll.i9_everify_work_authorization_packet`
- `payroll.garnishment_deduction_limit_packet`
- `statutory.sec_edgar_filing_intake_packet`
- `statutory.xbrl_tagging_validation_packet`
- `statutory.esef_annual_report_package_packet`
- `equity.rule701_disclosure_threshold_packet`
- `equity.section16_ownership_filing_packet`
- `close.month_end_close_task_evidence_packet`
- `close.intercompany_reconciliation_packet`
- `audit.sox_control_evidence_packet`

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
