# Procurement, Vendor Management, Spend Approval, Purchase Order, Contract, And Accounts Payable Worker Actions

Batch completed: `2026-06-10T02:58:05Z`

This slice adds vendor onboarding, vendor dedupe, supplier risk screening,
spend request intake, approval routing, budget checks, requisitions, purchase
order creation and changes, goods receipt matching, invoice extraction, invoice
coding, three-way match, invoice approval, AP payment runs, AP exceptions,
expense policy review, card transaction coding, AP accruals, contract intake,
signature status, renewal alerts, SOW milestone acceptance, ERP sync
reconciliation, vendor payment-detail changes, and month-end AP close packets.

## Sources

- QuickBooks Online PurchaseOrder API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchaseorder
- QuickBooks Online Bill API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill
- QuickBooks Online Vendor API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor
- QuickBooks Online Purchase API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchase
- QuickBooks Online Account API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/account
- Xero Purchase Orders API: https://developer.xero.com/documentation/api/accounting/purchaseorders
- Xero Invoices API: https://developer.xero.com/documentation/api/accounting/invoices
- Xero Contacts API: https://developer.xero.com/documentation/api/accounting/contacts
- Xero Payments API: https://developer.xero.com/documentation/api/accounting/payments
- Xero Tracking Categories API: https://developer.xero.com/documentation/api/accounting/trackingcategories
- Ramp Developer API Index: https://docs.ramp.com/llms-api.txt
- Ramp Expense APIs: https://docs.ramp.com/llms-api.txt
- Ramp Bill Pay APIs: https://docs.ramp.com/llms-api.txt
- Ramp Vendor APIs: https://docs.ramp.com/llms-api.txt
- Coupa Core API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api
- Coupa Suppliers API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/suppliers-api
- Coupa Purchase Orders API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/purchase-orders-api
- Coupa Invoices API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/invoices-api
- SAP Ariba APIs: https://api.sap.com/package/SAPAribaAPIs/overview
- Oracle NetSuite SuiteTalk REST Web Services: https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1540391670.html
- NetSuite Purchase Order Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/purchaseorder.html
- NetSuite Vendor Bill Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/vendorbill.html
- Bill.com Developer Documentation: https://developer.bill.com/
- DocuSign eSignature Envelopes: https://developers.docusign.com/docs/esign-rest-api/esign101/concepts/envelopes/
- DocuSign Connect Webhooks: https://developers.docusign.com/platform/webhooks/connect/
- AWS Textract Analyze Expense: https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html

## New Actions

