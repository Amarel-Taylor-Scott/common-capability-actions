# Billing, Subscription, Entitlement, Usage Metering, Pricing, Invoicing, And Revenue Retention Worker Actions

Batch completed: `2026-06-10T02:51:04Z`

This slice adds product/price catalog governance, subscription lifecycle state,
checkout confirmation, entitlement provisioning, usage meter events, usage
aggregation reconciliation, invoice lifecycle controls, failed-payment alerts,
dunning/revenue recovery, trial conversion guardrails, plan changes, prorations
and credits, discounts, tax/currency localization, payment method update flows,
webhook idempotency, cancellation/retention, pause/resume access, customer
portal policy, refunds/credit notes, entitlement drift audits, revenue exports,
contract commits/credits, seat true-ups, and renewal-risk alerts.

## Sources

- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Products and Prices Overview: https://docs.stripe.com/products-prices/overview
- Stripe Entitlements: https://docs.stripe.com/billing/entitlements
- Stripe Usage-Based Billing: https://docs.stripe.com/billing/subscriptions/usage-based
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Revenue Recovery: https://docs.stripe.com/billing/revenue-recovery
- Stripe Webhooks: https://docs.stripe.com/webhooks
- Stripe Subscription Trials: https://docs.stripe.com/billing/subscriptions/trials
- Stripe Change Subscriptions: https://docs.stripe.com/billing/subscriptions/change
- Stripe Customer Portal: https://docs.stripe.com/customer-management
- Chargebee Subscriptions API: https://apidocs.chargebee.com/docs/api/subscriptions
- Chargebee Invoices API: https://apidocs.chargebee.com/docs/api/invoices
- Chargebee Usages API: https://apidocs.chargebee.com/docs/api/usages
- Chargebee Events API: https://apidocs.chargebee.com/docs/api/events
- Chargebee Credit Notes API: https://apidocs.chargebee.com/docs/api/credit_notes
- Chargebee Item Prices API: https://apidocs.chargebee.com/docs/api/item_prices
- Paddle Products and Prices: https://developer.paddle.com/build/products/create-products-prices
- Paddle Subscriptions: https://developer.paddle.com/build/subscriptions/overview
- Paddle Transactions: https://developer.paddle.com/build/transactions/overview
- Paddle Webhooks: https://developer.paddle.com/webhooks/overview
- Paddle Customer Portal: https://developer.paddle.com/build/customer-portal
- RevenueCat Entitlements: https://www.revenuecat.com/docs/getting-started/entitlements
- RevenueCat Webhooks: https://www.revenuecat.com/docs/integrations/webhooks
- Metronome Product Access: https://docs.metronome.com/guides/customers-billing/manage-customers/manage-product-access
- Metronome Usage Events: https://docs.metronome.com/guides/events/send-usage-events
- Metronome Invoices: https://docs.metronome.com/guides/invoices

## New Actions

