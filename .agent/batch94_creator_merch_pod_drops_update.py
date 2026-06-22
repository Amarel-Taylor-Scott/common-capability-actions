#!/usr/bin/env python3
"""Append Batch 94 creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 94
SLICE = "creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows"
NEXT_SLICE = "live events, ticketing, venues, fan meetups, concessions, and event operations workflows"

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
    ("copyright.copyright_basics", "U.S. Copyright Office Copyright Basics", "https://www.copyright.gov/circs/circ01.pdf", "U.S. Copyright Office", "Official Copyright Office context for copyright ownership, works, and rights."),
    ("copyright.dmca_directory", "U.S. Copyright Office DMCA Designated Agent Directory", "https://www.copyright.gov/dmca-directory/", "U.S. Copyright Office", "Official Copyright Office context for DMCA designated agent records."),
    ("uspto.trademark_basics", "USPTO Trademark Basics", "https://www.uspto.gov/trademarks/basics", "USPTO", "Official USPTO context for trademark basics."),
    ("uspto.trademark_search", "USPTO Trademark Search", "https://www.uspto.gov/trademarks/search", "USPTO", "Official USPTO context for searching trademarks."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising and marketing claims."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance for endorsements, influencers, and reviews."),
    ("ftc.mail_order_rule", "FTC Mail, Internet, or Telephone Order Merchandise Rule", "https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule", "U.S. Federal Trade Commission", "Official FTC rule context for shipping representations and delay handling."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative-option programs."),
    ("ftc.consumer_reviews_rule", "FTC Consumer Reviews and Testimonials Rule", "https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials", "U.S. Federal Trade Commission", "Official FTC legal-library context for consumer reviews and testimonials."),
    ("ftc.dark_patterns_report", "FTC Bringing Dark Patterns to Light", "https://www.ftc.gov/reports/bringing-dark-patterns-light", "U.S. Federal Trade Commission", "Official FTC report context for dark-pattern risks."),
    ("irs.digital_assets", "IRS Digital Assets", "https://www.irs.gov/businesses/small-businesses-self-employed/digital-assets", "IRS", "Official IRS context for digital asset tax terminology and reporting caveats."),
    ("sec.investment_contract_digital_assets_framework", "SEC Framework for Investment Contract Analysis of Digital Assets", "https://www.sec.gov/corpfin/framework-investment-contract-analysis-digital-assets", "SEC", "Official SEC staff framework context for digital asset investment-contract caveats."),
    ("w3c.wcag22", "W3C Web Content Accessibility Guidelines 2.2", "https://www.w3.org/TR/WCAG22/", "W3C", "W3C recommendation context for accessible product pages and checkout flows."),
    ("shopify.products", "Shopify Admin GraphQL Product Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/Product", "Shopify", "Official Shopify developer context for product records."),
    ("shopify.fulfillment_orders", "Shopify Admin GraphQL FulfillmentOrder Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder", "Shopify", "Official Shopify developer context for fulfillment order records."),
    ("shopify.orders", "Shopify Admin GraphQL Order Object", "https://shopify.dev/docs/api/admin-graphql/latest/objects/Order", "Shopify", "Official Shopify developer context for order records."),
    ("stripe.checkout", "Stripe Checkout", "https://docs.stripe.com/payments/checkout", "Stripe", "Official Stripe context for hosted checkout flows."),
    ("stripe.payment_intents", "Stripe Payment Intents API", "https://docs.stripe.com/api/payment_intents", "Stripe", "Official Stripe context for payment intent lifecycle."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("stripe.disputes", "Stripe Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for payment disputes."),
    ("stripe.connect", "Stripe Connect", "https://docs.stripe.com/connect", "Stripe", "Official Stripe context for multi-party marketplace payments and payouts."),
    ("stripe.tax", "Stripe Tax", "https://docs.stripe.com/tax", "Stripe", "Official Stripe context for sales tax calculation and reporting support."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for item catalogs and product data."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/reference/square/inventory-api", "Square", "Official Square API context for inventory counts, changes, and inventory state."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for disputes and dispute evidence workflows."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("gs1.epcis", "GS1 EPCIS and CBV", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 context for event-based visibility, chain-of-custody, and item lifecycle data."),
    ("gs1.digital_link", "GS1 Digital Link", "https://ref.gs1.org/standards/digital-link/", "GS1", "Official GS1 context for web-resolvable product and asset identifiers."),
    ("usps.returns", "USPS Returns", "https://www.usps.com/business/returns.htm", "USPS", "Official USPS context for business returns workflows."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "CPSC", "Official CPSC context for recalled consumer products."),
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
        "deterministic_first_path": str(spec.get("det", "collect_creator_merch_pod_drop_fancommerce_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_creator_merch_pod_drop_digital_collectible_or_fancommerce_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "creator_item_artwork_order_drop_payment_token_or_entitlement_scope_recorded",
            "rights_disclosure_inventory_fulfillment_tax_payment_privacy_or_access_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + creator_item_artwork_order_drop_token_or_entitlement_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_creator_merch_pod_drop_fancommerce_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_creator_merch_pod_drop_digital_collectible_or_fancommerce_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_creator_merch_pod_drop_digital_collectible_or_fancommerce_action_without_creator_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_payment_wallet_fan_membership_artwork_order_or_entitlement_data_without_authorized_recipient_review",
                "treat_unreviewed_creator_merch_pod_drop_digital_collectible_or_fancommerce_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "creator_item_artwork_order_drop_token_or_entitlement_ref",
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
    {"id": "creatormerch.brand_ip_rights_clearance_packet", "name": "Creator Merch Brand IP Rights Clearance Packet", "cat": "legal_ops", "score": 50, "sources": ["copyright.copyright_basics", "uspto.trademark_basics", "uspto.trademark_search"], "one": "Clear creator merch artwork and brand use with copyright owner, trademark search, license scope, excluded marks, and approval receipt.", "problem": "Agents need IP clearance receipts before creating, listing, or printing creator merchandise.", "receipts": ["creator_ref", "artwork_ref", "license_scope_status", "trademark_search_status", "decision"]},
    {"id": "creatormerch.influencer_endorsement_disclosure_packet", "name": "Creator Merch Influencer Endorsement Disclosure Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["ftc.endorsements", "ftc.advertising_marketing_internet", "twilio.messaging_compliance"], "one": "Review creator merch promotion with material connection, endorsement disclosure, channel copy, message consent, and receipt.", "problem": "Agents need endorsement and communication receipts before launching creator merch campaigns.", "receipts": ["creator_ref", "campaign_ref", "endorsement_disclosure_status", "message_consent_status", "decision"]},
    {"id": "creatormerch.fan_data_privacy_consent_packet", "name": "Creator Merch Fan Data Privacy Consent Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.privacy_framework", "ftc.negative_option_rule", "twilio.messaging_compliance"], "one": "Capture fan-commerce consent with customer data scope, SMS/email consent, membership or subscription caveat, and privacy receipt.", "problem": "Agents need privacy and consent receipts before segmenting, messaging, or retaining fan customer data.", "receipts": ["fan_ref", "creator_ref", "consent_status", "data_scope", "decision"]},
    {"id": "creatormerch.product_page_accessibility_packet", "name": "Creator Merch Product Page Accessibility Packet", "cat": "legal_ops", "score": 48, "sources": ["w3c.wcag22", "ftc.advertising_marketing_internet", "shopify.products"], "one": "Review creator merch product pages for accessible media/text, claim clarity, variant visibility, checkout path caveat, and receipt.", "problem": "Agents need accessibility and claim receipts before publishing product pages or drop landing pages.", "receipts": ["product_ref", "page_ref", "accessibility_status", "claim_review_status", "decision"]},
    {"id": "creatormerch.customer_review_testimonial_packet", "name": "Creator Merch Customer Review Testimonial Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.consumer_reviews_rule", "ftc.endorsements", "ftc.advertising_marketing_internet"], "one": "Validate creator merch reviews and testimonials with source, incentive status, moderation rule, display copy, and approval receipt.", "problem": "Agents need review/testimonial receipts before publishing social proof or using fan quotes in merch campaigns.", "receipts": ["review_ref", "creator_ref", "incentive_status", "testimonial_review_status", "decision"]},
    {"id": "printondemand.artwork_file_preflight_packet", "name": "Print-On-Demand Artwork File Preflight Packet", "cat": "data_validation", "score": 50, "sources": ["copyright.copyright_basics", "square.catalog", "shopify.products"], "one": "Preflight POD artwork with file specs, rights owner, product mapping, resolution/crop caveat, and production approval receipt.", "problem": "Agents need artwork and rights receipts before routing files into print-on-demand production.", "receipts": ["artwork_ref", "product_ref", "file_spec_status", "rights_status", "decision"]},
    {"id": "printondemand.variant_size_color_catalog_packet", "name": "Print-On-Demand Variant Size Color Catalog Packet", "cat": "data_validation", "score": 49, "sources": ["square.catalog", "shopify.products", "w3c.wcag22"], "one": "Build POD variant catalogs with size/color matrix, accessible option labels, SKU mapping, inventory policy, and receipt.", "problem": "Agents need variant catalog receipts before launching multi-size and multi-color merch products.", "receipts": ["product_ref", "variant_ref", "sku_mapping_status", "accessibility_status", "decision"]},
    {"id": "printondemand.production_order_routing_packet", "name": "Print-On-Demand Production Order Routing Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["shopify.fulfillment_orders", "square.orders", "gs1.epcis"], "one": "Route POD production orders with order item, artwork, fulfillment order, custody event, production vendor, and receipt.", "problem": "Agents need production routing receipts before sending orders to print vendors or marking work in progress.", "receipts": ["order_ref", "fulfillment_order_ref", "artwork_ref", "production_status", "decision"]},
    {"id": "printondemand.quality_defect_reprint_packet", "name": "Print-On-Demand Quality Defect Reprint Packet", "cat": "customer_support", "score": 49, "sources": ["square.disputes_api", "stripe.refunds", "shopify.fulfillment_orders"], "one": "Handle POD defects with order, photo evidence, defect category, reprint/refund path, dispute caveat, and reviewer receipt.", "problem": "Agents need quality and refund receipts before issuing reprints, credits, or refunds.", "receipts": ["order_ref", "defect_ref", "evidence_status", "reprint_or_refund_status", "decision"]},
    {"id": "printondemand.shipping_delay_notice_packet", "name": "Print-On-Demand Shipping Delay Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["ftc.mail_order_rule", "shopify.fulfillment_orders", "twilio.messaging_compliance"], "one": "Prepare POD shipping delay notices with promised date, revised ship date, customer consent/notice state, fulfillment status, and receipt.", "problem": "Agents need delay and customer-notice receipts before changing ship dates or customer expectations.", "receipts": ["order_ref", "fulfillment_order_ref", "promised_date_status", "notice_status", "decision"]},
    {"id": "drop.launch_window_queue_packet", "name": "Drop Launch Window Queue Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["stripe.checkout", "square.inventory", "nist.privacy_framework"], "one": "Open creator drops with launch window, queue/waitlist state, checkout capacity, privacy scope, and receipt.", "problem": "Agents need launch-window and queue receipts before sending fans into high-demand merch drops.", "receipts": ["drop_ref", "queue_ref", "inventory_status", "checkout_capacity_status", "decision"]},
    {"id": "drop.limited_inventory_allocation_packet", "name": "Drop Limited Inventory Allocation Packet", "cat": "data_validation", "score": 50, "sources": ["square.inventory", "shopify.products", "gs1.epcis"], "one": "Allocate limited drop inventory with SKU counts, reserved units, oversell guard, custody events, and receipt.", "problem": "Agents need allocation receipts before reserving, releasing, or selling scarce drop inventory.", "receipts": ["drop_ref", "sku_ref", "available_inventory_status", "allocation_status", "decision"]},
    {"id": "drop.presale_delivery_date_packet", "name": "Drop Presale Delivery Date Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.mail_order_rule", "stripe.payment_intents", "twilio.messaging_compliance"], "one": "Review presale drops with charge timing, promised delivery date, delay/cancellation notice path, customer consent, and receipt.", "problem": "Agents need presale delivery receipts before charging customers for not-yet-shipped limited merch.", "receipts": ["drop_ref", "order_ref", "delivery_date_status", "customer_notice_status", "decision"]},
    {"id": "drop.anti_bot_fraud_packet", "name": "Drop Anti-Bot Fraud Packet", "cat": "security_compliance", "score": 49, "sources": ["pci.dss_standards", "nist.privacy_framework", "stripe.payment_intents"], "one": "Screen drop checkout risk with queue token, payment intent, bot/fraud signal, privacy scope, card-data boundary, and receipt.", "problem": "Agents need fraud and privacy receipts before throttling buyers, canceling orders, or changing checkout rules.", "receipts": ["drop_ref", "buyer_ref", "payment_intent_ref", "fraud_signal_status", "decision"]},
    {"id": "drop.sellout_restock_waitlist_packet", "name": "Drop Sellout Restock Waitlist Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "square.inventory", "ftc.advertising_marketing_internet"], "one": "Manage sellout and restock waitlists with inventory state, marketing claim, opt-in status, priority rule, and receipt.", "problem": "Agents need inventory and consent receipts before sending restock alerts or changing scarcity claims.", "receipts": ["drop_ref", "waitlist_ref", "inventory_status", "notification_consent_status", "decision"]},
    {"id": "limitededition.edition_numbering_provenance_packet", "name": "Limited Edition Numbering Provenance Packet", "cat": "data_validation", "score": 49, "sources": ["gs1.digital_link", "gs1.epcis", "copyright.copyright_basics"], "one": "Issue limited edition numbers with item ID, series size, provenance event, artwork rights caveat, and receipt.", "problem": "Agents need edition and provenance receipts before presenting goods as limited or numbered editions.", "receipts": ["edition_ref", "series_ref", "provenance_status", "rights_caveat", "decision"]},
    {"id": "limitededition.authenticity_certificate_packet", "name": "Limited Edition Authenticity Certificate Packet", "cat": "context_verification", "score": 49, "sources": ["uspto.trademark_search", "copyright.copyright_basics", "gs1.digital_link"], "one": "Create authenticity certificates with creator/brand identity, edition metadata, trademark/copyright caveat, resolver link, and receipt.", "problem": "Agents need authenticity receipts before creating certificates, QR pages, or provenance claims.", "receipts": ["certificate_ref", "edition_ref", "brand_identity_status", "resolver_status", "decision"]},
    {"id": "limitededition.secondary_resale_policy_packet", "name": "Limited Edition Secondary Resale Policy Packet", "cat": "legal_ops", "score": 48, "sources": ["ftc.advertising_marketing_internet", "stripe.connect", "uspto.trademark_basics"], "one": "Review limited edition resale policy with creator terms, brand claims, marketplace payout path, fees, and disclosure receipt.", "problem": "Agents need resale policy receipts before routing limited edition goods into secondary-market workflows.", "receipts": ["edition_ref", "marketplace_ref", "resale_policy_status", "fee_disclosure_status", "decision"]},
    {"id": "digitalcollectibles.metadata_rights_mint_packet", "name": "Digital Collectibles Metadata Rights Mint Packet", "cat": "legal_ops", "score": 50, "sources": ["copyright.copyright_basics", "irs.digital_assets", "ftc.advertising_marketing_internet"], "one": "Prepare digital collectible metadata with media rights, tax caveat, claim review, mint parameters, and approval receipt.", "problem": "Agents need rights and disclosure receipts before minting or selling digital collectibles tied to creator media.", "receipts": ["token_ref", "metadata_ref", "rights_status", "claim_review_status", "decision"]},
    {"id": "digitalcollectibles.wallet_checkout_risk_packet", "name": "Digital Collectibles Wallet Checkout Risk Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.payment_intents", "pci.dss_standards", "nist.privacy_framework"], "one": "Review digital collectible checkout with wallet/payment reference, risk signal, card-data boundary, privacy scope, and receipt.", "problem": "Agents need payment and privacy receipts before routing wallet-linked or card-funded collectible purchases.", "receipts": ["buyer_ref", "token_ref", "payment_status", "privacy_scope", "decision"]},
    {"id": "digitalcollectibles.royalty_payout_statement_packet", "name": "Digital Collectibles Royalty Payout Statement Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.connect", "irs.digital_assets", "sec.investment_contract_digital_assets_framework"], "one": "Prepare collectible royalty statements with creator payee, sale event, payout split, tax/digital-asset caveat, and securities-risk review flag.", "problem": "Agents need payout and legal-risk receipts before calculating royalties or presenting royalty-like economics.", "receipts": ["creator_ref", "sale_event_ref", "payout_status", "risk_review_status", "decision"]},
    {"id": "digitalcollectibles.token_gated_access_entitlement_packet", "name": "Digital Collectibles Token-Gated Access Entitlement Packet", "cat": "security_compliance", "score": 49, "sources": ["stripe.checkout", "nist.privacy_framework", "ftc.negative_option_rule"], "one": "Manage token-gated fan access with entitlement, purchase/subscription state, revocation path, privacy scope, and receipt.", "problem": "Agents need entitlement and consent receipts before granting, renewing, or revoking token-gated content access.", "receipts": ["fan_ref", "token_ref", "entitlement_status", "revocation_path_status", "decision"]},
    {"id": "digitalcollectibles.reveal_randomization_claim_packet", "name": "Digital Collectibles Reveal Randomization Claim Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.dark_patterns_report", "ftc.advertising_marketing_internet", "nist.privacy_framework"], "one": "Review collectible reveal mechanics with randomness claim, rarity table, customer-facing disclosure, privacy scope, and reviewer receipt.", "problem": "Agents need reveal and rarity disclosure receipts before launching randomized collectible drops.", "receipts": ["drop_ref", "rarity_table_ref", "randomization_claim_status", "disclosure_status", "decision"]},
    {"id": "fancommerce.membership_discount_entitlement_packet", "name": "Fan Commerce Membership Discount Entitlement Packet", "cat": "finance_accounting", "score": 49, "sources": ["ftc.negative_option_rule", "stripe.checkout", "square.catalog"], "one": "Apply fan membership discounts with entitlement source, recurring billing caveat, catalog price, discount rule, and receipt.", "problem": "Agents need entitlement and negative-option receipts before applying or marketing fan discounts.", "receipts": ["fan_ref", "membership_ref", "discount_rule_status", "billing_caveat", "decision"]},
    {"id": "fancommerce.refund_return_support_packet", "name": "Fan Commerce Refund Return Support Packet", "cat": "customer_support", "score": 49, "sources": ["stripe.refunds", "square.disputes_api", "usps.returns"], "one": "Resolve fan commerce returns with order, return method, refund path, dispute evidence, customer notice, and receipt.", "problem": "Agents need return/refund receipts before issuing credits, labels, or dispute responses for fan purchases.", "receipts": ["order_ref", "fan_ref", "return_status", "refund_or_dispute_status", "decision"]},
]

QUARANTINE = [
    {"item": "Creator merch IP, brand, endorsement, customer review, or product-page action completed without creator authorization, copyright/trademark source, endorsement/review disclosure, claim review, accessibility, and reviewer receipts", "url": URLS["copyright.copyright_basics"], "reason": "Creator merch workflows can misuse artwork, marks, endorsements, testimonials, or inaccessible product-page claims.", "risk": "license_unclear", "safe_alternative": "Use brand IP rights clearance, influencer endorsement disclosure, fan data privacy consent, product page accessibility, and customer review/testimonial packets."},
    {"item": "Print-on-demand artwork, variant, production routing, reprint, quality, refund, or shipping-delay action completed without artwork rights, product variant, order/fulfillment, quality evidence, delay notice, and refund receipts", "url": URLS["ftc.mail_order_rule"], "reason": "POD workflows can print unauthorized art, misroute variants, miss promised ship dates, or refund without evidence.", "risk": "unsafe", "safe_alternative": "Use artwork file preflight, variant catalog, production routing, quality defect reprint, and shipping delay notice packets."},
    {"item": "Drop, limited-edition, scarcity, queue, presale, allocation, restock, authenticity, or resale action completed without inventory, queue, presale delivery, anti-bot/fraud, edition, provenance, claim, and customer notice receipts", "url": URLS["ftc.dark_patterns_report"], "reason": "Drop commerce can overstate scarcity, oversell inventory, obscure delivery timing, or create unfair queue/allocation mechanics.", "risk": "unsafe", "safe_alternative": "Use launch window queue, limited inventory allocation, presale delivery date, anti-bot fraud, sellout/restock waitlist, edition provenance, authenticity, and resale policy packets."},
    {"item": "Digital collectible mint, metadata, wallet checkout, royalty, token-gated access, reveal, rarity, or payout action completed without rights, tax/digital-asset, privacy, payment, entitlement, rarity disclosure, and legal-risk review receipts", "url": URLS["irs.digital_assets"], "reason": "Digital collectible workflows combine rights, wallet/payment, tax, access control, royalty, rarity, and securities-risk caveats.", "risk": "unsafe", "safe_alternative": "Use metadata rights mint, wallet checkout risk, royalty payout statement, token-gated entitlement, and reveal randomization claim packets."},
    {"item": "Fan commerce membership, discount, subscription, message, return, refund, dispute, or support action completed without fan consent, negative-option disclosure, entitlement source, order evidence, return method, refund path, and dispute receipts", "url": URLS["ftc.negative_option_rule"], "reason": "Fan commerce can blur marketing consent, recurring billing, entitlements, discounts, returns, and payment disputes.", "risk": "privacy", "safe_alternative": "Use fan data privacy consent, membership discount entitlement, and refund return support packets with explicit consent and payment receipts."},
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
    marker = "## Batch 94 - Creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Copyright Office copyright and DMCA context, USPTO trademark basics and search, FTC advertising, endorsements, mail-order shipping, negative-option, consumer-review, and dark-pattern contexts, IRS digital assets, SEC digital-asset investment-contract framework context, W3C WCAG, Shopify product/order/fulfillment objects, Stripe Checkout, Payment Intents, refunds, disputes, Connect, Tax, Square orders/catalog/inventory/disputes, Twilio messaging compliance, NIST privacy, GS1 EPCIS/Digital Link, USPS returns, CPSC recalls, and PCI standards.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["creator merch IP and disclosure workflow", "print-on-demand artwork and fulfillment workflow", "limited drop queue and presale workflow", "limited edition provenance workflow", "digital collectible entitlement workflow", "fan commerce refund and membership workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["creator merch rights preflight endpoint", "POD production order routing endpoint", "drop inventory allocation endpoint", "digital collectible metadata receipt endpoint", "fan commerce refund endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["POD fulfillment routing worker", "drop queue anti-bot worker", "limited edition provenance worker", "digital collectible entitlement worker", "fan commerce support reconciliation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["creator merch rights reviewer", "POD shipping delay reviewer", "drop scarcity disclosure reviewer", "digital collectible rarity reviewer", "fan commerce entitlement reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["creator merch rights MCP tool", "POD fulfillment MCP tool", "drop inventory allocation MCP tool", "digital collectible entitlement MCP tool", "fan commerce refund MCP tool"])
    write_json(ROOT / "catalog" / "creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-patterns.json", {"schema": "common-capability-actions.creator_merch_print_on_demand_drops_limited_editions_digital_collectibles_fan_commerce_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-worker-actions.md").write_text(f"""# Creator Merch, Print-On-Demand, Drops, Limited Editions, Digital Collectibles, And Fan Commerce Worker Actions

