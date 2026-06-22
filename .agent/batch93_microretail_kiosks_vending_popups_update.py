#!/usr/bin/env python3
"""Append Batch 93 micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 93
SLICE = "micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows"
NEXT_SLICE = "creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows"

SCORE_FIELDS = [
    "frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability",
    "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("usda.snap_retailer", "USDA FNS SNAP Retailer", "https://www.fns.usda.gov/snap/retailer", "USDA Food and Nutrition Service", "Official USDA FNS context for SNAP retailer authorization and retailer participation."),
    ("usda.snap_farmers_markets", "USDA FNS SNAP Farmers Markets", "https://www.fns.usda.gov/snap/retailer/farmers-markets", "USDA Food and Nutrition Service", "Official USDA FNS context for SNAP authorization at farmers markets."),
    ("usda.ams_fmpp", "USDA AMS Farmers Market Promotion Program", "https://www.ams.usda.gov/services/grants/fmpp", "USDA Agricultural Marketing Service", "Official USDA AMS context for farmers market and local food promotion."),
    ("ecfr.snap_retailer_part_278", "eCFR SNAP Retailer Participation Rules", "https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-C/part-278", "eCFR", "Official eCFR context for SNAP retailer participation requirements."),
    ("irs.publication_583", "IRS Publication 583", "https://www.irs.gov/publications/p583", "IRS", "Official IRS context for starting a business and keeping records."),
    ("irs.form_1099_k", "IRS Form 1099-K", "https://www.irs.gov/businesses/understanding-your-form-1099-k", "IRS", "Official IRS context for payment card and third-party network transaction reporting."),
    ("fda.vending_machine_labeling", "FDA Vending Machine Labeling Requirements", "https://www.fda.gov/food/food-labeling-nutrition/vending-machine-labeling-requirements", "FDA", "Official FDA context for vending machine labeling requirements."),
    ("osha.heat", "OSHA Heat", "https://www.osha.gov/heat", "OSHA", "Official OSHA context for heat hazards relevant to outdoor temporary commerce."),
    ("osha.emergency_preparedness", "OSHA Emergency Preparedness and Response", "https://www.osha.gov/emergency-preparedness", "OSHA", "Official OSHA context for emergency preparedness and response planning."),
    ("sba.licenses_permits", "SBA Apply for Licenses and Permits", "https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits", "U.S. Small Business Administration", "Official SBA context for business licenses and permits."),
    ("fda.food_code_2022", "FDA Food Code 2022", "https://www.fda.gov/food/fda-food-code/food-code-2022", "FDA", "Official FDA Food Code context for retail food protection."),
    ("fda.food_allergens", "FDA Food Allergies", "https://www.fda.gov/food/food-labeling-nutrition/food-allergies", "FDA", "Official FDA context for food allergens."),
    ("fda.food_labeling_nutrition", "FDA Food Labeling and Nutrition", "https://www.fda.gov/food/food-labeling-nutrition", "FDA", "Official FDA context for food labeling and nutrition."),
    ("fda.retail_food_protection", "FDA Retail Food Protection", "https://www.fda.gov/food/retail-food-protection", "FDA", "Official FDA context for retail food protection programs."),
    ("fda.fsma_produce_safety", "FDA FSMA Produce Safety Rule", "https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety", "FDA", "Official FDA context for produce safety."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, and Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recalls and safety alerts."),
    ("usda.ams_market_news", "USDA AMS Market News", "https://www.ams.usda.gov/market-news", "USDA Agricultural Marketing Service", "Official USDA AMS context for commodity market news and price data."),
    ("usda.ams_organic_program", "USDA National Organic Program", "https://www.ams.usda.gov/about-ams/programs-offices/national-organic-program", "USDA Agricultural Marketing Service", "Official USDA AMS context for organic claims."),
    ("cdc.food_safety", "CDC Food Safety", "https://www.cdc.gov/food-safety/index.html", "CDC", "Official CDC context for food-safety caveats."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising and marketing claims."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations and commercial facilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("nfpa.life_safety_code", "NFPA 101 Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101", "NFPA", "Primary NFPA context for life-safety code requirements and occupancy safety."),
    ("stripe.terminal", "Stripe Terminal", "https://docs.stripe.com/terminal", "Stripe", "Official Stripe context for in-person payments with Terminal."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("stripe.disputes", "Stripe Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for payment disputes."),
    ("stripe.connect", "Stripe Connect", "https://docs.stripe.com/connect", "Stripe", "Official Stripe context for multi-party marketplace payments."),
    ("stripe.tax", "Stripe Tax", "https://docs.stripe.com/tax", "Stripe", "Official Stripe context for sales tax calculation and reporting support."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for item catalogs and product data."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/reference/square/inventory-api", "Square", "Official Square API context for inventory counts, changes, and inventory state."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for disputes and dispute evidence workflows."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and stop planning."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("gs1.epcis", "GS1 EPCIS and CBV", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 context for event-based visibility, chain-of-custody, and item lifecycle data."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_microretail_kiosk_vending_popup_market_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_microretail_kiosk_vending_popup_market_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "vendor_location_item_device_payment_food_or_event_scope_recorded",
            "permit_accessibility_food_safety_payment_tax_privacy_or_weather_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + vendor_event_location_device_stall_order_or_item_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_microretail_kiosk_vending_popup_market_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_microretail_kiosk_vending_popup_market_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_microretail_kiosk_vending_popup_market_action_without_vendor_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_payment_location_device_health_tax_snap_or_food_safety_data_without_authorized_recipient_review",
                "treat_unreviewed_microretail_kiosk_vending_popup_market_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "vendor_event_location_device_stall_order_or_item_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "microretail.permit_license_location_packet", "name": "Micro-Retail Permit License Location Packet", "cat": "legal_ops", "score": 49, "sources": ["sba.licenses_permits", "irs.publication_583", "ada.title_iii"], "one": "Prepare micro-retail location packets with permit/license source, business record caveat, accessibility note, location scope, and receipt.", "problem": "Agents need permit, business-record, and public-accommodation receipts before opening or moving micro-retail operations.", "receipts": ["vendor_ref", "location_ref", "permit_status", "accessibility_caveat", "decision"]},
    {"id": "microretail.pos_tax_receipt_closeout_packet", "name": "Micro-Retail POS Tax Receipt Closeout Packet", "cat": "finance_accounting", "score": 50, "sources": ["irs.publication_583", "irs.form_1099_k", "square.orders", "stripe.terminal"], "one": "Close POS shifts with order totals, tax/fee lines, payment channel, receipt archive, 1099-K caveat, and reviewer receipt.", "problem": "Agents need daily closeout receipts before reporting sales, reconciling payments, or summarizing micro-retail revenue.", "receipts": ["vendor_ref", "shift_ref", "order_total_status", "tax_reporting_caveat", "decision"]},
    {"id": "microretail.inventory_sku_restock_packet", "name": "Micro-Retail Inventory SKU Restock Packet", "cat": "data_validation", "score": 49, "sources": ["square.inventory", "square.catalog", "gs1.epcis"], "one": "Track micro-retail SKU inventory with catalog item, stock movement, restock threshold, shrinkage caveat, and chain-of-custody receipt.", "problem": "Agents need SKU and inventory receipts before reordering, transferring, or reporting micro-retail stock.", "receipts": ["vendor_ref", "sku_ref", "inventory_delta_status", "restock_status", "decision"]},
    {"id": "microretail.price_display_fee_disclosure_packet", "name": "Micro-Retail Price Display Fee Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.advertising_marketing_internet", "ftc.junk_fees_rule", "square.catalog"], "one": "Verify price displays with catalog price, advertised claim, surcharge/fee disclosure, customer-facing text, and approval receipt.", "problem": "Agents need price and fee receipts before publishing shelf tags, kiosk screens, pop-up menus, or social sales offers.", "receipts": ["item_ref", "price_ref", "fee_disclosure_status", "claim_review_status", "decision"]},
    {"id": "microretail.cash_drawer_shift_variance_packet", "name": "Micro-Retail Cash Drawer Shift Variance Packet", "cat": "finance_accounting", "score": 48, "sources": ["irs.publication_583", "pci.dss_standards", "square.orders"], "one": "Reconcile cash drawers with shift owner, order totals, cash count, variance reason, card-data boundary, and receipt.", "problem": "Agents need variance and payment-boundary receipts before accepting cash discrepancies or escalating shift reviews.", "receipts": ["vendor_ref", "shift_ref", "cash_count_status", "variance_reason", "decision"]},
    {"id": "kiosk.self_service_accessibility_privacy_packet", "name": "Kiosk Self-Service Accessibility Privacy Packet", "cat": "security_compliance", "score": 50, "sources": ["ada.title_iii", "access_board.ada_standards", "nist.privacy_framework"], "one": "Review kiosk flows for accessibility, public-accommodation caveat, screen privacy, data collection scope, and receipt.", "problem": "Agents need accessibility and privacy receipts before activating self-service kiosks in public or commercial facilities.", "receipts": ["kiosk_ref", "location_ref", "accessibility_status", "privacy_scope", "decision"]},
    {"id": "kiosk.device_health_remote_restock_packet", "name": "Kiosk Device Health Remote Restock Packet", "cat": "devops_sre", "score": 48, "sources": ["square.inventory", "stripe.terminal", "pci.dss_standards"], "one": "Monitor kiosk device health with payment terminal status, inventory/restock signal, offline risk, card-data boundary, and operations receipt.", "problem": "Agents need device-health receipts before dispatching restock crews or marking self-service kiosks healthy.", "receipts": ["kiosk_ref", "terminal_ref", "inventory_status", "payment_boundary_status", "decision"]},
    {"id": "kiosk.outage_offline_order_reconciliation_packet", "name": "Kiosk Outage Offline Order Reconciliation Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["stripe.terminal", "square.orders", "nist.privacy_framework"], "one": "Reconcile kiosk outages with offline orders, payment-capture status, customer privacy scope, retry queue, and reviewer receipt.", "problem": "Agents need outage and payment-capture receipts before replaying kiosk orders or contacting customers.", "receipts": ["kiosk_ref", "outage_ref", "offline_order_status", "privacy_scope", "decision"]},
    {"id": "vending.machine_label_calorie_allergen_packet", "name": "Vending Machine Label Calorie Allergen Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.vending_machine_labeling", "fda.food_allergens", "fda.food_labeling_nutrition"], "one": "Review vending product labels with calorie/allergen/nutrition source, item slot, display status, and approval receipt.", "problem": "Agents need vending label receipts before changing product planograms or machine screens.", "receipts": ["machine_ref", "sku_ref", "label_status", "allergen_caveat", "decision"]},
    {"id": "vending.temperature_food_safety_packet", "name": "Vending Temperature Food Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.food_code_2022", "fda.retail_food_protection", "cdc.food_safety"], "one": "Track vending temperature and food-safety exceptions with product type, hold-time caveat, sensor reading, lockout decision, and receipt.", "problem": "Agents need temperature and food-safety receipts before selling refrigerated, frozen, or time-sensitive vending items.", "receipts": ["machine_ref", "sensor_ref", "temperature_status", "food_safety_decision", "decision"]},
    {"id": "vending.cashless_payment_refund_packet", "name": "Vending Cashless Payment Refund Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.refunds", "square.disputes_api", "pci.dss_standards"], "one": "Handle vending cashless payment issues with transaction, vend status, refund/dispute path, card-data boundary, and receipt.", "problem": "Agents need payment and dispute receipts before refunding failed vends or responding to card disputes.", "receipts": ["machine_ref", "transaction_ref", "vend_status", "refund_or_dispute_status", "decision"]},
    {"id": "vending.restock_route_spoilage_packet", "name": "Vending Restock Route Spoilage Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "fda.food_code_2022", "square.inventory"], "one": "Plan vending restock routes with SKU demand, route stops, food spoilage caveat, expiration/rotation status, and receipt.", "problem": "Agents need route and spoilage receipts before dispatching restock workers or updating vending inventory.", "receipts": ["route_ref", "machine_ref", "sku_rotation_status", "spoilage_caveat", "decision"]},
    {"id": "vending.product_recall_lockout_packet", "name": "Vending Product Recall Lockout Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.recalls_market_withdrawals_safety_alerts", "square.catalog", "square.inventory"], "one": "Block recalled vending products with SKU match, affected slots, lockout/removal instruction, inventory adjustment, and receipt.", "problem": "Agents need recall and lockout receipts before selling or restocking potentially affected vending products.", "receipts": ["machine_ref", "sku_ref", "recall_match_status", "lockout_status", "decision"]},
    {"id": "popup.event_permit_site_plan_packet", "name": "Pop-Up Event Permit Site Plan Packet", "cat": "legal_ops", "score": 49, "sources": ["sba.licenses_permits", "nfpa.life_safety_code", "osha.emergency_preparedness"], "one": "Prepare pop-up site packets with event permit source, booth location, egress/fire caveat, emergency plan, and approval receipt.", "problem": "Agents need site, permit, and emergency receipts before opening temporary commerce booths or pop-up shops.", "receipts": ["event_ref", "vendor_ref", "site_plan_status", "emergency_plan_status", "decision"]},
    {"id": "popup.temporary_food_booth_sanitation_packet", "name": "Pop-Up Temporary Food Booth Sanitation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.food_code_2022", "fda.retail_food_protection", "cdc.food_safety"], "one": "Review temporary food booths with menu items, handwashing/sanitation caveat, temperature control, permit source, and receipt.", "problem": "Agents need sanitation and food-safety receipts before selling sampled, prepared, refrigerated, or ready-to-eat foods at pop-ups.", "receipts": ["event_ref", "vendor_ref", "menu_ref", "sanitation_status", "decision"]},
    {"id": "popup.power_cord_fire_weather_packet", "name": "Pop-Up Power Cord Fire Weather Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.emergency_preparedness", "osha.heat", "nfpa.life_safety_code"], "one": "Screen pop-up setup for power cords, heat/weather exposure, fire/egress caveats, emergency contact, and receipt.", "problem": "Agents need temporary-site safety receipts before approving outdoor booths, extension cords, tents, heaters, or weather-sensitive setups.", "receipts": ["event_ref", "booth_ref", "power_status", "weather_heat_status", "decision"]},
    {"id": "popup.sales_tax_receipt_reporting_packet", "name": "Pop-Up Sales Tax Receipt Reporting Packet", "cat": "finance_accounting", "score": 49, "sources": ["irs.publication_583", "irs.form_1099_k", "square.orders", "stripe.tax"], "one": "Close pop-up sales reports with orders, tax lines, payment channels, 1099-K caveat, receipt archive, and reviewer receipt.", "problem": "Agents need tax and payment receipts before summarizing temporary commerce revenue or preparing marketplace payouts.", "receipts": ["event_ref", "vendor_ref", "order_total_status", "tax_caveat", "decision"]},
    {"id": "farmersmarket.vendor_application_stall_assignment_packet", "name": "Farmers Market Vendor Application Stall Assignment Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["usda.ams_fmpp", "sba.licenses_permits", "google.maps_routes"], "one": "Assign farmers market stalls with vendor application, product category, permit caveat, stall map/route, and receipt.", "problem": "Agents need vendor and stall receipts before confirming farmers market participation or site logistics.", "receipts": ["market_ref", "vendor_ref", "stall_ref", "permit_caveat", "decision"]},
    {"id": "farmersmarket.snap_ebt_authorization_packet", "name": "Farmers Market SNAP EBT Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["usda.snap_retailer", "usda.snap_farmers_markets", "ecfr.snap_retailer_part_278"], "one": "Prepare SNAP/EBT farmers market packets with retailer authorization source, eligible items caveat, device/token handling, and receipt.", "problem": "Agents need SNAP authorization and eligible-item receipts before enabling EBT acceptance at markets.", "receipts": ["market_ref", "vendor_ref", "snap_authorization_status", "eligible_item_caveat", "decision"]},
    {"id": "farmersmarket.produce_label_origin_price_packet", "name": "Farmers Market Produce Label Origin Price Packet", "cat": "data_validation", "score": 49, "sources": ["fda.fsma_produce_safety", "usda.ams_market_news", "ftc.advertising_marketing_internet"], "one": "Review produce labels with origin, variety, unit price, food-safety caveat, market price source, and receipt.", "problem": "Agents need produce origin and price receipts before creating stall signage, labels, or product pages.", "receipts": ["market_ref", "vendor_ref", "produce_item_ref", "price_label_status", "decision"]},
    {"id": "farmersmarket.food_sample_allergen_packet", "name": "Farmers Market Food Sample Allergen Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.food_code_2022", "fda.food_allergens", "cdc.food_safety"], "one": "Review market samples with ingredient/allergen caveat, serving method, temperature/sanitation status, and customer-facing notice receipt.", "problem": "Agents need sampling and allergen receipts before approving tastings or prepared-food demos.", "receipts": ["market_ref", "vendor_ref", "sample_ref", "allergen_status", "decision"]},
    {"id": "farmersmarket.organic_claim_receipt_packet", "name": "Farmers Market Organic Claim Receipt Packet", "cat": "legal_ops", "score": 49, "sources": ["usda.ams_organic_program", "ftc.advertising_marketing_internet", "square.catalog"], "one": "Validate organic or local product claims with source caveat, catalog item, signage text, claim owner, and receipt.", "problem": "Agents need claim receipts before publishing organic, local, farm-grown, or sustainability claims at markets.", "receipts": ["market_ref", "vendor_ref", "item_ref", "claim_review_status", "decision"]},
    {"id": "temporarycommerce.event_settlement_revenue_share_packet", "name": "Temporary Commerce Event Settlement Revenue Share Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.connect", "square.orders", "irs.form_1099_k"], "one": "Settle temporary multivendor events with seller IDs, gross sales, revenue share, fees, payout status, tax caveat, and receipt.", "problem": "Agents need settlement and tax-reporting receipts before paying vendors or closing event books.", "receipts": ["event_ref", "vendor_ref", "gross_sales_status", "payout_status", "decision"]},
    {"id": "temporarycommerce.multivendor_refund_dispute_packet", "name": "Temporary Commerce Multivendor Refund Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.disputes", "stripe.refunds", "square.disputes_api"], "one": "Resolve temporary commerce refunds and disputes with order, seller, buyer, event, evidence, refund path, and receipt.", "problem": "Agents need buyer/seller/event receipts before refunding, allocating liability, or responding to disputes.", "receipts": ["event_ref", "vendor_ref", "order_ref", "refund_or_dispute_status", "decision"]},
    {"id": "temporarycommerce.end_of_event_cleanup_waste_packet", "name": "Temporary Commerce End Of Event Cleanup Waste Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fda.food_code_2022", "cdc.food_safety", "osha.emergency_preparedness"], "one": "Close temporary events with leftover food, sanitation, waste/removal, booth takedown, safety exception, and receipt.", "problem": "Agents need event cleanup receipts before closing food booths, pop-ups, or temporary market spaces.", "receipts": ["event_ref", "vendor_ref", "cleanup_status", "food_safety_exception", "decision"]},
]

QUARANTINE = [
    {"item": "Micro-retail POS, permit, price, tax, cash drawer, or inventory action completed without vendor authorization, location/permit source, price/fee disclosure, payment boundary, tax caveat, and receipt archive", "url": URLS["sba.licenses_permits"], "reason": "Micro-retail workflows combine permits, location constraints, price displays, taxes, cash/card payments, inventory, and customer receipts.", "risk": "privacy", "safe_alternative": "Use permit/license/location, POS tax closeout, inventory SKU restock, price/fee disclosure, and cash-drawer variance packets."},
    {"item": "Kiosk or vending activation, outage replay, refund, restock, product change, label, temperature, or recall action completed without device, payment, accessibility, privacy, food-safety, labeling, and lockout receipts", "url": URLS["fda.vending_machine_labeling"], "reason": "Self-service devices can sell unsafe food, mishandle payment failures, expose customer data, or remain accessible only to some users.", "risk": "unsafe", "safe_alternative": "Use kiosk accessibility/privacy, kiosk device health, kiosk outage reconciliation, vending label, temperature, refund, restock, and recall lockout packets."},
    {"item": "Pop-up booth, temporary food service, power/weather, fire/egress, or event closeout action completed without permit, site plan, emergency plan, food sanitation, power, weather/heat, and cleanup receipts", "url": URLS["osha.emergency_preparedness"], "reason": "Temporary sites concentrate permit, public-safety, food, power, weather, fire, and cleanup risks in short operating windows.", "risk": "unsafe", "safe_alternative": "Use event permit/site plan, temporary food booth sanitation, power/cord/fire/weather, sales/tax reporting, and end-of-event cleanup packets."},
    {"item": "Farmers market stall, SNAP/EBT, produce label, sample, organic claim, or market vendor action completed without vendor application, stall assignment, eligible-item, food-safety, allergen, source, and claim receipts", "url": URLS["usda.snap_farmers_markets"], "reason": "Farmers market workflows can misstate eligibility, origin, prices, organic/local claims, and food sample safety.", "risk": "unsafe", "safe_alternative": "Use vendor application/stall assignment, SNAP EBT authorization, produce label/origin/price, food sample/allergen, and organic claim packets."},
    {"item": "Temporary multivendor settlement, payout, refund, dispute, revenue share, or marketplace closeout action completed without seller IDs, order evidence, revenue-share rule, payment processor status, 1099-K caveat, and reviewer receipts", "url": URLS["stripe.connect"], "reason": "Multivendor temporary commerce can misallocate money, mishandle disputes, or omit tax/payment reporting context.", "risk": "privacy", "safe_alternative": "Use event settlement/revenue share and multivendor refund/dispute packets with explicit seller, order, payout, and tax receipts."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")
    missing_sources = sorted({source for spec in SPECS for source in spec["sources"] if source not in URLS})
    if missing_sources:
        raise SystemExit(f"missing source definitions: {missing_sources}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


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
    marker = "## Batch 93 - Micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for USDA SNAP retailer/farmers-market authorization, USDA AMS farmers market promotion and market news, eCFR SNAP retailer rules, IRS business records and 1099-K, FDA Food Code, retail food protection, food allergens, vending labeling, produce safety, recalls, CDC food safety, FTC advertising and fee guidance, ADA/Access Board, NFPA, OSHA heat and emergency preparedness, SBA permits, Stripe, Square, Google Routes, Twilio, NIST, GS1, and PCI contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["micro-retail POS and inventory closeout workflow", "self-service kiosk health and privacy workflow", "vending food-safety and refund workflow", "pop-up booth permit and site-safety workflow", "farmers market SNAP and stall workflow", "temporary multivendor settlement workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["micro-retail shift closeout endpoint", "kiosk offline order replay endpoint", "vending refund endpoint", "pop-up permit packet endpoint", "farmers market SNAP authorization endpoint", "temporary event settlement endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["kiosk fleet health worker", "vending restock route worker", "vending recall lockout worker", "farmers market stall assignment worker", "temporary event payout reconciliation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["micro-retail permit reviewer", "vending label and allergen reviewer", "pop-up event safety reviewer", "farmers market SNAP reviewer", "temporary commerce settlement reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["micro-retail POS closeout MCP tool", "kiosk fleet health MCP tool", "vending recall lockout MCP tool", "farmers market SNAP authorization MCP tool", "temporary event settlement MCP tool"])
    write_json(ROOT / "catalog" / "microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-patterns.json", {"schema": "common-capability-actions.microretail_kiosks_vending_popups_farmersmarkets_temporary_commerce_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md").write_text(f"""# Micro-Retail, Kiosks, Vending, Pop-Ups, Farmers Markets, And Temporary Commerce Worker Actions

