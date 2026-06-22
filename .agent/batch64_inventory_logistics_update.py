#!/usr/bin/env python3
"""Append Batch 64 inventory, warehouse, fulfillment, returns, logistics, and supply-chain exception actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:05:43Z"
BATCH = 64
SLICE = "inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows"
NEXT_SLICE = "manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows"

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
    ("shopify.inventory_level", "Shopify InventoryLevel Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryLevel", "Shopify", "Official Shopify context for inventory quantities, locations, item availability, and per-location stock state."),
    ("shopify.inventory_item", "Shopify InventoryItem Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryItem", "Shopify", "Official Shopify context for inventory item identity, SKU-like fields, tracking, costs, and product variant links."),
    ("shopify.location", "Shopify Location Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/Location", "Shopify", "Official Shopify context for fulfillment and inventory locations, activation state, addresses, and location metadata."),
    ("shopify.fulfillment_order", "Shopify FulfillmentOrder Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder", "Shopify", "Official Shopify context for fulfillment orders, assigned locations, line items, request status, and fulfillment routing."),
    ("shopify.order", "Shopify Order Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/Order", "Shopify", "Official Shopify context for orders, line items, fulfillments, refunds, returns, shipping, and customer-visible order state."),
    ("shopify.return", "Shopify Return Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/Return", "Shopify", "Official Shopify context for return objects, return lines, reverse fulfillment, refunding, and return lifecycle state."),
    ("shopify.refund", "Shopify Refund Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/Refund", "Shopify", "Official Shopify context for refunds, refund line items, transactions, order links, and customer financial adjustments."),
    ("shopify.product_variant", "Shopify ProductVariant Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/ProductVariant", "Shopify", "Official Shopify context for variants, SKU, inventory item linkage, prices, and product sellable units."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/docs/inventory-api/what-it-does", "Square", "Official Square context for inventory counts, adjustments, physical counts, transfers, and inventory state."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square context for catalog objects, item variations, categories, modifiers, and sellable item definitions."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square context for order objects, line items, fulfillment, pricing, taxes, discounts, and order lifecycle state."),
    ("square.refunds", "Square Refunds API", "https://developer.squareup.com/reference/square/refunds-api", "Square", "Official Square context for payment refunds, refund amounts, reasons, orders, and refund lifecycle records."),
    ("bigcommerce.orders", "BigCommerce Orders API", "https://developer.bigcommerce.com/docs/rest-management/orders", "BigCommerce", "Official BigCommerce context for orders, shipping addresses, products, status, shipments, and order management."),
    ("bigcommerce.catalog_products", "BigCommerce Catalog Products API", "https://developer.bigcommerce.com/docs/rest-catalog/products", "BigCommerce", "Official BigCommerce context for product catalog records, variants, inventory, SKUs, options, and product data."),
    ("easypost.shipments", "EasyPost Shipments API", "https://docs.easypost.com/docs/shipments", "EasyPost", "Official EasyPost context for shipments, rates, labels, parcels, addresses, customs info, and carrier services."),
    ("easypost.trackers", "EasyPost Trackers API", "https://docs.easypost.com/docs/trackers", "EasyPost", "Official EasyPost context for tracking codes, statuses, carrier tracking events, and delivery updates."),
    ("easypost.pickups", "EasyPost Pickups API", "https://docs.easypost.com/docs/pickups", "EasyPost", "Official EasyPost context for pickup requests, carrier pickup windows, addresses, and shipment handoff workflows."),
    ("easypost.carriers", "EasyPost Carriers", "https://docs.easypost.com/docs/carriers", "EasyPost", "Official EasyPost context for carriers, carrier accounts, services, capabilities, and shipping configuration."),
    ("shippo.shipments", "Shippo Shipments", "https://docs.goshippo.com/docs/shipments/", "Shippo", "Official Shippo context for shipments, rates, addresses, parcels, labels, and shipment lifecycle."),
    ("shippo.tracking", "Shippo Tracking", "https://docs.goshippo.com/docs/tracking/", "Shippo", "Official Shippo context for tracking numbers, tracking status, carrier events, and delivery progress."),
    ("shippo.returns", "Shippo Returns", "https://docs.goshippo.com/docs/returns/", "Shippo", "Official Shippo context for return labels, return shipments, and reverse-logistics shipping workflows."),
    ("aftership.tracking", "AfterShip Tracking API Quick Start", "https://www.aftership.com/docs/tracking/quickstart/api-quick-start", "AfterShip", "Official AfterShip context for tracking creation, checkpoints, statuses, delivery events, and shipment visibility."),
    ("aftership.returns", "AfterShip Returns API Quick Start", "https://www.aftership.com/docs/returns/quickstart/api-quick-start", "AfterShip", "Official AfterShip context for returns portal workflows, RMAs, return requests, and reverse logistics."),
    ("netsuite.inventory_adjustment", "NetSuite Inventory Adjustment Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/inventoryadjustment.html", "Oracle NetSuite", "Official NetSuite record context for inventory adjustments, items, quantities, locations, accounts, and adjustment reasons."),
    ("netsuite.item_fulfillment", "NetSuite Item Fulfillment Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/itemfulfillment.html", "Oracle NetSuite", "Official NetSuite record context for item fulfillments, shipping status, order links, item lines, packages, and fulfillment execution."),
    ("netsuite.transfer_order", "NetSuite Transfer Order Record", "https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/transferorder.html", "Oracle NetSuite", "Official NetSuite record context for transfer orders, source/destination locations, item lines, quantities, and transfer lifecycle."),
    ("odoo.inventory", "Odoo Inventory Documentation", "https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory.html", "Odoo", "Official Odoo context for inventory operations, warehouses, locations, replenishment, routes, receipts, deliveries, and adjustments."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_inventory_logistics_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_inventory_fulfillment_or_logistics_action_to_human_review_before_stock_customer_or_carrier_mutation")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "inventory_order_or_shipment_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + sku_order_shipment_or_return_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_inventory_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_inventory_logistics_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "adjust_inventory_or_fulfillment_state_without_source_receipts_and_approval",
                "ship_refund_or_return_order_without_customer_order_policy_and_carrier_receipts",
                "hide_stockout_backorder_recall_expiration_or_delivery_exception_state",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "sku_order_shipment_or_return_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenOptimizationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "inventory.sku_master_packet", "name": "SKU Master Packet", "cat": "data_validation", "score": 50, "sources": ["shopify.inventory_item", "shopify.product_variant", "square.catalog", "bigcommerce.catalog_products"], "one": "Normalize SKU master data with variant/item identity, barcode, tracked state, sellable status, dimensions, cost, channel links, and owner.", "problem": "Agents need SKU receipts before syncing inventory, accepting orders, or generating replenishment plans.", "receipts": ["sku_ref", "variant_ref", "channel_count", "tracked_status", "decision"], "forbidden": ["sync_inventory_for_unmapped_or_untracked_sku", "hide_duplicate_sku_or_variant", "change_sellable_state_without_owner_review"]},
    {"id": "inventory.location_bin_mapping_packet", "name": "Location Bin Mapping Packet", "cat": "data_validation", "score": 49, "sources": ["shopify.location", "square.inventory", "netsuite.transfer_order", "odoo.inventory"], "one": "Map warehouses, stores, fulfillment locations, bins, active state, addresses, pick zones, transfer routes, and ownership.", "problem": "Agents need location/bin receipts before moving stock or routing fulfillment.", "receipts": ["location_ref", "bin_count", "active_status", "route_count", "decision"], "forbidden": ["move_or_allocate_stock_to_unmapped_location", "ship_from_inactive_or_wrong_address", "hide_bin_or_route_conflict"]},
    {"id": "inventory.inventory_level_reconciliation_packet", "name": "Inventory Level Reconciliation Packet", "cat": "context_verification", "score": 50, "sources": ["shopify.inventory_level", "square.inventory", "netsuite.inventory_adjustment"], "one": "Reconcile on-hand, available, reserved, committed, incoming, and adjusted quantities by SKU/location/source with variance evidence.", "problem": "Agents need stock reconciliation receipts before publishing availability or adjusting counts.", "receipts": ["sku_ref", "location_ref", "source_quantity", "variance", "decision"], "forbidden": ["publish_or_adjust_inventory_without_reconciliation", "hide_reserved_committed_or_incoming_quantity", "overwrite_source_of_truth_without_policy"]},
    {"id": "inventory.cycle_count_variance_packet", "name": "Cycle Count Variance Packet", "cat": "finance_accounting", "score": 48, "sources": ["square.inventory", "netsuite.inventory_adjustment", "odoo.inventory"], "one": "Review cycle counts with expected quantity, counted quantity, variance, count method, counter, reason, adjustment account, and approver.", "problem": "Agents need cycle-count receipts before posting inventory adjustments.", "receipts": ["count_ref", "sku_ref", "location_ref", "variance", "decision"], "forbidden": ["post_adjustment_without_count_and_reason", "hide_high_value_or_repeated_variance", "adjust_wrong_location_or_account"]},
    {"id": "inventory.reorder_replenishment_packet", "name": "Reorder Replenishment Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["odoo.inventory", "square.inventory", "shopify.inventory_level"], "one": "Trigger replenishment with reorder point, safety stock, demand forecast, lead time, supplier/source, open POs/transfers, and owner approval.", "problem": "Agents need replenishment receipts before creating purchase, transfer, or production requests.", "receipts": ["sku_ref", "location_ref", "reorder_point", "recommended_quantity", "decision"], "forbidden": ["create_replenishment_without_open_order_and_lead_time_review", "ignore_safety_stock_or_demand_caveat", "overbuy_from_stale_forecast"]},
    {"id": "inventory.purchase_receipt_putaway_packet", "name": "Purchase Receipt Putaway Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["odoo.inventory", "netsuite.transfer_order", "shopify.location"], "one": "Receive inbound stock with PO/transfer reference, SKU, quantity, damage/shortage, lot/serial, destination bin, putaway task, and exception status.", "problem": "Agents need receiving receipts before increasing available inventory or releasing backorders.", "receipts": ["receipt_ref", "sku_ref", "quantity", "putaway_status", "decision"], "forbidden": ["increase_available_inventory_without_receipt_and_putaway", "hide_shortage_damage_or_lot_issue", "receive_to_wrong_location_or_bin"]},
    {"id": "inventory.allocation_reservation_packet", "name": "Allocation Reservation Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["shopify.fulfillment_order", "shopify.inventory_level", "square.orders"], "one": "Reserve stock for orders with SKU, quantity, fulfillment location, priority, promised date, substitution rules, and release/expiry policy.", "problem": "Agents need allocation receipts before promising, picking, or preventing oversells.", "receipts": ["order_ref", "sku_ref", "reserved_quantity", "location_ref", "decision"], "forbidden": ["reserve_unavailable_or_wrong_location_stock", "oversell_by_ignoring_existing_reservations", "hide_substitution_or_release_policy"]},
    {"id": "inventory.order_fulfillment_release_packet", "name": "Order Fulfillment Release Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["shopify.fulfillment_order", "shopify.order", "square.orders", "bigcommerce.orders"], "one": "Release orders to fulfillment with fraud/payment/hold status, inventory allocation, address validation, service level, split shipment, and exception review.", "problem": "Agents need release receipts before pick/pack/ship operations start.", "receipts": ["order_ref", "fulfillment_order_ref", "allocation_status", "hold_status", "decision"], "forbidden": ["release_order_without_payment_hold_and_inventory_review", "ship_to_invalid_or_restricted_address", "ignore_split_or_partial_fulfillment_policy"]},
    {"id": "inventory.pick_pack_wave_packet", "name": "Pick Pack Wave Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["shopify.fulfillment_order", "netsuite.item_fulfillment", "odoo.inventory"], "one": "Build pick/pack waves with order lines, SKU/location/bin, pick priority, cartonization, shortages, substitutions, pack checks, and worker assignment.", "problem": "Agents need wave receipts before assigning warehouse work.", "receipts": ["wave_ref", "order_count", "line_count", "shortage_count", "decision"], "forbidden": ["create_pick_wave_without_allocations_and_bins", "hide_shortage_or_substitution", "pack_order_without_line_verification"]},
    {"id": "inventory.shipment_label_manifest_packet", "name": "Shipment Label Manifest Packet", "cat": "logistics_trade_customs", "score": 49, "sources": ["easypost.shipments", "shippo.shipments", "netsuite.item_fulfillment"], "one": "Create shipment labels and manifests with parcel, address, carrier, service, customs data, insurance, reference IDs, and label/manifest status.", "problem": "Agents need label receipts before handing parcels to carriers.", "receipts": ["shipment_ref", "carrier", "service", "label_status", "decision"], "forbidden": ["buy_label_without_valid_address_parcel_and_order_ref", "hide_customs_or_insurance_requirement", "manifest_wrong_carrier_or_service"]},
    {"id": "inventory.carrier_rate_service_selection_packet", "name": "Carrier Rate Service Selection Packet", "cat": "logistics_trade_customs", "score": 48, "sources": ["easypost.shipments", "easypost.carriers", "shippo.shipments"], "one": "Select carrier services with rates, transit estimates, delivery promise, restrictions, insurance, carrier account, cost, and fallback policy.", "problem": "Agents need rate-selection receipts before buying labels or promising delivery.", "receipts": ["shipment_ref", "rate_count", "selected_service", "cost", "decision"], "forbidden": ["select_service_without_rate_delivery_and_restriction_review", "hide_surcharge_or_insurance_gap", "promise_delivery_from_stale_rate"]},
    {"id": "inventory.tracking_event_ingestion_packet", "name": "Tracking Event Ingestion Packet", "cat": "data_ingestion", "score": 49, "sources": ["easypost.trackers", "shippo.tracking", "aftership.tracking"], "one": "Ingest tracking events with carrier, tracking number, status, checkpoints, event time, delivery estimate, exception code, and order linkage.", "problem": "Agents need tracking receipts before updating customers or fulfillment status.", "receipts": ["tracking_ref", "carrier", "status", "checkpoint_count", "decision"], "forbidden": ["update_delivery_state_without_carrier_tracking_event", "hide_exception_or_stale_tracking", "attach_tracking_to_wrong_order"]},
    {"id": "inventory.delivery_exception_packet", "name": "Delivery Exception Packet", "cat": "notification_alerting", "score": 49, "sources": ["aftership.tracking", "easypost.trackers", "shippo.tracking"], "one": "Detect delivery exceptions with carrier status, failed attempt, address issue, delay, lost/damaged signal, customer impact, SLA, and escalation path.", "problem": "Agents need exception receipts before customer messaging, reshipment, claims, or carrier escalation.", "receipts": ["exception_ref", "tracking_ref", "exception_code", "sla_status", "decision"], "forbidden": ["reship_refund_or_message_without_exception_receipt", "hide_carrier_delay_or_customer_impact", "escalate_wrong_tracking_or_order"]},
    {"id": "inventory.return_authorization_packet", "name": "Return Authorization Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["shopify.return", "aftership.returns", "shippo.returns"], "one": "Authorize returns with order, items, eligibility, reason, condition expectation, return window, label, refund/exchange route, and policy decision.", "problem": "Agents need RMA receipts before issuing return labels or promising refunds/exchanges.", "receipts": ["return_ref", "order_ref", "item_count", "eligibility_status", "decision"], "forbidden": ["authorize_return_without_order_policy_and_window", "issue_label_for_ineligible_or_final_sale_item", "hide_refund_exchange_condition"]},
    {"id": "inventory.return_receipt_disposition_packet", "name": "Return Receipt Disposition Packet", "cat": "context_verification", "score": 48, "sources": ["shopify.return", "aftership.returns", "shopify.inventory_level"], "one": "Receive returns with item condition, quantity, disposition, restock decision, quarantine, repair/scrap route, and refund/exchange trigger.", "problem": "Agents need disposition receipts before restocking or refunding returned items.", "receipts": ["return_ref", "sku_ref", "condition", "disposition", "decision"], "forbidden": ["restock_or_refund_without_return_receipt_and_condition", "hide_damage_or_missing_item", "return_wrong_sku_to_available_stock"]},
    {"id": "inventory.refund_exchange_policy_packet", "name": "Refund Exchange Policy Packet", "cat": "human_approval_review", "score": 48, "sources": ["shopify.refund", "square.refunds", "shopify.return"], "one": "Review refunds/exchanges with order, payment, return condition, item eligibility, restocking fee, replacement stock, financial impact, and approver.", "problem": "Agents need refund/exchange receipts before changing customer financial state or inventory.", "receipts": ["order_ref", "return_ref", "refund_ref", "amount", "decision"], "forbidden": ["refund_or_exchange_without_order_return_and_payment_review", "hide_restocking_fee_or_replacement_stock_gap", "refund_wrong_amount_or_customer"]},
    {"id": "inventory.stockout_backorder_alert_packet", "name": "Stockout Backorder Alert Packet", "cat": "notification_alerting", "score": 49, "sources": ["shopify.inventory_level", "square.inventory", "bigcommerce.orders"], "one": "Alert stockouts and backorders with affected SKU/location, open orders, incoming supply, ETA, customer promise, substitution, and escalation owner.", "problem": "Agents need stockout receipts before customer outreach or fulfillment replanning.", "receipts": ["sku_ref", "location_ref", "open_order_count", "eta_status", "decision"], "forbidden": ["message_customer_or_replan_without_stockout_and_eta_receipt", "hide_open_order_or_incoming_supply", "oversell_by_ignoring_backorder_state"]},
    {"id": "inventory.safety_stock_forecast_packet", "name": "Safety Stock Forecast Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["odoo.inventory", "shopify.inventory_level", "square.inventory"], "one": "Calculate safety stock with demand history, lead time, service level, seasonality, open supply, stockout risk, and forecast caveats.", "problem": "Agents need forecast receipts before changing reorder points or replenishment quantities.", "receipts": ["sku_ref", "location_ref", "service_level", "recommended_stock", "decision"], "forbidden": ["change_safety_stock_without_forecast_and_lead_time_receipt", "hide_seasonality_or_data_gap", "overfit_from_short_history"]},
    {"id": "inventory.lot_serial_traceability_packet", "name": "Lot Serial Traceability Packet", "cat": "security_compliance", "score": 49, "sources": ["netsuite.inventory_adjustment", "odoo.inventory", "shopify.inventory_item"], "one": "Trace lot/serial items with inbound source, location, quantity, fulfillment links, returns, adjustments, hold status, and recall readiness.", "problem": "Agents need traceability receipts before shipping, recalling, or adjusting serialized/lot-controlled goods.", "receipts": ["lot_or_serial_ref", "sku_ref", "location_ref", "status", "decision"], "forbidden": ["ship_or_adjust_lot_without_traceability_receipt", "hide_recall_hold_or_expiration_status", "mix_serials_or_lots_across_orders"]},
    {"id": "inventory.expiration_recall_hold_packet", "name": "Expiration Recall Hold Packet", "cat": "security_compliance", "score": 49, "sources": ["netsuite.inventory_adjustment", "odoo.inventory", "shopify.fulfillment_order"], "one": "Apply expiration, quality, or recall holds with SKU/lot, affected locations/orders, reason, hold owner, release criteria, and customer impact.", "problem": "Agents need hold receipts before blocking stock, orders, or shipments.", "receipts": ["hold_ref", "sku_ref", "lot_ref", "affected_order_count", "decision"], "forbidden": ["release_or_ship_held_stock_without_owner_approval", "hide_affected_orders_or_locations", "apply_hold_without_reason_and_scope"]},
    {"id": "inventory.adjustment_approval_packet", "name": "Inventory Adjustment Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["netsuite.inventory_adjustment", "square.inventory", "shopify.inventory_level"], "one": "Gate inventory adjustments with SKU, location, old/new quantity, reason, valuation impact, evidence, requester, approver, and posting receipt.", "problem": "Agents need approval receipts before changing book or sellable inventory.", "receipts": ["adjustment_ref", "sku_ref", "location_ref", "quantity_delta", "decision"], "forbidden": ["post_inventory_adjustment_without_reason_evidence_and_approval", "hide_valuation_or_sellable_impact", "adjust_wrong_sku_location_or_period"]},
    {"id": "inventory.channel_inventory_sync_packet", "name": "Channel Inventory Sync Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["shopify.inventory_level", "square.inventory", "bigcommerce.catalog_products"], "one": "Sync inventory across channels with source of truth, SKU mapping, available/reserved quantities, update timestamp, conflict policy, and rollback.", "problem": "Agents need channel-sync receipts before publishing availability to marketplaces or stores.", "receipts": ["sync_ref", "sku_ref", "channel_count", "conflict_count", "decision"], "forbidden": ["sync_channel_inventory_without_source_of_truth_and_mapping", "overwrite_newer_or_conflicting_availability", "hide_failed_channel_update"]},
    {"id": "inventory.warehouse_task_priority_packet", "name": "Warehouse Task Priority Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["odoo.inventory", "shopify.fulfillment_order", "netsuite.item_fulfillment"], "one": "Prioritize warehouse tasks with due time, order priority, carrier cutoff, pick zone, inventory risk, labor capacity, exception flags, and supervisor review.", "problem": "Agents need task-priority receipts before reordering warehouse work.", "receipts": ["task_ref", "priority_score", "cutoff_time", "exception_status", "decision"], "forbidden": ["resequence_warehouse_tasks_without_cutoff_and_capacity_review", "hide_exception_or_priority_override", "starve_older_or_high_sla_orders"]},
    {"id": "inventory.transfer_crossdock_packet", "name": "Transfer Crossdock Packet", "cat": "logistics_trade_customs", "score": 48, "sources": ["netsuite.transfer_order", "odoo.inventory", "shopify.location"], "one": "Coordinate transfers and cross-dock moves with source/destination, SKU, quantity, ETA, carrier, receiving plan, allocation, and exception status.", "problem": "Agents need transfer receipts before moving stock or reallocating incoming supply.", "receipts": ["transfer_ref", "source_location", "destination_location", "quantity", "decision"], "forbidden": ["transfer_or_crossdock_without_source_destination_and_receipt_plan", "hide_in_transit_or_allocation_conflict", "route_stock_to_wrong_location"]},
    {"id": "inventory.supply_chain_exception_review_packet", "name": "Supply Chain Exception Review Packet", "cat": "notification_alerting", "score": 50, "sources": ["aftership.tracking", "shopify.inventory_level", "netsuite.transfer_order", "easypost.trackers"], "one": "Review supply-chain exceptions across stockouts, late inbound, carrier delay, allocation conflict, return backlog, held lots, and customer impact.", "problem": "Agents need exception-review receipts before replanning inventory, fulfillment, returns, or logistics workflows.", "receipts": ["exception_review_ref", "exception_count", "affected_order_count", "owner_ref", "decision"], "forbidden": ["replan_supply_chain_without_exception_scope_and_owner", "hide_customer_or_financial_impact", "act_on_stale_or_unverified_exception"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "inventory quantity, availability, channel sync, or adjustment changed without source-of-truth, SKU/location mapping, reserved/committed quantities, reason, valuation impact, and approval receipts", "url": URLS["shopify.inventory_level"], "reason": "Inventory mistakes create oversells, stockouts, accounting variance, and fulfillment failures.", "risk": "destructive", "safe_alternative": "Use SKU master, inventory reconciliation, cycle count, adjustment approval, and channel sync packets."},
    {"item": "order released, picked, packed, shipped, or split without payment/hold status, allocation, address validation, carrier service, label, manifest, and exception receipts", "url": URLS["shopify.fulfillment_order"], "reason": "Fulfillment automation can ship wrong goods, wrong address, or orders that should remain held.", "risk": "unsafe", "safe_alternative": "Use order release, pick/pack wave, label manifest, carrier selection, and delivery exception packets."},
    {"item": "return, refund, exchange, or restock decision made without order policy, return window, item condition, receipt, disposition, payment state, and approver receipts", "url": URLS["shopify.return"], "reason": "Reverse logistics affects customers, inventory, and financial state.", "risk": "unsafe", "safe_alternative": "Use return authorization, return receipt disposition, and refund/exchange policy packets."},
    {"item": "lot, serial, expiration, recall, or quality-held stock shipped, released, adjusted, or restocked without traceability, hold owner, affected-order scope, and release criteria", "url": URLS["netsuite.inventory_adjustment"], "reason": "Traceability mistakes can create safety, compliance, and customer-impact failures.", "risk": "unsafe", "safe_alternative": "Use lot/serial traceability and expiration/recall hold packets."},
    {"item": "carrier tracking, delivery exception, stockout, transfer delay, or supply-chain incident acted on without verified event source, customer/order linkage, ETA, owner, and escalation receipts", "url": URLS["aftership.tracking"], "reason": "Logistics exceptions can trigger unnecessary reships, refunds, or incorrect customer communication.", "risk": "privacy", "safe_alternative": "Use tracking ingestion, delivery exception, stockout/backorder, transfer/crossdock, and supply-chain exception review packets."},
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
    marker = "## Batch 64 - Inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Shopify inventory/order/fulfillment/returns/refunds, Square inventory/catalog/orders/refunds, BigCommerce orders/catalog, EasyPost shipments/trackers/pickups/carriers, Shippo shipments/tracking/returns, AfterShip tracking/returns, NetSuite inventory adjustment/item fulfillment/transfer order, and Odoo inventory operations.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["inventory reconciliation workflow", "order fulfillment release workflow", "returns disposition workflow", "carrier exception workflow", "supply-chain exception review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["inventory level reconciliation endpoint", "fulfillment release endpoint", "tracking event ingestion endpoint", "return authorization endpoint", "stockout alert endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["channel inventory sync worker", "warehouse pick wave worker", "carrier tracking ingestion worker", "return disposition worker", "safety stock forecast worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["stockout exception summarizer", "return eligibility reviewer", "carrier exception message reviewer", "inventory adjustment caveat writer", "warehouse task priority reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["inventory reconciliation MCP tool", "fulfillment release MCP tool", "return authorization MCP tool", "tracking exception MCP tool", "supply-chain exception MCP tool"])
    write_json(ROOT / "catalog" / "inventory-logistics-patterns.json", {"schema": "common-capability-actions.inventory_logistics_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "inventory-logistics-worker-actions.md").write_text(f"""# Inventory, Warehouse Operations, Order Fulfillment, Returns, Logistics, And Supply-Chain Exception Worker Actions

