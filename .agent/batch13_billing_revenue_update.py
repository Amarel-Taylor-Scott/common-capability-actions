#!/usr/bin/env python3
"""Append Batch 13 billing, metering, entitlements, and revenue-ops actions."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T19:31:10Z"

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


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


SOURCES = [
    ("stripe.billing", "Billing", "https://docs.stripe.com/billing", "Stripe", "Official Stripe Billing overview for subscriptions, usage, invoicing, pricing, customer portal, and revenue recovery."),
    ("stripe.webhooks", "Receive Stripe events in your webhook endpoint", "https://docs.stripe.com/webhooks", "Stripe", "Official Stripe webhook guidance for event destinations, POST handlers, signatures, thin/snapshot events, and local testing."),
    ("stripe.subscription_webhooks", "Using webhooks with subscriptions", "https://docs.stripe.com/billing/subscriptions/webhooks", "Stripe", "Official subscription webhook lifecycle guidance including subscription, invoice, payment failure, and entitlement update events."),
    ("stripe.usage_recording_api", "Record usage for billing with the API", "https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api", "Stripe", "Official Stripe usage-meter event guidance, idempotency, timestamps, rate limits, and meter error events."),
    ("stripe.entitlements", "Entitlements", "https://docs.stripe.com/billing/entitlements", "Stripe", "Official Stripe entitlement overview for granting and revoking product feature access."),
    ("stripe.invoicing_overview", "How invoicing works", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe invoicing overview."),
    ("stripe.revenue_recovery", "Revenue recovery", "https://docs.stripe.com/billing/revenue-recovery", "Stripe", "Official Stripe revenue recovery overview."),
    ("stripe.revenue_recognition", "Revenue Recognition", "https://docs.stripe.com/revenue-recognition", "Stripe", "Official Stripe Revenue Recognition overview."),
    ("stripe.customer_management", "Provide a customer portal to your customers", "https://docs.stripe.com/customer-management", "Stripe", "Official Stripe customer portal documentation for subscription and payment-method self-service."),
    ("stripe.tax", "Stripe Tax", "https://docs.stripe.com/tax", "Stripe", "Official Stripe Tax overview for sales tax, VAT, GST, registration, calculation, filing, and thresholds."),
    ("stripe.reports", "Stripe reporting", "https://docs.stripe.com/reports", "Stripe", "Official Stripe reporting overview for balance, payout reconciliation, reports, revenue recognition, and accounting exports."),
    ("stripe.disputes", "Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe disputes overview for chargebacks and evidence response workflows."),
    ("paddle.webhooks", "Webhooks", "https://developer.paddle.com/webhooks/", "Paddle", "Official Paddle Billing webhook index covering customer, subscription, transaction, adjustment, payout, API key, and report events."),
    ("chargebee.events", "Events", "https://apidocs.chargebee.com/docs/api/events", "Chargebee", "Official Chargebee Events API documentation covering webhooks, retries, duplicate handling, out-of-order delivery, and resource versions."),
    ("openmeter.docs", "Documentation", "https://openmeter.io/docs", "OpenMeter", "Official OpenMeter documentation for metering, billing, subscriptions, entitlements, limits, usage syncs, notifications, and Kubernetes deployment."),
    ("metronome.api_quickstart", "API quickstart", "https://docs.metronome.com/guides/get-started/api-quickstart", "Metronome", "Official Metronome API quickstart for usage-based billing integrations."),
    ("lago.docs", "Welcome to Lago", "https://docs.getlago.com/", "Lago", "Official Lago documentation home for open-source billing guides, APIs, templates, and integrations."),
    ("killbill.subscription_guide", "Kill Bill subscription guide", "https://docs.killbill.io/latest/userguide_subscription", "Kill Bill", "Official Kill Bill subscription billing guide for catalog, subscriptions, plans, add-ons, invoices, and billing rules."),
]


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


URLS = {sid: url for sid, _, url, _, _ in SOURCES}
STRIPE_CORE = [URLS["stripe.billing"], URLS["stripe.webhooks"], URLS["stripe.subscription_webhooks"]]
USAGE = [URLS["stripe.usage_recording_api"], URLS["openmeter.docs"], URLS["metronome.api_quickstart"], URLS["lago.docs"]]
ENTITLEMENTS = [URLS["stripe.entitlements"], URLS["openmeter.docs"], URLS["killbill.subscription_guide"]]
INVOICES = [URLS["stripe.invoicing_overview"], URLS["stripe.subscription_webhooks"], URLS["stripe.reports"]]
REVOPS = [URLS["stripe.reports"], URLS["stripe.revenue_recognition"], URLS["stripe.revenue_recovery"]]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    input_contract: str,
    output_contract: str,
    runtime_classes: list[str],
    interfaces: list[str],
    deterministic: str,
    fallback: str,
    success: list[str],
    idempotency: str,
    retry: str,
    dlq: str,
    forbidden: list[str],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    notes: str,
    implementations: list[str] | None = None,
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["cloud_function", "queue_worker", "k8s_job"],
        "agent_problem_it_solves": problem,
        "input_contract": input_contract,
        "output_contract": output_contract,
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipt_fields,
        "openhubs": openhubs,
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


ACTIONS = [
    action(
        "billing.webhook_event_verify_ingest",
        "Billing Webhook Event Verify Ingest",
        "api_connector",
        "Verify billing-provider webhook authenticity, normalize the event, dedupe it, and emit a durable billing event receipt.",
        "Agents need a trusted revenue-event boundary before reacting to payments, subscriptions, invoices, disputes, or entitlements.",
        "BillingWebhookEventIngestRequest.v1",
        "BillingWebhookEventReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "edge_function"],
        ["HTTP API", "webhook", "MCP tool", "event trigger"],
        "verify_signature_parse_event_dedupe_and_persist_before_downstream_actions",
        "route_unverified_or_unknown_event_to_quarantine_review",
        ["signature_or_auth_checked", "event_id_present", "provider_recorded", "dedupe_status_recorded", "receipt_written"],
        "provider + account_context + event_id",
        "return_2xx_only_after_durable_enqueue_when_provider_requires_retry_safety",
        "dead_letter_invalid_signature_unknown_schema_or_repeated_processing_failure",
        ["accept_unverified_webhook", "log_provider_secret", "mutate_entitlement_before_durable_event"],
        ["provider", "event_id", "event_type", "account_context", "schema_version", "dedupe_status", "received_at"],
        ["OpenEndpointHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        50,
        [URLS["stripe.webhooks"], URLS["paddle.webhooks"], URLS["chargebee.events"]],
        "Core revenue-plane ingress primitive for payment providers and billing engines.",
    ),
    action(
        "billing.subscription_lifecycle_sync",
        "Subscription Lifecycle Sync",
        "workflow_orchestration",
        "Synchronize subscription status, plan, period, trial, pause, cancel, and renewal transitions into an internal subscription state ledger.",
        "Agents need reliable subscription state before granting access, sending lifecycle messages, or forecasting revenue.",
        "SubscriptionLifecycleSyncRequest.v1",
        "SubscriptionLifecycleSyncReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow"],
        ["event trigger", "HTTP API", "MCP tool", "queue command"],
        "apply_event_ordering_and_resource_version_rules_to_subscription_state",
        "fetch_provider_resource_or_route_out_of_order_conflict_to_review",
        ["subscription_id_present", "provider_status_recorded", "resource_version_checked", "internal_state_written"],
        "provider + subscription_id + provider_event_id_or_resource_version",
        "retry_provider_read_and_state_compare_and_swap",
        "dead_letter_conflicting_resource_version_or_unknown_status",
        ["grant_access_from_unverified_status", "ignore_out_of_order_event", "overwrite_state_without_receipt"],
        ["provider", "subscription_id", "previous_status", "new_status", "resource_version", "event_id", "applied_at"],
        ["OpenStateHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub"],
        50,
        STRIPE_CORE + [URLS["paddle.webhooks"], URLS["chargebee.events"], URLS["killbill.subscription_guide"]],
        "Common SaaS runtime worker for subscription revenue systems.",
    ),
    action(
        "billing.entitlement_access_reconcile",
        "Entitlement Access Reconcile",
        "context_verification",
        "Reconcile product feature access from subscription, entitlement, plan, add-on, and limit records with grant/revoke receipts.",
        "Agents need feature-access truth from billing contracts instead of guessing access from invoices or marketing plan names.",
        "EntitlementAccessReconcileRequest.v1",
        "EntitlementAccessReconcileReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "local_function"],
        ["event trigger", "HTTP API", "MCP tool", "SDK"],
        "derive_entitlements_from_verified_billing_state_and_write_access_diff",
        "route_conflicting_plan_or_manual_override_to_human_review",
        ["billing_state_verified", "feature_key_present", "grant_revoke_diff_recorded", "policy_version_present"],
        "customer_id + feature_key + entitlement_version + billing_state_hash",
        "retry_read_only_entitlement_fetch_and_access_store_compare_and_swap",
        "dead_letter_unverified_billing_state_or_conflicting_manual_override",
        ["grant_access_from_unverified_webhook", "drop_manual_override_without_review", "log_customer_secret"],
        ["customer_hash", "feature_key", "previous_access", "new_access", "policy_version", "source_event_id", "diff_hash"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenStateHub", "OpenReconciliationHub"],
        50,
        ENTITLEMENTS + STRIPE_CORE,
        "Direct Teleon fit: stable product access contract, changing provider/runtime implementations.",
    ),
    action(
        "billing.usage_meter_event_ingest",
        "Usage Meter Event Ingest",
        "data_ingestion",
        "Ingest usage events with customer, meter, value, timestamp, idempotency, dimensions, and cardinality guard receipts.",
        "Agents and services need a safe metering boundary before usage can affect invoices, limits, or entitlements.",
        "UsageMeterEventIngestRequest.v1",
        "UsageMeterEventReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "edge_function"],
        ["HTTP API", "SDK", "MCP tool", "event trigger"],
        "validate_meter_customer_value_timestamp_and_dimensions_before_durable_write",
        "route_invalid_meter_or_out_of_window_timestamp_to_meter_error_queue",
        ["meter_key_present", "customer_mapping_present", "value_valid", "timestamp_window_checked", "idempotency_key_recorded"],
        "tenant + meter_key + identifier_or_event_hash",
        "retry_before_provider_send_with_idempotency_key",
        "dead_letter_invalid_meter_customer_value_timestamp_or_dimension_cardinality",
        ["send_usage_without_idempotency", "accept_future_or_too_old_timestamp_without_policy", "log_api_secret"],
        ["tenant", "meter_key", "customer_hash", "value", "timestamp", "identifier", "dimension_hash", "status"],
        ["OpenReceiptHub", "OpenStateHub", "OpenVerificationHub", "OpenToolsHub"],
        50,
        USAGE,
        "High-frequency cloud/K8s worker pattern for AI, API, infrastructure, and SaaS usage billing.",
    ),
    action(
        "billing.usage_meter_preaggregate_flush",
        "Usage Meter Preaggregate Flush",
        "workflow_orchestration",
        "Pre-aggregate high-volume usage into bounded meter windows, then flush provider-safe batches with rate-limit and reconciliation receipts.",
        "Agents need a reusable worker for high-volume metering without flooding billing providers or duplicating invoiceable usage.",
        "UsageMeterPreaggregateFlushRequest.v1",
        "UsageMeterPreaggregateFlushReceipt.v1",
        ["queue_worker", "k8s_job", "cron_worker", "cloud_run_job"],
        ["schedule", "queue command", "HTTP API", "MCP tool"],
        "aggregate_usage_by_meter_customer_window_and_flush_with_provider_rate_policy",
        "fallback_to_internal_ledger_only_when_provider_rate_or_session_is_unavailable",
        ["aggregation_window_recorded", "input_count_recorded", "output_count_recorded", "provider_rate_policy_checked", "flush_receipt_written"],
        "tenant + meter_key + customer_hash + aggregation_window + aggregation_version",
        "retry_provider_flush_with_same_batch_id_and_backoff",
        "dead_letter_batch_after_retry_budget_or_provider_cardinality_rejection",
        ["flush_without_batch_id", "double_count_usage_after_retry", "ignore_provider_rate_limit"],
        ["tenant", "meter_key", "window", "input_count", "aggregated_value", "batch_id", "provider_status"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenStateHub", "OpenHardeningHub"],
        49,
        USAGE,
        "Standard K8s/queue worker for usage-based billing at scale.",
    ),
    action(
        "billing.meter_error_report_route",
        "Meter Error Report Route",
        "notification_alerting",
        "Route provider meter error reports, invalid meter events, missing meters, and cardinality failures into repair queues with sample evidence.",
        "Agents need meter error receipts before repairing usage pipelines or backfilling invoice-impacting data.",
        "MeterErrorReportRouteRequest.v1",
        "MeterErrorReportRouteReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "durable_workflow"],
        ["webhook", "event trigger", "MCP tool", "dashboard action"],
        "classify_meter_error_event_collect_samples_and_route_repair_ticket",
        "pause_provider_flush_or_route_to_human_review_for_invoice_risk",
        ["error_code_recorded", "sample_error_present", "meter_id_recorded", "repair_route_recorded"],
        "provider + meter_id + error_report_event_id",
        "retry_ticket_or_alert_delivery_not_usage_mutation",
        "dead_letter_unknown_meter_error_or_missing_repair_route",
        ["auto_backfill_without_review", "ignore_meter_error", "drop_invalid_usage_without_receipt"],
        ["provider", "meter_id", "error_code", "sample_count", "affected_window", "repair_route", "severity"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        [URLS["stripe.usage_recording_api"], URLS["stripe.webhooks"], URLS["openmeter.docs"]],
        "Turns billing-meter failures into governed repair workflows.",
    ),
    action(
        "billing.invoice_lifecycle_sync",
        "Invoice Lifecycle Sync",
        "finance_accounting",
        "Synchronize invoice created, finalized, paid, failed, voided, uncollectible, and upcoming states into an internal invoice ledger.",
        "Agents need invoice state with receipts before sending reminders, granting access, forecasting cash, or reconciling revenue.",
        "InvoiceLifecycleSyncRequest.v1",
        "InvoiceLifecycleSyncReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job"],
        ["event trigger", "HTTP API", "MCP tool", "queue command"],
        "apply_verified_invoice_events_to_internal_invoice_state_with_resource_versions",
        "fetch_provider_invoice_or_route_conflict_to_review",
        ["invoice_id_present", "invoice_status_recorded", "customer_mapping_present", "ledger_update_written"],
        "provider + invoice_id + event_id_or_resource_version",
        "retry_provider_invoice_fetch_and_compare_and_swap",
        "dead_letter_unknown_status_or_conflicting_invoice_state",
        ["mark_invoice_paid_without_verified_event", "overwrite_accounting_state_without_receipt"],
        ["provider", "invoice_id", "customer_hash", "previous_status", "new_status", "amount_due", "currency", "event_id"],
        ["OpenReceiptHub", "OpenStateHub", "OpenReconciliationHub", "OpenVerificationHub"],
        49,
        INVOICES + [URLS["paddle.webhooks"], URLS["chargebee.events"]],
        "Separates invoice truth from downstream customer messaging and accounting workflows.",
    ),
    action(
        "billing.invoice_finalization_failure_triage",
        "Invoice Finalization Failure Triage",
        "human_approval_review",
        "Classify invoice finalization failures, missing tax/location data, automatic tax errors, and collection blockers with repair instructions.",
        "Agents need a safe path to repair invoices without blindly retrying or collecting payment from invalid invoices.",
        "InvoiceFinalizationFailureTriageRequest.v1",
        "InvoiceFinalizationFailureTriageReceipt.v1",
        ["queue_worker", "durable_workflow", "cloud_function", "human_review"],
        ["event trigger", "dashboard action", "MCP tool", "queue command"],
        "inspect_failure_reason_tax_status_customer_location_and_route_repair",
        "hold_collection_and_route_to_human_review_when_repair_is_ambiguous",
        ["invoice_id_present", "failure_reason_recorded", "tax_or_location_status_checked", "repair_route_recorded"],
        "provider + invoice_id + finalization_failure_event_id",
        "retry_read_only_failure_inspection_not_payment_collection",
        "dead_letter_missing_invoice_or_unknown_failure_class",
        ["auto_collect_failed_invoice_without_repair", "ignore_tax_location_requirement", "retry_unbounded_finalization"],
        ["provider", "invoice_id", "failure_reason", "tax_status", "repair_route", "hold_collection", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        [URLS["stripe.subscription_webhooks"], URLS["stripe.invoicing_overview"], URLS["stripe.tax"]],
        "Revenue-critical workflow where approval gates matter.",
    ),
    action(
        "billing.payment_failure_recovery_route",
        "Payment Failure Recovery Route",
        "sales_marketing_ops",
        "Route failed invoice or transaction payments into retry, payment-method update, authentication-required, dunning, or cancellation-risk workflows.",
        "Agents need a governed recovery path that coordinates billing events, customer comms, and access policy.",
        "PaymentFailureRecoveryRouteRequest.v1",
        "PaymentFailureRecoveryRouteReceipt.v1",
        ["queue_worker", "durable_workflow", "cloud_function", "cron_worker"],
        ["event trigger", "HTTP API", "MCP tool", "dashboard action"],
        "classify_failure_status_payment_intent_subscription_and_recovery_policy",
        "fallback_to_human_review_for_high_value_or_compliance_sensitive_accounts",
        ["failure_event_verified", "recovery_policy_version_present", "route_recorded", "notification_gate_checked"],
        "provider + invoice_or_transaction_id + failure_event_id + policy_version",
        "retry_notification_or_ticket_delivery_not_duplicate_billing_mutation",
        "dead_letter_missing_customer_mapping_or_recovery_policy",
        ["spam_customer_without_preference_gate", "cancel_access_without_policy", "log_payment_method_secret"],
        ["provider", "customer_hash", "invoice_id", "failure_class", "recovery_route", "policy_version", "status"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenHardeningHub"],
        48,
        [URLS["stripe.subscription_webhooks"], URLS["stripe.revenue_recovery"], URLS["paddle.webhooks"]],
        "Extends the existing finance dunning concept with provider lifecycle evidence.",
    ),
    action(
        "billing.payment_action_required_notify",
        "Payment Action Required Notify",
        "notification_alerting",
        "Create a customer notification task when payment authentication or action is required, gated by preferences and subscription state.",
        "Agents can notify users about required payment actions only after verifying the event and message policy.",
        "PaymentActionRequiredNotifyRequest.v1",
        "PaymentActionRequiredNotifyReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow"],
        ["event trigger", "MCP tool", "dashboard action"],
        "verify_action_required_event_check_notification_policy_and_enqueue_message",
        "route_to_support_review_when_customer_or_subscription_context_is_ambiguous",
        ["event_verified", "action_required_status_present", "notification_policy_checked", "message_task_created"],
        "provider + payment_intent_or_invoice_id + notification_policy_version",
        "retry_message_enqueue_with_dedupe_key",
        "dead_letter_missing_customer_contact_or_policy_denial",
        ["send_without_verified_payment_event", "send_without_preference_gate", "include_sensitive_payment_data"],
        ["provider", "customer_hash", "invoice_id", "payment_status", "channel", "policy_version", "message_task_id"],
        ["OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub", "OpenToolsHub"],
        46,
        [URLS["stripe.subscription_webhooks"], URLS["stripe.customer_management"]],
        "A common support/revenue workflow that should be event-driven and preference-gated.",
    ),
    action(
        "billing.refund_dispute_reconcile",
        "Refund Dispute Reconcile",
        "finance_accounting",
        "Reconcile refunds, disputes, chargebacks, adjustments, and invoice/payment links into a case ledger with evidence receipts.",
        "Agents need a consistent dispute/refund state before drafting evidence packs or updating finance systems.",
        "RefundDisputeReconcileRequest.v1",
        "RefundDisputeReconcileReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow"],
        ["event trigger", "HTTP API", "MCP tool", "dashboard action"],
        "map_refund_or_dispute_to_charge_payment_invoice_subscription_and_case",
        "route_unmatched_or_high_value_case_to_human_review",
        ["provider_event_verified", "payment_mapping_present", "case_state_written", "evidence_deadline_recorded_if_present"],
        "provider + dispute_or_refund_id + event_id",
        "retry_provider_case_and_payment_fetches_with_backoff",
        "dead_letter_unmatched_payment_or_unknown_dispute_reason",
        ["submit_dispute_evidence_without_review", "ignore_chargeback_fee", "drop_deadline_without_receipt"],
        ["provider", "case_id", "payment_id", "invoice_id", "amount", "currency", "reason", "deadline"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["stripe.disputes"], URLS["stripe.subscription_webhooks"], URLS["paddle.webhooks"]],
        "Pairs with existing dispute evidence pack work and adds reconciliation boundaries.",
    ),
    action(
        "billing.catalog_price_snapshot",
        "Catalog Price Snapshot",
        "context_freshness",
        "Snapshot products, prices, plans, add-ons, billing intervals, tax behavior, and catalog rules into a versioned pricing manifest.",
        "Agents need current pricing/catalog truth before proposing plan changes, quotes, migrations, or entitlement mappings.",
        "CatalogPriceSnapshotRequest.v1",
        "CatalogPriceSnapshotReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "k8s_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_catalog_prices_plans_addons_and_hash_versioned_manifest",
        "route_missing_tax_or_owner_metadata_to_catalog_review",
        ["product_count_recorded", "price_count_recorded", "tax_behavior_recorded", "manifest_hash_present"],
        "provider + catalog_scope + snapshot_date",
        "retry_read_only_catalog_fetch",
        "dead_letter_provider_unreachable_or_schema_unknown",
        ["publish_unreviewed_price_change", "drop_tax_behavior", "log_api_secret"],
        ["provider", "catalog_scope", "product_count", "price_count", "plan_count", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"],
        49,
        [URLS["stripe.billing"], URLS["killbill.subscription_guide"], URLS["lago.docs"], URLS["openmeter.docs"]],
        "Catalog snapshots are prerequisite evidence for revenue-task automation.",
    ),
    action(
        "billing.plan_change_proration_quote",
        "Plan Change Proration Quote",
        "human_approval_review",
        "Compute or request a dry-run plan-change quote with proration, tax, invoice preview, entitlement diff, and approval receipts.",
        "Agents should produce change evidence before upgrading, downgrading, or migrating subscriptions.",
        "PlanChangeProrationQuoteRequest.v1",
        "PlanChangeProrationQuoteReceipt.v1",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        ["dashboard action", "HTTP API", "MCP tool"],
        "simulate_plan_change_from_current_subscription_catalog_and_tax_policy",
        "route_to_approval_for_real_subscription_mutation",
        ["current_plan_recorded", "target_plan_recorded", "proration_summary_present", "entitlement_diff_present", "no_mutation_confirmed"],
        "subscription_id + target_plan + quote_policy_version + request_id",
        "retry_read_only_quote_fetch_or_internal_simulation",
        "dead_letter_missing_catalog_or_subscription_state",
        ["mutate_subscription_during_quote", "hide_proration_or_tax_effect", "auto_apply_without_approval"],
        ["subscription_id", "current_plan", "target_plan", "proration_amount", "tax_estimate", "entitlement_diff_hash", "approval_required"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenTemplatesHub"],
        48,
        [URLS["stripe.billing"], URLS["stripe.customer_management"], URLS["killbill.subscription_guide"]],
        "Proposal-first worker for plan changes and customer-success workflows.",
    ),
    action(
        "billing.trial_end_preflight",
        "Trial End Preflight",
        "workflow_orchestration",
        "Check trial-ending subscriptions for payment method readiness, entitlement transition, customer notification policy, and conversion-risk evidence.",
        "Agents can prepare lifecycle actions around trials without surprising customers or incorrectly revoking access.",
        "TrialEndPreflightRequest.v1",
        "TrialEndPreflightReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "durable_workflow"],
        ["schedule", "event trigger", "MCP tool", "dashboard action"],
        "inspect_trial_end_event_payment_method_entitlement_and_notification_policy",
        "route_missing_payment_method_or_high_value_account_to_success_workflow",
        ["trial_end_date_recorded", "payment_method_status_present", "entitlement_transition_present", "notification_policy_checked"],
        "provider + subscription_id + trial_end_date + policy_version",
        "retry_read_only_subscription_and_customer_fetches",
        "dead_letter_missing_customer_mapping_or_policy",
        ["notify_without_preference_gate", "end_trial_without_verified_event", "revoke_access_without_entitlement_policy"],
        ["provider", "subscription_id", "trial_end_date", "payment_method_status", "route", "policy_version", "status"],
        ["OpenStateHub", "OpenReceiptHub", "OpenReviewHub", "OpenOptimizationHub"],
        47,
        [URLS["stripe.subscription_webhooks"], URLS["paddle.webhooks"], URLS["chargebee.events"]],
        "Common SaaS lifecycle worker for conversion and customer-success loops.",
    ),
    action(
        "billing.customer_portal_session_policy",
        "Customer Portal Session Policy",
        "security_compliance",
        "Create or authorize customer portal sessions only after tenant, customer, return URL, allowed action, and expiration policy checks.",
        "Agents need a scoped self-service portal handoff instead of broad billing-account access.",
        "CustomerPortalSessionPolicyRequest.v1",
        "CustomerPortalSessionPolicyReceipt.v1",
        ["cloud_function", "edge_function", "queue_worker", "local_function"],
        ["HTTP API", "MCP tool", "SDK", "dashboard action"],
        "validate_customer_mapping_allowed_flow_return_url_and_session_expiration_policy",
        "deny_or_route_to_support_review_when_scope_is_ambiguous",
        ["customer_mapping_verified", "allowed_action_recorded", "return_url_allowlisted", "expiration_policy_recorded"],
        "tenant + customer_hash + allowed_action + request_id",
        "retry_session_create_once_with_idempotency_key",
        "dead_letter_customer_mapping_missing_or_return_url_disallowed",
        ["create_portal_for_wrong_customer", "allow_unscoped_billing_admin_access", "unsafe_return_url"],
        ["tenant", "customer_hash", "allowed_action", "return_url_hash", "expires_at", "session_created"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenToolsHub", "OpenVerificationHub"],
        47,
        [URLS["stripe.customer_management"], URLS["stripe.billing"]],
        "Useful for support-agent and customer-success workflows.",
    ),
    action(
        "billing.tax_location_requirement_check",
        "Tax Location Requirement Check",
        "security_compliance",
        "Check customer location, tax registration, tax code, and calculation readiness before invoice finalization or subscription billing.",
        "Agents need tax readiness evidence before approving billing changes or retrying failed invoices.",
        "TaxLocationRequirementCheckRequest.v1",
        "TaxLocationRequirementCheckReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "event trigger"],
        "validate_customer_location_tax_code_registration_and_invoice_tax_status",
        "hold_invoice_or_route_to_finance_review_when_location_inputs_are_missing",
        ["customer_location_present", "tax_code_recorded", "registration_status_checked", "decision_recorded"],
        "tenant + customer_hash + invoice_or_subscription_id + tax_policy_version",
        "retry_read_only_tax_status_fetches",
        "dead_letter_missing_location_or_tax_policy",
        ["finalize_invoice_with_missing_required_tax_inputs", "invent_tax_code", "ignore_registration_threshold_warning"],
        ["tenant", "customer_hash", "invoice_id", "tax_code", "location_status", "registration_status", "decision"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        48,
        [URLS["stripe.tax"], URLS["stripe.subscription_webhooks"], URLS["stripe.invoicing_overview"]],
        "High-value compliance gate for billing automation.",
    ),
    action(
        "billing.revenue_recognition_schedule_snapshot",
        "Revenue Recognition Schedule Snapshot",
        "finance_accounting",
        "Snapshot recognized, deferred, unbilled, refunded, disputed, and adjustment revenue schedules with period and accounting-policy receipts.",
        "Agents need accounting-period evidence before producing finance reports or revenue-operation recommendations.",
        "RevenueRecognitionScheduleSnapshotRequest.v1",
        "RevenueRecognitionScheduleSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_revenue_schedule_reports_validate_period_and_hash_export",
        "route_policy_or_period_mismatch_to_finance_review",
        ["period_recorded", "accounting_policy_version_present", "export_hash_present", "summary_totals_recorded"],
        "provider + accounting_period + report_type + policy_version",
        "retry_report_generation_or_download_with_same_period",
        "dead_letter_missing_report_or_policy_mismatch",
        ["book_revenue_without_accounting_review", "change_period_without_version", "publish_customer_level_export_without_policy"],
        ["provider", "period", "policy_version", "recognized_total", "deferred_total", "export_hash", "review_required"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenContextHub"],
        47,
        [URLS["stripe.revenue_recognition"], URLS["stripe.reports"]],
        "Finance-facing batch worker; evidence, not promotion authority.",
    ),
    action(
        "billing.mrr_arr_metric_snapshot",
        "MRR ARR Metric Snapshot",
        "context_freshness",
        "Compute MRR, ARR, churn, expansion, contraction, trial, active, and past-due snapshots from versioned billing-state definitions.",
        "Agents need stable SaaS metrics with definitions before reasoning about growth or revenue health.",
        "MRRARRMetricSnapshotRequest.v1",
        "MRRARRMetricSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "compute_metrics_from_subscription_invoice_and_catalog_snapshots_with_versioned_definitions",
        "route_definition_or_data_freshness_gaps_to_finance_review",
        ["metric_definition_version_present", "billing_state_snapshot_present", "window_recorded", "lineage_hash_present"],
        "tenant + metric_set_version + window",
        "retry_read_only_billing_ledger_queries",
        "dead_letter_missing_definition_or_stale_billing_state",
        ["compare_metrics_without_definition_version", "mix_cash_and_accrual_without_label", "publish_user_level_data_without_policy"],
        ["tenant", "window", "metric_definition_version", "mrr", "arr", "churn", "lineage_hash", "freshness_status"],
        ["OpenContextHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        47,
        REVOPS + [URLS["stripe.billing"]],
        "Reusable revenue analytics worker for GTM and finance agents.",
    ),
    action(
        "billing.credit_balance_adjustment_review",
        "Credit Balance Adjustment Review",
        "human_approval_review",
        "Prepare credit, coupon, discount, adjustment, and account-balance changes as review packets with invoice and customer-impact evidence.",
        "Agents should not alter customer balances or credits without explicit evidence and approval.",
        "CreditBalanceAdjustmentReviewRequest.v1",
        "CreditBalanceAdjustmentReviewReceipt.v1",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        ["dashboard action", "HTTP API", "MCP tool"],
        "collect_customer_invoice_balance_and_adjustment_reason_then_route_approval",
        "block_mutation_until_approved_and_idempotency_key_is_present",
        ["customer_mapping_verified", "adjustment_reason_recorded", "invoice_impact_present", "approval_route_recorded"],
        "tenant + customer_hash + adjustment_hash + request_id",
        "retry_evidence_collection_not_balance_mutation",
        "dead_letter_missing_approval_route_or_customer_mapping",
        ["apply_credit_without_approval", "double_apply_adjustment", "hide_customer_impact"],
        ["tenant", "customer_hash", "adjustment_type", "amount", "currency", "reason", "approval_status"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        46,
        [URLS["stripe.billing"], URLS["paddle.webhooks"], URLS["chargebee.events"], URLS["lago.docs"]],
        "Proposal-first capability for support, success, and finance teams.",
    ),
    action(
        "billing.seat_count_sync",
        "Seat Count Sync",
        "data_validation",
        "Sync active seats or licensed users from identity/workspace systems into billing quantities with diff, approval, and proration receipts.",
        "Agents need a governed path between product usage/workspaces and invoice-impacting subscription quantities.",
        "SeatCountSyncRequest.v1",
        "SeatCountSyncReceipt.v1",
        ["queue_worker", "cron_worker", "k8s_job", "cloud_function"],
        ["schedule", "event trigger", "HTTP API", "MCP tool"],
        "compare_workspace_seats_to_billing_quantity_and_prepare_or_apply_policy_bound_diff",
        "route_large_or_invoice_impacting_diff_to_human_review",
        ["workspace_count_recorded", "billing_quantity_recorded", "diff_recorded", "approval_policy_checked"],
        "tenant + subscription_id + workspace_id + count_window + policy_version",
        "retry_read_only_identity_and_billing_fetches",
        "dead_letter_missing_subscription_mapping_or_large_unapproved_diff",
        ["change_billable_quantity_without_policy", "bill_inactive_or_unlicensed_users", "ignore_proration_impact"],
        ["tenant", "subscription_id", "workspace_id", "workspace_count", "billing_quantity", "diff", "approval_required"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["stripe.billing"], URLS["openmeter.docs"], URLS["killbill.subscription_guide"]],
        "Common B2B SaaS worker at the boundary of product state and billing state.",
    ),
    action(
        "billing.subscription_migration_dry_run",
        "Subscription Migration Dry Run",
        "human_approval_review",
        "Dry-run subscription migrations across plans, prices, providers, tenants, or billing engines with diff, rollback, and customer-impact receipts.",
        "Agents can plan billing migrations without mutating revenue contracts or customer access.",
        "SubscriptionMigrationDryRunRequest.v1",
        "SubscriptionMigrationDryRunReceipt.v1",
        ["durable_workflow", "k8s_job", "queue_worker", "human_review"],
        ["CLI", "dashboard action", "HTTP API", "MCP tool"],
        "map_source_subscriptions_to_target_catalog_compute_diff_and_validate_rollbacks",
        "route_blockers_to_finance_product_and_support_review",
        ["source_count_recorded", "target_catalog_version_present", "diff_summary_present", "rollback_plan_present", "no_mutation_confirmed"],
        "migration_id + source_snapshot_hash + target_catalog_hash",
        "retry_read_only_mapping_and_validation_steps",
        "dead_letter_unmapped_plan_missing_customer_or_no_rollback_path",
        ["execute_migration_without_approval", "drop_entitlement_diff", "ignore_tax_or_proration_effect"],
        ["migration_id", "source_count", "mapped_count", "unmapped_count", "diff_hash", "rollback_plan_hash", "approval_required"],
        ["OpenReviewHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        [URLS["stripe.billing"], URLS["killbill.subscription_guide"], URLS["lago.docs"], URLS["chargebee.events"]],
        "High-value harness action for billing-system migrations and pricing overhauls.",
    ),
    action(
        "billing.payout_reconciliation_pack",
        "Payout Reconciliation Pack",
        "finance_accounting",
        "Assemble payout, balance transaction, fee, refund, dispute, invoice, and accounting-export evidence into a reconciliation packet.",
        "Agents need payout evidence packets before closing books or explaining cash movement.",
        "PayoutReconciliationPackRequest.v1",
        "PayoutReconciliationPackReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_payout_report_balance_transactions_and_related_objects_then_hash_pack",
        "route_unmatched_or_material_variance_to_finance_review",
        ["payout_id_or_period_present", "transaction_count_recorded", "variance_recorded", "export_hash_present"],
        "provider + payout_id_or_period + report_version",
        "retry_report_fetch_or_export_download",
        "dead_letter_missing_payout_or_unmatched_material_variance",
        ["mark_reconciled_with_unmatched_variance", "omit_fees_refunds_or_disputes", "publish_sensitive_export_without_policy"],
        ["provider", "payout_id", "period", "gross", "fees", "refunds", "disputes", "variance", "export_hash"],
        ["OpenReceiptHub", "OpenReconciliationHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["stripe.reports"], URLS["paddle.webhooks"], URLS["stripe.disputes"]],
        "Recurring finance worker with a clear source-backed receipt surface.",
    ),
]


QUARANTINE = [
    {
        "item": "billing provider webhook mutation without signature verification, durable event receipt, and idempotency key",
        "url": "https://docs.stripe.com/webhooks",
        "reason": "Payment and subscription events can be duplicated, forged, delayed, or delivered out of order; downstream mutations must wait for verification and durable receipts.",
        "risk": "unsafe",
        "safe_alternative": "Verify provider authenticity, persist the event, dedupe by event ID, and process through idempotent queue workers.",
    },
    {
        "item": "entitlement grant or revoke from unverified billing state",
        "url": "https://docs.stripe.com/billing/entitlements",
        "reason": "Feature access changes affect customer contracts and must be reconciled against verified subscription/entitlement state.",
        "risk": "destructive",
        "safe_alternative": "Use entitlement access reconciliation with source event receipts and manual-review routes for conflicts.",
    },
    {
        "item": "usage meter events without idempotency, timestamp-window, cardinality, and retry safeguards",
        "url": "https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api",
        "reason": "Usage events can directly affect invoices; duplicate or invalid usage can overbill or underbill customers.",
        "risk": "unsafe",
        "safe_alternative": "Use usage meter ingest and preaggregation workers with idempotency keys, meter validation, bounded timestamps, and error-report routing.",
    },
    {
        "item": "payment failure or trial-end customer messaging without verified event, preference gate, and suppression policy",
        "url": "https://docs.stripe.com/billing/subscriptions/webhooks",
        "reason": "Billing lifecycle communications can spam, confuse, or mislead customers if not tied to verified lifecycle events and preferences.",
        "risk": "privacy",
        "safe_alternative": "Route notifications through verified payment/trial receipts and notification preference gates.",
    },
    {
        "item": "tax filing, revenue recognition, payout close, or accounting-book mutation without finance approval",
        "url": "https://docs.stripe.com/revenue-recognition",
        "reason": "Accounting and tax actions are high-stakes and require policy, period, source, and approval evidence.",
        "risk": "destructive",
        "safe_alternative": "Produce read-only finance evidence packets and route material changes through human review.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text(
        "\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n"
    )
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"],
        )
        writer.writeheader()
        for a in actions:
            writer.writerow(
                {
                    "action_id": a["action_id"],
                    "display_name": a["display_name"],
                    "category": a["category"],
                    "teleon_fit_score": a["teleon_fit_score"],
                    "primary_runtime": (a.get("runtime_classes") or [""])[0],
                    "source_count": len(a.get("source_urls") or []),
                }
            )


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for src in source_entries():
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 13 - Billing, metering, entitlements, and revenue operations sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for subscription billing, usage metering, entitlements, invoice lifecycle, revenue recovery, tax, reporting, disputes, and revenue operations worker patterns.\n\n"
            + rows
            + "\n"
        )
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
    patterns = [
        "billing webhook event verify ingest",
        "subscription lifecycle sync",
        "entitlement access reconcile",
        "usage meter event ingest",
        "usage meter preaggregate flush",
        "meter error report route",
        "invoice lifecycle sync",
        "invoice finalization failure triage",
        "payment failure recovery route",
        "payment action required notify",
        "refund dispute reconcile",
        "catalog price snapshot",
        "plan change proration quote",
        "trial end preflight",
        "customer portal session policy",
        "tax location requirement check",
        "revenue recognition schedule snapshot",
        "MRR ARR metric snapshot",
        "credit balance adjustment review",
        "seat count sync",
        "subscription migration dry run",
        "payout reconciliation pack",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "verified billing webhook to queue workflow",
            "subscription entitlement reconciliation workflow",
            "usage meter preaggregation workflow",
            "invoice failure triage workflow",
            "payment recovery dunning workflow",
            "billing migration dry-run workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "billing webhook endpoint",
            "usage meter event endpoint",
            "customer portal session endpoint",
            "tax readiness preflight endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "usage preaggregation worker",
            "billing ledger reconciliation worker",
            "payout reconciliation worker",
            "subscription migration dry-run job",
        ],
    )
    write_json(
        ROOT / "catalog" / "billing-revenue-patterns.json",
        {
            "schema": "common-capability-actions.billing_revenue_patterns.v1",
            "patterns": patterns,
            "updated_at": NOW,
        },
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)"
            for i, a in enumerate(top_actions(actions, 50), 1)
        )
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['one_liner']}"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)
        )
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)
        )
        + "\n"
    )


def write_billing_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "billing-revenue-worker-actions.md").write_text(
        f"""# Billing, Metering, Entitlements, And Revenue Worker Actions

