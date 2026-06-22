# Micro-Retail, Kiosks, Vending, Pop-Ups, Farmers Markets, And Temporary Commerce Worker Actions

Batch 93 completed: `2026-06-10T07:41:15Z`

This slice adds micro-retail permit/location, POS tax closeout, SKU inventory
restock, price/fee disclosure, cash drawer variance, kiosk accessibility and
privacy, kiosk device health, kiosk offline-order reconciliation, vending
calorie/allergen labels, vending temperature and food safety, vending refunds,
vending restock/spoilage, vending recall lockout, pop-up permit/site plan,
temporary food booth sanitation, pop-up power/fire/weather, pop-up tax
reporting, farmers market vendor/stall assignment, SNAP/EBT authorization,
produce origin/price labeling, food sample/allergen review, organic claim
review, temporary event settlement, multivendor refund/dispute, and end-of-event
cleanup receipts.

## Sources

- USDA FNS SNAP Retailer: https://www.fns.usda.gov/snap/retailer
- USDA FNS SNAP Farmers Markets: https://www.fns.usda.gov/snap/retailer/farmers-markets
- USDA AMS Farmers Market Promotion Program: https://www.ams.usda.gov/services/grants/fmpp
- eCFR SNAP Retailer Participation Rules: https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-C/part-278
- IRS Publication 583: https://www.irs.gov/publications/p583
- IRS Form 1099-K: https://www.irs.gov/businesses/understanding-your-form-1099-k
- FDA Vending Machine Labeling Requirements: https://www.fda.gov/food/food-labeling-nutrition/vending-machine-labeling-requirements
- OSHA Heat: https://www.osha.gov/heat
- OSHA Emergency Preparedness and Response: https://www.osha.gov/emergency-preparedness
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- FDA Food Labeling and Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA FSMA Produce Safety Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- FDA Recalls, Market Withdrawals, and Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- USDA AMS Market News: https://www.ams.usda.gov/market-news
- USDA National Organic Program: https://www.ams.usda.gov/about-ams/programs-offices/national-organic-program
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- Stripe Terminal: https://docs.stripe.com/terminal
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Connect: https://docs.stripe.com/connect
- Stripe Tax: https://docs.stripe.com/tax
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## New Actions

- `microretail.permit_license_location_packet` (49/50): Prepare micro-retail location packets with permit/license source, business record caveat, accessibility note, location scope, and receipt.
- `microretail.pos_tax_receipt_closeout_packet` (50/50): Close POS shifts with order totals, tax/fee lines, payment channel, receipt archive, 1099-K caveat, and reviewer receipt.
- `microretail.inventory_sku_restock_packet` (49/50): Track micro-retail SKU inventory with catalog item, stock movement, restock threshold, shrinkage caveat, and chain-of-custody receipt.
- `microretail.price_display_fee_disclosure_packet` (49/50): Verify price displays with catalog price, advertised claim, surcharge/fee disclosure, customer-facing text, and approval receipt.
- `microretail.cash_drawer_shift_variance_packet` (48/50): Reconcile cash drawers with shift owner, order totals, cash count, variance reason, card-data boundary, and receipt.
- `kiosk.self_service_accessibility_privacy_packet` (50/50): Review kiosk flows for accessibility, public-accommodation caveat, screen privacy, data collection scope, and receipt.
- `kiosk.device_health_remote_restock_packet` (48/50): Monitor kiosk device health with payment terminal status, inventory/restock signal, offline risk, card-data boundary, and operations receipt.
- `kiosk.outage_offline_order_reconciliation_packet` (49/50): Reconcile kiosk outages with offline orders, payment-capture status, customer privacy scope, retry queue, and reviewer receipt.
- `vending.machine_label_calorie_allergen_packet` (49/50): Review vending product labels with calorie/allergen/nutrition source, item slot, display status, and approval receipt.
- `vending.temperature_food_safety_packet` (50/50): Track vending temperature and food-safety exceptions with product type, hold-time caveat, sensor reading, lockout decision, and receipt.
- `vending.cashless_payment_refund_packet` (49/50): Handle vending cashless payment issues with transaction, vend status, refund/dispute path, card-data boundary, and receipt.
- `vending.restock_route_spoilage_packet` (49/50): Plan vending restock routes with SKU demand, route stops, food spoilage caveat, expiration/rotation status, and receipt.
- `vending.product_recall_lockout_packet` (50/50): Block recalled vending products with SKU match, affected slots, lockout/removal instruction, inventory adjustment, and receipt.
- `popup.event_permit_site_plan_packet` (49/50): Prepare pop-up site packets with event permit source, booth location, egress/fire caveat, emergency plan, and approval receipt.
- `popup.temporary_food_booth_sanitation_packet` (50/50): Review temporary food booths with menu items, handwashing/sanitation caveat, temperature control, permit source, and receipt.
- `popup.power_cord_fire_weather_packet` (49/50): Screen pop-up setup for power cords, heat/weather exposure, fire/egress caveats, emergency contact, and receipt.
- `popup.sales_tax_receipt_reporting_packet` (49/50): Close pop-up sales reports with orders, tax lines, payment channels, 1099-K caveat, receipt archive, and reviewer receipt.
- `farmersmarket.vendor_application_stall_assignment_packet` (48/50): Assign farmers market stalls with vendor application, product category, permit caveat, stall map/route, and receipt.
- `farmersmarket.snap_ebt_authorization_packet` (50/50): Prepare SNAP/EBT farmers market packets with retailer authorization source, eligible items caveat, device/token handling, and receipt.
- `farmersmarket.produce_label_origin_price_packet` (49/50): Review produce labels with origin, variety, unit price, food-safety caveat, market price source, and receipt.
- `farmersmarket.food_sample_allergen_packet` (50/50): Review market samples with ingredient/allergen caveat, serving method, temperature/sanitation status, and customer-facing notice receipt.
- `farmersmarket.organic_claim_receipt_packet` (49/50): Validate organic or local product claims with source caveat, catalog item, signage text, claim owner, and receipt.
- `temporarycommerce.event_settlement_revenue_share_packet` (50/50): Settle temporary multivendor events with seller IDs, gross sales, revenue share, fees, payout status, tax caveat, and receipt.
- `temporarycommerce.multivendor_refund_dispute_packet` (49/50): Resolve temporary commerce refunds and disputes with order, seller, buyer, event, evidence, refund path, and receipt.
- `temporarycommerce.end_of_event_cleanup_waste_packet` (48/50): Close temporary events with leftover food, sanitation, waste/removal, booth takedown, safety exception, and receipt.