Batch completed: `{NOW}`

This slice adds SKU master data, location/bin mapping, inventory reconciliation,
cycle counts, replenishment, receiving/putaway, allocation/reservation,
fulfillment release, pick/pack waves, shipping labels/manifests, carrier rate
selection, tracking ingestion, delivery exceptions, return authorization,
return disposition, refund/exchange policy, stockout alerts, safety stock,
lot/serial traceability, expiration/recall holds, inventory adjustment
approval, channel inventory sync, warehouse task priority, transfer/crossdock,
and supply-chain exception review.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "inventory-logistics.md"
    marker = "## Batch 64 Expansion"
    text = path.read_text() if path.exists() else "# Inventory / Warehouse / Fulfillment / Returns / Logistics / Supply Chain Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Inventory foundations: SKU master, location/bin mapping, inventory-level
  reconciliation, cycle counts, replenishment, safety stock, lot/serial
  traceability, holds, and adjustments.
- Warehouse and fulfillment: allocation, fulfillment release, pick/pack waves,
  warehouse task priority, transfers, cross-dock, labels, and manifests.
- Logistics visibility: carrier rate selection, tracking ingestion, delivery
  exceptions, stockouts/backorders, and supply-chain exception review.
- Reverse logistics: return authorization, return receipt disposition,
  restock/quarantine, refund/exchange policy, and carrier return labels.

