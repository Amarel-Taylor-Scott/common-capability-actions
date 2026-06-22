# Billing / Subscription / Entitlement / Metering / Revenue Retention Use Cases

## Batch 62 Expansion

High-fit CapabilityAction families:

- Billing foundations: product/price catalogs, subscription lifecycle state,
  checkout confirmation, customer portal policy, tax/currency localization, and
  webhook idempotency.
- Access and entitlement governance: entitlement provisioning, pause/resume
  access, entitlement drift audits, and trial conversion guardrails.
- Usage and invoicing: meter events, usage aggregation reconciliation, invoice
  lifecycle control, proration/credits, refunds/credit notes, contract commits,
  seat true-ups, and revenue exports.
- Revenue retention: payment failures, dunning/recovery, cancellation/retention,
  renewal-risk alerts, payment method update flows, and discount policy.

Representative Batch 62 action IDs:

- `billing.product_price_catalog_packet`
- `billing.subscription_lifecycle_state_packet`
- `billing.checkout_purchase_confirmation_packet`
- `billing.entitlement_provisioning_packet`
- `billing.usage_meter_event_packet`
- `billing.usage_aggregation_reconciliation_packet`
- `billing.invoice_lifecycle_control_packet`
- `billing.invoice_payment_failure_packet`
- `billing.dunning_revenue_recovery_packet`
- `billing.trial_conversion_guardrail_packet`
- `billing.plan_upgrade_downgrade_packet`
- `billing.proration_credit_adjustment_packet`
- `billing.discount_coupon_policy_packet`
- `billing.tax_currency_localization_packet`
- `billing.payment_method_update_packet`
- `billing.webhook_idempotency_packet`
- `billing.subscription_cancellation_retention_packet`
- `billing.pause_resume_access_packet`
- `billing.customer_portal_policy_packet`
- `billing.refund_credit_note_packet`
- `billing.entitlement_audit_drift_packet`
- `billing.revenue_recognition_export_packet`
- `billing.contract_commit_credit_packet`
- `billing.seat_quantity_trueup_packet`
- `billing.renewal_risk_alert_packet`

Primary Batch 62 report:

```text
/home/username/code_projects/common-capability-actions/reports/billing-subscription-worker-actions.md
```