## Highest-Fit Candidates

- `farmersmarket.food_sample_allergen_packet` - Farmers Market Food Sample Allergen Packet
- `farmersmarket.snap_ebt_authorization_packet` - Farmers Market SNAP EBT Authorization Packet
- `kiosk.self_service_accessibility_privacy_packet` - Kiosk Self-Service Accessibility Privacy Packet
- `microretail.pos_tax_receipt_closeout_packet` - Micro-Retail POS Tax Receipt Closeout Packet
- `popup.temporary_food_booth_sanitation_packet` - Pop-Up Temporary Food Booth Sanitation Packet
- `temporarycommerce.event_settlement_revenue_share_packet` - Temporary Commerce Event Settlement Revenue Share Packet
- `vending.product_recall_lockout_packet` - Vending Product Recall Lockout Packet
- `vending.temperature_food_safety_packet` - Vending Temperature Food Safety Packet
- `farmersmarket.organic_claim_receipt_packet` - Farmers Market Organic Claim Receipt Packet
- `farmersmarket.produce_label_origin_price_packet` - Farmers Market Produce Label Origin Price Packet
- `kiosk.outage_offline_order_reconciliation_packet` - Kiosk Outage Offline Order Reconciliation Packet
- `microretail.inventory_sku_restock_packet` - Micro-Retail Inventory SKU Restock Packet

## Teleon Takeaways

- Micro-retail workflows need permit, location, price/fee, POS, cash drawer,
  sales tax, payment, inventory, and receipt archives.
- Kiosk and vending workflows need accessibility, privacy, device-health,
  offline-order, label, allergen, temperature, recall, refund, and restock
  receipts.
- Pop-up and temporary food workflows need event permit, site plan, sanitation,
  power/fire/weather, heat, emergency, tax reporting, and cleanup receipts.
- Farmers market and temporary multivendor workflows need vendor application,
  stall assignment, SNAP/EBT authorization, eligible item, produce origin,
  sample/allergen, organic claim, settlement, payout, and dispute receipts.

## Honest Gaps

- No package was installed and no USDA, FDA, IRS, eCFR, FTC, SBA, OSHA, ADA,
  Access Board, NFPA, CDC, Stripe, Square, Twilio, Google Routes, NIST, GS1,
  PCI, cloud resource, paid API, secret, browser, container, POS, kiosk,
  vending machine, farmers market system, SNAP/EBT system, food booth system,
  payment processor, route system, or production temporary-commerce system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any permit, food-safety, SNAP/EBT,
  payment, tax, route, kiosk, vending, farmers market, or temporary commerce
  integration is configured or healthy.
