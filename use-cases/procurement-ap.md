# Procurement / Vendor Management / Spend Approval / Purchase Orders / Contracts / Accounts Payable Use Cases

## Batch 63 Expansion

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

- `procurement.vendor_onboarding_packet`
- `procurement.vendor_master_dedupe_packet`
- `procurement.supplier_risk_screen_packet`
- `procurement.spend_request_intake_packet`
- `procurement.approval_routing_policy_packet`
- `procurement.budget_availability_check_packet`
- `procurement.purchase_requisition_packet`
- `procurement.purchase_order_creation_packet`
- `procurement.purchase_order_change_packet`
- `procurement.goods_receipt_match_packet`
- `procurement.invoice_capture_extraction_packet`
- `procurement.invoice_coding_packet`
- `procurement.three_way_match_packet`
- `procurement.invoice_approval_packet`
- `procurement.ap_payment_run_packet`
- `procurement.expense_policy_review_packet`
- `procurement.card_transaction_coding_packet`
- `procurement.ap_accrual_packet`
- `procurement.contract_intake_packet`
- `procurement.contract_signature_status_packet`
- `procurement.contract_renewal_alert_packet`
- `procurement.sow_milestone_acceptance_packet`
- `procurement.erp_sync_reconciliation_packet`
- `procurement.vendor_payment_detail_change_packet`
- `procurement.month_end_ap_close_packet`

Primary Batch 63 report:

```text
/home/username/code_projects/common-capability-actions/reports/procurement-ap-worker-actions.md
```
