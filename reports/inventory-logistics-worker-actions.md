# Inventory, Warehouse Operations, Order Fulfillment, Returns, Logistics, And Supply-Chain Exception Worker Actions

Batch completed: `2026-06-10T03:05:43Z`

This slice adds SKU master data, location/bin mapping, inventory reconciliation,
cycle counts, replenishment, receiving/putaway, allocation/reservation,
fulfillment release, pick/pack waves, shipping labels/manifests, carrier rate
selection, tracking ingestion, delivery exceptions, return authorization,
return disposition, refund/exchange policy, stockout alerts, safety stock,
lot/serial traceability, expiration/recall holds, inventory adjustment
approval, channel inventory sync, warehouse task priority, transfer/crossdock,
and supply-chain exception review.

## Sources

- Shopify InventoryLevel Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryLevel
- Shopify InventoryItem Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryItem
- Shopify Location Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Location
- Shopify FulfillmentOrder Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder
- Shopify Order Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Order
- Shopify Return Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Return
- Shopify Refund Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Refund
- Shopify ProductVariant Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/ProductVariant
- Square Inventory API: https://developer.squareup.com/docs/inventory-api/what-it-does
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Refunds API: https://developer.squareup.com/reference/square/refunds-api
- BigCommerce Orders API: https://developer.bigcommerce.com/docs/rest-management/orders
- BigCommerce Catalog Products API: https://developer.bigcommerce.com/docs/rest-catalog/products
- EasyPost Shipments API: https://docs.easypost.com/docs/shipments
- EasyPost Trackers API: https://docs.easypost.com/docs/trackers
- EasyPost Pickups API: https://docs.easypost.com/docs/pickups
- EasyPost Carriers: https://docs.easypost.com/docs/carriers
- Shippo Shipments: https://docs.goshippo.com/docs/shipments/
- Shippo Tracking: https://docs.goshippo.com/docs/tracking/
- Shippo Returns: https://docs.goshippo.com/docs/returns/
- AfterShip Tracking API Quick Start: https://www.aftership.com/docs/tracking/quickstart/api-quick-start
- AfterShip Returns API Quick Start: https://www.aftership.com/docs/returns/quickstart/api-quick-start
- NetSuite Inventory Adjustment Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/inventoryadjustment.html
- NetSuite Item Fulfillment Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/itemfulfillment.html
- NetSuite Transfer Order Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/transferorder.html
- Odoo Inventory Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory.html

## New Actions