Batch 94 completed: `{NOW}`

This slice adds creator merch IP rights clearance, influencer disclosure, fan
data consent, accessible product pages, review/testimonial governance, POD
artwork preflight, size/color cataloging, production routing, defect/reprint
handling, shipping delay notices, drop launch queues, limited-inventory
allocation, presale delivery dates, anti-bot/fraud screening, sellout/restock
waitlists, edition numbering, authenticity certificates, secondary resale
policy, digital collectible metadata rights, wallet checkout risk, royalty
payout statements, token-gated entitlements, reveal/randomization claims,
membership discount entitlements, and fan-commerce refunds/returns.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Creator merch workflows need IP, trademark, endorsement, review/testimonial,
  product-page accessibility, fan-data consent, and marketing disclosure
  receipts.
- Print-on-demand workflows need artwork preflight, variant catalog, production
  routing, quality evidence, reprint/refund, fulfillment, and delay-notice
  receipts.
- Drops and limited editions need queue, inventory allocation, presale delivery,
  anti-bot/fraud, scarcity claim, edition numbering, authenticity, provenance,
  and secondary resale receipts.
- Digital collectibles and fan commerce need metadata rights, wallet/payment,
  tax/digital-asset, royalty/payout, token-gated entitlement, reveal/rarity,
  membership, discount, return, and dispute receipts.

