# Inventory / Warehouse / Fulfillment / Returns / Logistics / Supply Chain Use Cases

## Batch 64 Expansion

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

- `inventory.sku_master_packet`
- `inventory.location_bin_mapping_packet`
- `inventory.inventory_level_reconciliation_packet`
- `inventory.cycle_count_variance_packet`
- `inventory.reorder_replenishment_packet`
- `inventory.purchase_receipt_putaway_packet`
- `inventory.allocation_reservation_packet`
- `inventory.order_fulfillment_release_packet`
- `inventory.pick_pack_wave_packet`
- `inventory.shipment_label_manifest_packet`
- `inventory.carrier_rate_service_selection_packet`
- `inventory.tracking_event_ingestion_packet`
- `inventory.delivery_exception_packet`
- `inventory.return_authorization_packet`
- `inventory.return_receipt_disposition_packet`
- `inventory.refund_exchange_policy_packet`
- `inventory.stockout_backorder_alert_packet`
- `inventory.safety_stock_forecast_packet`
- `inventory.lot_serial_traceability_packet`
- `inventory.expiration_recall_hold_packet`
- `inventory.adjustment_approval_packet`
- `inventory.channel_inventory_sync_packet`
- `inventory.warehouse_task_priority_packet`
- `inventory.transfer_crossdock_packet`
- `inventory.supply_chain_exception_review_packet`

Primary Batch 64 report:

```text
/home/username/code_projects/common-capability-actions/reports/inventory-logistics-worker-actions.md
```