- `billing.product_price_catalog_packet` (50/50): Normalize products, prices, currencies, intervals, tiers, add-ons, lookup keys, active state, and catalog owner approval.
- `billing.subscription_lifecycle_state_packet` (50/50): Track subscription lifecycle with customer, plan, status, period dates, trial, cancellation, renewal, scheduled changes, and source events.
- `billing.checkout_purchase_confirmation_packet` (49/50): Confirm purchases with transaction/session, customer, products, prices, payment status, invoice, entitlement plan, webhook event, and idempotency key.
- `billing.entitlement_provisioning_packet` (50/50): Provision entitlements from active subscription/product access with feature key, customer/user mapping, activation event, expiry, and audit receipt.
- `billing.usage_meter_event_packet` (50/50): Validate usage meter events with customer, meter name, quantity, timestamp, transaction/idempotency key, product mapping, and acceptance receipt.
- `billing.usage_aggregation_reconciliation_packet` (49/50): Reconcile usage totals by customer, subscription, meter, billing period, raw events, aggregation rule, invoice line, and variance.
- `billing.invoice_lifecycle_control_packet` (50/50): Control invoice lifecycle with draft/final/open/paid/void status, line items, taxes, credits, payment attempts, due date, and owner review.
- `billing.invoice_payment_failure_packet` (49/50): Detect invoice payment failures with invoice, customer, attempt count, failure reason, retry schedule, payment method state, and customer-safe next action.
- `billing.dunning_revenue_recovery_packet` (49/50): Govern dunning with failed invoice, retry rules, grace period, customer segment, message cadence, access policy, and recovery outcome.
- `billing.trial_conversion_guardrail_packet` (49/50): Gate trial conversion with trial end, payment method, reminder status, pricing, entitlements, usage value, cancellation path, and approval policy.
- `billing.plan_upgrade_downgrade_packet` (49/50): Review plan changes with current plan, target plan, effective date, proration, entitlements, limits, invoice impact, and customer/owner approval.
- `billing.proration_credit_adjustment_packet` (48/50): Validate prorations, credits, and billing adjustments with reason, period, line items, credit note, invoice impact, approval, and audit trail.
- `billing.discount_coupon_policy_packet` (48/50): Gate discounts with coupon/promotion, eligibility, duration, stacking, renewal impact, margin caveat, approver, and audit receipt.
- `billing.tax_currency_localization_packet` (48/50): Check billing localization with currency, customer country, tax IDs, invoice language/details, price availability, and compliance owner review.
- `billing.payment_method_update_packet` (48/50): Coordinate payment method update flows with customer portal, failed invoice context, authentication boundary, customer notification, and retry outcome.
- `billing.webhook_idempotency_packet` (50/50): Process billing webhooks with event ID, signature status, provider, event type, object ref, replay status, idempotency key, and side-effect log.
- `billing.subscription_cancellation_retention_packet` (48/50): Review cancellations with reason, effective date, access end, invoice state, retention offer eligibility, feedback, owner, and customer-safe response.
- `billing.pause_resume_access_packet` (47/50): Coordinate subscription pauses/resumes with billing status, entitlement state, effective dates, customer notice, invoice impact, and rollback plan.
- `billing.customer_portal_policy_packet` (48/50): Govern customer portal actions with allowed self-service operations, subscription scope, payment method boundaries, cancellation behavior, and audit policy.
- `billing.refund_credit_note_packet` (49/50): Review refunds and credit notes with transaction, invoice, reason, amount, customer, product access impact, approval, and accounting receipt.
- `billing.entitlement_audit_drift_packet` (49/50): Detect entitlement drift between billing source, product access store, user/account mapping, feature keys, subscription status, and revocation state.
- `billing.revenue_recognition_export_packet` (47/50): Prepare revenue exports with invoice lines, service period, usage, credits, taxes, customer, product, currency, status, and accounting caveats.
- `billing.contract_commit_credit_packet` (48/50): Track contract commits and credits with customer, contract period, committed amount, drawdown usage, remaining balance, overage policy, and owner review.
- `billing.seat_quantity_trueup_packet` (48/50): Reconcile seat quantities with active users, subscription quantity, billing period, plan rules, pending changes, invoice impact, and approver.
- `billing.renewal_risk_alert_packet` (48/50): Alert renewal risk with renewal date, payment health, usage/adoption context, cancellation signals, unpaid invoices, owner, and recommended action.

## Highest-Fit Candidates

- `billing.entitlement_provisioning_packet` - Entitlement Provisioning Packet
- `billing.invoice_lifecycle_control_packet` - Invoice Lifecycle Control Packet
- `billing.product_price_catalog_packet` - Product Price Catalog Packet
- `billing.subscription_lifecycle_state_packet` - Subscription Lifecycle State Packet
- `billing.usage_meter_event_packet` - Usage Meter Event Packet
- `billing.webhook_idempotency_packet` - Webhook Idempotency Packet
- `billing.checkout_purchase_confirmation_packet` - Checkout Purchase Confirmation Packet
- `billing.dunning_revenue_recovery_packet` - Dunning Revenue Recovery Packet
- `billing.entitlement_audit_drift_packet` - Entitlement Audit Drift Packet
- `billing.invoice_payment_failure_packet` - Invoice Payment Failure Packet
- `billing.plan_upgrade_downgrade_packet` - Plan Upgrade Downgrade Packet
- `billing.refund_credit_note_packet` - Refund Credit Note Packet

## Teleon Takeaways

- Billing actions are customer-impacting financial mutations and should require
  source-backed receipts, owner approval, idempotency, and audit trails.
- Entitlements should be reconciled against billing truth before access is
  granted, revoked, paused, or resumed.
- Usage-based billing needs meter mapping, dedupe keys, billing-period scope,
  raw-event-to-invoice reconciliation, and variance review.
- Revenue recovery and retention workflows should distinguish customer-safe
  messages from actual billing or access changes.

## Honest Gaps

- No package was installed and no Stripe, Chargebee, Paddle, RevenueCat,
  Metronome, cloud resource, paid API, secret, browser, container, or
  production billing system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local billing integration is configured or
  healthy.