## Honest Gaps

- No package was installed and no Copyright Office, USPTO, FTC, IRS, SEC, W3C,
  Shopify, Stripe, Square, Twilio, NIST, GS1, USPS, CPSC, PCI, cloud resource,
  paid API, secret, browser, container, merch store, print-on-demand vendor,
  drop platform, marketplace, wallet, token contract, payment processor,
  fulfillment system, messaging system, or production fan-commerce system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any IP, product, fulfillment, drop,
  digital collectible, token, payment, wallet, tax, messaging, refund, or fan
  commerce integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce.md"
    marker = "## Batch 94 Expansion"
    text = path.read_text() if path.exists() else "# Creator Merch / Print-On-Demand / Drops / Limited Editions / Digital Collectibles / Fan Commerce Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Creator merch: IP rights, trademark checks, endorsements, fan-data consent,
  accessible product pages, and review/testimonial governance.
- Print-on-demand: artwork preflight, variants, production routing, quality
  defects, reprints, refunds, fulfillment, and shipping delay notices.
- Drops and limited editions: queues, limited inventory, presales, anti-bot
  checks, waitlists, edition numbering, authenticity, provenance, and resale.
- Digital collectibles and fan commerce: metadata rights, wallet checkout,
  royalties, token-gated access, reveal/randomization, membership discounts,
  returns, refunds, and disputes.

