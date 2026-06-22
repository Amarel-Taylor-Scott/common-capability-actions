#!/usr/bin/env python3
"""Append Batch 36 retail, ecommerce, marketplace, and omnichannel actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:34:00Z"
BATCH = 36
SLICE = "retail, ecommerce, marketplace, merchandising, returns, and omnichannel operations worker actions"
NEXT_SLICE = "travel, hospitality, reservations, ticketing, events, and guest operations worker actions"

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
    ("shopify.order", "Shopify Admin GraphQL Order", "https://shopify.dev/docs/api/admin-graphql/latest/objects/order", "Shopify", "Order object context for purchase lifecycle, fulfillment, returns, refunds, risks, and customer/order fields."),
    ("shopify.product", "Shopify Admin GraphQL Product", "https://shopify.dev/docs/api/admin-graphql/latest/objects/product", "Shopify", "Product object context for catalog, variants, media, publications, and merchandising metadata."),
    ("shopify.inventory_level", "Shopify Admin GraphQL InventoryLevel", "https://shopify.dev/docs/api/admin-graphql/latest/objects/inventorylevel", "Shopify", "Inventory level context for location-scoped availability and inventory data."),
    ("shopify.return", "Shopify Admin GraphQL Return", "https://shopify.dev/docs/api/admin-graphql/latest/objects/return", "Shopify", "Return object context for returns and reverse-logistics workflows."),
    ("bigcommerce.orders", "BigCommerce Orders V2", "https://docs.bigcommerce.com/developer/api-reference/rest/admin/management/orders", "BigCommerce", "Order management API context for order coupons, products, shipping addresses, taxes, statuses, and shipments."),
    ("amazon.spapi.orders", "Amazon Selling Partner API Orders v0", "https://developer-docs.amazon.com/sp-api/reference/orders-v0", "Amazon Selling Partner API", "Orders, catalog, feeds, fulfillment, returns, listings, notifications, and finance endpoint index context."),
    ("ebay.inventory_item", "eBay Inventory API createOrReplaceInventoryItem", "https://developer.ebay.com/api-docs/sell/inventory/resources/inventory_item/methods/createOrReplaceInventoryItem", "eBay Developers Program", "Inventory item, SKU, quantity, package, identifiers, offer, location, and publish-readiness context."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Orders API context for order creation, search, POS/online sales, returns, and payment itemization."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Catalog API context for items, variations, categories, discounts, taxes, modifiers, and batch upsert."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/reference/square/inventory-api", "Square", "Inventory counts, changes, adjustments, physical counts, and transfers context."),
    ("square.refunds", "Square Refunds API", "https://developer.squareup.com/reference/square/refunds-api", "Square", "Refund constraints, statuses, payment refund endpoints, and balance requirements context."),
    ("stripe.payment_intents", "Stripe Payment Intents API", "https://docs.stripe.com/api/payment_intents", "Stripe", "Payment Intent API context for payment authorization and capture workflows."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Refund API context for refund creation and status workflows."),
    ("google.merchant_api", "Google Merchant API", "https://developers.google.com/merchant/api", "Google for Developers", "Merchant API context for product, account, and shopping-merchant workflows."),
    ("schema.product", "Schema.org Product", "https://schema.org/Product", "Schema.org", "Product structured-data vocabulary including identifiers, GTIN, SKU, variants, product details, and return-policy links."),
    ("schema.offer", "Schema.org Offer", "https://schema.org/Offer", "Schema.org", "Offer structured-data vocabulary for price, availability, seller, item condition, shipping, and offers."),
    ("google.product_structured_data", "Google Product Structured Data", "https://developers.google.com/search/docs/appearance/structured-data/product", "Google Search Central", "Product structured-data guidance for merchant listings, product snippets, offers, ratings, and return/shipping policy markup."),
    ("gs1.digital_link", "GS1 Digital Link", "https://ref.gs1.org/standards/digital-link/", "GS1", "Standard context for encoding GS1 identifiers in web URI structures and resolving product information/services."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["source_hash", "artifact_hash", "decision"]))
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_retail_commerce_marketplace_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_price_inventory_payment_refund_listing_or_customer_message_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "freshness_timestamp_recorded", "decision_or_review_status_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + channel_or_store_ref + order_or_sku_ref + source_hash + policy_version")),
        "retry_strategy": "retry_read_only_refresh_or_draft_step_with_same_scope_source_hash_and_idempotency_key",
        "dlq_strategy": "dead_letter_price_inventory_payment_refund_listing_or_customer_action_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["mutate_price_inventory_listing_payment_refund_or_customer_message_without_approval", "hide_channel_scope_or_policy", "bypass_marketplace_or_privacy_terms"])),
        },
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "retail.product_catalog_schema_validate", "name": "Product Catalog Schema Validate", "cat": "data_validation", "score": 50, "sources": ["shopify.product", "square.catalog", "schema.product"], "one": "Validate catalog records for title, description, variant, SKU, GTIN, brand, media, taxonomy, attributes, publication channel, and required metadata.", "problem": "Agents need catalog validation receipts before publishing or syncing product data.", "receipts": ["product_ref", "variant_count", "identifier_count", "validation_error_count", "decision"], "forbidden": ["publish_product_without_required_identifiers", "overwrite_catalog_without_source_hash", "hide_channel_or_language_scope"]},
    {"id": "retail.product_identifier_gtin_digital_link_check", "name": "Product Identifier GTIN Digital Link Check", "cat": "context_verification", "score": 49, "sources": ["schema.product", "gs1.digital_link", "ebay.inventory_item"], "one": "Check SKU, GTIN, UPC/EAN/ISBN, MPN, brand, GS1 Digital Link, marketplace identifiers, and duplicate product identity conflicts.", "problem": "Agents need product identity evidence before matching, listing, or enrichment.", "receipts": ["sku", "gtin_status", "identifier_conflict_count", "digital_link_ref", "decision"], "forbidden": ["claim_product_identity_without_identifier_source", "merge_distinct_products_without_review", "hide_identifier_conflict"]},
    {"id": "retail.merchandising_structured_data_packet", "name": "Merchandising Structured Data Packet", "cat": "structured_extraction", "score": 48, "sources": ["schema.product", "schema.offer", "google.product_structured_data"], "one": "Prepare structured-data packets for product, offer, price, availability, ratings, shipping, return policy, condition, images, and canonical URLs.", "problem": "Agents need search/merchant structured-data receipts before page or feed publication.", "receipts": ["product_url", "product_schema_hash", "offer_schema_hash", "validation_error_count", "decision"], "forbidden": ["publish_misleading_structured_data", "invent_rating_or_offer", "hide_missing_required_markup"]},
    {"id": "retail.price_promotion_approval_gate", "name": "Price Promotion Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["shopify.product", "square.catalog", "schema.offer"], "one": "Gate price or promotion changes by SKU, channel, current price, proposed price, discount, margin, tax, effective window, and approval authority.", "problem": "Agents must not change prices or promotions without margin, channel, and approval evidence.", "receipts": ["sku", "current_price", "proposed_price", "effective_window", "decision"], "forbidden": ["change_price_or_discount_without_approval", "hide_margin_or_tax_impact", "publish_promotion_outside_allowed_window"]},
    {"id": "retail.inventory_availability_multichannel_snapshot", "name": "Inventory Availability Multichannel Snapshot", "cat": "context_freshness", "score": 49, "sources": ["shopify.inventory_level", "square.inventory", "ebay.inventory_item"], "one": "Snapshot sellable inventory by SKU, variant, location, channel, reserve, backorder, pickup availability, marketplace availability, and freshness.", "problem": "Agents need multichannel availability receipts before promising stock to customers.", "receipts": ["sku", "location_count", "channel_count", "available_quantity", "freshness_status"], "forbidden": ["promise_stock_from_stale_inventory", "hide_reservation_or_hold", "mix_location_or_channel_scope"]},
    {"id": "retail.inventory_adjustment_approval_gate", "name": "Inventory Adjustment Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["square.inventory", "shopify.inventory_level"], "one": "Gate inventory adjustments by SKU, location, reason, before/after quantity, source count, physical count, variance, approval threshold, and audit hash.", "problem": "Agents must not mutate inventory counts without variance and authority receipts.", "receipts": ["sku", "location_ref", "quantity_before", "quantity_after", "decision"], "forbidden": ["post_inventory_adjustment_without_approval", "hide_physical_count_or_variance", "ignore_location_or_channel_scope"]},
    {"id": "retail.store_pickup_availability_receipt", "name": "Store Pickup Availability Receipt", "cat": "context_verification", "score": 48, "sources": ["shopify.inventory_level", "ebay.inventory_item", "square.inventory"], "one": "Verify buy-online-pickup-in-store availability using store location, SKU, quantity, pickup window, fulfillment time, cutoff, reservation, and stale marker.", "problem": "Agents need pickup-promise evidence before customer-facing availability messages.", "receipts": ["store_ref", "sku", "pickup_window", "available_quantity", "stale_marker"], "forbidden": ["promise_pickup_without_current_location_inventory", "hide_cutoff_or_fulfillment_time", "overbook_reserved_stock"]},
    {"id": "ecommerce.order_intake_normalize_receipt", "name": "Order Intake Normalize Receipt", "cat": "data_ingestion", "score": 50, "sources": ["shopify.order", "bigcommerce.orders", "square.orders", "amazon.spapi.orders"], "one": "Normalize orders across channels with order id, source, customer scope, line items, totals, taxes, discounts, payment status, fulfillment status, and timestamps.", "problem": "Agents need normalized order receipts before fulfillment, support, analytics, or accounting workflows.", "receipts": ["order_ref", "channel_ref", "line_item_count", "total_amount", "normalization_hash"], "forbidden": ["drop_order_source_or_payment_status", "merge_orders_without_identifier_evidence", "expose_unneeded_customer_data"]},
    {"id": "ecommerce.order_risk_review_packet", "name": "Order Risk Review Packet", "cat": "security_compliance", "score": 49, "sources": ["shopify.order", "stripe.payment_intents", "square.orders"], "one": "Create order-risk packets with payment status, billing/shipping mismatch, customer history, IP/source, disputes, high-risk flags, fulfillment hold, and reviewer decision.", "problem": "Agents need fraud/risk evidence without automatically canceling or accusing customers.", "receipts": ["order_ref", "risk_signal_count", "payment_ref", "fulfillment_hold", "decision"], "forbidden": ["cancel_or_accuse_customer_without_review", "use_unapproved_discriminatory_signal", "hide_false_positive_uncertainty"]},
    {"id": "ecommerce.payment_authorization_capture_gate", "name": "Payment Authorization Capture Gate", "cat": "human_approval_review", "score": 50, "sources": ["stripe.payment_intents", "shopify.order", "square.orders"], "one": "Gate payment capture by order, authorization amount, currency, fulfillment status, risk status, partial capture amount, idempotency key, and approval policy.", "problem": "Agents must not capture or settle payments without order and risk receipts.", "receipts": ["order_ref", "payment_intent_ref", "authorized_amount", "capture_amount", "decision"], "forbidden": ["capture_payment_without_authority", "capture_more_than_authorized_or_shippable", "hide_risk_or_fulfillment_hold"]},
    {"id": "ecommerce.order_fulfillment_allocation_packet", "name": "Order Fulfillment Allocation Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["shopify.order", "shopify.inventory_level", "bigcommerce.orders", "amazon.spapi.orders"], "one": "Allocate fulfillment by order, line item, location, channel, inventory, shipping method, split shipment, carrier, SLA, and exception.", "problem": "Agents need allocation receipts before reserving inventory or creating fulfillment work.", "receipts": ["order_ref", "line_item_count", "location_ref", "allocation_status", "exception_count"], "forbidden": ["allocate_unavailable_inventory", "hide_split_or_partial_fulfillment", "change_fulfillment_location_without_receipt"]},
    {"id": "ecommerce.shipment_tracking_customer_promise_packet", "name": "Shipment Tracking Customer Promise Packet", "cat": "notification_alerting", "score": 48, "sources": ["shopify.order", "bigcommerce.orders", "amazon.spapi.orders"], "one": "Prepare customer-promise packets with carrier/tracking, fulfillment status, delivery estimate, delay exception, customer notification eligibility, and message approval.", "problem": "Agents need tracking evidence before customer-facing shipment messages.", "receipts": ["order_ref", "tracking_ref", "delivery_window", "delay_status", "decision"], "forbidden": ["notify_customer_from_stale_tracking", "promise_delivery_without_carrier_or_fulfillment_source", "hide_customer_notification_policy"]},
    {"id": "ecommerce.return_authorization_policy_gate", "name": "Return Authorization Policy Gate", "cat": "human_approval_review", "score": 50, "sources": ["shopify.return", "square.refunds", "schema.product", "google.product_structured_data"], "one": "Gate return authorization by order, line item, return window, item condition, reason, policy, restock eligibility, refund estimate, and approval decision.", "problem": "Agents need return-policy evidence before authorizing reverse logistics.", "receipts": ["order_ref", "return_ref", "return_reason", "policy_status", "decision"], "forbidden": ["authorize_return_outside_policy_without_approval", "hide_item_condition_or_window", "promise_refund_before_review"]},
    {"id": "ecommerce.refund_approval_receipt", "name": "Refund Approval Receipt", "cat": "finance_accounting", "score": 50, "sources": ["stripe.refunds", "square.refunds", "shopify.order"], "one": "Gate refunds by payment, order, return, amount, currency, reason, prior refunds, balance/status constraints, authority level, and idempotency key.", "problem": "Agents must not issue refunds without payment, policy, and authority evidence.", "receipts": ["order_ref", "payment_ref", "refund_amount", "prior_refund_total", "decision"], "forbidden": ["issue_refund_without_approval", "refund_more_than_collected_or_allowed", "hide_prior_refund_or_balance_constraint"]},
    {"id": "ecommerce.chargeback_dispute_evidence_packet", "name": "Chargeback Dispute Evidence Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.payment_intents", "shopify.order", "square.orders"], "one": "Assemble dispute evidence with order, payment, customer communication, fulfillment, delivery, refund/return status, product description, and submission deadline.", "problem": "Agents need dispute evidence packets before payment-dispute response workflows.", "receipts": ["dispute_ref", "order_ref", "payment_ref", "evidence_count", "deadline"], "forbidden": ["submit_dispute_evidence_without_review", "include_unscoped_customer_data", "invent_delivery_or_communication_evidence"]},
    {"id": "marketplace.listing_publish_readiness_gate", "name": "Marketplace Listing Publish Readiness Gate", "cat": "human_approval_review", "score": 50, "sources": ["ebay.inventory_item", "amazon.spapi.orders", "google.merchant_api", "shopify.product"], "one": "Gate marketplace listing publication by SKU, title, description, identifiers, category, price, inventory, images, condition, shipping, return policy, and channel rules.", "problem": "Agents must not publish marketplace listings without completeness and policy receipts.", "receipts": ["sku", "channel_ref", "identifier_status", "required_field_error_count", "decision"], "forbidden": ["publish_listing_without_required_fields", "hide_marketplace_policy_or_content_error", "publish_unapproved_price_or_inventory"]},
    {"id": "marketplace.offer_quantity_sync_receipt", "name": "Marketplace Offer Quantity Sync Receipt", "cat": "context_freshness", "score": 49, "sources": ["ebay.inventory_item", "amazon.spapi.orders", "shopify.inventory_level"], "one": "Sync offer quantity evidence across store, marketplace, fulfillment channel, inventory location, reserve, sellable quantity, and stale-source markers.", "problem": "Agents need offer quantity receipts before marketplace sync or oversell prevention.", "receipts": ["sku", "marketplace_ref", "sellable_quantity", "source_count", "freshness_status"], "forbidden": ["sync_quantity_from_stale_source", "oversell_reserved_or_held_inventory", "hide_channel_conflict"]},
    {"id": "marketplace.amazon_spapi_order_sync_receipt", "name": "Amazon SP-API Order Sync Receipt", "cat": "data_ingestion", "score": 48, "sources": ["amazon.spapi.orders"], "one": "Normalize Amazon SP-API order, item, address, buyer-info, regulated-info, shipment status, returns, fees, and notification metadata into scoped receipts.", "problem": "Agents need marketplace order evidence without over-collecting restricted customer fields.", "receipts": ["amazon_order_ref", "item_count", "marketplace_ref", "restricted_field_count", "sync_hash"], "forbidden": ["collect_restricted_fields_without_need", "drop_marketplace_or_status_scope", "mutate_order_or_shipment_without_approval"]},
    {"id": "marketplace.ebay_inventory_offer_publish_gate", "name": "eBay Inventory Offer Publish Gate", "cat": "human_approval_review", "score": 48, "sources": ["ebay.inventory_item"], "one": "Gate eBay offer publication by inventory item, SKU, condition, product identifiers, package data, quantity, location, language header, offer, and revision limits.", "problem": "Agents need eBay publish-readiness receipts before active listing changes.", "receipts": ["sku", "inventory_item_hash", "offer_ref", "quantity", "decision"], "forbidden": ["replace_inventory_item_without_current_record", "ignore_revision_or_language_requirements", "publish_offer_without_required_fields"]},
    {"id": "marketplace.google_merchant_product_feed_validate", "name": "Google Merchant Product Feed Validate", "cat": "data_validation", "score": 49, "sources": ["google.merchant_api", "google.product_structured_data", "schema.product", "schema.offer"], "one": "Validate merchant product feed records for product identifiers, offer fields, availability, price, shipping/returns, structured-data parity, and policy errors.", "problem": "Agents need merchant-feed receipts before search/shopping publication.", "receipts": ["product_ref", "feed_ref", "identifier_status", "offer_status", "validation_error_count"], "forbidden": ["publish_misleading_or_policy_blocked_feed", "hide_price_or_availability_mismatch", "invent_review_or_rating_data"]},
    {"id": "omnichannel.pos_online_order_reconciliation", "name": "POS Online Order Reconciliation", "cat": "finance_accounting", "score": 49, "sources": ["square.orders", "shopify.order", "bigcommerce.orders"], "one": "Reconcile POS and online orders by channel, location, payment, taxes, discounts, returns, refunds, cash drawer/export state, and accounting period.", "problem": "Agents need omnichannel sales receipts before accounting or operations summaries.", "receipts": ["reconciliation_batch_ref", "channel_count", "order_count", "variance_count", "decision"], "forbidden": ["post_accounting_adjustment_without_review", "merge_channels_without_source", "hide_refund_or_tax_variance"]},
    {"id": "omnichannel.customer_profile_order_history_snapshot", "name": "Customer Profile Order History Snapshot", "cat": "customer_support", "score": 48, "sources": ["shopify.order", "square.orders", "bigcommerce.orders"], "one": "Snapshot customer-scoped order history with data-minimized identity, order status, returns, refunds, service notes, preferences, consent, and retention policy.", "problem": "Agents need scoped customer history for support without overexposing personal data.", "receipts": ["customer_ref", "order_count", "data_minimization_status", "retention_policy", "snapshot_hash"], "forbidden": ["expose_unneeded_customer_pii", "ignore_consent_or_retention_scope", "combine_profiles_without_identity_review"]},
    {"id": "omnichannel.loyalty_promotion_eligibility_check", "name": "Loyalty Promotion Eligibility Check", "cat": "sales_marketing_ops", "score": 48, "sources": ["shopify.order", "square.orders", "schema.offer"], "one": "Check customer eligibility for loyalty or promotion offers using channel, order history, consent, segment, promotion window, exclusions, margin, and policy.", "problem": "Agents need eligibility receipts before applying discounts or sending offers.", "receipts": ["customer_ref", "promotion_ref", "eligibility_status", "exclusion_count", "decision"], "forbidden": ["apply_discount_without_eligibility", "message_customer_without_consent", "hide_promotion_exclusion_or_margin_impact"]},
    {"id": "merchandising.product_review_return_reason_trend_packet", "name": "Product Review Return Reason Trend Packet", "cat": "context_verification", "score": 48, "sources": ["shopify.return", "amazon.spapi.orders", "google.product_structured_data"], "one": "Aggregate review and return reason trends by SKU, channel, time window, reason, rating/topic, return rate, evidence count, and quality-action owner.", "problem": "Agents need source-backed merchandising trend packets before product-content or quality recommendations.", "receipts": ["sku", "channel_count", "time_window", "return_reason_count", "trend_hash"], "forbidden": ["infer_quality_problem_without_source_counts", "expose_customer_review_pii", "change_product_copy_without_review"]},
    {"id": "retail.webhook_event_replay_idempotency_check", "name": "Retail Webhook Event Replay Idempotency Check", "cat": "workflow_orchestration", "score": 49, "sources": ["shopify.order", "square.orders", "amazon.spapi.orders"], "one": "Validate commerce webhook/event replay safety with event id, topic, resource id, timestamp, source channel, dedupe key, processing state, and retry/DLQ receipt.", "problem": "Agents and workers need idempotent event receipts before order, inventory, payment, return, or catalog side effects.", "receipts": ["event_id", "topic", "resource_ref", "dedupe_key", "processing_status"], "forbidden": ["process_duplicate_event_without_idempotency", "drop_event_without_dlq_receipt", "mutate_resource_from_unverified_webhook"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "price, promotion, catalog, listing, inventory, fulfillment, return, refund, payment-capture, or customer-message mutation executed without source record, approval authority, channel scope, idempotency key, and rollback/void path", "url": URLS["shopify.order"], "reason": "Commerce mutations can charge customers, change public offers, create fulfillment commitments, or alter financial records.", "risk": "destructive", "safe_alternative": "Use price, inventory, listing, payment, refund, return, and customer-message approval gates with receipts."},
    {"item": "customer order history, buyer info, address, payment status, loyalty profile, or marketplace restricted field over-collected or merged without need, consent/scope, minimization, and retention policy", "url": URLS["amazon.spapi.orders"], "reason": "Retail and marketplace records can include restricted personal, order, payment, and support data.", "risk": "privacy", "safe_alternative": "Use data-minimized customer/order snapshots with restricted-field markers and retention receipts."},
    {"item": "marketplace listing or product feed published with misleading price, availability, reviews, ratings, identifiers, shipping, return policy, or structured data", "url": URLS["google.product_structured_data"], "reason": "Marketplace and merchant-feed errors can mislead customers and trigger platform policy issues.", "risk": "unsafe", "safe_alternative": "Use listing readiness, merchant-feed validation, structured-data parity, and policy-error receipts."},
    {"item": "refund, chargeback, payment capture, order cancellation, or inventory adjustment automated from model output without payment/source status, prior-action history, authority, and financial audit receipt", "url": URLS["stripe.refunds"], "reason": "Financial commerce actions are high-stakes and often irreversible or externally visible.", "risk": "destructive", "safe_alternative": "Use finance/accounting approval receipts with prior refund, payment status, balance, and dispute evidence."},
    {"item": "inventory availability, pickup promise, delivery date, shipment tracking, or offer quantity synchronized from stale or conflicting channel data without source freshness and channel/location scope", "url": URLS["ebay.inventory_item"], "reason": "Stale inventory and delivery promises cause oversells, missed pickups, and customer harm.", "risk": "unsafe", "safe_alternative": "Use multichannel availability, pickup, offer quantity, tracking, and webhook idempotency receipts."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({
                "action_id": a["action_id"],
                "display_name": a["display_name"],
                "category": a["category"],
                "teleon_fit_score": a["teleon_fit_score"],
                "primary_runtime": (a.get("runtime_classes") or [""])[0],
                "source_count": len(a.get("source_urls") or []),
            })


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
    marker = "## Batch 36 - Retail, ecommerce, marketplace, merchandising, returns, and omnichannel"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and standards-oriented sources used for retail catalog, orders, inventory, marketplace listing, product structured data, payments, refunds, returns, and omnichannel worker actions.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["commerce order intake workflow", "marketplace listing approval workflow", "returns and refunds approval workflow", "omnichannel inventory sync workflow", "retail webhook idempotency workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["commerce webhook dedupe endpoint", "merchant feed validation endpoint", "payment capture preflight endpoint", "refund approval receipt endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["multichannel inventory reconciliation worker", "marketplace offer quantity sync worker", "order normalization worker", "structured-data validation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["commerce order evidence summary", "marketplace listing readiness summary", "return policy evidence summary", "product structured data issue summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["catalog validation MCP tool", "commerce order MCP tool", "marketplace listing MCP tool", "refund approval MCP tool", "inventory availability MCP tool"])
    write_json(ROOT / "catalog" / "retail-ecommerce-marketplace-omnichannel-patterns.json", {"schema": "common-capability-actions.retail_ecommerce_marketplace_omnichannel_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "retail-ecommerce-marketplace-omnichannel-worker-actions.md").write_text(f"""# Retail, Ecommerce, Marketplace, Merchandising, Returns, And Omnichannel Worker Actions