- `procurement.vendor_onboarding_packet` (50/50): Onboard vendors with legal name, tax fields, addresses, contacts, payment method boundary, owner, risk review, and master-data approval.
- `procurement.vendor_master_dedupe_packet` (49/50): Deduplicate vendor masters by legal name, aliases, tax ID, address, email/domain, payment profile, ERP IDs, and confidence.
- `procurement.supplier_risk_screen_packet` (48/50): Review supplier risk with business identity, geography, category, spend level, sanctions/insurance/compliance status, source evidence, and approver.
- `procurement.spend_request_intake_packet` (49/50): Normalize spend requests with requester, vendor, amount, currency, category, business purpose, budget, contract/quote attachment, and route.
- `procurement.approval_routing_policy_packet` (50/50): Route approvals by amount, category, department, budget owner, legal/security flags, vendor risk, exception status, and escalation path.
- `procurement.budget_availability_check_packet` (49/50): Check budget availability with department/cost center, account/category, committed spend, available balance, variance, and owner decision.
- `procurement.purchase_requisition_packet` (49/50): Prepare requisitions with vendor, items/services, quantities, amounts, delivery dates, requester, budget, attachments, and approval status.
- `procurement.purchase_order_creation_packet` (50/50): Create purchase orders with supplier, approved requisition, line items, taxes, currency, shipping, terms, owner, and ERP sync receipt.
- `procurement.purchase_order_change_packet` (48/50): Review PO changes with original PO, changed lines, amount/quantity/date deltas, supplier notice, budget impact, and approver.
- `procurement.goods_receipt_match_packet` (48/50): Match received goods/services against PO lines with quantity, delivery evidence, partial receipt, variance, requester confirmation, and exception status.
- `procurement.invoice_capture_extraction_packet` (49/50): Extract invoice fields with supplier, invoice number, dates, totals, taxes, line items, remittance details, confidence, and source document hash.
- `procurement.invoice_coding_packet` (49/50): Code invoices to accounts, cost centers, projects, tax codes, departments, approval routes, and accounting dimensions with source evidence.
- `procurement.three_way_match_packet` (50/50): Compare purchase order, goods/service receipt, and supplier invoice by vendor, PO lines, quantities, unit price, tax, totals, and tolerances.
- `procurement.invoice_approval_packet` (50/50): Route invoice approvals with vendor, amount, PO/match status, coding, requester, budget, policy exceptions, due date, and approver decision.
- `procurement.ap_payment_run_packet` (49/50): Prepare AP payment runs with approved bills, due dates, payment method, bank/payment boundary, cash forecast, remittance, and final approval.
- `procurement.expense_policy_review_packet` (48/50): Review employee expenses with merchant, amount, category, receipt, business purpose, policy rule, coding, approver, and exception status.
- `procurement.card_transaction_coding_packet` (48/50): Code card transactions with merchant, employee, receipt, GL account, department, tax, project, memo, policy exception, and sync receipt.
- `procurement.ap_accrual_packet` (48/50): Prepare AP accruals from received/unbilled POs, service periods, estimated amounts, cost centers, reversal timing, and evidence.
- `procurement.contract_intake_packet` (49/50): Intake procurement contracts with vendor, agreement type, spend, term, renewal, owners, signature status, related PO/request, and legal route.
- `procurement.contract_signature_status_packet` (48/50): Track contract signature status with envelope, recipients, routing order, completed documents, webhook event, effective date, and storage handoff.
- `procurement.contract_renewal_alert_packet` (48/50): Alert contract renewals with vendor, term, renewal date, notice window, spend history, owner, cancellation rights, and recommended action.
- `procurement.sow_milestone_acceptance_packet` (48/50): Review SOW milestones with signed scope, deliverable, acceptance criteria, PO line, invoice dependency, requester confirmation, and approver.
- `procurement.erp_sync_reconciliation_packet` (49/50): Reconcile procurement/AP sync across source system and ERP with object IDs, statuses, line totals, vendors, dimensions, timestamps, and drift.
- `procurement.vendor_payment_detail_change_packet` (50/50): Gate vendor payment-detail changes with vendor identity, requester, old/new payment boundary, verification evidence, callback status, and approver.
- `procurement.month_end_ap_close_packet` (49/50): Assemble AP close with open bills, unpaid/overdue items, received-unbilled POs, accruals, unmatched payments, vendor credits, and exceptions.

## Highest-Fit Candidates

- `procurement.approval_routing_policy_packet` - Approval Routing Policy Packet
- `procurement.invoice_approval_packet` - Invoice Approval Packet
- `procurement.purchase_order_creation_packet` - Purchase Order Creation Packet
- `procurement.three_way_match_packet` - Three-Way Match Packet
- `procurement.vendor_onboarding_packet` - Vendor Onboarding Packet
- `procurement.vendor_payment_detail_change_packet` - Vendor Payment Detail Change Packet
- `procurement.ap_payment_run_packet` - AP Payment Run Packet
- `procurement.budget_availability_check_packet` - Budget Availability Check Packet
- `procurement.contract_intake_packet` - Contract Intake Packet
- `procurement.erp_sync_reconciliation_packet` - ERP Sync Reconciliation Packet
- `procurement.invoice_capture_extraction_packet` - Invoice Capture Extraction Packet
- `procurement.invoice_coding_packet` - Invoice Coding Packet

## Teleon Takeaways

- Procurement automation should gate external commitments with vendor identity,
  budget, policy route, approvers, quotes/contracts, and PO receipts.
- AP automation needs extraction confidence, duplicate checks, coding,
  PO/receipt matching, payment-boundary controls, and final approval.
- Vendor master and payment-detail changes are high-risk workflows that need
  independent verification and audit trails.
- Contract and SOW actions need signature, term, renewal, milestone, and
  procurement linkage receipts before spend is released.

## Honest Gaps

- No package was installed and no QuickBooks, Xero, Ramp, Coupa, SAP Ariba,
  NetSuite, Bill.com, DocuSign, AWS, cloud resource, paid API, secret, browser,
  container, or production procurement/AP system was executed or called by this
  batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local procurement integration is configured or
  healthy.