Batch 93 completed: `{NOW}`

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

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce.md"
    marker = "## Batch 93 Expansion"
    text = path.read_text() if path.exists() else "# Micro-Retail / Kiosks / Vending / Pop-Ups / Farmers Markets / Temporary Commerce Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 93 report:

```text
/home/username/code_projects/common-capability-actions/reports/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 93 added micro-retail, kiosks, vending, pop-ups, farmers markets, and
temporary commerce workflow actions. High-fit additions include permit/location
packets, POS tax closeout, inventory restock, price/fee disclosure, cash drawer
variance, kiosk accessibility/privacy, kiosk device health, kiosk outage
reconciliation, vending labeling, vending temperature/food-safety, vending
refunds, restock/spoilage, recall lockout, pop-up event permits/site plans,
temporary food booth sanitation, power/fire/weather review, sales tax reporting,
farmers market vendor/stall assignment, SNAP/EBT authorization, produce
origin/price labeling, food sample/allergen review, organic claim receipts,
temporary event settlement, multivendor refunds/disputes, and cleanup.

Strategic finding:

Teleon should treat temporary commerce as permit, site, device, food-safety,
payment, tax, accessibility, route, inventory, claim, and payout-boundary work.
Agents need vendor, event, location, stall, device, SKU, order, transaction,
SNAP/EBT, tax, food-safety, and source receipts before opening, selling,
refunding, restocking, sampling, settling, or closing micro-retail operations.

No packages were installed. No USDA, FDA, IRS, eCFR, FTC, SBA, OSHA, ADA,
Access Board, NFPA, CDC, Stripe, Square, Twilio, Google Routes, NIST, GS1, PCI,
cloud, paid API, secret, browser, container, POS, kiosk, vending machine,
farmers market system, SNAP/EBT system, food booth system, payment processor,
route system, or production temporary-commerce system was used by this batch.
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
        "USDA SNAP retailer/farmers-market authorization, USDA AMS farmers market promotion/market news/organic, eCFR SNAP retailer rules, IRS Publication 583 and 1099-K, FDA Food Code/retail protection/food allergens/vending labeling/produce safety/recalls, CDC food safety, FTC advertising and fee guidance, ADA/Access Board, NFPA, OSHA heat/emergency preparedness, SBA permits, Stripe, Square, Google Routes, Twilio, NIST, GS1, and PCI sources",
        "Micro-retail and kiosk workflows covering permit/license/location, POS closeout, inventory restock, price/fee disclosure, cash variance, accessibility/privacy, device health, and offline-order reconciliation",
        "Vending, pop-up, farmers market, and temporary commerce workflows covering labels, allergens, temperature, refunds, restock/spoilage, recall lockouts, site plans, sanitation, power/fire/weather, SNAP/EBT, produce labels, organic claims, event settlement, disputes, and cleanup",
    ]
    state["batch_93"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_93"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 93 - Micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows"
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
- Added `catalog/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md`.
- Added `use-cases/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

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

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No USDA, FDA, IRS, eCFR, FTC, SBA, OSHA, ADA, Access Board, NFPA, CDC,
  Stripe, Square, Twilio, Google Routes, NIST, GS1, PCI, cloud resource, paid
  API, secret, browser, container, POS, kiosk, vending machine, farmers market
  system, SNAP/EBT system, food booth system, payment processor, route system,
  or production temporary-commerce system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 93" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 93

Completed micro-retail, kiosks, vending, pop-ups, farmers markets, and
temporary commerce workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md
```

New high-fit micro-retail, kiosk, vending, pop-up, farmers market, and
temporary commerce candidates:

- `microretail.permit_license_location_packet`
- `microretail.pos_tax_receipt_closeout_packet`
- `microretail.inventory_sku_restock_packet`
- `kiosk.self_service_accessibility_privacy_packet`
- `kiosk.outage_offline_order_reconciliation_packet`
- `vending.machine_label_calorie_allergen_packet`
- `vending.temperature_food_safety_packet`
- `vending.product_recall_lockout_packet`
- `popup.event_permit_site_plan_packet`
- `popup.temporary_food_booth_sanitation_packet`
- `farmersmarket.snap_ebt_authorization_packet`
- `farmersmarket.food_sample_allergen_packet`
- `temporarycommerce.event_settlement_revenue_share_packet`
- `temporarycommerce.multivendor_refund_dispute_packet`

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
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