Batch completed: `{NOW}`

This slice adds catalog, product identity, structured data, pricing,
inventory, order, payment, fulfillment, return, refund, dispute, marketplace,
merchant-feed, POS, loyalty, merchandising, and webhook idempotency capability
candidates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Commerce automation should distinguish read-only evidence packets from
  externally visible mutations such as price changes, listing publication,
  inventory adjustments, payment capture, refunds, returns, and customer
  messaging.
- Product and marketplace workflows need SKU/GTIN/identifier evidence,
  structured-data parity, channel scope, feed validation, and policy-error
  receipts.
- Omnichannel order and inventory tasks need source channel, location,
  reservation, fulfillment, refund, tax, and customer-data minimization
  receipts.
- Webhook/event workers need idempotency, replay, retry, and DLQ receipts before
  order, inventory, payment, return, or catalog side effects.

## Honest Gaps

- No package was installed and no Shopify, BigCommerce, Amazon SP-API, eBay,
  Square, Stripe, Google Merchant, marketplace, POS, payment, refund, listing,
  inventory, cloud resource, paid API, secret, browser, container, order,
  customer, or product account was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local retail, ecommerce, marketplace, payment,
  POS, or omnichannel integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "retail-ecommerce-marketplace-omnichannel.md"
    marker = "## Batch 36 Expansion"
    text = path.read_text() if path.exists() else "# Retail / Ecommerce / Marketplace / Omnichannel Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Catalog and merchandising: catalog schema validation, GTIN/Digital Link
  checks, structured-data packets, price/promotion approval gates, and product
  review/return trend packets.