- `inventory.sku_master_packet` (50/50): Normalize SKU master data with variant/item identity, barcode, tracked state, sellable status, dimensions, cost, channel links, and owner.
- `inventory.location_bin_mapping_packet` (49/50): Map warehouses, stores, fulfillment locations, bins, active state, addresses, pick zones, transfer routes, and ownership.
- `inventory.inventory_level_reconciliation_packet` (50/50): Reconcile on-hand, available, reserved, committed, incoming, and adjusted quantities by SKU/location/source with variance evidence.
- `inventory.cycle_count_variance_packet` (48/50): Review cycle counts with expected quantity, counted quantity, variance, count method, counter, reason, adjustment account, and approver.
- `inventory.reorder_replenishment_packet` (49/50): Trigger replenishment with reorder point, safety stock, demand forecast, lead time, supplier/source, open POs/transfers, and owner approval.
- `inventory.purchase_receipt_putaway_packet` (48/50): Receive inbound stock with PO/transfer reference, SKU, quantity, damage/shortage, lot/serial, destination bin, putaway task, and exception status.
- `inventory.allocation_reservation_packet` (49/50): Reserve stock for orders with SKU, quantity, fulfillment location, priority, promised date, substitution rules, and release/expiry policy.
- `inventory.order_fulfillment_release_packet` (50/50): Release orders to fulfillment with fraud/payment/hold status, inventory allocation, address validation, service level, split shipment, and exception review.
- `inventory.pick_pack_wave_packet` (48/50): Build pick/pack waves with order lines, SKU/location/bin, pick priority, cartonization, shortages, substitutions, pack checks, and worker assignment.
- `inventory.shipment_label_manifest_packet` (49/50): Create shipment labels and manifests with parcel, address, carrier, service, customs data, insurance, reference IDs, and label/manifest status.
- `inventory.carrier_rate_service_selection_packet` (48/50): Select carrier services with rates, transit estimates, delivery promise, restrictions, insurance, carrier account, cost, and fallback policy.
- `inventory.tracking_event_ingestion_packet` (49/50): Ingest tracking events with carrier, tracking number, status, checkpoints, event time, delivery estimate, exception code, and order linkage.
- `inventory.delivery_exception_packet` (49/50): Detect delivery exceptions with carrier status, failed attempt, address issue, delay, lost/damaged signal, customer impact, SLA, and escalation path.
- `inventory.return_authorization_packet` (49/50): Authorize returns with order, items, eligibility, reason, condition expectation, return window, label, refund/exchange route, and policy decision.
- `inventory.return_receipt_disposition_packet` (48/50): Receive returns with item condition, quantity, disposition, restock decision, quarantine, repair/scrap route, and refund/exchange trigger.
- `inventory.refund_exchange_policy_packet` (48/50): Review refunds/exchanges with order, payment, return condition, item eligibility, restocking fee, replacement stock, financial impact, and approver.
- `inventory.stockout_backorder_alert_packet` (49/50): Alert stockouts and backorders with affected SKU/location, open orders, incoming supply, ETA, customer promise, substitution, and escalation owner.
- `inventory.safety_stock_forecast_packet` (48/50): Calculate safety stock with demand history, lead time, service level, seasonality, open supply, stockout risk, and forecast caveats.
- `inventory.lot_serial_traceability_packet` (49/50): Trace lot/serial items with inbound source, location, quantity, fulfillment links, returns, adjustments, hold status, and recall readiness.
- `inventory.expiration_recall_hold_packet` (49/50): Apply expiration, quality, or recall holds with SKU/lot, affected locations/orders, reason, hold owner, release criteria, and customer impact.
- `inventory.adjustment_approval_packet` (50/50): Gate inventory adjustments with SKU, location, old/new quantity, reason, valuation impact, evidence, requester, approver, and posting receipt.
- `inventory.channel_inventory_sync_packet` (49/50): Sync inventory across channels with source of truth, SKU mapping, available/reserved quantities, update timestamp, conflict policy, and rollback.
- `inventory.warehouse_task_priority_packet` (47/50): Prioritize warehouse tasks with due time, order priority, carrier cutoff, pick zone, inventory risk, labor capacity, exception flags, and supervisor review.
- `inventory.transfer_crossdock_packet` (48/50): Coordinate transfers and cross-dock moves with source/destination, SKU, quantity, ETA, carrier, receiving plan, allocation, and exception status.
- `inventory.supply_chain_exception_review_packet` (50/50): Review supply-chain exceptions across stockouts, late inbound, carrier delay, allocation conflict, return backlog, held lots, and customer impact.

## Highest-Fit Candidates

- `inventory.adjustment_approval_packet` - Inventory Adjustment Approval Packet
- `inventory.inventory_level_reconciliation_packet` - Inventory Level Reconciliation Packet
- `inventory.order_fulfillment_release_packet` - Order Fulfillment Release Packet
- `inventory.sku_master_packet` - SKU Master Packet
- `inventory.supply_chain_exception_review_packet` - Supply Chain Exception Review Packet
- `inventory.allocation_reservation_packet` - Allocation Reservation Packet
- `inventory.channel_inventory_sync_packet` - Channel Inventory Sync Packet
- `inventory.delivery_exception_packet` - Delivery Exception Packet
- `inventory.expiration_recall_hold_packet` - Expiration Recall Hold Packet
- `inventory.location_bin_mapping_packet` - Location Bin Mapping Packet
- `inventory.lot_serial_traceability_packet` - Lot Serial Traceability Packet
- `inventory.reorder_replenishment_packet` - Reorder Replenishment Packet

## Teleon Takeaways

- Inventory automation should start from SKU, location, available/reserved
  quantity, and source-of-truth receipts before publishing or adjusting stock.
- Fulfillment actions need payment/hold, allocation, address, carrier, label,
  manifest, and exception evidence before warehouse or carrier mutation.
- Returns and refunds require policy, condition, disposition, payment, restock,
  and approval receipts.
- Logistics exceptions should link carrier events to orders, customers, ETAs,
  owner review, and safe escalation paths.

## Honest Gaps

- No package was installed and no Shopify, Square, BigCommerce, EasyPost,
  Shippo, AfterShip, NetSuite, Odoo, cloud resource, paid API, secret, browser,
  container, or production inventory/logistics system was executed or called by
  this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local inventory integration is configured or
  healthy.