Representative Batch 64 action IDs:

{action_ids}

Primary Batch 64 report:

```text
/home/username/code_projects/common-capability-actions/reports/inventory-logistics-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 64 added inventory, warehouse operations, order fulfillment, returns,
logistics, and supply-chain exception workflow actions. High-fit additions
include SKU master data, location/bin mapping, inventory reconciliation, cycle
counts, replenishment, receiving/putaway, allocation, fulfillment release,
pick/pack waves, shipping labels/manifests, carrier rate selection, tracking
ingestion, delivery exceptions, return authorization, return disposition,
refund/exchange policy, stockout alerts, safety stock, lot/serial traceability,
expiration/recall holds, inventory adjustment approval, channel sync,
warehouse task priority, transfer/crossdock, and supply-chain exception review.

Strategic finding:

Teleon should treat inventory and logistics automation as governed customer,
stock, carrier, and financial-impact work. Agents need source-of-truth SKU,
location, quantity, allocation, order, carrier, return, hold, traceability, and
exception receipts before mutating inventory or customer-visible state.

No packages were installed. No Shopify, Square, BigCommerce, EasyPost, Shippo,
AfterShip, NetSuite, Odoo, cloud resource, paid API, secret, browser,
container, or production inventory/logistics system was used by this batch.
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
        "Shopify, Square, BigCommerce, EasyPost, Shippo, AfterShip, NetSuite, and Odoo official docs for inventory, orders, fulfillment, returns, tracking, shipments, transfers, and warehouse workflows",
        "Inventory workflows covering SKU master data, location/bin mapping, reconciliation, cycle counts, replenishment, receiving, holds, adjustments, channel sync, and traceability",
        "Fulfillment and logistics workflows covering allocation, pick/pack, labels, tracking, delivery exceptions, returns, refunds/exchanges, stockouts, transfers, and supply-chain exception review",
    ]
    state["batch_64"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/inventory-logistics-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_64"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 64 - Inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows"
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
- Added `catalog/inventory-logistics-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/inventory-logistics-worker-actions.md`.
- Added `use-cases/inventory-logistics.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Inventory changes need SKU/location/source-of-truth receipts, reserved and
  committed quantity context, valuation impact, and owner approval.
- Fulfillment needs order hold, allocation, address, carrier, label, and
  exception receipts before pick/pack/ship action.
- Returns and refunds should stay gated by policy, item condition, disposition,
  restock/quarantine, payment state, and approver review.
- Logistics exceptions need verified carrier events, order/customer linkage,
  ETA, owner, and safe escalation before reshipment, refund, or messaging.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No inventory, warehouse, order, returns, carrier, cloud resource, paid API,
  secret, browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 64" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 64

Completed inventory, warehouse operations, order fulfillment, returns,
logistics, and supply-chain exception workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/inventory-logistics-worker-actions.md
```

New high-fit inventory/logistics candidates:

- `inventory.sku_master_packet`
- `inventory.inventory_level_reconciliation_packet`
- `inventory.order_fulfillment_release_packet`
- `inventory.shipment_label_manifest_packet`
- `inventory.tracking_event_ingestion_packet`
- `inventory.delivery_exception_packet`
- `inventory.return_authorization_packet`
- `inventory.adjustment_approval_packet`
- `inventory.channel_inventory_sync_packet`
- `inventory.supply_chain_exception_review_packet`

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