- Inventory and fulfillment: multichannel availability snapshots, inventory
  adjustment gates, store-pickup receipts, allocation packets, shipment promise
  packets, marketplace quantity sync, and event replay idempotency.
- Orders and payments: normalized order intake, risk review packets, payment
  capture gates, refund approval receipts, and dispute evidence packets.
- Returns and customer operations: return authorization gates, customer profile
  order-history snapshots, loyalty/promotion eligibility checks, and
  data-minimized support context.
- Marketplace and feeds: listing readiness gates, Amazon SP-API order sync,
  eBay inventory offer publish gates, and Google Merchant feed validation.

Primary Batch 36 report:

```text
/home/username/code_projects/common-capability-actions/reports/retail-ecommerce-marketplace-omnichannel-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 36 added retail, ecommerce, marketplace, merchandising, returns, and
omnichannel actions. High-fit additions include catalog schema validation,
price/promotion approval, inventory adjustment approval, order intake
normalization, payment capture gates, return authorization, refund approval,
marketplace listing readiness, Google Merchant feed validation, POS/online
reconciliation, and webhook idempotency checks.

Strategic finding:

Teleon should treat commerce operations as externally visible business-action
governance. Stable CapabilityTasks can span storefronts, POS systems,
marketplaces, payment providers, merchant feeds, cloud functions, K8s workers,
and human review only when channel scope, product identifiers, customer-data
minimization, order/payment status, policy gates, idempotency, and approval
receipts are preserved.

No packages were installed. No Shopify, BigCommerce, Amazon SP-API, eBay,
Square, Stripe, Google Merchant, marketplace, POS, payment, refund, listing,
inventory, cloud resource, paid API, secret, browser, container, order,
customer, or product account was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_36"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/retail-ecommerce-marketplace-omnichannel-worker-actions.md", "source_focus": ["Shopify, BigCommerce, Square, and Amazon SP-API for order, inventory, catalog, fulfillment, return, and POS/omnichannel patterns", "eBay Inventory, Google Merchant, Schema.org Product/Offer, Google product structured data, and GS1 Digital Link for marketplace listing and product-feed validation", "Stripe and Square payment/refund docs for payment capture, refund approval, and dispute/financial evidence patterns"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_36"]["primary_report"], "source_focus": state["batch_36"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 36 - Retail, ecommerce, marketplace, merchandising, returns, and omnichannel"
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
- Added `catalog/retail-ecommerce-marketplace-omnichannel-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/retail-ecommerce-marketplace-omnichannel-worker-actions.md`.
- Added `use-cases/retail-ecommerce-marketplace-omnichannel.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Commerce mutations need approval gates because they can change public offers, charge customers, alter financial records, or trigger fulfillment promises.
- Product and marketplace workers need SKU/GTIN/identifier, structured-data, feed, policy, and channel-scope receipts.
- Omnichannel inventory and order workers need location, channel, reservation, refund, tax, and customer-data minimization evidence.
- Webhook/event workers need idempotency and replay receipts before downstream side effects.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Shopify, BigCommerce, Amazon SP-API, eBay, Square, Stripe, Google
  Merchant, marketplace, POS, payment, refund, listing, inventory, cloud
  resource, paid API, secret, browser, container, order, customer, or product
  account was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 36" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 36

Completed retail, ecommerce, marketplace, merchandising, returns, and omnichannel worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/retail-ecommerce-marketplace-omnichannel-worker-actions.md
```

New high-fit commerce candidates:

- `retail.product_catalog_schema_validate`
- `retail.price_promotion_approval_gate`
- `retail.inventory_adjustment_approval_gate`
- `ecommerce.order_intake_normalize_receipt`
- `ecommerce.payment_authorization_capture_gate`
- `ecommerce.return_authorization_policy_gate`
- `ecommerce.refund_approval_receipt`
- `marketplace.listing_publish_readiness_gate`
- `marketplace.google_merchant_product_feed_validate`
- `retail.webhook_event_replay_idempotency_check`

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
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
