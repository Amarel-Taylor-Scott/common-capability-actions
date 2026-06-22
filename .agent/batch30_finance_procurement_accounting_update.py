#!/usr/bin/env python3
"""Append Batch 30 finance, billing, payments, invoicing, tax, procurement, and accounting actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:31:52Z"
BATCH = 30
SLICE = "finance, billing, payments, invoicing, tax, procurement, and accounting worker actions"
NEXT_SLICE = "sales, marketing, CRM, growth, customer-success, and revenue-operations worker actions"

SCORE_FIELDS = ["frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability", "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability"]

SOURCES = [
    ("stripe.api_invoices", "Stripe Invoices API", "https://docs.stripe.com/api/invoices", "Stripe", "Invoice object, lifecycle endpoints, and invoice event documentation."),
    ("stripe.treasury_outbound", "Stripe Treasury Outbound Payments API", "https://docs.stripe.com/api/treasury/outbound_payments", "Stripe", "OutboundPayment API for moving funds to external accounts."),
    ("stripe.tax_overview", "Stripe Tax", "https://docs.stripe.com/tax", "Stripe", "Tax calculation, registration, filing, threshold, and product tax-code docs."),
    ("plaid.transactions_intro", "Plaid Transactions", "https://plaid.com/docs/transactions/", "Plaid", "Transactions sync, cursor, webhook, transaction state, and category docs."),
    ("xero.invoices", "Xero Accounting API Invoices", "https://developer.xero.com/documentation/api/accounting/invoices", "Xero", "Xero invoice API docs."),
    ("xero.banktransactions", "Xero Accounting API Bank Transactions", "https://developer.xero.com/documentation/api/accounting/banktransactions", "Xero", "Xero bank transaction API docs."),
    ("intuit.qbo_bill", "QuickBooks Online Bill API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill", "Intuit", "QuickBooks Online Bill entity API docs."),
    ("intuit.qbo_purchaseorder", "QuickBooks Online PurchaseOrder API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchaseorder", "Intuit", "QuickBooks Online PurchaseOrder API docs."),
    ("intuit.qbo_journalentry", "QuickBooks Online JournalEntry API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/journalentry", "Intuit", "QuickBooks Online JournalEntry API docs."),
    ("intuit.qbo_vendor", "QuickBooks Online Vendor API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor", "Intuit", "QuickBooks Online Vendor API docs."),
    ("peppol.billing_3", "Peppol BIS Billing 3.0", "https://docs.peppol.eu/poacc/billing/3.0/", "OpenPeppol", "Peppol e-invoicing billing specification."),
    ("iso20022.message_definitions", "ISO 20022 Message Definitions", "https://www.iso20022.org/iso-20022-message-definitions", "ISO 20022", "ISO 20022 message definition catalogue."),
    ("irs.form_w9", "IRS Form W-9", "https://www.irs.gov/forms-pubs/about-form-w-9", "IRS", "Form W-9 official information."),
    ("irs.form_1099_nec", "IRS Form 1099-NEC", "https://www.irs.gov/forms-pubs/about-form-1099-nec", "IRS", "Form 1099-NEC official information."),
    ("irs.tin_matching", "IRS TIN Matching", "https://www.irs.gov/tax-professionals/taxpayer-identification-number-tin-matching", "IRS", "IRS TIN matching program information."),
    ("odoo.accounting", "Odoo Accounting", "https://www.odoo.com/documentation/18.0/applications/finance/accounting.html", "Odoo", "Odoo accounting documentation."),
    ("odoo.expenses", "Odoo Expenses", "https://www.odoo.com/documentation/18.0/applications/finance/expenses.html", "Odoo", "Odoo expense management documentation."),
    ("coupa.purchase_orders", "Coupa Purchase Orders", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/purchase-orders-api", "Coupa", "Coupa purchase order API documentation."),
    ("coupa.invoices", "Coupa Invoices", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/invoices-api", "Coupa", "Coupa invoice API documentation."),
    ("lago.docs", "Lago Documentation", "https://docs.getlago.com/", "Lago", "Open-source billing and usage-based billing documentation."),
    ("openmeter.docs", "OpenMeter Documentation", "https://openmeter.io/docs", "OpenMeter", "Metering and usage-billing documentation."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def source_entries() -> list[dict[str, object]]:
    return [{"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes} for sid, title, url, publisher, notes in SOURCES]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["scope_hash", "source_count", "decision"]))
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_finance_procurement_or_accounting_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_financial_mutation_missing_evidence_or_material_variance_to_human_review")),
        "success_criteria": list(spec.get("success", [f"{receipts[0]}_recorded", "source_handles_recorded", "decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + source_object_hash + policy_version")),
        "retry_strategy": "retry_read_only_finance_procurement_or_accounting_worker_with_same_scope_and_policy_hash",
        "dlq_strategy": "dead_letter_unverifiable_material_or_policy_blocked_finance_record_after_retry_budget",
        "security_policy": {"secrets_required": False, "forbidden": list(spec.get("forbidden", ["mutate_financial_record_without_approval", "invent_amount_or_tax_treatment", "drop_source_evidence"]))},
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "accounting.ap_bill_capture_validation", "name": "AP Bill Capture Validation", "cat": "finance_accounting", "score": 50, "sources": ["intuit.qbo_bill", "xero.invoices", "peppol.billing_3"], "one": "Validate accounts-payable bill fields, supplier, due date, currency, tax, line items, attachments, duplicate keys, and approval route.", "problem": "Agents need bill evidence before creating payables or routing payments.", "receipts": ["vendor_hash", "bill_number", "amount", "currency", "decision"], "forbidden": ["create_bill_without_vendor_match", "ignore_duplicate_invoice_number", "invent_tax_or_due_date"], "idem": "vendor_hash + bill_number + amount + bill_date"},
    {"id": "accounting.purchase_order_three_way_match", "name": "Purchase Order Three-Way Match", "cat": "finance_accounting", "score": 50, "sources": ["intuit.qbo_purchaseorder", "coupa.purchase_orders", "coupa.invoices"], "one": "Match purchase order, receipt/goods evidence, and supplier invoice by item, quantity, price, tax, freight, tolerance, and exception status.", "problem": "Agents need deterministic three-way match receipts before approving supplier invoices.", "receipts": ["po_hash", "receipt_hash", "invoice_hash", "variance_count", "decision"], "forbidden": ["approve_invoice_with_material_variance", "drop_receipt_evidence", "change_po_without_owner"], "runtimes": ["local_function", "queue_worker", "k8s_job", "human_review"], "idem": "po_hash + receipt_hash + invoice_hash + tolerance_policy_hash"},
    {"id": "procurement.requisition_budget_policy_check", "name": "Requisition Budget Policy Check", "cat": "human_approval_review", "score": 49, "sources": ["coupa.purchase_orders", "odoo.accounting"], "one": "Check purchase requisition requester, cost center, budget, category, supplier, approval chain, spend threshold, and policy exceptions.", "problem": "Agents need spend-control receipts before converting requests into POs.", "receipts": ["requester_hash", "cost_center", "amount", "budget_status", "decision"], "forbidden": ["approve_spend_without_budget", "split_purchase_to_avoid_threshold", "hide_exception"]},
    {"id": "procurement.purchase_order_change_order_review", "name": "Purchase Order Change Order Review", "cat": "human_approval_review", "score": 48, "sources": ["intuit.qbo_purchaseorder", "coupa.purchase_orders"], "one": "Review PO changes for line, quantity, price, delivery date, supplier, approval impact, budget impact, and downstream invoice variance.", "problem": "Agents need change-order evidence before altering procurement commitments.", "receipts": ["po_hash", "old_po_hash", "new_po_hash", "delta_amount", "decision"], "forbidden": ["change_committed_po_without_approval", "hide_price_or_quantity_delta", "ignore_budget_impact"]},
    {"id": "procurement.supplier_onboarding_tax_bank_review", "name": "Supplier Onboarding Tax Bank Review", "cat": "security_compliance", "score": 50, "sources": ["intuit.qbo_vendor", "irs.form_w9", "irs.tin_matching"], "one": "Review supplier onboarding with legal name, address, tax form, TIN status, bank-account handle, sanctions/source checks, and approver evidence.", "problem": "Agents need vendor master-data gates before enabling payments.", "receipts": ["vendor_hash", "tax_form_status", "tin_match_status", "bank_handle_hash", "decision"], "forbidden": ["store_raw_bank_account_in_agent_context", "approve_vendor_without_tax_review", "skip_sanctions_or_owner_review"]},
    {"id": "procurement.supplier_bank_account_change_gate", "name": "Supplier Bank Account Change Gate", "cat": "human_approval_review", "score": 50, "sources": ["intuit.qbo_vendor", "stripe.treasury_outbound", "iso20022.message_definitions"], "one": "Gate supplier bank-account changes with requester, old/new account handle hashes, verification, callback evidence, payment hold, and approver decision.", "problem": "Agents need anti-fraud approval packets before changing where money is sent.", "receipts": ["vendor_hash", "old_account_handle", "new_account_handle", "verification_status", "decision"], "forbidden": ["change_bank_account_without_callback", "show_full_account_number", "release_payment_during_unapproved_change"]},
    {"id": "treasury.outbound_payment_approval_pack", "name": "Outbound Payment Approval Pack", "cat": "human_approval_review", "score": 50, "sources": ["stripe.treasury_outbound", "iso20022.message_definitions"], "one": "Prepare outbound payment evidence with beneficiary, bank handle, amount, currency, purpose, source balance, approval, sanctions, and cutoff status.", "problem": "Agents must not initiate money movement without approval and audit evidence.", "receipts": ["beneficiary_hash", "amount", "currency", "purpose_hash", "decision"], "forbidden": ["send_payment_without_approval", "ignore_sanctions_or_bank_change_hold", "log_full_bank_details"], "runtimes": ["durable_workflow", "queue_worker", "cloud_function", "human_review"]},
    {"id": "treasury.iso20022_payment_file_validation", "name": "ISO 20022 Payment File Validation", "cat": "data_validation", "score": 49, "sources": ["iso20022.message_definitions"], "one": "Validate ISO 20022 payment file message type, debtor/creditor fields, amounts, currencies, remittance info, control totals, and bank cutover decision.", "problem": "Agents need payment-file receipts before bank upload or treasury workflow handoff.", "receipts": ["message_type", "payment_count", "control_total", "currency_count", "decision"], "forbidden": ["upload_invalid_payment_file", "ignore_control_total_mismatch", "drop_remittance_reference"], "runtimes": ["local_job", "queue_worker", "k8s_job", "human_review"]},
    {"id": "treasury.bank_statement_balance_import_check", "name": "Bank Statement Balance Import Check", "cat": "data_ingestion", "score": 49, "sources": ["plaid.transactions_intro", "xero.banktransactions", "odoo.accounting"], "one": "Import bank statement or transaction feed with account scope, opening/closing balance, transaction count, pending/posted state, cursor, and freshness receipts.", "problem": "Agents need bank-feed evidence before reconciling cash or cash forecasts.", "receipts": ["account_hash", "opening_balance", "closing_balance", "transaction_count", "freshness_status"], "forbidden": ["merge_personal_bank_data_without_scope", "overwrite_cursor_without_receipt", "ignore_balance_mismatch"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "k8s_job"]},
    {"id": "treasury.bank_transaction_reconciliation_match", "name": "Bank Transaction Reconciliation Match", "cat": "finance_accounting", "score": 50, "sources": ["plaid.transactions_intro", "xero.banktransactions", "odoo.accounting"], "one": "Match bank transactions to invoices, bills, payouts, fees, refunds, transfers, and journal entries with confidence, variance, and review status.", "problem": "Agents need match evidence before marking cash, AR, or AP as reconciled.", "receipts": ["bank_transaction_hash", "candidate_count", "match_confidence", "variance", "decision"], "forbidden": ["mark_reconciled_without_match_evidence", "ignore_duplicate_bank_transaction", "hide_variance"]},
    {"id": "expense.card_transaction_policy_review", "name": "Card Transaction Policy Review", "cat": "finance_accounting", "score": 48, "sources": ["plaid.transactions_intro", "odoo.expenses"], "one": "Review card transactions for employee, merchant, category, amount, receipt requirement, spend policy, tax treatment, and approval routing.", "problem": "Agents need expense policy receipts before reimbursement or corporate-card approval.", "receipts": ["employee_hash", "merchant", "amount", "category", "decision"], "forbidden": ["approve_out_of_policy_expense_without_review", "store_card_sensitive_data", "invent_missing_receipt"]},
    {"id": "expense.receipt_expense_match_review", "name": "Receipt Expense Match Review", "cat": "document_decomposition", "score": 48, "sources": ["odoo.expenses", "plaid.transactions_intro"], "one": "Match receipt OCR/extraction to expense or card transaction with merchant, date, amount, tax, tip, currency, attendee, and exception receipts.", "problem": "Agents need document-to-transaction evidence before approving expense claims.", "receipts": ["receipt_hash", "transaction_hash", "match_confidence", "exception_count", "decision"], "forbidden": ["approve_receipt_without_transaction_match", "drop_tax_or_tip_difference", "expose_card_number"]},
    {"id": "accounting.gl_journal_entry_approval_gate", "name": "GL Journal Entry Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["intuit.qbo_journalentry", "odoo.accounting"], "one": "Gate journal entries by debit/credit balance, accounts, entity, period, supporting evidence, preparer, approver, reversal status, and materiality.", "problem": "Agents must not post or alter GL entries without balanced, supported, approved evidence.", "receipts": ["journal_hash", "debit_total", "credit_total", "period", "decision"], "forbidden": ["post_unbalanced_journal", "book_without_supporting_evidence", "backdate_without_approval"], "runtimes": ["durable_workflow", "queue_worker", "local_function", "human_review"]},
    {"id": "accounting.period_close_checklist_receipt", "name": "Accounting Period Close Checklist Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["odoo.accounting", "xero.invoices", "intuit.qbo_journalentry"], "one": "Track period-close tasks, reconciliations, accruals, deferrals, approvals, locked periods, late entries, and close decision receipts.", "problem": "Agents need close-state evidence before finance reporting or metric snapshots.", "receipts": ["period", "task_count", "open_exception_count", "locked_status", "decision"], "forbidden": ["close_period_with_open_material_exception", "post_after_lock_without_approval", "hide_late_entry"]},
    {"id": "accounting.chart_of_accounts_mapping_review", "name": "Chart Of Accounts Mapping Review", "cat": "data_validation", "score": 48, "sources": ["odoo.accounting", "intuit.qbo_journalentry"], "one": "Review chart-of-accounts mapping across systems with account type, normal balance, tax category, entity, cost center, and unmapped accounts.", "problem": "Agents need mapping receipts before sync, migration, or reporting across ledgers.", "receipts": ["mapping_hash", "account_count", "unmapped_count", "conflict_count", "decision"], "forbidden": ["map_account_without_type_check", "hide_unmapped_account", "mix_cash_and_accrual_without_label"]},
    {"id": "accounting.intercompany_elimination_packet", "name": "Intercompany Elimination Packet", "cat": "finance_accounting", "score": 47, "sources": ["odoo.accounting", "intuit.qbo_journalentry"], "one": "Prepare intercompany elimination evidence with entities, reciprocal accounts, currencies, FX rates, invoices, variances, and reviewer decision.", "problem": "Agents need structured consolidation evidence before proposing elimination entries.", "receipts": ["group_hash", "entity_count", "reciprocal_pair_count", "variance_total", "decision"], "forbidden": ["post_elimination_without_counterparty_match", "ignore_fx_difference", "hide_unmatched_intercompany_balance"]},
    {"id": "accounting.fx_rate_revaluation_snapshot", "name": "FX Rate Revaluation Snapshot", "cat": "finance_accounting", "score": 47, "sources": ["odoo.accounting", "xero.banktransactions"], "one": "Snapshot foreign-currency balances, rate source, revaluation date, unrealized gain/loss, accounts, period, and approval decision.", "problem": "Agents need FX evidence before revaluing balances or explaining currency variance.", "receipts": ["period", "currency_count", "rate_source", "gain_loss_total", "decision"], "forbidden": ["use_unapproved_fx_rate", "revalue_closed_period_without_review", "hide_rate_source"]},
    {"id": "accounting.ar_ap_aging_snapshot", "name": "AR AP Aging Snapshot", "cat": "context_freshness", "score": 48, "sources": ["stripe.api_invoices", "xero.invoices", "intuit.qbo_bill"], "one": "Snapshot receivables and payables aging buckets with invoice/bill status, due dates, disputed amounts, credits, contacts, and freshness status.", "problem": "Agents need aging evidence before collections, payment runs, cash forecasts, or finance summaries.", "receipts": ["period", "ar_total", "ap_total", "overdue_count", "freshness_status"], "forbidden": ["send_collections_without_policy", "pay_disputed_bill_without_review", "mix_stale_invoice_state"]},
    {"id": "accounting.cashflow_forecast_input_pack", "name": "Cashflow Forecast Input Pack", "cat": "context_verification", "score": 48, "sources": ["stripe.api_invoices", "plaid.transactions_intro", "xero.banktransactions", "intuit.qbo_bill"], "one": "Assemble forecast inputs from cash balance, AR, AP, subscriptions, payroll/reserved items, expected payouts, confidence, and assumption receipts.", "problem": "Agents need source-handled assumptions before forecasting cash or recommending spend.", "receipts": ["forecast_window", "source_count", "assumption_hash", "confidence", "decision"], "forbidden": ["present_forecast_as_certain", "hide_assumptions", "ignore_restricted_cash"]},
    {"id": "tax.vat_gst_invoice_validation_receipt", "name": "VAT GST Invoice Validation Receipt", "cat": "security_compliance", "score": 49, "sources": ["peppol.billing_3", "stripe.tax_overview", "xero.invoices"], "one": "Validate VAT/GST invoice fields, supplier/customer tax IDs, jurisdiction, line tax codes, totals, exemptions, reverse charge, and e-invoice rules.", "problem": "Agents need invoice-tax validation receipts before filing, approving, or sending invoices.", "receipts": ["invoice_hash", "jurisdiction", "tax_total", "exception_count", "decision"], "forbidden": ["invent_tax_code", "send_noncompliant_tax_invoice", "ignore_total_mismatch"]},
    {"id": "tax.vendor_w9_1099_classification_packet", "name": "Vendor W-9 1099 Classification Packet", "cat": "security_compliance", "score": 49, "sources": ["irs.form_w9", "irs.form_1099_nec", "intuit.qbo_vendor"], "one": "Review vendor W-9 status, entity type, exemption codes, reportable payments, 1099-NEC classification, backup withholding, and review decision.", "problem": "Agents need tax-form evidence before vendor payments and year-end reporting.", "receipts": ["vendor_hash", "w9_status", "entity_type", "reportable_amount", "decision"], "forbidden": ["classify_vendor_without_tax_form", "expose_tin_in_agent_context", "skip_backup_withholding_warning"]},
    {"id": "tax.tin_matching_preflight_packet", "name": "TIN Matching Preflight Packet", "cat": "security_compliance", "score": 48, "sources": ["irs.tin_matching", "irs.form_w9"], "one": "Prepare TIN matching preflight with legal name, TIN handle, vendor scope, consent/source form, result status, and remediation route without exposing TIN.", "problem": "Agents need TIN-match evidence without handling raw taxpayer identifiers.", "receipts": ["vendor_hash", "tin_handle_hash", "name_hash", "match_status", "decision"], "forbidden": ["store_raw_tin", "run_match_without_authorized_source", "ignore_mismatch_remediation"]},
    {"id": "tax.sales_tax_nexus_threshold_monitor", "name": "Sales Tax Nexus Threshold Monitor", "cat": "context_freshness", "score": 48, "sources": ["stripe.tax_overview"], "one": "Monitor sales-tax nexus or registration thresholds with jurisdiction, transaction totals, taxable sales, product categories, registration status, and alert decision.", "problem": "Agents need threshold evidence before recommending tax registration or billing changes.", "receipts": ["jurisdiction", "window", "taxable_sales", "threshold_status", "decision"], "forbidden": ["claim_tax_obligation_without_threshold_source", "ignore_registration_status", "hide_jurisdiction_scope"]},
    {"id": "accounting.einvoice_peppol_ubl_validation", "name": "E-Invoice Peppol UBL Validation", "cat": "data_validation", "score": 49, "sources": ["peppol.billing_3", "iso20022.message_definitions"], "one": "Validate Peppol/UBL e-invoice structure, business rules, parties, endpoints, tax totals, line totals, references, and transport-readiness receipt.", "problem": "Agents need e-invoice validation evidence before sending or ingesting structured invoices.", "receipts": ["invoice_hash", "profile_id", "endpoint_id_hash", "rule_failure_count", "decision"], "forbidden": ["send_invalid_einvoice", "ignore_endpoint_mismatch", "drop_validation_errors"]},
    {"id": "ar.customer_payment_cash_application_match", "name": "Customer Payment Cash Application Match", "cat": "finance_accounting", "score": 49, "sources": ["stripe.api_invoices", "xero.banktransactions", "plaid.transactions_intro"], "one": "Match customer payments to open invoices using remittance references, customer, amount, currency, fees, partial payment, overpayment, and variance receipts.", "problem": "Agents need cash-application evidence before closing receivables or applying credits.", "receipts": ["payment_hash", "invoice_candidate_count", "matched_invoice_id", "variance", "decision"], "forbidden": ["apply_cash_without_invoice_match", "ignore_overpayment", "hide_fee_or_currency_variance"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "invoice, bill, purchase order, journal, or bank transaction mutated without source object, approval, idempotency key, and audit receipt", "url": URLS["intuit.qbo_bill"], "reason": "Finance records have legal, tax, cash, and reporting consequences when changed incorrectly.", "risk": "destructive", "safe_alternative": "Use AP bill, PO match, journal approval, and bank reconciliation receipts before mutation."},
    {"item": "supplier bank-account or outbound payment action executed without callback/verification, approval, sanctions/tax checks, and no-raw-bank-data policy", "url": URLS["stripe.treasury_outbound"], "reason": "Money movement and supplier master-data changes are high-fraud workflows.", "risk": "privacy", "safe_alternative": "Use supplier bank-change gates and outbound payment approval packets."},
    {"item": "tax, VAT/GST, 1099, TIN, or nexus conclusion generated from model memory without official source, jurisdiction, form, threshold, and reviewer receipt", "url": URLS["irs.form_w9"], "reason": "Tax classifications and obligations are jurisdictional and evidence-sensitive.", "risk": "unsafe", "safe_alternative": "Use tax validation, W-9/1099 classification, TIN preflight, and nexus monitoring receipts."},
    {"item": "expense, receipt, or card transaction approved without transaction match, receipt evidence, spend policy, tax handling, and exception routing", "url": URLS["odoo.expenses"], "reason": "Expense automation can reimburse invalid claims or leak card data if evidence is weak.", "risk": "privacy", "safe_alternative": "Use card transaction policy and receipt-expense match review packets."},
    {"item": "cash forecast, aging, revenue, or close metric published without definition version, data freshness, source lineage, material exceptions, and assumption receipt", "url": URLS["odoo.accounting"], "reason": "Finance summaries are often treated as truth and can drive spend or investor/customer decisions.", "risk": "unsafe", "safe_alternative": "Use aging, cashflow, period close, and metric input packets with source handles and assumptions."},
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({"action_id": a["action_id"], "display_name": a["display_name"], "category": a["category"], "teleon_fit_score": a["teleon_fit_score"], "primary_runtime": (a.get("runtime_classes") or [""])[0], "source_count": len(a.get("source_urls") or [])})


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
    marker = "## Batch 30 - Finance, billing, payments, invoicing, tax, procurement, and accounting"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for AP, procurement, payment approval, bank reconciliation, expenses, GL accounting, tax, e-invoicing, and finance close workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["procure-to-pay approval workflow", "bank reconciliation workflow", "period close workflow", "tax compliance preflight workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["AP bill validation endpoint", "supplier bank change review endpoint", "bank transaction match endpoint", "tax preflight endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["three-way match worker", "payment file validation worker", "cash application worker", "period close evidence worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["finance variance explanation", "tax evidence summary", "procurement exception summary", "cash forecast assumption review"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["finance reconciliation MCP tool", "procurement review MCP tool", "tax preflight MCP tool", "accounting close MCP tool"])
    write_json(ROOT / "catalog" / "finance-procurement-accounting-patterns.json", {"schema": "common-capability-actions.finance_procurement_accounting_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "finance-procurement-accounting-worker-actions.md").write_text(f"""# Finance, Billing, Payments, Invoicing, Tax, Procurement, And Accounting Worker Actions

