# Retail, Ecommerce, Marketplace, Merchandising, Returns, And Omnichannel Worker Actions

Batch completed: `2026-06-10T05:34:00Z`

This slice adds catalog, product identity, structured data, pricing,
inventory, order, payment, fulfillment, return, refund, dispute, marketplace,
merchant-feed, POS, loyalty, merchandising, and webhook idempotency capability
candidates.

## Sources

- Shopify Admin GraphQL Order: https://shopify.dev/docs/api/admin-graphql/latest/objects/order
- Shopify Admin GraphQL Product: https://shopify.dev/docs/api/admin-graphql/latest/objects/product
- Shopify Admin GraphQL InventoryLevel: https://shopify.dev/docs/api/admin-graphql/latest/objects/inventorylevel
- Shopify Admin GraphQL Return: https://shopify.dev/docs/api/admin-graphql/latest/objects/return
- BigCommerce Orders V2: https://docs.bigcommerce.com/developer/api-reference/rest/admin/management/orders
- Amazon Selling Partner API Orders v0: https://developer-docs.amazon.com/sp-api/reference/orders-v0
- eBay Inventory API createOrReplaceInventoryItem: https://developer.ebay.com/api-docs/sell/inventory/resources/inventory_item/methods/createOrReplaceInventoryItem
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Refunds API: https://developer.squareup.com/reference/square/refunds-api
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Google Merchant API: https://developers.google.com/merchant/api
- Schema.org Product: https://schema.org/Product
- Schema.org Offer: https://schema.org/Offer
- Google Product Structured Data: https://developers.google.com/search/docs/appearance/structured-data/product
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/

## New Actions

- `retail.product_catalog_schema_validate` (50/50): Validate catalog records for title, description, variant, SKU, GTIN, brand, media, taxonomy, attributes, publication channel, and required metadata.
- `retail.product_identifier_gtin_digital_link_check` (49/50): Check SKU, GTIN, UPC/EAN/ISBN, MPN, brand, GS1 Digital Link, marketplace identifiers, and duplicate product identity conflicts.
- `retail.merchandising_structured_data_packet` (48/50): Prepare structured-data packets for product, offer, price, availability, ratings, shipping, return policy, condition, images, and canonical URLs.
- `retail.price_promotion_approval_gate` (50/50): Gate price or promotion changes by SKU, channel, current price, proposed price, discount, margin, tax, effective window, and approval authority.
- `retail.inventory_availability_multichannel_snapshot` (49/50): Snapshot sellable inventory by SKU, variant, location, channel, reserve, backorder, pickup availability, marketplace availability, and freshness.
- `retail.inventory_adjustment_approval_gate` (50/50): Gate inventory adjustments by SKU, location, reason, before/after quantity, source count, physical count, variance, approval threshold, and audit hash.
- `retail.store_pickup_availability_receipt` (48/50): Verify buy-online-pickup-in-store availability using store location, SKU, quantity, pickup window, fulfillment time, cutoff, reservation, and stale marker.
- `ecommerce.order_intake_normalize_receipt` (50/50): Normalize orders across channels with order id, source, customer scope, line items, totals, taxes, discounts, payment status, fulfillment status, and timestamps.
- `ecommerce.order_risk_review_packet` (49/50): Create order-risk packets with payment status, billing/shipping mismatch, customer history, IP/source, disputes, high-risk flags, fulfillment hold, and reviewer decision.
- `ecommerce.payment_authorization_capture_gate` (50/50): Gate payment capture by order, authorization amount, currency, fulfillment status, risk status, partial capture amount, idempotency key, and approval policy.
- `ecommerce.order_fulfillment_allocation_packet` (49/50): Allocate fulfillment by order, line item, location, channel, inventory, shipping method, split shipment, carrier, SLA, and exception.
- `ecommerce.shipment_tracking_customer_promise_packet` (48/50): Prepare customer-promise packets with carrier/tracking, fulfillment status, delivery estimate, delay exception, customer notification eligibility, and message approval.
- `ecommerce.return_authorization_policy_gate` (50/50): Gate return authorization by order, line item, return window, item condition, reason, policy, restock eligibility, refund estimate, and approval decision.
- `ecommerce.refund_approval_receipt` (50/50): Gate refunds by payment, order, return, amount, currency, reason, prior refunds, balance/status constraints, authority level, and idempotency key.
- `ecommerce.chargeback_dispute_evidence_packet` (49/50): Assemble dispute evidence with order, payment, customer communication, fulfillment, delivery, refund/return status, product description, and submission deadline.
- `marketplace.listing_publish_readiness_gate` (50/50): Gate marketplace listing publication by SKU, title, description, identifiers, category, price, inventory, images, condition, shipping, return policy, and channel rules.
- `marketplace.offer_quantity_sync_receipt` (49/50): Sync offer quantity evidence across store, marketplace, fulfillment channel, inventory location, reserve, sellable quantity, and stale-source markers.
- `marketplace.amazon_spapi_order_sync_receipt` (48/50): Normalize Amazon SP-API order, item, address, buyer-info, regulated-info, shipment status, returns, fees, and notification metadata into scoped receipts.
- `marketplace.ebay_inventory_offer_publish_gate` (48/50): Gate eBay offer publication by inventory item, SKU, condition, product identifiers, package data, quantity, location, language header, offer, and revision limits.
- `marketplace.google_merchant_product_feed_validate` (49/50): Validate merchant product feed records for product identifiers, offer fields, availability, price, shipping/returns, structured-data parity, and policy errors.
- `omnichannel.pos_online_order_reconciliation` (49/50): Reconcile POS and online orders by channel, location, payment, taxes, discounts, returns, refunds, cash drawer/export state, and accounting period.
- `omnichannel.customer_profile_order_history_snapshot` (48/50): Snapshot customer-scoped order history with data-minimized identity, order status, returns, refunds, service notes, preferences, consent, and retention policy.
- `omnichannel.loyalty_promotion_eligibility_check` (48/50): Check customer eligibility for loyalty or promotion offers using channel, order history, consent, segment, promotion window, exclusions, margin, and policy.
- `merchandising.product_review_return_reason_trend_packet` (48/50): Aggregate review and return reason trends by SKU, channel, time window, reason, rating/topic, return rate, evidence count, and quality-action owner.
- `retail.webhook_event_replay_idempotency_check` (49/50): Validate commerce webhook/event replay safety with event id, topic, resource id, timestamp, source channel, dedupe key, processing state, and retry/DLQ receipt.

## Highest-Fit Candidates

- `ecommerce.order_intake_normalize_receipt` - Order Intake Normalize Receipt
- `ecommerce.payment_authorization_capture_gate` - Payment Authorization Capture Gate
- `ecommerce.refund_approval_receipt` - Refund Approval Receipt
- `ecommerce.return_authorization_policy_gate` - Return Authorization Policy Gate
- `marketplace.listing_publish_readiness_gate` - Marketplace Listing Publish Readiness Gate
- `retail.inventory_adjustment_approval_gate` - Inventory Adjustment Approval Gate
- `retail.price_promotion_approval_gate` - Price Promotion Approval Gate
- `retail.product_catalog_schema_validate` - Product Catalog Schema Validate
- `ecommerce.chargeback_dispute_evidence_packet` - Chargeback Dispute Evidence Packet
- `ecommerce.order_fulfillment_allocation_packet` - Order Fulfillment Allocation Packet
- `ecommerce.order_risk_review_packet` - Order Risk Review Packet
- `marketplace.google_merchant_product_feed_validate` - Google Merchant Product Feed Validate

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
