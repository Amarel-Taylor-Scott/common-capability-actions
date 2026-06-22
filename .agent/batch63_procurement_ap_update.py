#!/usr/bin/env python3
"""Append Batch 63 procurement, vendor, spend approval, PO, contract, and AP actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:58:05Z"
BATCH = 63
SLICE = "procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows"
NEXT_SLICE = "inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows"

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
    ("qbo.purchase_order", "QuickBooks Online PurchaseOrder API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchaseorder", "Intuit", "Official QuickBooks context for purchase orders, vendors, lines, quantities, amounts, and PO lifecycle fields."),
    ("qbo.bill", "QuickBooks Online Bill API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill", "Intuit", "Official QuickBooks context for vendor bills, AP line items, due dates, balances, vendors, and bill lifecycle fields."),
    ("qbo.vendor", "QuickBooks Online Vendor API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor", "Intuit", "Official QuickBooks context for vendor records, names, contacts, addresses, tax flags, and vendor master data."),
    ("qbo.purchase", "QuickBooks Online Purchase API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchase", "Intuit", "Official QuickBooks context for purchases, expense lines, accounts, vendors, payment methods, and transaction coding."),
    ("qbo.account", "QuickBooks Online Account API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/account", "Intuit", "Official QuickBooks context for chart of accounts, expense accounts, account types, and coding targets."),
    ("xero.purchase_orders", "Xero Purchase Orders API", "https://developer.xero.com/documentation/api/accounting/purchaseorders", "Xero", "Official Xero context for purchase orders, suppliers, line items, status, dates, and procurement lifecycle fields."),
    ("xero.invoices", "Xero Invoices API", "https://developer.xero.com/documentation/api/accounting/invoices", "Xero", "Official Xero context for accounts-payable invoices, invoice lines, due dates, contacts, payments, and invoice status."),
    ("xero.contacts", "Xero Contacts API", "https://developer.xero.com/documentation/api/accounting/contacts", "Xero", "Official Xero context for supplier/contact records, addresses, tax numbers, accounts payable state, and vendor identities."),
    ("xero.payments", "Xero Payments API", "https://developer.xero.com/documentation/api/accounting/payments", "Xero", "Official Xero context for payments, invoice payment allocation, accounts, dates, and payment status."),
    ("xero.tracking_categories", "Xero Tracking Categories API", "https://developer.xero.com/documentation/api/accounting/trackingcategories", "Xero", "Official Xero context for accounting dimensions, tracking categories, cost centers, and coded transaction reporting."),
    ("ramp.api_index", "Ramp Developer API Index", "https://docs.ramp.com/llms-api.txt", "Ramp", "Official Ramp machine-readable API index for spend management, cards, reimbursements, bills, vendors, accounting, and transaction workflows."),
    ("ramp.expenses", "Ramp Expense APIs", "https://docs.ramp.com/llms-api.txt", "Ramp", "Official Ramp context for expense, card transaction, reimbursement, coding, and approval-related API surfaces."),
    ("ramp.bills", "Ramp Bill Pay APIs", "https://docs.ramp.com/llms-api.txt", "Ramp", "Official Ramp context for vendor bills, bill pay, payments, approvals, and accounting sync surfaces."),
    ("ramp.vendors", "Ramp Vendor APIs", "https://docs.ramp.com/llms-api.txt", "Ramp", "Official Ramp context for vendors, vendor ownership, bank/payment context, and payable workflows."),
    ("coupa.core_api", "Coupa Core API", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api", "Coupa", "Official Coupa context for core procurement APIs, resource patterns, authentication context, and integration boundaries."),
    ("coupa.suppliers", "Coupa Suppliers API", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/suppliers-api", "Coupa", "Official Coupa context for supplier records, supplier identifiers, vendor master data, and supplier lifecycle workflows."),
    ("coupa.purchase_orders", "Coupa Purchase Orders API", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/purchase-orders-api", "Coupa", "Official Coupa context for purchase orders, PO lines, suppliers, amounts, statuses, and procurement execution."),
    ("coupa.invoices", "Coupa Invoices API", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/invoices-api", "Coupa", "Official Coupa context for invoices, invoice lines, suppliers, matching, approvals, and AP invoice lifecycle."),
    ("sap.ariba_apis", "SAP Ariba APIs", "https://api.sap.com/package/SAPAribaAPIs/overview", "SAP", "Official SAP API Business Hub context for Ariba procurement APIs, sourcing, supplier, buying, invoicing, and procurement integration surfaces."),
    ("oracle.netsuite_rest", "Oracle NetSuite SuiteTalk REST Web Services", "https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1540391670.html", "Oracle NetSuite", "Official NetSuite context for REST web services, record access, transactions, vendors, purchase orders, and vendor bills."),
    ("netsuite.purchase_order_record", "NetSuite Purchase Order Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/purchaseorder.html", "Oracle NetSuite", "Official NetSuite record browser context for purchase order fields, vendors, lines, approvals, status, and transaction data."),
    ("netsuite.vendor_bill_record", "NetSuite Vendor Bill Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/vendorbill.html", "Oracle NetSuite", "Official NetSuite record browser context for vendor bill fields, AP lines, vendors, approvals, due dates, and bill status."),
    ("billcom.developer", "Bill.com Developer Documentation", "https://developer.bill.com/", "Bill.com", "Official Bill.com developer entry point for bills, vendors, payments, AP automation, approvals, and payment workflows."),
    ("docusign.envelopes", "DocuSign eSignature Envelopes", "https://developers.docusign.com/docs/esign-rest-api/esign101/concepts/envelopes/", "DocuSign", "Official DocuSign context for envelopes, recipients, documents, routing, status, and executed agreement workflows."),
    ("docusign.connect", "DocuSign Connect Webhooks", "https://developers.docusign.com/platform/webhooks/connect/", "DocuSign", "Official DocuSign context for Connect webhooks, envelope events, status notifications, and contract execution receipts."),
    ("aws.textract_invoices", "AWS Textract Analyze Expense", "https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html", "AWS", "Official AWS context for invoice/receipt extraction concepts, fields, line items, totals, and document-processing outputs."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_procurement_ap_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_procurement_or_ap_action_to_human_review_before_vendor_financial_or_contract_mutation")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "procurement_or_ap_scope_recorded", "approval_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + vendor_or_document_ref + procurement_action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_procurement_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_procurement_ap_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "create_or_pay_vendor_bill_without_invoice_po_receipt_and_approval",
                "change_vendor_master_or_bank_payment_state_without_verification",
                "execute_contract_or_commit_spend_without_owner_budget_and_policy_review",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "vendor_or_document_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "procurement.vendor_onboarding_packet", "name": "Vendor Onboarding Packet", "cat": "security_compliance", "score": 50, "sources": ["qbo.vendor", "xero.contacts", "coupa.suppliers", "ramp.vendors"], "one": "Onboard vendors with legal name, tax fields, addresses, contacts, payment method boundary, owner, risk review, and master-data approval.", "problem": "Agents need vendor onboarding receipts before creating payable vendors or routing spend.", "receipts": ["vendor_ref", "legal_name", "tax_status", "owner_ref", "decision"], "forbidden": ["create_vendor_without_identity_tax_and_owner_review", "store_bank_details_without_payment_boundary", "hide_duplicate_or_high_risk_vendor"]},
    {"id": "procurement.vendor_master_dedupe_packet", "name": "Vendor Master Dedupe Packet", "cat": "context_verification", "score": 49, "sources": ["qbo.vendor", "xero.contacts", "coupa.suppliers", "oracle.netsuite_rest"], "one": "Deduplicate vendor masters by legal name, aliases, tax ID, address, email/domain, payment profile, ERP IDs, and confidence.", "problem": "Agents need vendor-dedupe receipts before creating vendors or merging AP identities.", "receipts": ["vendor_ref", "duplicate_count", "confidence", "erp_ref", "decision"], "forbidden": ["create_duplicate_vendor_without_dedupe_check", "merge_distinct_suppliers_without_confidence", "drop_payment_or_tax_history"]},
    {"id": "procurement.supplier_risk_screen_packet", "name": "Supplier Risk Screen Packet", "cat": "security_compliance", "score": 48, "sources": ["sap.ariba_apis", "coupa.suppliers", "qbo.vendor"], "one": "Review supplier risk with business identity, geography, category, spend level, sanctions/insurance/compliance status, source evidence, and approver.", "problem": "Agents need supplier-risk receipts before approving new vendors or high-risk purchases.", "receipts": ["supplier_ref", "risk_level", "evidence_count", "approver_ref", "decision"], "forbidden": ["approve_high_risk_supplier_without_evidence_and_owner", "ignore_geography_or_category_risk", "hide_missing_insurance_or_compliance_review"]},
    {"id": "procurement.spend_request_intake_packet", "name": "Spend Request Intake Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ramp.expenses", "coupa.core_api", "sap.ariba_apis"], "one": "Normalize spend requests with requester, vendor, amount, currency, category, business purpose, budget, contract/quote attachment, and route.", "problem": "Agents need complete spend request receipts before routing approvals or creating requisitions.", "receipts": ["request_ref", "requester_ref", "vendor_ref", "amount", "decision"], "forbidden": ["route_spend_without_amount_vendor_purpose_and_budget", "hide_missing_quote_or_contract", "skip_policy_route"]},
    {"id": "procurement.approval_routing_policy_packet", "name": "Approval Routing Policy Packet", "cat": "human_approval_review", "score": 50, "sources": ["coupa.core_api", "ramp.api_index", "sap.ariba_apis"], "one": "Route approvals by amount, category, department, budget owner, legal/security flags, vendor risk, exception status, and escalation path.", "problem": "Agents need approval-policy receipts before committing spend or progressing AP documents.", "receipts": ["approval_ref", "policy_ref", "approver_count", "exception_status", "decision"], "forbidden": ["approve_spend_without_policy_route_and_approvers", "skip_legal_security_or_budget_exception", "self_approve_or_bypass_required_approver"]},
    {"id": "procurement.budget_availability_check_packet", "name": "Budget Availability Check Packet", "cat": "finance_accounting", "score": 49, "sources": ["xero.tracking_categories", "qbo.account", "ramp.expenses"], "one": "Check budget availability with department/cost center, account/category, committed spend, available balance, variance, and owner decision.", "problem": "Agents need budget receipts before approving spend or creating purchase orders.", "receipts": ["budget_ref", "cost_center", "available_amount", "variance", "decision"], "forbidden": ["approve_spend_without_budget_availability", "hide_committed_or_pending_spend", "code_to_wrong_department_or_account"]},
    {"id": "procurement.purchase_requisition_packet", "name": "Purchase Requisition Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["coupa.core_api", "sap.ariba_apis", "netsuite.purchase_order_record"], "one": "Prepare requisitions with vendor, items/services, quantities, amounts, delivery dates, requester, budget, attachments, and approval status.", "problem": "Agents need requisition receipts before creating or changing purchase orders.", "receipts": ["requisition_ref", "vendor_ref", "line_count", "approval_status", "decision"], "forbidden": ["create_po_without_requisition_and_approval", "hide_missing_quote_or_delivery_requirement", "change_requester_or_budget_without_review"]},
    {"id": "procurement.purchase_order_creation_packet", "name": "Purchase Order Creation Packet", "cat": "finance_accounting", "score": 50, "sources": ["qbo.purchase_order", "xero.purchase_orders", "coupa.purchase_orders", "netsuite.purchase_order_record"], "one": "Create purchase orders with supplier, approved requisition, line items, taxes, currency, shipping, terms, owner, and ERP sync receipt.", "problem": "Agents need PO creation receipts before sending commitments to suppliers or syncing ERP state.", "receipts": ["po_ref", "supplier_ref", "line_count", "amount_total", "decision"], "forbidden": ["issue_po_without_approved_requisition_and_supplier", "hide_tax_currency_or_terms", "sync_duplicate_or_unbalanced_po"]},
    {"id": "procurement.purchase_order_change_packet", "name": "Purchase Order Change Packet", "cat": "human_approval_review", "score": 48, "sources": ["qbo.purchase_order", "xero.purchase_orders", "coupa.purchase_orders"], "one": "Review PO changes with original PO, changed lines, amount/quantity/date deltas, supplier notice, budget impact, and approver.", "problem": "Agents need PO-change receipts before altering committed spend.", "receipts": ["po_ref", "change_ref", "delta_amount", "approver_ref", "decision"], "forbidden": ["change_po_without_delta_and_approval", "hide_budget_supplier_or_delivery_impact", "change_closed_or_invoiced_po_without_exception"]},
    {"id": "procurement.goods_receipt_match_packet", "name": "Goods Receipt Match Packet", "cat": "context_verification", "score": 48, "sources": ["coupa.purchase_orders", "coupa.invoices", "xero.purchase_orders"], "one": "Match received goods/services against PO lines with quantity, delivery evidence, partial receipt, variance, requester confirmation, and exception status.", "problem": "Agents need receipt-match evidence before approving supplier invoices.", "receipts": ["receipt_ref", "po_ref", "line_match_count", "variance", "decision"], "forbidden": ["approve_invoice_without_receipt_or_service_confirmation", "hide_partial_or_over_receipt", "match_to_wrong_po_line"]},
    {"id": "procurement.invoice_capture_extraction_packet", "name": "Invoice Capture Extraction Packet", "cat": "document_decomposition", "score": 49, "sources": ["aws.textract_invoices", "qbo.bill", "xero.invoices"], "one": "Extract invoice fields with supplier, invoice number, dates, totals, taxes, line items, remittance details, confidence, and source document hash.", "problem": "Agents need extraction receipts before coding, matching, or approving AP invoices.", "receipts": ["document_ref", "invoice_number", "supplier_ref", "confidence", "decision"], "forbidden": ["create_bill_from_low_confidence_or_unreviewed_extraction", "drop_tax_total_or_line_item", "ignore_duplicate_invoice_number"]},
    {"id": "procurement.invoice_coding_packet", "name": "Invoice Coding Packet", "cat": "finance_accounting", "score": 49, "sources": ["qbo.bill", "xero.invoices", "qbo.account", "xero.tracking_categories"], "one": "Code invoices to accounts, cost centers, projects, tax codes, departments, approval routes, and accounting dimensions with source evidence.", "problem": "Agents need coding receipts before posting bills to accounting systems.", "receipts": ["bill_ref", "line_count", "account_count", "tracking_ref", "decision"], "forbidden": ["post_bill_without_account_cost_center_and_tax_review", "code_expense_to_wrong_dimension", "hide_uncoded_or_ambiguous_line"]},
    {"id": "procurement.three_way_match_packet", "name": "Three-Way Match Packet", "cat": "context_verification", "score": 50, "sources": ["qbo.purchase_order", "qbo.bill", "coupa.invoices", "coupa.purchase_orders"], "one": "Compare purchase order, goods/service receipt, and supplier invoice by vendor, PO lines, quantities, unit price, tax, totals, and tolerances.", "problem": "Agents need three-way-match receipts before approving PO-backed invoices.", "receipts": ["match_ref", "po_ref", "invoice_ref", "variance_count", "decision"], "forbidden": ["approve_po_invoice_without_three_way_match", "hide_price_quantity_or_tax_variance", "force_match_wrong_vendor_or_po"]},
    {"id": "procurement.invoice_approval_packet", "name": "Invoice Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["qbo.bill", "xero.invoices", "coupa.invoices", "ramp.bills"], "one": "Route invoice approvals with vendor, amount, PO/match status, coding, requester, budget, policy exceptions, due date, and approver decision.", "problem": "Agents need approval receipts before posting, scheduling, or paying vendor bills.", "receipts": ["invoice_ref", "approval_ref", "amount", "exception_count", "decision"], "forbidden": ["approve_invoice_without_coding_match_and_policy_route", "skip_requester_or_budget_owner", "approve_duplicate_or_suspicious_invoice"]},
    {"id": "procurement.ap_payment_run_packet", "name": "AP Payment Run Packet", "cat": "finance_accounting", "score": 49, "sources": ["xero.payments", "qbo.bill", "ramp.bills", "billcom.developer"], "one": "Prepare AP payment runs with approved bills, due dates, payment method, bank/payment boundary, cash forecast, remittance, and final approval.", "problem": "Agents need payment-run receipts before initiating vendor payments.", "receipts": ["payment_run_ref", "bill_count", "payment_method", "amount_total", "decision"], "forbidden": ["pay_unapproved_or_duplicate_bill", "change_payment_method_without_verification", "skip_cash_or_final_approval_review"]},
    {"id": "procurement.expense_policy_review_packet", "name": "Expense Policy Review Packet", "cat": "security_compliance", "score": 48, "sources": ["ramp.expenses", "qbo.purchase", "xero.tracking_categories"], "one": "Review employee expenses with merchant, amount, category, receipt, business purpose, policy rule, coding, approver, and exception status.", "problem": "Agents need expense-policy receipts before reimbursement or card transaction posting.", "receipts": ["expense_ref", "employee_ref", "policy_ref", "exception_status", "decision"], "forbidden": ["approve_expense_without_receipt_purpose_and_policy", "ignore_duplicate_or_personal_spend", "code_expense_to_wrong_account"]},
    {"id": "procurement.card_transaction_coding_packet", "name": "Card Transaction Coding Packet", "cat": "data_validation", "score": 48, "sources": ["ramp.expenses", "qbo.purchase", "qbo.account"], "one": "Code card transactions with merchant, employee, receipt, GL account, department, tax, project, memo, policy exception, and sync receipt.", "problem": "Agents need card-coding receipts before accounting sync or month-end close.", "receipts": ["transaction_ref", "merchant", "account_ref", "receipt_status", "decision"], "forbidden": ["sync_card_transaction_without_receipt_and_coding", "hide_policy_exception_or_missing_memo", "code_personal_or_duplicate_spend"]},
    {"id": "procurement.ap_accrual_packet", "name": "AP Accrual Packet", "cat": "finance_accounting", "score": 48, "sources": ["xero.purchase_orders", "qbo.purchase_order", "qbo.bill"], "one": "Prepare AP accruals from received/unbilled POs, service periods, estimated amounts, cost centers, reversal timing, and evidence.", "problem": "Agents need accrual receipts before month-end close entries.", "receipts": ["accrual_ref", "po_count", "estimated_amount", "reversal_period", "decision"], "forbidden": ["book_accrual_without_received_unbilled_evidence", "hide_estimate_or_reversal_policy", "duplicate_accrual_for_existing_bill"]},
    {"id": "procurement.contract_intake_packet", "name": "Contract Intake Packet", "cat": "legal_ops", "score": 49, "sources": ["docusign.envelopes", "docusign.connect", "coupa.core_api"], "one": "Intake procurement contracts with vendor, agreement type, spend, term, renewal, owners, signature status, related PO/request, and legal route.", "problem": "Agents need contract-intake receipts before routing legal review or committing spend.", "receipts": ["contract_ref", "vendor_ref", "term_ref", "signature_status", "decision"], "forbidden": ["route_or_execute_contract_without_vendor_spend_and_legal_route", "hide_renewal_or_signature_status", "detach_contract_from_related_request_or_po"]},
    {"id": "procurement.contract_signature_status_packet", "name": "Contract Signature Status Packet", "cat": "legal_ops", "score": 48, "sources": ["docusign.envelopes", "docusign.connect"], "one": "Track contract signature status with envelope, recipients, routing order, completed documents, webhook event, effective date, and storage handoff.", "problem": "Agents need signature receipts before releasing POs, onboarding vendors, or activating services.", "receipts": ["envelope_ref", "recipient_count", "status", "event_ref", "decision"], "forbidden": ["treat_contract_as_executed_without_envelope_completion_receipt", "ignore_declined_or_voided_status", "release_spend_before_signature_policy"]},
    {"id": "procurement.contract_renewal_alert_packet", "name": "Contract Renewal Alert Packet", "cat": "notification_alerting", "score": 48, "sources": ["docusign.envelopes", "coupa.suppliers", "sap.ariba_apis"], "one": "Alert contract renewals with vendor, term, renewal date, notice window, spend history, owner, cancellation rights, and recommended action.", "problem": "Agents need renewal receipts before notifying owners or starting renewal workflows.", "receipts": ["contract_ref", "renewal_date", "notice_window", "owner_ref", "decision"], "forbidden": ["alert_or_auto_renew_without_term_and_notice_receipt", "hide_spend_or_cancellation_rights", "notify_wrong_owner"]},
    {"id": "procurement.sow_milestone_acceptance_packet", "name": "SOW Milestone Acceptance Packet", "cat": "human_approval_review", "score": 48, "sources": ["docusign.envelopes", "qbo.purchase_order", "coupa.purchase_orders"], "one": "Review SOW milestones with signed scope, deliverable, acceptance criteria, PO line, invoice dependency, requester confirmation, and approver.", "problem": "Agents need milestone acceptance receipts before approving services invoices.", "receipts": ["milestone_ref", "sow_ref", "po_ref", "acceptance_status", "decision"], "forbidden": ["approve_services_invoice_without_milestone_acceptance", "hide_scope_or_acceptance_gap", "pay_for_unapproved_deliverable"]},
    {"id": "procurement.erp_sync_reconciliation_packet", "name": "ERP Sync Reconciliation Packet", "cat": "context_verification", "score": 49, "sources": ["oracle.netsuite_rest", "qbo.bill", "xero.invoices", "ramp.api_index"], "one": "Reconcile procurement/AP sync across source system and ERP with object IDs, statuses, line totals, vendors, dimensions, timestamps, and drift.", "problem": "Agents need sync receipts before trusting or repairing ERP procurement state.", "receipts": ["sync_ref", "source_object_ref", "erp_object_ref", "drift_count", "decision"], "forbidden": ["repair_or_mutate_erp_state_without_sync_reconciliation", "hide_line_vendor_or_status_drift", "overwrite_source_of_truth_without_policy"]},
    {"id": "procurement.vendor_payment_detail_change_packet", "name": "Vendor Payment Detail Change Packet", "cat": "security_compliance", "score": 50, "sources": ["qbo.vendor", "ramp.vendors", "billcom.developer"], "one": "Gate vendor payment-detail changes with vendor identity, requester, old/new payment boundary, verification evidence, callback status, and approver.", "problem": "Agents need high-friction receipts before changing vendor payment instructions.", "receipts": ["vendor_ref", "change_ref", "verification_status", "approver_ref", "decision"], "forbidden": ["change_vendor_payment_details_without_independent_verification", "accept_email_only_bank_change_request", "hide_callback_or_approver_result"]},
    {"id": "procurement.month_end_ap_close_packet", "name": "Month-End AP Close Packet", "cat": "finance_accounting", "score": 49, "sources": ["qbo.bill", "xero.invoices", "xero.payments", "qbo.purchase_order"], "one": "Assemble AP close with open bills, unpaid/overdue items, received-unbilled POs, accruals, unmatched payments, vendor credits, and exceptions.", "problem": "Agents need AP close receipts before month-end reporting or controller review.", "receipts": ["close_ref", "open_bill_count", "accrual_count", "exception_count", "decision"], "forbidden": ["close_ap_without_open_bill_payment_and_accrual_review", "hide_unmatched_payment_or_vendor_credit", "report_close_from_unreconciled_data"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "vendor created, merged, approved, or payment details changed without identity, tax, duplicate, risk, payment-boundary, callback, owner, and approval receipts", "url": URLS["qbo.vendor"], "reason": "Vendor master mistakes create fraud, payment, compliance, and duplicate-spend risk.", "risk": "unsafe", "safe_alternative": "Use vendor onboarding, vendor dedupe, supplier risk, and vendor payment detail change packets."},
    {"item": "spend request, approval, requisition, purchase order, or PO change committed without budget, policy route, required approvers, supplier, quote/contract, and line-level receipts", "url": URLS["coupa.purchase_orders"], "reason": "Procurement actions create external spend commitments and must be policy-gated.", "risk": "destructive", "safe_alternative": "Use spend request intake, approval routing, budget check, requisition, PO creation, and PO change packets."},
    {"item": "supplier invoice posted, approved, or paid without extraction confidence, duplicate invoice check, coding, PO/receipt matching, approval route, payment-boundary, and final authorization", "url": URLS["qbo.bill"], "reason": "AP automation can pay wrong, duplicate, fraudulent, or unmatched invoices.", "risk": "unsafe", "safe_alternative": "Use invoice extraction, coding, three-way match, invoice approval, payment run, and AP close packets."},
    {"item": "contract, SOW, renewal, or milestone treated as approved or executed without envelope/signature status, legal route, term/notice window, PO/request linkage, and owner review", "url": URLS["docusign.envelopes"], "reason": "Procurement contract errors can create unapproved commitments or missed renewals.", "risk": "unsafe", "safe_alternative": "Use contract intake, signature status, renewal alert, and SOW milestone acceptance packets."},
    {"item": "ERP/AP sync state repaired, overwritten, or trusted without cross-system IDs, vendor/line/status totals, source-of-truth policy, timestamps, drift review, and rollback receipt", "url": URLS["oracle.netsuite_rest"], "reason": "ERP drift repairs can corrupt accounting and procurement records when source authority is unclear.", "risk": "destructive", "safe_alternative": "Use ERP sync reconciliation and month-end AP close packets before mutation or reporting."},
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
    marker = "## Batch 63 - Procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for QuickBooks purchase orders/bills/vendors/purchases/accounts, Xero purchase orders/invoices/contacts/payments/tracking categories, Ramp API index, Coupa suppliers/purchase orders/invoices/core API, SAP Ariba APIs, Oracle NetSuite REST and record browser pages, Bill.com developer docs, DocuSign envelopes/connect, and AWS Textract invoice extraction concepts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["vendor onboarding workflow", "spend approval workflow", "purchase order lifecycle workflow", "three-way match workflow", "AP payment run workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["vendor dedupe endpoint", "budget availability check endpoint", "invoice extraction endpoint", "PO match endpoint", "vendor payment detail change gate endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["vendor master reconciliation worker", "AP invoice coding worker", "ERP sync reconciliation worker", "month-end AP close worker", "contract renewal alert worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["invoice variance explainer", "vendor risk reviewer", "contract renewal reviewer", "AP close exception summarizer", "spend approval policy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["vendor onboarding MCP tool", "spend approval MCP tool", "three-way match MCP tool", "AP payment run MCP tool", "contract renewal MCP tool"])
    write_json(ROOT / "catalog" / "procurement-ap-patterns.json", {"schema": "common-capability-actions.procurement_ap_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "procurement-ap-worker-actions.md").write_text(f"""# Procurement, Vendor Management, Spend Approval, Purchase Order, Contract, And Accounts Payable Worker Actions

