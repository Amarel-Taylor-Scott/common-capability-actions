#!/usr/bin/env python3
"""Append Batch 62 billing, subscription, entitlement, metering, invoicing, and revenue-retention actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:51:04Z"
BATCH = 62
SLICE = "billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows"
NEXT_SLICE = "procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows"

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
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring subscriptions, subscription lifecycle, billing cycles, invoices, and subscription state."),
    ("stripe.products_prices", "Stripe Products and Prices Overview", "https://docs.stripe.com/products-prices/overview", "Stripe", "Official Stripe context for products, prices, recurring intervals, currencies, price IDs, and product catalog modeling."),
    ("stripe.entitlements", "Stripe Entitlements", "https://docs.stripe.com/billing/entitlements", "Stripe", "Official Stripe context for feature entitlements, active entitlement events, lookup keys, product features, and access provisioning."),
    ("stripe.usage_based", "Stripe Usage-Based Billing", "https://docs.stripe.com/billing/subscriptions/usage-based", "Stripe", "Official Stripe context for metered billing, meter events, usage records, aggregation, and invoicing usage."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, invoice lifecycle, payment collection, invoice items, and customer billing."),
    ("stripe.revenue_recovery", "Stripe Revenue Recovery", "https://docs.stripe.com/billing/revenue-recovery", "Stripe", "Official Stripe context for failed-payment recovery, retries, recovery automations, and dunning-like billing workflows."),
    ("stripe.webhooks", "Stripe Webhooks", "https://docs.stripe.com/webhooks", "Stripe", "Official Stripe context for webhook endpoints, event handling, signatures, retries, and asynchronous billing events."),
    ("stripe.trials", "Stripe Subscription Trials", "https://docs.stripe.com/billing/subscriptions/trials", "Stripe", "Official Stripe context for trials, trial periods, trial settings, conversion behavior, and trial lifecycle."),
    ("stripe.subscription_changes", "Stripe Change Subscriptions", "https://docs.stripe.com/billing/subscriptions/change", "Stripe", "Official Stripe context for subscription updates, price changes, proration, quantity changes, and plan transitions."),
    ("stripe.customer_portal", "Stripe Customer Portal", "https://docs.stripe.com/customer-management", "Stripe", "Official Stripe context for customer self-service portal, billing details, subscription management, payment methods, and invoices."),
    ("chargebee.subscriptions", "Chargebee Subscriptions API", "https://apidocs.chargebee.com/docs/api/subscriptions", "Chargebee", "Official Chargebee context for subscription objects, lifecycle operations, plans/items, add-ons, billing periods, and subscription changes."),
    ("chargebee.invoices", "Chargebee Invoices API", "https://apidocs.chargebee.com/docs/api/invoices", "Chargebee", "Official Chargebee context for invoices, invoice states, line items, payments, credits, and collections."),
    ("chargebee.usages", "Chargebee Usages API", "https://apidocs.chargebee.com/docs/api/usages", "Chargebee", "Official Chargebee context for usage records, metered components, subscription usage, and usage-based billing."),
    ("chargebee.events", "Chargebee Events API", "https://apidocs.chargebee.com/docs/api/events", "Chargebee", "Official Chargebee context for billing events, event types, webhooks, event retrieval, and asynchronous integration receipts."),
    ("chargebee.credit_notes", "Chargebee Credit Notes API", "https://apidocs.chargebee.com/docs/api/credit_notes", "Chargebee", "Official Chargebee context for credit notes, refunds, adjustments, line items, and billing corrections."),
    ("chargebee.item_prices", "Chargebee Item Prices API", "https://apidocs.chargebee.com/docs/api/item_prices", "Chargebee", "Official Chargebee context for item prices, plans, add-ons, billing frequency, currencies, and catalog pricing."),
    ("paddle.products_prices", "Paddle Products and Prices", "https://developer.paddle.com/build/products/create-products-prices", "Paddle", "Official Paddle context for products, prices, billing intervals, currencies, catalog setup, and product-price relationships."),
    ("paddle.subscriptions", "Paddle Subscriptions", "https://developer.paddle.com/build/subscriptions/overview", "Paddle", "Official Paddle context for subscription lifecycle, recurring billing, subscription updates, cancellation, and scheduled changes."),
    ("paddle.transactions", "Paddle Transactions", "https://developer.paddle.com/build/transactions/overview", "Paddle", "Official Paddle context for transactions, payments, checkout, invoices, billing details, and purchase flow state."),
    ("paddle.webhooks", "Paddle Webhooks", "https://developer.paddle.com/webhooks/overview", "Paddle", "Official Paddle context for webhook destinations, event types, signatures, retries, and subscription/payment event handling."),
    ("paddle.customer_portal", "Paddle Customer Portal", "https://developer.paddle.com/build/customer-portal", "Paddle", "Official Paddle context for customer portal sessions, self-service subscription management, payment methods, and customer-facing billing actions."),
    ("revenuecat.entitlements", "RevenueCat Entitlements", "https://www.revenuecat.com/docs/getting-started/entitlements", "RevenueCat", "Official RevenueCat context for entitlements, products, offerings, active access, and subscription-backed feature access."),
    ("revenuecat.webhooks", "RevenueCat Webhooks", "https://www.revenuecat.com/docs/integrations/webhooks", "RevenueCat", "Official RevenueCat context for webhook delivery, subscription lifecycle events, product events, and backend integrations."),
    ("metronome.product_access", "Metronome Product Access", "https://docs.metronome.com/guides/customers-billing/manage-customers/manage-product-access", "Metronome", "Official Metronome context for customer product access, plans, contracts, commitments, and billing access state."),
    ("metronome.usage_events", "Metronome Usage Events", "https://docs.metronome.com/guides/events/send-usage-events", "Metronome", "Official Metronome context for usage event ingestion, customer IDs, transaction IDs, deduplication, and metered billing events."),
    ("metronome.invoices", "Metronome Invoices", "https://docs.metronome.com/guides/invoices", "Metronome", "Official Metronome context for invoices, billable usage, invoice review, invoice status, and usage-based billing outputs."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_billing_subscription_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_billing_or_revenue_action_to_human_review_before_customer_or_financial_mutation")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "billing_scope_recorded", "financial_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_or_subscription_ref + billing_action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_billing_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_billing_subscription_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "change_customer_billing_state_without_financial_owner_approval",
                "provision_or_revoke_entitlement_without_subscription_and_payment_receipt",
                "emit_usage_or_invoice_adjustment_without_idempotency_and_reconciliation",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "customer_or_subscription_ref", "billing_scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenOptimizationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "billing.product_price_catalog_packet", "name": "Product Price Catalog Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.products_prices", "chargebee.item_prices", "paddle.products_prices"], "one": "Normalize products, prices, currencies, intervals, tiers, add-ons, lookup keys, active state, and catalog owner approval.", "problem": "Agents need catalog receipts before quoting, checkout, entitlement mapping, or subscription changes.", "receipts": ["catalog_ref", "product_count", "price_count", "currency_count", "decision"], "forbidden": ["quote_or_checkout_without_active_price_catalog", "mix_catalog_versions_without_policy", "hide_inactive_price_or_currency_gap"]},
    {"id": "billing.subscription_lifecycle_state_packet", "name": "Subscription Lifecycle State Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.subscriptions", "chargebee.subscriptions", "paddle.subscriptions"], "one": "Track subscription lifecycle with customer, plan, status, period dates, trial, cancellation, renewal, scheduled changes, and source events.", "problem": "Agents need lifecycle receipts before changing access, renewals, or customer messaging.", "receipts": ["subscription_ref", "customer_ref", "status", "period_ref", "decision"], "forbidden": ["change_access_or_renewal_without_subscription_state", "ignore_scheduled_change_or_cancellation", "hide_conflicting_provider_status"]},
    {"id": "billing.checkout_purchase_confirmation_packet", "name": "Checkout Purchase Confirmation Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["paddle.transactions", "stripe.subscriptions", "stripe.webhooks"], "one": "Confirm purchases with transaction/session, customer, products, prices, payment status, invoice, entitlement plan, webhook event, and idempotency key.", "problem": "Agents need purchase receipts before onboarding paid users or provisioning access.", "receipts": ["transaction_ref", "customer_ref", "payment_status", "invoice_ref", "decision"], "forbidden": ["provision_paid_access_without_purchase_and_payment_receipt", "double_process_checkout_webhook", "hide_failed_or_pending_payment_state"]},
    {"id": "billing.entitlement_provisioning_packet", "name": "Entitlement Provisioning Packet", "cat": "security_compliance", "score": 50, "sources": ["stripe.entitlements", "revenuecat.entitlements", "metronome.product_access"], "one": "Provision entitlements from active subscription/product access with feature key, customer/user mapping, activation event, expiry, and audit receipt.", "problem": "Agents need entitlement receipts before granting or changing product access.", "receipts": ["entitlement_ref", "feature_key", "customer_or_user_ref", "access_status", "decision"], "forbidden": ["grant_entitlement_without_active_subscription_or_product_access", "map_entitlement_to_wrong_user_or_account", "hide_expiry_or_revocation_state"]},
    {"id": "billing.usage_meter_event_packet", "name": "Usage Meter Event Packet", "cat": "data_validation", "score": 50, "sources": ["stripe.usage_based", "chargebee.usages", "metronome.usage_events"], "one": "Validate usage meter events with customer, meter name, quantity, timestamp, transaction/idempotency key, product mapping, and acceptance receipt.", "problem": "Agents need metering receipts before billing usage or enforcing quotas.", "receipts": ["usage_event_ref", "customer_ref", "meter_ref", "quantity", "decision"], "forbidden": ["emit_usage_without_idempotency_and_customer_mapping", "bill_usage_from_unmapped_meter", "hide_duplicate_or_late_usage_event"]},
    {"id": "billing.usage_aggregation_reconciliation_packet", "name": "Usage Aggregation Reconciliation Packet", "cat": "context_verification", "score": 49, "sources": ["stripe.usage_based", "chargebee.usages", "metronome.invoices"], "one": "Reconcile usage totals by customer, subscription, meter, billing period, raw events, aggregation rule, invoice line, and variance.", "problem": "Agents need usage reconciliation receipts before invoicing or quota enforcement.", "receipts": ["reconciliation_ref", "event_count", "invoice_line_ref", "variance", "decision"], "forbidden": ["invoice_usage_without_event_to_line_reconciliation", "ignore_duplicate_late_or_negative_usage", "hide_aggregation_rule_change"]},
    {"id": "billing.invoice_lifecycle_control_packet", "name": "Invoice Lifecycle Control Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.invoicing", "chargebee.invoices", "metronome.invoices"], "one": "Control invoice lifecycle with draft/final/open/paid/void status, line items, taxes, credits, payment attempts, due date, and owner review.", "problem": "Agents need invoice-state receipts before sending, voiding, collecting, or adjusting invoices.", "receipts": ["invoice_ref", "status", "line_item_count", "amount_due", "decision"], "forbidden": ["send_void_or_adjust_invoice_without_state_and_owner_review", "hide_line_item_tax_or_credit_variance", "collect_from_unapproved_invoice"]},
    {"id": "billing.invoice_payment_failure_packet", "name": "Invoice Payment Failure Packet", "cat": "notification_alerting", "score": 49, "sources": ["stripe.revenue_recovery", "stripe.invoicing", "paddle.webhooks"], "one": "Detect invoice payment failures with invoice, customer, attempt count, failure reason, retry schedule, payment method state, and customer-safe next action.", "problem": "Agents need failure receipts before dunning, access change, or customer communication.", "receipts": ["invoice_ref", "customer_ref", "failure_reason", "retry_status", "decision"], "forbidden": ["dun_or_revoke_access_without_failure_and_retry_receipt", "hide_payment_method_or_retry_state", "message_customer_from_unverified_failure"]},
    {"id": "billing.dunning_revenue_recovery_packet", "name": "Dunning Revenue Recovery Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["stripe.revenue_recovery", "chargebee.invoices", "paddle.subscriptions"], "one": "Govern dunning with failed invoice, retry rules, grace period, customer segment, message cadence, access policy, and recovery outcome.", "problem": "Agents need revenue-recovery receipts before escalating failed payments or changing service access.", "receipts": ["dunning_ref", "invoice_ref", "retry_count", "grace_period_status", "decision"], "forbidden": ["start_dunning_without_invoice_and_retry_policy", "revoke_access_before_grace_policy", "overmessage_customer_after_recovery_or_cancellation"]},
    {"id": "billing.trial_conversion_guardrail_packet", "name": "Trial Conversion Guardrail Packet", "cat": "human_approval_review", "score": 49, "sources": ["stripe.trials", "stripe.subscriptions", "paddle.subscriptions"], "one": "Gate trial conversion with trial end, payment method, reminder status, pricing, entitlements, usage value, cancellation path, and approval policy.", "problem": "Agents need trial guardrails before converting users, billing them, or changing access.", "receipts": ["trial_ref", "customer_ref", "trial_end", "payment_method_status", "decision"], "forbidden": ["convert_trial_without_notice_payment_and_pricing_receipt", "hide_cancellation_or_optout_path", "grant_or_revoke_entitlement_without_trial_state"]},
    {"id": "billing.plan_upgrade_downgrade_packet", "name": "Plan Upgrade Downgrade Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["stripe.subscription_changes", "chargebee.subscriptions", "paddle.subscriptions"], "one": "Review plan changes with current plan, target plan, effective date, proration, entitlements, limits, invoice impact, and customer/owner approval.", "problem": "Agents need plan-change receipts before mutating subscription or access state.", "receipts": ["subscription_ref", "from_plan", "to_plan", "effective_at", "decision"], "forbidden": ["change_plan_without_invoice_and_entitlement_impact", "hide_proration_or_limit_change", "downgrade_without_customer_or_owner_approval"]},
    {"id": "billing.proration_credit_adjustment_packet", "name": "Proration Credit Adjustment Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.subscription_changes", "chargebee.credit_notes", "stripe.invoicing"], "one": "Validate prorations, credits, and billing adjustments with reason, period, line items, credit note, invoice impact, approval, and audit trail.", "problem": "Agents need adjustment receipts before issuing credits or changing customer balances.", "receipts": ["adjustment_ref", "invoice_ref", "credit_note_ref", "amount", "decision"], "forbidden": ["issue_credit_or_proration_without_reason_and_approval", "hide_negative_invoice_or_balance_impact", "adjust_wrong_billing_period"]},
    {"id": "billing.discount_coupon_policy_packet", "name": "Discount Coupon Policy Packet", "cat": "human_approval_review", "score": 48, "sources": ["stripe.products_prices", "chargebee.subscriptions", "paddle.transactions"], "one": "Gate discounts with coupon/promotion, eligibility, duration, stacking, renewal impact, margin caveat, approver, and audit receipt.", "problem": "Agents need discount policy receipts before applying or extending promotions.", "receipts": ["discount_ref", "customer_ref", "duration", "amount_or_percent", "decision"], "forbidden": ["apply_discount_without_eligibility_and_approval", "stack_promotions_against_policy", "hide_renewal_or_margin_impact"]},
    {"id": "billing.tax_currency_localization_packet", "name": "Tax Currency Localization Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.products_prices", "stripe.invoicing", "paddle.transactions"], "one": "Check billing localization with currency, customer country, tax IDs, invoice language/details, price availability, and compliance owner review.", "problem": "Agents need localization receipts before checkout or invoicing customers in different regions.", "receipts": ["customer_ref", "currency", "country", "tax_status", "decision"], "forbidden": ["checkout_or_invoice_without_currency_and_tax_review", "use_unavailable_price_or_currency", "hide_missing_tax_or_invoice_details"]},
    {"id": "billing.payment_method_update_packet", "name": "Payment Method Update Packet", "cat": "security_compliance", "score": 48, "sources": ["stripe.customer_portal", "stripe.revenue_recovery", "paddle.customer_portal"], "one": "Coordinate payment method update flows with customer portal, failed invoice context, authentication boundary, customer notification, and retry outcome.", "problem": "Agents need payment-method receipts before prompting customers or retrying collection.", "receipts": ["customer_ref", "portal_session_ref", "invoice_ref", "retry_status", "decision"], "forbidden": ["collect_or_store_payment_method_outside_approved_portal", "retry_payment_without_customer_context", "hide_authentication_or_portal_boundary"]},
    {"id": "billing.webhook_idempotency_packet", "name": "Webhook Idempotency Packet", "cat": "data_validation", "score": 50, "sources": ["stripe.webhooks", "chargebee.events", "paddle.webhooks", "revenuecat.webhooks"], "one": "Process billing webhooks with event ID, signature status, provider, event type, object ref, replay status, idempotency key, and side-effect log.", "problem": "Agents need webhook receipts before mutating billing, entitlement, CRM, or customer state.", "receipts": ["event_ref", "provider", "event_type", "signature_status", "decision"], "forbidden": ["mutate_state_from_unsigned_or_duplicate_webhook", "double_process_provider_event", "drop_side_effect_or_replay_receipt"]},
    {"id": "billing.subscription_cancellation_retention_packet", "name": "Subscription Cancellation Retention Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["stripe.subscription_changes", "paddle.subscriptions", "chargebee.subscriptions"], "one": "Review cancellations with reason, effective date, access end, invoice state, retention offer eligibility, feedback, owner, and customer-safe response.", "problem": "Agents need cancellation receipts before retention outreach, access changes, or churn reporting.", "receipts": ["subscription_ref", "cancellation_reason", "effective_at", "retention_status", "decision"], "forbidden": ["retain_or_revoke_without_cancellation_and_access_receipt", "ignore_customer_cancellation_instruction", "hide_unpaid_invoice_or_refund_obligation"]},
    {"id": "billing.pause_resume_access_packet", "name": "Pause Resume Access Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["stripe.subscriptions", "chargebee.subscriptions", "revenuecat.entitlements"], "one": "Coordinate subscription pauses/resumes with billing status, entitlement state, effective dates, customer notice, invoice impact, and rollback plan.", "problem": "Agents need pause/resume receipts before changing billed access or service limits.", "receipts": ["subscription_ref", "pause_status", "resume_at", "entitlement_status", "decision"], "forbidden": ["pause_or_resume_without_billing_and_entitlement_review", "hide_invoice_or_access_impact", "miss_customer_notification"]},
    {"id": "billing.customer_portal_policy_packet", "name": "Customer Portal Policy Packet", "cat": "security_compliance", "score": 48, "sources": ["stripe.customer_portal", "paddle.customer_portal", "stripe.subscriptions"], "one": "Govern customer portal actions with allowed self-service operations, subscription scope, payment method boundaries, cancellation behavior, and audit policy.", "problem": "Agents need portal policy receipts before directing customers to self-service billing actions.", "receipts": ["portal_policy_ref", "customer_ref", "allowed_action_count", "scope_hash", "decision"], "forbidden": ["send_customer_to_portal_without_allowed_action_policy", "allow_unreviewed_cancellation_or_plan_change", "hide_payment_method_boundary"]},
    {"id": "billing.refund_credit_note_packet", "name": "Refund Credit Note Packet", "cat": "finance_accounting", "score": 49, "sources": ["chargebee.credit_notes", "stripe.invoicing", "paddle.transactions"], "one": "Review refunds and credit notes with transaction, invoice, reason, amount, customer, product access impact, approval, and accounting receipt.", "problem": "Agents need refund/credit receipts before changing cash, balances, or customer access.", "receipts": ["refund_or_credit_ref", "invoice_ref", "transaction_ref", "amount", "decision"], "forbidden": ["issue_refund_or_credit_without_invoice_transaction_and_approval", "hide_access_or_revenue_impact", "refund_wrong_customer_or_period"]},
    {"id": "billing.entitlement_audit_drift_packet", "name": "Entitlement Audit Drift Packet", "cat": "context_verification", "score": 49, "sources": ["stripe.entitlements", "revenuecat.entitlements", "metronome.product_access"], "one": "Detect entitlement drift between billing source, product access store, user/account mapping, feature keys, subscription status, and revocation state.", "problem": "Agents need drift receipts before reconciling access or responding to support escalations.", "receipts": ["entitlement_audit_ref", "drift_count", "customer_or_user_ref", "source_status", "decision"], "forbidden": ["auto_correct_entitlement_drift_without_source_review", "grant_access_from_stale_subscription", "hide_revocation_or_mapping_conflict"]},
    {"id": "billing.revenue_recognition_export_packet", "name": "Revenue Recognition Export Packet", "cat": "finance_accounting", "score": 47, "sources": ["stripe.invoicing", "chargebee.invoices", "metronome.invoices"], "one": "Prepare revenue exports with invoice lines, service period, usage, credits, taxes, customer, product, currency, status, and accounting caveats.", "problem": "Agents need revenue export receipts before sending data to finance, reporting, or reconciliation workflows.", "receipts": ["export_ref", "invoice_count", "line_item_count", "currency_count", "decision"], "forbidden": ["export_revenue_without_invoice_status_and_period_fields", "mix_draft_and_final_invoice_lines_without_caveat", "hide_credit_tax_or_currency_impact"]},
    {"id": "billing.contract_commit_credit_packet", "name": "Contract Commit Credit Packet", "cat": "finance_accounting", "score": 48, "sources": ["metronome.product_access", "metronome.invoices", "stripe.usage_based"], "one": "Track contract commits and credits with customer, contract period, committed amount, drawdown usage, remaining balance, overage policy, and owner review.", "problem": "Agents need commit/credit receipts before invoicing usage or alerting account teams.", "receipts": ["contract_ref", "commit_amount", "drawdown_amount", "remaining_balance", "decision"], "forbidden": ["apply_commit_or_credit_without_contract_and_usage_receipt", "hide_overage_or_expiry_policy", "invoice_against_wrong_contract_period"]},
    {"id": "billing.seat_quantity_trueup_packet", "name": "Seat Quantity True-Up Packet", "cat": "data_validation", "score": 48, "sources": ["stripe.subscription_changes", "chargebee.subscriptions", "paddle.subscriptions"], "one": "Reconcile seat quantities with active users, subscription quantity, billing period, plan rules, pending changes, invoice impact, and approver.", "problem": "Agents need true-up receipts before changing quantities or billing for seats.", "receipts": ["subscription_ref", "active_seat_count", "billed_quantity", "variance", "decision"], "forbidden": ["change_seat_quantity_without_active_user_and_invoice_receipt", "ignore_pending_subscription_change", "hide_negative_or_prorated_adjustment"]},
    {"id": "billing.renewal_risk_alert_packet", "name": "Renewal Risk Alert Packet", "cat": "notification_alerting", "score": 48, "sources": ["stripe.subscriptions", "chargebee.subscriptions", "paddle.subscriptions", "stripe.revenue_recovery"], "one": "Alert renewal risk with renewal date, payment health, usage/adoption context, cancellation signals, unpaid invoices, owner, and recommended action.", "problem": "Agents need renewal-risk receipts before notifying success, sales, or finance teams.", "receipts": ["renewal_ref", "subscription_ref", "risk_signal_count", "owner_ref", "decision"], "forbidden": ["alert_or_escalate_renewal_without_subscription_and_payment_context", "hide_unpaid_invoice_or_cancellation_signal", "recommend_outreach_without_owner"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "customer billing, subscription, plan, quantity, discount, refund, credit, trial conversion, or cancellation state changed without customer/subscription source receipts, financial owner approval, invoice impact, and audit trail", "url": URLS["stripe.subscriptions"], "reason": "Billing mutations affect customer access, cash, accounting, and contractual expectations.", "risk": "destructive", "safe_alternative": "Use subscription lifecycle, plan change, trial guardrail, proration/credit, discount policy, refund/credit, and cancellation retention packets."},
    {"item": "product access or entitlements granted, revoked, paused, or resumed without active subscription/product-access source, user/account mapping, expiry, revocation state, and drift review", "url": URLS["stripe.entitlements"], "reason": "Entitlement mistakes can create unauthorized access or unjustified lockouts.", "risk": "unsafe", "safe_alternative": "Use entitlement provisioning, pause/resume access, customer portal policy, and entitlement audit drift packets."},
    {"item": "usage meter events, quantity true-ups, commits, credits, or usage invoices generated without idempotency keys, meter mapping, raw event reconciliation, period scope, and variance receipt", "url": URLS["metronome.usage_events"], "reason": "Usage billing errors directly affect customer charges and revenue accuracy.", "risk": "unsafe", "safe_alternative": "Use usage meter event, usage aggregation reconciliation, contract commit credit, and seat quantity true-up packets."},
    {"item": "billing webhook side effects applied from unsigned, duplicate, replayed, stale, or ambiguous provider events without event ID, signature, object ref, idempotency, and side-effect log", "url": URLS["stripe.webhooks"], "reason": "Webhook mistakes can double-charge, double-provision, revoke access incorrectly, or corrupt billing state.", "risk": "unsafe", "safe_alternative": "Use webhook idempotency packets before any billing or entitlement mutation."},
    {"item": "dunning, revenue recovery, payment method prompts, renewal-risk alerts, or customer billing messages sent without invoice/payment state, retry/grace policy, customer-safe copy, and owner review", "url": URLS["stripe.revenue_recovery"], "reason": "Customer billing communication can harm trust if based on stale or incorrect payment state.", "risk": "privacy", "safe_alternative": "Use invoice payment failure, dunning recovery, payment method update, renewal risk, and customer portal policy packets."},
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
    marker = "## Batch 62 - Billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Stripe subscriptions/products/prices/entitlements/usage-based billing/invoicing/revenue recovery/webhooks/trials/customer portal, Chargebee subscriptions/invoices/usages/events/credit notes/item prices, Paddle products/prices/subscriptions/transactions/webhooks/customer portal, RevenueCat entitlements/webhooks, and Metronome product access/usage events/invoices.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["subscription lifecycle governance workflow", "entitlement provisioning workflow", "usage metering reconciliation workflow", "invoice lifecycle workflow", "revenue recovery workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["billing webhook idempotency endpoint", "usage meter event validator endpoint", "entitlement provisioning endpoint", "invoice payment failure endpoint", "renewal risk alert endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["usage aggregation reconciliation worker", "entitlement drift audit worker", "invoice lifecycle monitor worker", "dunning recovery worker", "revenue recognition export worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["billing change reviewer", "subscription lifecycle explainer", "invoice caveat writer", "entitlement drift reviewer", "revenue recovery message reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["billing catalog MCP tool", "subscription lifecycle MCP tool", "usage metering MCP tool", "invoice lifecycle MCP tool", "entitlement audit MCP tool"])
    write_json(ROOT / "catalog" / "billing-subscription-patterns.json", {"schema": "common-capability-actions.billing_subscription_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "billing-subscription-worker-actions.md").write_text(f"""# Billing, Subscription, Entitlement, Usage Metering, Pricing, Invoicing, And Revenue Retention Worker Actions