Representative Batch 94 action IDs:

{action_ids}

Primary Batch 94 report:

```text
/home/username/code_projects/common-capability-actions/reports/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 94 added creator merch, print-on-demand, drops, limited editions, digital
collectibles, and fan commerce workflow actions. High-fit additions include IP
rights clearance, influencer disclosure, fan data consent, product-page
accessibility, review/testimonial governance, POD artwork preflight, variant
cataloging, production routing, defect/reprint handling, shipping delay notices,
launch queues, limited-inventory allocation, presale delivery dates, anti-bot
fraud checks, sellout/restock waitlists, edition provenance, authenticity
certificates, resale policy, metadata rights, wallet checkout risk, royalty
payout statements, token-gated entitlements, reveal/randomization claims,
membership discounts, and fan commerce refund/return support.

Strategic finding:

Teleon should treat creator commerce as rights, claim, inventory, queue,
fulfillment, payment, tax, entitlement, fan-data, and provenance-boundary work.
Agents need creator, artwork, product, variant, order, fulfillment, drop, token,
payment, fan, entitlement, rights, disclosure, and source receipts before
printing, launching, charging, refunding, minting, granting access, or claiming
scarcity or authenticity.

No packages were installed. No Copyright Office, USPTO, FTC, IRS, SEC, W3C,
Shopify, Stripe, Square, Twilio, NIST, GS1, USPS, CPSC, PCI, cloud, paid API,
secret, browser, container, merch store, print-on-demand vendor, drop platform,
marketplace, wallet, token contract, payment processor, fulfillment system,
messaging system, or production fan-commerce system was used by this batch.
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
        "Copyright Office, USPTO, FTC advertising/endorsement/mail-order/negative-option/review/dark-pattern, IRS digital assets, SEC digital-asset framework, W3C WCAG, Shopify product/order/fulfillment, Stripe, Square, Twilio, NIST, GS1, USPS, CPSC, and PCI sources",
        "Creator merch and POD workflows covering IP clearance, endorsements, fan consent, product accessibility, reviews, artwork preflight, variant catalogs, production routing, quality defects, refunds, and shipping delay notices",
        "Drop, limited edition, digital collectible, and fan-commerce workflows covering queues, limited inventory, presale delivery, anti-bot/fraud, waitlists, edition provenance, authenticity, resale policy, metadata rights, wallet checkout, royalties, token-gating, reveal claims, memberships, returns, and disputes",
    ]
    state["batch_94"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_94"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 94 - Creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows"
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
- Added `catalog/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-worker-actions.md`.
- Added `use-cases/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Creator merch workflows need IP, trademark, endorsement, review/testimonial,
  product-page accessibility, fan-data consent, and marketing disclosure
  receipts.