Batch completed: `{NOW}`

This slice catalogs billing-provider webhooks, subscription lifecycle,
entitlements, usage metering, invoice lifecycle, payment recovery, tax
readiness, revenue recognition, MRR/ARR snapshots, and payout reconciliation
worker actions that can become Teleon CapabilityTasks.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend(
            [
                f"## {item['item']}",
                "",
                f"- URL: {item.get('url', '')}",
                f"- Risk: {item.get('risk', '')}",
                f"- Reason: {item.get('reason', '')}",
                f"- Safe alternative: {item.get('safe_alternative', '')}",
                "",
            ]
        )
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: thirteen bounded research batches complete.

Completed slices:

1. cloud functions and Kubernetes workers
2. MCP Registry and read-only agent-facing worker wrappers
3. n8n/Zapier workflow templates and common business automation patterns
4. schema-bound agent and tool ecosystems
5. document processing and RAG ingestion repos
6. official free/limited LLM endpoint due diligence with quarantine
7. domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations
8. DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture
9. data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions
10. AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions
11. browser automation, public-page crawling, rendered extraction, visual QA, crawl governance, screenshot/trace receipts, and continuous rendered-page monitoring
12. product analytics, experimentation, feature flags, notifications, personalization, recommendation, and growth worker actions
13. billing, payments, subscriptions, entitlements, metering, usage-based pricing, tax readiness, revenue recognition, and revenue operations worker actions

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

