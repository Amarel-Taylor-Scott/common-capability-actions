# Finance, Billing, Payments, Invoicing, Tax, Procurement, And Accounting Worker Actions

Batch completed: `2026-06-10T01:31:52Z`

This slice extends the billing/revenue catalog into finance back-office
workflows: AP, procurement, supplier onboarding, payment approval, bank
reconciliation, expenses, GL, period close, tax, e-invoicing, and cash
application.

## Sources

- Stripe Invoices API: https://docs.stripe.com/api/invoices
- Stripe Treasury Outbound Payments API: https://docs.stripe.com/api/treasury/outbound_payments
- Stripe Tax: https://docs.stripe.com/tax
- Plaid Transactions: https://plaid.com/docs/transactions/
- Xero Accounting API Invoices: https://developer.xero.com/documentation/api/accounting/invoices
- Xero Accounting API Bank Transactions: https://developer.xero.com/documentation/api/accounting/banktransactions
- QuickBooks Online Bill API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill
- QuickBooks Online PurchaseOrder API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchaseorder
- QuickBooks Online JournalEntry API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/journalentry
- QuickBooks Online Vendor API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor
- Peppol BIS Billing 3.0: https://docs.peppol.eu/poacc/billing/3.0/
- ISO 20022 Message Definitions: https://www.iso20022.org/iso-20022-message-definitions
- IRS Form W-9: https://www.irs.gov/forms-pubs/about-form-w-9
- IRS Form 1099-NEC: https://www.irs.gov/forms-pubs/about-form-1099-nec
- IRS TIN Matching: https://www.irs.gov/tax-professionals/taxpayer-identification-number-tin-matching
- Odoo Accounting: https://www.odoo.com/documentation/18.0/applications/finance/accounting.html
- Odoo Expenses: https://www.odoo.com/documentation/18.0/applications/finance/expenses.html
- Coupa Purchase Orders: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/purchase-orders-api
- Coupa Invoices: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/invoices-api
- Lago Documentation: https://docs.getlago.com/
- OpenMeter Documentation: https://openmeter.io/docs

## New Actions