Batch completed: `{NOW}`

This slice extends the billing/revenue catalog into finance back-office
workflows: AP, procurement, supplier onboarding, payment approval, bank
reconciliation, expenses, GL, period close, tax, e-invoicing, and cash
application.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Finance agents should prepare evidence and approvals before mutation. Bills,
  POs, journals, payment files, bank reconciliations, tax forms, and supplier
  records need source handles, idempotency, materiality, and review receipts.
- Procure-to-pay is a strong Teleon domain because each step is contract-like:
  requisition, PO, receipt, invoice, approval, payment, reconciliation.
- Tax and e-invoicing capabilities must be jurisdiction- and source-backed.
  Model memory cannot decide VAT/GST, TIN, W-9/1099, nexus, or Peppol rules.
- Cash and accounting summaries should preserve assumptions, freshness, metric
  definitions, close status, and material exceptions.

## Honest Gaps

- No package was installed and no finance system, bank connection, payment API,
  procurement platform, tax service, accounting ledger, cloud resource, paid
  API, secret, browser, container, or production financial data was executed or
  called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local finance, accounting, banking,
  procurement, or tax integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 30 added finance, payments, procurement, invoicing, tax, and accounting
actions. High-fit additions include AP bill validation, three-way match,
supplier onboarding and bank-change gates, outbound payment approvals, ISO
20022 payment-file validation, bank reconciliation, GL journal approval, period
close receipts, VAT/GST invoice validation, W-9/1099/TIN packets, Peppol
e-invoice validation, and cash application matching.

