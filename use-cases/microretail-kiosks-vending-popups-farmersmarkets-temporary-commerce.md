# Micro-Retail / Kiosks / Vending / Pop-Ups / Farmers Markets / Temporary Commerce Use Cases

## Batch 93 Expansion

High-fit CapabilityAction families:

- Micro-retail: permits, location, POS closeout, tax caveats, SKU restock,
  price/fee disclosure, and cash drawer variance.
- Kiosks and vending: accessibility, privacy, device health, offline order
  replay, label/allergen review, food temperature, cashless refunds, restock
  routes, spoilage, and recall lockout.
- Pop-ups and temporary food booths: event permits, site plans, sanitation,
  power/fire/weather/heat safety, emergency plans, tax reporting, and cleanup.
- Farmers markets and temporary commerce: stall assignment, SNAP/EBT
  authorization, produce origin/price labeling, food sample/allergen review,
  organic claims, event settlement, payouts, refunds, and disputes.

Representative Batch 93 action IDs:

- `microretail.permit_license_location_packet`
- `microretail.pos_tax_receipt_closeout_packet`
- `microretail.inventory_sku_restock_packet`
- `microretail.price_display_fee_disclosure_packet`
- `microretail.cash_drawer_shift_variance_packet`
- `kiosk.self_service_accessibility_privacy_packet`
- `kiosk.device_health_remote_restock_packet`
- `kiosk.outage_offline_order_reconciliation_packet`
- `vending.machine_label_calorie_allergen_packet`
- `vending.temperature_food_safety_packet`
- `vending.cashless_payment_refund_packet`
- `vending.restock_route_spoilage_packet`
- `vending.product_recall_lockout_packet`
- `popup.event_permit_site_plan_packet`
- `popup.temporary_food_booth_sanitation_packet`
- `popup.power_cord_fire_weather_packet`
- `popup.sales_tax_receipt_reporting_packet`
- `farmersmarket.vendor_application_stall_assignment_packet`
- `farmersmarket.snap_ebt_authorization_packet`
- `farmersmarket.produce_label_origin_price_packet`
- `farmersmarket.food_sample_allergen_packet`
- `farmersmarket.organic_claim_receipt_packet`
- `temporarycommerce.event_settlement_revenue_share_packet`
- `temporarycommerce.multivendor_refund_dispute_packet`
- `temporarycommerce.end_of_event_cleanup_waste_packet`

Primary Batch 93 report:

```text
/home/username/code_projects/common-capability-actions/reports/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md
```