Batch completed: `{NOW}`

This slice adds product/price catalog governance, subscription lifecycle state,
checkout confirmation, entitlement provisioning, usage meter events, usage
aggregation reconciliation, invoice lifecycle controls, failed-payment alerts,
dunning/revenue recovery, trial conversion guardrails, plan changes, prorations
and credits, discounts, tax/currency localization, payment method update flows,
webhook idempotency, cancellation/retention, pause/resume access, customer
portal policy, refunds/credit notes, entitlement drift audits, revenue exports,
contract commits/credits, seat true-ups, and renewal-risk alerts.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "billing-subscription.md"
    marker = "## Batch 62 Expansion"
    text = path.read_text() if path.exists() else "# Billing / Subscription / Entitlement / Metering / Revenue Retention Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 62 report:

```text
/home/username/code_projects/common-capability-actions/reports/billing-subscription-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 62 added billing, subscription, entitlement, usage metering, pricing,
invoicing, and revenue retention workflow actions. High-fit additions include
product/price catalog governance, subscription lifecycle state, checkout
confirmation, entitlement provisioning, usage meter events, usage
reconciliation, invoice lifecycle control, failed-payment detection, dunning
and recovery, trial conversion guardrails, plan changes, prorations/credits,
discount policy, tax/currency localization, payment method updates, webhook
idempotency, cancellation/retention, pause/resume access, customer portal
policy, refunds/credit notes, entitlement drift audits, revenue exports,
contract commits/credits, seat true-ups, and renewal-risk alerts.

Strategic finding:

Teleon should treat billing automation as governed financial and access-control
work. Customer billing state, invoices, entitlements, usage events, discounts,
credits, refunds, dunning, renewals, and cancellations require idempotent
receipts, reconciliation, owner approval, and audit trails before agents act.

No packages were installed. No Stripe, Chargebee, Paddle, RevenueCat,
Metronome, cloud resource, paid API, secret, browser, container, or production
billing system was used by this batch.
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
        "Stripe, Chargebee, Paddle, RevenueCat, and Metronome docs for subscriptions, products/prices, entitlements, usage metering, invoices, webhooks, customer portals, and revenue recovery",
        "Billing workflows covering subscription lifecycle, usage event idempotency, invoice state, payment failure, dunning, cancellation/retention, discounts, credits, refunds, and renewal risk",
        "Access-control workflows covering entitlements, product access, pause/resume, trial conversion, customer portal boundaries, and entitlement drift audits",
    ]
    state["batch_62"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/billing-subscription-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_62"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 62 - Billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows"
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
- Added `catalog/billing-subscription-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/billing-subscription-worker-actions.md`.
- Added `use-cases/billing-subscription.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Billing changes need financial owner review, invoice impact, customer-safe
  state, and audit receipts before mutation.
- Entitlements should be provisioned from active billing/product-access truth,
  then audited for drift against user/account mappings.
- Usage-based billing requires idempotency, meter mapping, period scope,
  raw-event reconciliation, and variance handling.
- Revenue recovery needs payment/invoice state, retry/grace policies, and
  customer-safe messaging before dunning or access changes.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No billing provider, payment platform, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 62" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 62

Completed billing, subscription, entitlement, usage metering, pricing,
invoicing, and revenue retention workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/billing-subscription-worker-actions.md
```

New high-fit billing candidates:

- `billing.product_price_catalog_packet`
- `billing.subscription_lifecycle_state_packet`
- `billing.entitlement_provisioning_packet`
- `billing.usage_meter_event_packet`
- `billing.invoice_lifecycle_control_packet`
- `billing.webhook_idempotency_packet`
- `billing.entitlement_audit_drift_packet`
- `billing.usage_aggregation_reconciliation_packet`
- `billing.trial_conversion_guardrail_packet`
- `billing.renewal_risk_alert_packet`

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