Strategic finding:

Teleon should treat finance automation as proposal-first, receipt-backed
workflow. A stable CapabilityTask can use different ledgers, banks, payment
providers, tax systems, procurement systems, and invoice standards only when
amounts, sources, approvals, idempotency, tax assumptions, materiality, and
audit evidence are preserved.

No packages were installed. No finance system, bank connection, payment API,
procurement platform, tax service, accounting ledger, cloud resource, paid API,
secret, browser, container, or production financial data was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_30"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/finance-procurement-accounting-worker-actions.md", "source_focus": ["Stripe, Plaid, Xero, QuickBooks, Odoo, Lago, OpenMeter", "Peppol, ISO 20022, IRS W-9/1099/TIN, Stripe Tax", "Coupa procurement, AP bills, POs, supplier onboarding, GL, period close, and bank reconciliation"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_30"]["primary_report"], "source_focus": state["batch_30"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 30 - Finance, billing, payments, invoicing, tax, procurement, and accounting"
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
- Added `catalog/finance-procurement-accounting-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/finance-procurement-accounting-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Finance automation should be proposal-first when money, tax, bank, vendor, or GL state can change.
- Procurement and AP are naturally decomposable into requisition, PO, receipt, invoice, approval, payment, and reconciliation capabilities.
- Tax and e-invoicing tasks need official source, jurisdiction, threshold/form, and validation receipts.
- Finance summaries need assumptions, freshness, materiality, definition versions, and source lineage.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No finance system, bank connection, payment API, procurement platform, tax
  service, accounting ledger, cloud resource, paid API, secret, browser,
  container, or production financial data was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 30" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 30

Completed finance, billing, payments, invoicing, tax, procurement, and accounting worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/finance-procurement-accounting-worker-actions.md
```

New high-fit finance/procurement/accounting candidates:

- `accounting.ap_bill_capture_validation`
- `accounting.purchase_order_three_way_match`
- `procurement.supplier_onboarding_tax_bank_review`
- `procurement.supplier_bank_account_change_gate`
- `treasury.outbound_payment_approval_pack`
- `treasury.bank_transaction_reconciliation_match`
- `accounting.gl_journal_entry_approval_gate`
- `tax.vat_gst_invoice_validation_receipt`
- `accounting.einvoice_peppol_ubl_validation`
- `ar.customer_payment_cash_application_match`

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

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
