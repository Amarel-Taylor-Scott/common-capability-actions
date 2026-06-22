# Billing, Metering, Entitlements, And Revenue Worker Actions

Batch completed: `2026-06-09T19:31:10Z`

This slice catalogs billing-provider webhooks, subscription lifecycle,
entitlements, usage metering, invoice lifecycle, payment recovery, tax
readiness, revenue recognition, MRR/ARR snapshots, and payout reconciliation
worker actions that can become Teleon CapabilityTasks.

## Sources

- Billing: https://docs.stripe.com/billing
- Receive Stripe events in your webhook endpoint: https://docs.stripe.com/webhooks
- Using webhooks with subscriptions: https://docs.stripe.com/billing/subscriptions/webhooks
- Record usage for billing with the API: https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api
- Entitlements: https://docs.stripe.com/billing/entitlements
- How invoicing works: https://docs.stripe.com/invoicing/overview
- Revenue recovery: https://docs.stripe.com/billing/revenue-recovery
- Revenue Recognition: https://docs.stripe.com/revenue-recognition
- Provide a customer portal to your customers: https://docs.stripe.com/customer-management
- Stripe Tax: https://docs.stripe.com/tax
- Stripe reporting: https://docs.stripe.com/reports
- Disputes: https://docs.stripe.com/disputes
- Webhooks: https://developer.paddle.com/webhooks/
- Events: https://apidocs.chargebee.com/docs/api/events
- Documentation: https://openmeter.io/docs
- API quickstart: https://docs.metronome.com/guides/get-started/api-quickstart
- Welcome to Lago: https://docs.getlago.com/
- Kill Bill subscription guide: https://docs.killbill.io/latest/userguide_subscription

## New Actions

- `billing.webhook_event_verify_ingest` (50/50): Verify billing-provider webhook authenticity, normalize the event, dedupe it, and emit a durable billing event receipt.
- `billing.subscription_lifecycle_sync` (50/50): Synchronize subscription status, plan, period, trial, pause, cancel, and renewal transitions into an internal subscription state ledger.
- `billing.entitlement_access_reconcile` (50/50): Reconcile product feature access from subscription, entitlement, plan, add-on, and limit records with grant/revoke receipts.
- `billing.usage_meter_event_ingest` (50/50): Ingest usage events with customer, meter, value, timestamp, idempotency, dimensions, and cardinality guard receipts.
- `billing.usage_meter_preaggregate_flush` (49/50): Pre-aggregate high-volume usage into bounded meter windows, then flush provider-safe batches with rate-limit and reconciliation receipts.
- `billing.meter_error_report_route` (48/50): Route provider meter error reports, invalid meter events, missing meters, and cardinality failures into repair queues with sample evidence.
- `billing.invoice_lifecycle_sync` (49/50): Synchronize invoice created, finalized, paid, failed, voided, uncollectible, and upcoming states into an internal invoice ledger.
- `billing.invoice_finalization_failure_triage` (48/50): Classify invoice finalization failures, missing tax/location data, automatic tax errors, and collection blockers with repair instructions.
- `billing.payment_failure_recovery_route` (48/50): Route failed invoice or transaction payments into retry, payment-method update, authentication-required, dunning, or cancellation-risk workflows.
- `billing.payment_action_required_notify` (46/50): Create a customer notification task when payment authentication or action is required, gated by preferences and subscription state.
- `billing.refund_dispute_reconcile` (48/50): Reconcile refunds, disputes, chargebacks, adjustments, and invoice/payment links into a case ledger with evidence receipts.
- `billing.catalog_price_snapshot` (49/50): Snapshot products, prices, plans, add-ons, billing intervals, tax behavior, and catalog rules into a versioned pricing manifest.
- `billing.plan_change_proration_quote` (48/50): Compute or request a dry-run plan-change quote with proration, tax, invoice preview, entitlement diff, and approval receipts.
- `billing.trial_end_preflight` (47/50): Check trial-ending subscriptions for payment method readiness, entitlement transition, customer notification policy, and conversion-risk evidence.
- `billing.customer_portal_session_policy` (47/50): Create or authorize customer portal sessions only after tenant, customer, return URL, allowed action, and expiration policy checks.
- `billing.tax_location_requirement_check` (48/50): Check customer location, tax registration, tax code, and calculation readiness before invoice finalization or subscription billing.
- `billing.revenue_recognition_schedule_snapshot` (47/50): Snapshot recognized, deferred, unbilled, refunded, disputed, and adjustment revenue schedules with period and accounting-policy receipts.
- `billing.mrr_arr_metric_snapshot` (47/50): Compute MRR, ARR, churn, expansion, contraction, trial, active, and past-due snapshots from versioned billing-state definitions.
- `billing.credit_balance_adjustment_review` (46/50): Prepare credit, coupon, discount, adjustment, and account-balance changes as review packets with invoice and customer-impact evidence.
- `billing.seat_count_sync` (48/50): Sync active seats or licensed users from identity/workspace systems into billing quantities with diff, approval, and proration receipts.
- `billing.subscription_migration_dry_run` (49/50): Dry-run subscription migrations across plans, prices, providers, tenants, or billing engines with diff, rollback, and customer-impact receipts.
- `billing.payout_reconciliation_pack` (48/50): Assemble payout, balance transaction, fee, refund, dispute, invoice, and accounting-export evidence into a reconciliation packet.

## Highest-Fit Candidates

- `billing.entitlement_access_reconcile` - Entitlement Access Reconcile
- `billing.subscription_lifecycle_sync` - Subscription Lifecycle Sync
- `billing.usage_meter_event_ingest` - Usage Meter Event Ingest
- `billing.webhook_event_verify_ingest` - Billing Webhook Event Verify Ingest
- `billing.catalog_price_snapshot` - Catalog Price Snapshot
- `billing.invoice_lifecycle_sync` - Invoice Lifecycle Sync
- `billing.subscription_migration_dry_run` - Subscription Migration Dry Run
- `billing.usage_meter_preaggregate_flush` - Usage Meter Preaggregate Flush
- `billing.invoice_finalization_failure_triage` - Invoice Finalization Failure Triage
- `billing.meter_error_report_route` - Meter Error Report Route
- `billing.payment_failure_recovery_route` - Payment Failure Recovery Route
- `billing.payout_reconciliation_pack` - Payout Reconciliation Pack

## Teleon Takeaways

- Billing systems are event-driven and asynchronous; event verification,
  idempotency, ordering, resource versions, and durable receipts are not
  optional.
- Usage metering needs a separate capability boundary for ingest,
  preaggregation, provider flush, error reports, cardinality, timestamps, and
  rate-limit handling.
- Entitlements are the product-access truth layer and should be reconciled from
  verified billing state before any agent grants or revokes access.
- Revenue operations tasks must be proposal-first where they mutate money,
  access, accounting records, tax posture, credits, discounts, or migrations.

## Honest Gaps

- No billing provider, payment processor, tax, revenue-recognition, cloud,
  K8s, or paid APIs were called.
- No customer, subscription, invoice, payment, entitlement, tax, payout, or
  accounting records were modified.
- Sources were used as public documentation starting points, not as proof that
  any vendor integration is implemented locally.