- Print-on-demand workflows need artwork preflight, variant catalog, production
  routing, quality evidence, reprint/refund, fulfillment, and delay-notice
  receipts.
- Drops and limited editions need queue, inventory allocation, presale delivery,
  anti-bot/fraud, scarcity claim, edition numbering, authenticity, provenance,
  and secondary resale receipts.
- Digital collectibles and fan commerce need metadata rights, wallet/payment,
  tax/digital-asset, royalty/payout, token-gated entitlement, reveal/rarity,
  membership, discount, return, and dispute receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Copyright Office, USPTO, FTC, IRS, SEC, W3C, Shopify, Stripe, Square,
  Twilio, NIST, GS1, USPS, CPSC, PCI, cloud resource, paid API, secret,
  browser, container, merch store, print-on-demand vendor, drop platform,
  marketplace, wallet, token contract, payment processor, fulfillment system,
  messaging system, or production fan-commerce system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 94" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 94

Completed creator merch, print-on-demand, drops, limited editions, digital
collectibles, and fan commerce workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-worker-actions.md
```

New high-fit creator merch, POD, drop, limited edition, digital collectible, and
fan commerce candidates:

- `creatormerch.brand_ip_rights_clearance_packet`
- `creatormerch.influencer_endorsement_disclosure_packet`
- `creatormerch.customer_review_testimonial_packet`
- `printondemand.artwork_file_preflight_packet`
- `printondemand.production_order_routing_packet`
- `printondemand.shipping_delay_notice_packet`
- `drop.limited_inventory_allocation_packet`
- `drop.presale_delivery_date_packet`
- `limitededition.edition_numbering_provenance_packet`
- `limitededition.authenticity_certificate_packet`
- `digitalcollectibles.metadata_rights_mint_packet`
- `digitalcollectibles.royalty_payout_statement_packet`
- `digitalcollectibles.token_gated_access_entitlement_packet`
- `fancommerce.membership_discount_entitlement_packet`
- `fancommerce.refund_return_support_packet`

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