Batch completed: `{NOW}`

This slice adds vendor onboarding, vendor dedupe, supplier risk screening,
spend request intake, approval routing, budget checks, requisitions, purchase
order creation and changes, goods receipt matching, invoice extraction, invoice
coding, three-way match, invoice approval, AP payment runs, AP exceptions,
expense policy review, card transaction coding, AP accruals, contract intake,
signature status, renewal alerts, SOW milestone acceptance, ERP sync
reconciliation, vendor payment-detail changes, and month-end AP close packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "procurement-ap.md"
    marker = "## Batch 63 Expansion"
    text = path.read_text() if path.exists() else "# Procurement / Vendor Management / Spend Approval / Purchase Orders / Contracts / Accounts Payable Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Vendor and supplier governance: onboarding, dedupe, risk screening, master
  data, and payment-detail changes.
- Spend and procurement workflow: request intake, approval routing, budget
  checks, requisitions, PO creation, PO changes, and ERP sync.
- Accounts payable: invoice extraction, coding, three-way match, approval,
  payment runs, payment exceptions, card coding, accruals, and AP close.
- Contract operations: contract intake, signature status, renewal alerts, SOW
  milestone acceptance, and procurement linkage.

Representative Batch 63 action IDs:

{action_ids}

Primary Batch 63 report:

```text
/home/username/code_projects/common-capability-actions/reports/procurement-ap-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 63 added procurement, vendor management, spend approvals, purchase
orders, contracts, and accounts payable workflow actions. High-fit additions
include vendor onboarding, vendor dedupe, supplier risk screening, spend
request intake, approval routing, budget checks, purchase requisitions, PO
creation and changes, goods receipt matching, invoice extraction, coding,
three-way match, invoice approval, AP payment runs, AP exceptions, expense
policy review, card transaction coding, AP accruals, contract intake, signature
status, renewal alerts, SOW milestone acceptance, ERP sync reconciliation,
vendor payment-detail changes, and month-end AP close.

Strategic finding:

Teleon should treat procurement and AP automation as governed spend,
commitment, vendor-risk, contract, and payment work. Agents need vendor
identity, budget, approval, PO, contract, invoice, match, payment-boundary, and
ERP reconciliation receipts before mutating financial systems or releasing
external commitments.

No packages were installed. No QuickBooks, Xero, Ramp, Coupa, SAP Ariba,
NetSuite, Bill.com, DocuSign, AWS, cloud resource, paid API, secret, browser,
container, or production procurement/AP system was used by this batch.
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
        "QuickBooks, Xero, NetSuite, Coupa, SAP Ariba, Bill.com, Ramp, DocuSign, and AWS Textract official docs for procurement, vendor, PO, AP, contract, and invoice extraction workflows",
        "Procurement workflows covering vendor onboarding, spend requests, approval routing, budgets, requisitions, purchase orders, and contract signature/renewal evidence",
        "AP workflows covering invoice capture, coding, three-way match, approval, payment runs, payment exceptions, expenses, card coding, accruals, ERP sync, and AP close",
    ]
    state["batch_63"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/procurement-ap-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_63"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 63 - Procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows"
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
- Added `catalog/procurement-ap-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/procurement-ap-worker-actions.md`.
- Added `use-cases/procurement-ap.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Vendor master and payment-detail changes need identity, tax, duplicate,
  risk, callback, payment-boundary, owner, and approval receipts.
- Spend commitments need budget, quote/contract, policy route, supplier, PO,
  and approver evidence before external commitment.
- AP automation needs extraction confidence, duplicate invoice checks, coding,
  PO/receipt matching, approval route, payment boundary, and final
  authorization.
- Contract/SOW workflows need signature status, terms, renewal windows,
  milestones, legal route, and procurement linkage.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No procurement, AP, ERP, contract, cloud resource, paid API, secret, browser,
  container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 63" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 63

Completed procurement, vendor management, spend approvals, purchase orders,
contracts, and accounts payable workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/procurement-ap-worker-actions.md
```

New high-fit procurement/AP candidates:

- `procurement.vendor_onboarding_packet`
- `procurement.approval_routing_policy_packet`
- `procurement.purchase_order_creation_packet`
- `procurement.three_way_match_packet`
- `procurement.invoice_approval_packet`
- `procurement.ap_payment_run_packet`
- `procurement.vendor_payment_detail_change_packet`
- `procurement.erp_sync_reconciliation_packet`
- `procurement.contract_signature_status_packet`
- `procurement.month_end_ap_close_packet`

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