The strongest Teleon candidates now include billing webhook verification,
subscription lifecycle sync, entitlement access reconciliation, usage meter
event ingest, usage preaggregation, catalog price snapshots, subscription
migration dry runs, invoice lifecycle sync, tax readiness checks, feature flag
evaluation receipts, experiment assignment receipts, consent privacy filters,
notification preference gates, browser render snapshots, visual diff assertions,
robots-policy checks, eval dataset snapshots, lineage event capture, artifact
attestation verification, secret scanning alert routing, sanctions source
refresh, MCP tool visibility policy, structured-output validation, stable vector
upserts, and source-handle checks.

Strategic finding:

Billing and revenue operations are strong Teleon territory because they combine
external events, asynchronous retries, idempotency, ordering, customer access,
usage metering, accounting evidence, and human approval boundaries. Agents can
help, but they should act through stable CapabilityTasks with receipts and
proposal-first gates for money, access, tax, accounting, and migration changes.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, billing-provider APIs, tax APIs, accounting APIs, payment
processors, or untrusted code were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["last_updated"] = NOW
    state["current_batch"] = 13
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["last_batch"] = {
        "batch": 13,
        "completed_at": NOW,
        "slice": "billing, payments, subscriptions, entitlements, metering, usage-based pricing, tax readiness, revenue recognition, and revenue operations worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/billing-revenue-worker-actions.md",
        "source_focus": [
            "Stripe Billing, webhooks, subscription webhooks, usage-based billing, entitlements, invoicing, revenue recovery, customer portal, tax, reports, disputes, and revenue recognition",
            "Paddle Billing webhooks",
            "Chargebee Events API",
            "OpenMeter billing and metering docs",
            "Metronome API quickstart",
            "Lago docs",
            "Kill Bill subscription billing guide",
        ],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 13 - Billing, metering, entitlements, and revenue operations worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: billing, payments, subscriptions, entitlements, metering,
usage-based pricing, tax readiness, revenue recognition, and revenue operations
worker actions.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/billing-revenue-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/billing-revenue-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Billing event ingestion must verify authenticity, dedupe, persist, and handle
  out-of-order delivery before downstream access or money mutations.
- Usage metering needs idempotency, timestamp windows, cardinality limits,
  preaggregation, rate-limit handling, and meter-error routes.
- Entitlements should be reconciled from verified billing state before feature
  access is granted or revoked.
- Revenue, tax, payouts, disputes, credits, and billing migrations require
  evidence packets and human approval boundaries.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No billing provider, payment processor, tax, revenue-recognition, cloud,
  K8s, accounting, or paid APIs were called.
- No customer, subscription, invoice, payment, entitlement, tax, payout, or
  accounting records were modified.

Next research slice: identity, auth, permissions, RBAC, SCIM, audit trails,
tenant isolation, secrets, and access-governance worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 13" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 13

Completed billing, payments, subscriptions, entitlements, metering,
usage-based pricing, tax readiness, revenue recognition, and revenue operations
worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/billing-revenue-worker-actions.md
```

New high-fit billing/revenue candidates:

- `billing.webhook_event_verify_ingest`
- `billing.subscription_lifecycle_sync`
- `billing.entitlement_access_reconcile`
- `billing.usage_meter_event_ingest`
- `billing.usage_meter_preaggregate_flush`
- `billing.catalog_price_snapshot`
- `billing.subscription_migration_dry_run`
- `billing.invoice_lifecycle_sync`
- `billing.tax_location_requirement_check`
- `billing.refund_dispute_reconcile`

Next recommended slice:

```text
identity, auth, permissions, RBAC, SCIM, audit trails, tenant isolation,
secrets, and access-governance worker actions
```
"""
        )


def main() -> None:
    actions = load_actions()
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_billing_report()
    write_quarantine_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(
        json.dumps(
            {
                "batch": 13,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