- `accounting.ap_bill_capture_validation` (50/50): Validate accounts-payable bill fields, supplier, due date, currency, tax, line items, attachments, duplicate keys, and approval route.
- `accounting.purchase_order_three_way_match` (50/50): Match purchase order, receipt/goods evidence, and supplier invoice by item, quantity, price, tax, freight, tolerance, and exception status.
- `procurement.requisition_budget_policy_check` (49/50): Check purchase requisition requester, cost center, budget, category, supplier, approval chain, spend threshold, and policy exceptions.
- `procurement.purchase_order_change_order_review` (48/50): Review PO changes for line, quantity, price, delivery date, supplier, approval impact, budget impact, and downstream invoice variance.
- `procurement.supplier_onboarding_tax_bank_review` (50/50): Review supplier onboarding with legal name, address, tax form, TIN status, bank-account handle, sanctions/source checks, and approver evidence.
- `procurement.supplier_bank_account_change_gate` (50/50): Gate supplier bank-account changes with requester, old/new account handle hashes, verification, callback evidence, payment hold, and approver decision.
- `treasury.outbound_payment_approval_pack` (50/50): Prepare outbound payment evidence with beneficiary, bank handle, amount, currency, purpose, source balance, approval, sanctions, and cutoff status.
- `treasury.iso20022_payment_file_validation` (49/50): Validate ISO 20022 payment file message type, debtor/creditor fields, amounts, currencies, remittance info, control totals, and bank cutover decision.
- `treasury.bank_statement_balance_import_check` (49/50): Import bank statement or transaction feed with account scope, opening/closing balance, transaction count, pending/posted state, cursor, and freshness receipts.
- `treasury.bank_transaction_reconciliation_match` (50/50): Match bank transactions to invoices, bills, payouts, fees, refunds, transfers, and journal entries with confidence, variance, and review status.
- `expense.card_transaction_policy_review` (48/50): Review card transactions for employee, merchant, category, amount, receipt requirement, spend policy, tax treatment, and approval routing.
- `expense.receipt_expense_match_review` (48/50): Match receipt OCR/extraction to expense or card transaction with merchant, date, amount, tax, tip, currency, attendee, and exception receipts.
- `accounting.gl_journal_entry_approval_gate` (50/50): Gate journal entries by debit/credit balance, accounts, entity, period, supporting evidence, preparer, approver, reversal status, and materiality.
- `accounting.period_close_checklist_receipt` (49/50): Track period-close tasks, reconciliations, accruals, deferrals, approvals, locked periods, late entries, and close decision receipts.
- `accounting.chart_of_accounts_mapping_review` (48/50): Review chart-of-accounts mapping across systems with account type, normal balance, tax category, entity, cost center, and unmapped accounts.
- `accounting.intercompany_elimination_packet` (47/50): Prepare intercompany elimination evidence with entities, reciprocal accounts, currencies, FX rates, invoices, variances, and reviewer decision.
- `accounting.fx_rate_revaluation_snapshot` (47/50): Snapshot foreign-currency balances, rate source, revaluation date, unrealized gain/loss, accounts, period, and approval decision.
- `accounting.ar_ap_aging_snapshot` (48/50): Snapshot receivables and payables aging buckets with invoice/bill status, due dates, disputed amounts, credits, contacts, and freshness status.
- `accounting.cashflow_forecast_input_pack` (48/50): Assemble forecast inputs from cash balance, AR, AP, subscriptions, payroll/reserved items, expected payouts, confidence, and assumption receipts.
- `tax.vat_gst_invoice_validation_receipt` (49/50): Validate VAT/GST invoice fields, supplier/customer tax IDs, jurisdiction, line tax codes, totals, exemptions, reverse charge, and e-invoice rules.
- `tax.vendor_w9_1099_classification_packet` (49/50): Review vendor W-9 status, entity type, exemption codes, reportable payments, 1099-NEC classification, backup withholding, and review decision.
- `tax.tin_matching_preflight_packet` (48/50): Prepare TIN matching preflight with legal name, TIN handle, vendor scope, consent/source form, result status, and remediation route without exposing TIN.
- `tax.sales_tax_nexus_threshold_monitor` (48/50): Monitor sales-tax nexus or registration thresholds with jurisdiction, transaction totals, taxable sales, product categories, registration status, and alert decision.
- `accounting.einvoice_peppol_ubl_validation` (49/50): Validate Peppol/UBL e-invoice structure, business rules, parties, endpoints, tax totals, line totals, references, and transport-readiness receipt.
- `ar.customer_payment_cash_application_match` (49/50): Match customer payments to open invoices using remittance references, customer, amount, currency, fees, partial payment, overpayment, and variance receipts.

## Highest-Fit Candidates

- `accounting.ap_bill_capture_validation` - AP Bill Capture Validation
- `accounting.gl_journal_entry_approval_gate` - GL Journal Entry Approval Gate
- `accounting.purchase_order_three_way_match` - Purchase Order Three-Way Match
- `procurement.supplier_bank_account_change_gate` - Supplier Bank Account Change Gate
- `procurement.supplier_onboarding_tax_bank_review` - Supplier Onboarding Tax Bank Review
- `treasury.bank_transaction_reconciliation_match` - Bank Transaction Reconciliation Match
- `treasury.outbound_payment_approval_pack` - Outbound Payment Approval Pack
- `accounting.einvoice_peppol_ubl_validation` - E-Invoice Peppol UBL Validation
- `accounting.period_close_checklist_receipt` - Accounting Period Close Checklist Receipt
- `ar.customer_payment_cash_application_match` - Customer Payment Cash Application Match
- `procurement.requisition_budget_policy_check` - Requisition Budget Policy Check
- `tax.vat_gst_invoice_validation_receipt` - VAT GST Invoice Validation Receipt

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
