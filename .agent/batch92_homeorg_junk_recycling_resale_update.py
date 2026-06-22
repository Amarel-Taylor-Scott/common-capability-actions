#!/usr/bin/env python3
"""Append Batch 92 home organization, junk removal, donation, recycling, resale, and circular-commerce actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 92
SLICE = "home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows"
NEXT_SLICE = "micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows"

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
    ("epa.smm", "EPA Sustainable Materials Management", "https://www.epa.gov/smm", "EPA", "Official EPA context for sustainable materials management and lifecycle material use."),
    ("epa.recycle", "EPA Reduce, Reuse, Recycle", "https://www.epa.gov/recycle", "EPA", "Official EPA context for reducing, reusing, recycling, and source reduction."),
    ("epa.household_hazardous_waste", "EPA Household Hazardous Waste", "https://www.epa.gov/hw/household-hazardous-waste-hhw", "EPA", "Official EPA context for household hazardous waste collection and handling caveats."),
    ("epa.electronics_donation_recycling", "EPA Electronics Donation and Recycling", "https://www.epa.gov/recycle/electronics-donation-and-recycling", "EPA", "Official EPA context for electronics donation and recycling."),
    ("epa.used_household_batteries", "EPA Used Household Batteries", "https://www.epa.gov/recycle/used-household-batteries", "EPA", "Official EPA context for used household battery recycling and disposal caveats."),
    ("epa.composting_home", "EPA Composting at Home", "https://www.epa.gov/recycle/composting-home", "EPA", "Official EPA context for household composting and food scrap diversion."),
    ("irs.publication_526", "IRS Publication 526 Charitable Contributions", "https://www.irs.gov/publications/p526", "IRS", "Official IRS context for charitable contribution records and donor acknowledgement caveats."),
    ("irs.form_8283", "IRS Form 8283", "https://www.irs.gov/forms-pubs/about-form-8283", "IRS", "Official IRS context for noncash charitable contribution reporting."),
    ("epa.warm", "EPA WARM", "https://www.epa.gov/warm", "EPA", "Official EPA context for Waste Reduction Model emissions/diversion estimates."),
    ("epa.rcrainfo", "EPA RCRAInfo", "https://www.epa.gov/enviro/rcrainfo", "EPA", "Official EPA context for hazardous waste handler and RCRAInfo data."),
    ("epa.used_oil_management", "EPA Managing, Reusing, and Recycling Used Oil", "https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil", "EPA", "Official EPA context for used oil management, reuse, recycling, and disposal pathways."),
    ("epa.section608", "EPA Section 608", "https://www.epa.gov/section608", "EPA", "Official EPA context for refrigerant management and technician requirements."),
    ("epa.bed_bugs", "EPA Bed Bugs", "https://www.epa.gov/bedbugs", "EPA", "Official EPA context for bed bug prevention and control."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "CPSC", "Official CPSC context for recalled consumer products."),
    ("cpsc.saferproducts", "SaferProducts.gov", "https://www.saferproducts.gov/", "CPSC", "Official CPSC consumer product safety incident database context."),
    ("cpsc.business_education", "CPSC Business Education", "https://www.cpsc.gov/Business--Manufacturing/Business-Education", "CPSC", "Official CPSC context for business responsibilities around consumer product safety."),
    ("irs.teos_search", "IRS Tax Exempt Organization Search", "https://www.irs.gov/charities-non-profits/tax-exempt-organization-search", "IRS", "Official IRS context for checking tax-exempt organization eligibility."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising and marketing claims."),
    ("ftc.nixing_the_fix", "FTC Nixing the Fix", "https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions", "U.S. Federal Trade Commission", "Official FTC repair-restriction report context."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("osha.materials_handling_storage", "OSHA Materials Handling and Storage", "https://www.osha.gov/materials-handling-storage", "OSHA", "Official OSHA context for materials handling, storage, and manual material movement safety."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for item catalogs and product data."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for disputes and dispute evidence workflows."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles and merchant customer records."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices and payment collection."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and pickup/delivery workflows."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("gs1.epcis", "GS1 EPCIS and CBV", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 context for event-based visibility, chain-of-custody, and item lifecycle data."),
    ("cdc.food_safety", "CDC Food Safety", "https://www.cdc.gov/food-safety/index.html", "CDC", "Official CDC context for food-safety caveats relevant to food scraps and household organic material handling."),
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
        "deterministic_first_path": str(spec.get("det", "collect_homeorg_junk_donation_recycling_resale_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_homeorg_junk_donation_recycling_resale_or_circular_commerce_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "customer_item_material_route_payment_or_destination_scope_recorded",
            "authorization_safety_privacy_product_recall_tax_or_disposal_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_item_material_route_destination_or_listing_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_homeorg_junk_donation_recycling_resale_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_homeorg_junk_donation_recycling_resale_or_circular_commerce_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_homeorg_junk_donation_recycling_resale_or_circular_commerce_action_without_customer_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_address_payment_item_condition_sensitive_data_route_or_donation_tax_data_without_authorized_recipient_review",
                "treat_unreviewed_homeorg_junk_donation_recycling_resale_or_circular_commerce_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "customer_item_material_route_destination_or_listing_ref",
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
    {"id": "homeorg.room_inventory_declutter_plan_packet", "name": "Room Inventory Declutter Plan Packet", "cat": "context_verification", "score": 48, "sources": ["square.customers_api", "nist.privacy_framework", "epa.smm"], "one": "Build room-by-room declutter plans with customer scope, item categories, sensitivity caveats, lifecycle destinations, and receipt.", "problem": "Agents need customer-approved room and item boundaries before organizing, discarding, donating, recycling, or selling household goods.", "receipts": ["customer_ref", "room_ref", "item_category_scope", "privacy_status", "decision"]},
    {"id": "homeorg.keep_donate_recycle_discard_packet", "name": "Keep Donate Recycle Discard Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["epa.recycle", "irs.publication_526", "cpsc.recalls"], "one": "Classify household items into keep, donate, recycle, or discard lanes with customer approval, recall screen, donation caveat, and destination receipt.", "problem": "Agents need disposition receipts before moving items out of a home or into donation, recycling, disposal, or resale lanes.", "receipts": ["customer_ref", "item_ref", "disposition_lane", "destination_status", "decision"]},
    {"id": "homeorg.sensitive_document_data_disposal_packet", "name": "Sensitive Document Data Disposal Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.privacy_framework", "epa.electronics_donation_recycling"], "one": "Handle sensitive papers and devices with privacy classification, customer authorization, data-wipe or shredding path, and disposal receipt.", "problem": "Agents need privacy and data-disposal receipts before recommending document shredding or electronics reuse/recycling.", "receipts": ["customer_ref", "data_classification", "wipe_or_shred_status", "disposal_destination", "decision"]},
    {"id": "homeorg.household_hazardous_item_sort_packet", "name": "Household Hazardous Item Sort Packet", "cat": "security_compliance", "score": 50, "sources": ["epa.household_hazardous_waste", "osha.hazcom", "epa.used_oil_management"], "one": "Sort household hazardous items with category, label/SDS caveat, storage condition, local drop-off requirement, and reviewer receipt.", "problem": "Agents need hazardous-material guardrails before placing paints, solvents, oils, cleaners, or pesticides into ordinary disposal workflows.", "receipts": ["customer_ref", "item_ref", "hazard_class", "dropoff_status", "decision"]},
    {"id": "homeorg.accessibility_safety_path_packet", "name": "Accessibility Safety Path Packet", "cat": "security_compliance", "score": 48, "sources": ["osha.slips_trips_falls", "nist.privacy_framework"], "one": "Review household organization plans for walking-path, trip-hazard, accessibility, privacy, and customer approval evidence.", "problem": "Agents need safety-path receipts before closing home organization work that changes access, floor storage, or mobility routes.", "receipts": ["customer_ref", "room_ref", "path_status", "accessibility_caveat", "decision"]},
    {"id": "junkremoval.volume_weight_quote_packet", "name": "Junk Removal Volume Weight Quote Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.orders", "ftc.junk_fees_rule", "google.maps_routes"], "one": "Prepare junk removal quotes with volume/weight, labor, route, fees, disposal caveats, customer approval, and payment/order receipt.", "problem": "Agents need quote and fee receipts before scheduling junk removal pickups or changing customer charges.", "receipts": ["customer_ref", "order_ref", "volume_weight_estimate", "fee_disclosure_status", "decision"]},
    {"id": "junkremoval.heavy_item_labor_safety_packet", "name": "Junk Removal Heavy Item Labor Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.materials_handling_storage", "osha.ppe"], "one": "Review heavy item removal with item size/weight, stairs/access path, equipment/PPE, crew caveat, and approval receipt.", "problem": "Agents need manual-handling safety receipts before approving furniture, piano, appliance, or bulk-item removal jobs.", "receipts": ["job_ref", "item_ref", "weight_size_status", "ppe_status", "decision"]},
    {"id": "junkremoval.appliance_refrigerant_recycling_packet", "name": "Appliance Refrigerant Recycling Packet", "cat": "security_compliance", "score": 50, "sources": ["epa.section608", "cpsc.recalls", "epa.recycle"], "one": "Route appliance pickup with refrigerant caveat, recall check, removal destination, technician/recycler handoff, and receipt.", "problem": "Agents need refrigerant and product-safety receipts before recycling refrigerators, freezers, air conditioners, or dehumidifiers.", "receipts": ["customer_ref", "appliance_ref", "refrigerant_caveat", "recall_status", "decision"]},
    {"id": "junkremoval.mattress_bedbug_bulk_item_packet", "name": "Mattress Bedbug Bulk Item Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.bed_bugs", "osha.ppe", "google.maps_routes"], "one": "Screen mattress and bulk textile pickups for bed bug caveat, bagging/PPE, route exception, customer notice, and disposal receipt.", "problem": "Agents need pest and PPE receipts before scheduling mattress or upholstered-item removal.", "receipts": ["customer_ref", "item_ref", "bedbug_caveat_status", "route_exception_status", "decision"]},
    {"id": "junkremoval.construction_debris_disposal_packet", "name": "Construction Debris Disposal Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.rcrainfo", "osha.materials_handling_storage"], "one": "Classify construction debris with material type, prohibited/hazard caveat, handling method, destination, and reviewer receipt.", "problem": "Agents need construction-debris guardrails before mixing renovation materials with ordinary junk removal or landfill workflows.", "receipts": ["job_ref", "material_class", "hazard_caveat_status", "destination_status", "decision"]},
    {"id": "junkremoval.electronics_ewaste_data_wipe_packet", "name": "Electronics E-Waste Data Wipe Packet", "cat": "security_compliance", "score": 50, "sources": ["epa.electronics_donation_recycling", "nist.privacy_framework"], "one": "Process electronics pickup with device type, data-bearing status, wipe/destruction authorization, recycler/donation destination, and receipt.", "problem": "Agents need e-waste and privacy receipts before donating or recycling computers, drives, phones, and connected devices.", "receipts": ["customer_ref", "device_ref", "data_wipe_status", "recycler_destination", "decision"]},
    {"id": "donationpickup.charity_eligibility_receipt_packet", "name": "Donation Pickup Charity Eligibility Receipt Packet", "cat": "finance_accounting", "score": 50, "sources": ["irs.teos_search", "irs.publication_526", "twilio.messaging_compliance"], "one": "Prepare donation pickup receipts with charity eligibility source, donor, pickup notice, item summary, acknowledgement caveat, and receipt.", "problem": "Agents need charity and donor acknowledgement receipts before promising tax-related donation documentation.", "receipts": ["donor_ref", "charity_ref", "eligibility_status", "acknowledgement_status", "decision"]},
    {"id": "donationpickup.item_condition_acceptance_packet", "name": "Donation Pickup Item Condition Acceptance Packet", "cat": "data_validation", "score": 49, "sources": ["irs.publication_526", "cpsc.recalls", "square.orders"], "one": "Validate donated item condition with acceptance criteria, recall screen, item photos/notes, pickup order, and destination receipt.", "problem": "Agents need condition and recall receipts before accepting items for charity pickup or thrift resale.", "receipts": ["donor_ref", "item_ref", "condition_status", "recall_status", "decision"]},
    {"id": "donationpickup.tax_acknowledgement_8283_packet", "name": "Donation Pickup Tax Acknowledgement 8283 Packet", "cat": "finance_accounting", "score": 50, "sources": ["irs.form_8283", "irs.publication_526"], "one": "Assemble noncash donation acknowledgement packets with donor, charity, item summary, valuation caveat, Form 8283 flag, and reviewer receipt.", "problem": "Agents need tax-document caveats before creating or routing noncash charitable contribution acknowledgements.", "receipts": ["donor_ref", "charity_ref", "noncash_item_summary", "form_8283_flag", "decision"]},
    {"id": "donationpickup.route_handoff_proof_packet", "name": "Donation Pickup Route Handoff Proof Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Capture donation pickup handoff proof with route stop, customer notice, item count, photos/signature/PIN, privacy scope, and receipt.", "problem": "Agents need route and proof receipts before marking donation pickups complete or closing donor inquiries.", "receipts": ["pickup_ref", "route_ref", "handoff_proof_status", "privacy_scope", "decision"]},
    {"id": "recycling.material_stream_sort_packet", "name": "Recycling Material Stream Sort Packet", "cat": "data_validation", "score": 49, "sources": ["epa.recycle", "epa.warm", "gs1.epcis"], "one": "Sort recyclables into material streams with contamination checks, destination, chain-of-custody, diversion estimate, and receipt.", "problem": "Agents need material-stream receipts before reporting diversion, routing pickups, or mixing recyclable materials.", "receipts": ["material_batch_ref", "stream_class", "contamination_status", "diversion_estimate_status", "decision"]},
    {"id": "recycling.battery_lithium_hazard_packet", "name": "Battery Lithium Hazard Packet", "cat": "security_compliance", "score": 50, "sources": ["epa.used_household_batteries", "osha.hazcom", "osha.ppe"], "one": "Route household battery recycling with chemistry, lithium/fire caveat, tape/bag instruction, PPE/handling caveat, and destination receipt.", "problem": "Agents need battery-specific safety receipts before recommending recycling or pickup for lithium, button, rechargeable, or lead-acid batteries.", "receipts": ["customer_ref", "battery_ref", "chemistry_status", "handling_instruction_status", "decision"]},
    {"id": "recycling.scrap_metal_appliance_packet", "name": "Scrap Metal Appliance Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.recycle", "epa.section608", "cpsc.recalls"], "one": "Process scrap metal and appliances with material class, refrigerant caveat, recall screen, recycler handoff, and receipt.", "problem": "Agents need appliance and scrap receipts before sending items to metal recycling, resale, or disposal lanes.", "receipts": ["item_ref", "material_class", "refrigerant_status", "recycler_handoff_status", "decision"]},
    {"id": "recycling.compost_food_scrap_packet", "name": "Compost Food Scrap Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.composting_home", "cdc.food_safety"], "one": "Create compost/food-scrap packets with accepted materials, contamination caveat, storage/odor/pest handling, food-safety caveat, and receipt.", "problem": "Agents need compost contamination and food-safety receipts before routing household organics or advising on home composting.", "receipts": ["customer_ref", "organic_material_ref", "accepted_material_status", "food_safety_caveat", "decision"]},
    {"id": "resale.item_listing_condition_disclosure_packet", "name": "Resale Item Listing Condition Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.advertising_marketing_internet", "cpsc.recalls", "square.catalog"], "one": "Prepare resale listings with item condition, defects, photos, product-safety/recall check, pricing source, and disclosure receipt.", "problem": "Agents need condition and safety disclosures before listing household items for resale.", "receipts": ["seller_ref", "item_ref", "condition_disclosure_status", "recall_status", "decision"]},
    {"id": "resale.recalled_product_block_packet", "name": "Recalled Product Block Packet", "cat": "security_compliance", "score": 50, "sources": ["cpsc.recalls", "cpsc.business_education"], "one": "Block unsafe resale candidates with recall/product-safety source, item match confidence, seller notice, disposition path, and reviewer receipt.", "problem": "Agents need recalled-product blocks before listing, donating, refurbishing, or reselling consumer goods.", "receipts": ["item_ref", "recall_match_status", "seller_notice_status", "block_status", "decision"]},
    {"id": "resale.payment_refund_dispute_packet", "name": "Resale Payment Refund Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.refunds", "square.disputes_api", "pci.dss_standards"], "one": "Handle resale payment issues with order, payment/refund state, dispute evidence, card-data boundary, buyer/seller notice, and receipt.", "problem": "Agents need payment and dispute receipts before issuing refunds, responding to disputes, or touching card-sensitive workflows.", "receipts": ["order_ref", "payment_ref", "refund_or_dispute_status", "pci_boundary_status", "decision"]},
    {"id": "resale.customer_meetup_pickup_safety_packet", "name": "Resale Customer Meetup Pickup Safety Packet", "cat": "security_compliance", "score": 48, "sources": ["google.maps_routes", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Coordinate resale pickup or meetup with route/location scope, buyer/seller contact consent, safety note, proof event, and privacy receipt.", "problem": "Agents need location and privacy receipts before arranging local pickup for secondhand item sales.", "receipts": ["listing_ref", "buyer_ref", "seller_ref", "location_scope", "decision"]},
    {"id": "circularcommerce.repair_reuse_refurbish_packet", "name": "Repair Reuse Refurbish Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ftc.nixing_the_fix", "epa.smm", "cpsc.recalls"], "one": "Route repair/reuse/refurbish candidates with repairability caveat, parts/source status, safety/recall screen, destination, and receipt.", "problem": "Agents need repair and reuse receipts before sending products into refurbish, resale, donation, or disposal lanes.", "receipts": ["item_ref", "repairability_status", "recall_status", "reuse_destination", "decision"]},
    {"id": "circularcommerce.impact_diversion_receipt_packet", "name": "Impact Diversion Receipt Packet", "cat": "data_validation", "score": 49, "sources": ["epa.warm", "epa.smm", "gs1.epcis"], "one": "Produce circular-commerce impact receipts with item/material lifecycle event, reuse/recycle/donation destination, diversion estimate, and source caveat.", "problem": "Agents need auditable diversion receipts before reporting climate, reuse, donation, recycling, or circular-commerce impact.", "receipts": ["item_or_material_ref", "destination_ref", "lifecycle_event_status", "diversion_estimate_status", "decision"]},
]

QUARANTINE = [
    {"item": "Home organization, declutter, discard, donate, or recycle action completed without customer authorization, item category, sensitive-data screen, hazardous-item caveat, destination, and reviewer receipts", "url": URLS["epa.recycle"], "reason": "Declutter workflows can incorrectly discard property, expose private data, mishandle hazardous items, or misroute donations and recycling.", "risk": "privacy", "safe_alternative": "Use room inventory, keep/donate/recycle/discard, sensitive document, hazardous item, and accessibility safety packets."},
    {"item": "Junk removal, bulk item, appliance, construction debris, or heavy-item action completed without quote, route, weight/volume, labor-safety, refrigerant/hazardous-material caveat, destination, and disposal receipts", "url": URLS["osha.materials_handling_storage"], "reason": "Junk removal workflows combine pricing, route, heavy-labor, refrigerant, e-waste, construction debris, and disposal risks.", "risk": "unsafe", "safe_alternative": "Use volume/weight quote, heavy item labor safety, appliance refrigerant recycling, mattress bedbug, construction debris, and e-waste data-wipe packets."},
    {"item": "Donation pickup, tax receipt, charity eligibility, or item condition action completed without charity source, donor/customer, item condition, valuation caveat, acknowledgement, route handoff, and tax-disclaimer receipts", "url": URLS["irs.publication_526"], "reason": "Donation workflows can overpromise tax value, misidentify charity eligibility, accept unsafe recalled goods, or lose handoff evidence.", "risk": "unsafe", "safe_alternative": "Use charity eligibility, item condition acceptance, tax acknowledgement 8283, and route handoff proof packets."},
    {"item": "Recycling, battery, e-waste, scrap, compost, or material-stream action completed without material class, contamination check, hazardous battery/electronics caveat, data-wipe/privacy scope, diversion destination, and source receipts", "url": URLS["epa.used_household_batteries"], "reason": "Recycling workflows can create fire, contamination, privacy, product-safety, and false-diversion-reporting risks.", "risk": "privacy", "safe_alternative": "Use material stream sort, battery lithium hazard, scrap metal appliance, compost food scrap, and electronics e-waste data-wipe packets."},
    {"item": "Resale, refurbish, circular-commerce, listing, payment, or meetup action completed without condition disclosure, recall/product-safety check, payment/refund boundary, pickup safety, repair/refurbish provenance, and buyer/seller privacy receipts", "url": URLS["cpsc.recalls"], "reason": "Secondhand and circular-commerce workflows can resell recalled products, obscure defects, mishandle payments, expose location data, or overclaim impact.", "risk": "privacy", "safe_alternative": "Use listing condition disclosure, recalled product block, payment/refund dispute, meetup pickup safety, repair/reuse/refurbish, and impact diversion packets."},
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
    marker = "## Batch 92 - Home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for EPA SMM, reduce/reuse/recycle, household hazardous waste, electronics donation/recycling, used household batteries, composting, WARM, RCRAInfo, used oil, Section 608, bed bugs, IRS charitable contribution and noncash donation forms, CPSC recalls and business education, FTC advertising/repair/fee guidance, OSHA materials handling/HazCom/PPE/slip-trip-fall guidance, Square, Stripe, Twilio, Google Routes, NIST, GS1, CDC food safety, and PCI contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["home organization disposition workflow", "junk removal disposal receipt workflow", "donation pickup tax acknowledgement workflow", "recycling material stream workflow", "resale circular-commerce safety workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["declutter item disposition endpoint", "junk removal quote endpoint", "donation receipt endpoint", "recycling material stream endpoint", "resale listing safety endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["hazardous household item review worker", "e-waste data wipe review worker", "donation handoff proof worker", "recycling diversion receipt worker", "recalled resale product block worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["declutter disposition reviewer", "junk removal quote reviewer", "donation tax caveat reviewer", "recycling contamination reviewer", "resale condition disclosure reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["home organization disposition MCP tool", "junk removal quote MCP tool", "donation pickup receipt MCP tool", "recycling material sort MCP tool", "resale recall check MCP tool"])
    write_json(ROOT / "catalog" / "home-organization-junk-removal-donation-recycling-resale-circular-commerce-patterns.json", {"schema": "common-capability-actions.home_organization_junk_removal_donation_recycling_resale_circular_commerce_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "home-organization-junk-removal-donation-recycling-resale-circular-commerce-worker-actions.md").write_text(f"""# Home Organization, Junk Removal, Donation, Recycling, Resale, And Circular-Commerce Worker Actions

Batch 92 completed: `{NOW}`

This slice adds home organization, declutter disposition, sensitive-data
disposal, household hazardous item sorting, accessibility/safety paths, junk
removal quoting, heavy-item labor safety, appliance/refrigerant recycling,
mattress/bedbug bulk-item handling, construction debris, e-waste data wipe,
donation charity eligibility, item condition acceptance, noncash donation tax
acknowledgement, donation handoff proof, recycling material streams, battery
lithium hazards, scrap/appliance recycling, compost/food scraps, resale listing
disclosures, recalled-product blocks, resale payment/refund/dispute handling,
meetup pickup safety, repair/reuse/refurbish, and circular-commerce impact
diversion receipts.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Home organization workflows need customer authorization, item categories,
  sensitive-data screens, hazardous-item caveats, disposition destinations, and
  safety-path receipts.
- Junk removal workflows need quote, route, labor-safety, refrigerant,
  construction-debris, mattress/pest, e-waste/privacy, and disposal receipts.
- Donation workflows need charity eligibility, donor acknowledgement, item
  condition, tax-document caveat, route handoff, and communication receipts.
- Recycling, resale, and circular-commerce workflows need material stream,
  contamination, battery/e-waste, recall, condition disclosure, payment/refund,
  meetup safety, repair provenance, and impact diversion receipts.

## Honest Gaps

- No package was installed and no EPA, CPSC, IRS, FTC, OSHA, CDC, Stripe,
  Square, Twilio, Google Routes, NIST, GS1, PCI, cloud resource, paid API,
  secret, browser, container, home organization system, junk removal platform,
  donation platform, recycling facility, resale marketplace, POS, payment
  processor, messaging system, route system, or production circular-commerce
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home organization, junk removal,
  donation, recycling, resale, payment, routing, messaging, product-safety,
  tax, or circular-commerce integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "home-organization-junk-removal-donation-recycling-resale-circular-commerce.md"
    marker = "## Batch 92 Expansion"
    text = path.read_text() if path.exists() else "# Home Organization / Junk Removal / Donation / Recycling / Resale / Circular-Commerce Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Home organization: room inventory, declutter disposition, sensitive document
  and device disposal, household hazardous item sorting, and safety-path review.
- Junk removal: volume/weight quotes, heavy-item labor safety, appliance
  refrigerant recycling, mattress/bedbug handling, construction debris, and
  e-waste data-wipe routing.
- Donation pickup: charity eligibility, item condition acceptance, noncash tax
  acknowledgement, and route handoff proof.
- Recycling and circular-commerce: material stream sorting, battery lithium
  hazards, scrap/appliance recycling, compost, resale listing disclosures,
  recalled-product blocks, payment/refund disputes, meetup pickup safety,
  repair/reuse/refurbish, and impact diversion receipts.

Representative Batch 92 action IDs:

{action_ids}

Primary Batch 92 report:

```text
/home/username/code_projects/common-capability-actions/reports/home-organization-junk-removal-donation-recycling-resale-circular-commerce-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 92 added home organization, junk removal, donation pickup, recycling,
resale, and circular-commerce workflow actions. High-fit additions include room
inventory declutter planning, keep/donate/recycle/discard disposition,
sensitive document and device disposal, household hazardous item sorting,
accessibility/safety paths, junk removal volume/weight quotes, heavy-item labor
safety, appliance refrigerant recycling, mattress/bedbug bulk-item handling,
construction debris, e-waste data wipe, charity eligibility, item condition
acceptance, noncash donation tax acknowledgement, route handoff proof, material
stream sorting, battery lithium hazards, scrap/appliance recycling, compost
food scraps, resale condition disclosures, recalled-product blocks,
payment/refund/dispute handling, meetup pickup safety, repair/reuse/refurbish,
and impact diversion receipts.

Strategic finding:

Teleon should treat household item lifecycle work as authorization, privacy,
hazard, product-safety, tax, route, payment, chain-of-custody, destination, and
impact-boundary work. Agents need customer, item, material, condition,
destination, tax, recall, route, proof, payment, and source receipts before
discarding, donating, recycling, reselling, refurbishing, charging, refunding,
or reporting circular-commerce impact.

No packages were installed. No EPA, CPSC, IRS, FTC, OSHA, CDC, Stripe, Square,
Twilio, Google Routes, NIST, GS1, PCI, cloud, paid API, secret, browser,
container, home organization system, junk removal platform, donation platform,
recycling facility, resale marketplace, POS, payment processor, messaging
system, route system, or production circular-commerce system was used by this
batch.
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
        "EPA SMM, reduce/reuse/recycle, household hazardous waste, electronics donation/recycling, used household batteries, composting, WARM, RCRAInfo, used oil, Section 608, bed bugs, IRS Publication 526/Form 8283/TEOS, CPSC recalls/business education, FTC advertising/repair/fee guidance, OSHA materials handling/HazCom/PPE/slip-trip-fall, Square, Stripe, Twilio, Google Routes, NIST, GS1, CDC food safety, and PCI sources",
        "Home organization and junk removal workflows covering room inventory, declutter disposition, sensitive-data disposal, household hazardous items, accessibility/safety paths, volume/weight quotes, heavy-item labor safety, appliance/refrigerant recycling, mattresses/bedbugs, construction debris, and e-waste data wipe",
        "Donation, recycling, resale, and circular-commerce workflows covering charity eligibility, item condition acceptance, noncash donation tax acknowledgement, route handoff proof, material stream sorting, battery lithium hazards, scrap/appliance recycling, compost, listing disclosures, recalled-product blocks, payment/refund disputes, meetup pickup safety, repair/reuse/refurbish, and impact diversion",
    ]
    state["batch_92"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/home-organization-junk-removal-donation-recycling-resale-circular-commerce-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_92"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 92 - Home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows"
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
- Added `catalog/home-organization-junk-removal-donation-recycling-resale-circular-commerce-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-organization-junk-removal-donation-recycling-resale-circular-commerce-worker-actions.md`.
- Added `use-cases/home-organization-junk-removal-donation-recycling-resale-circular-commerce.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Home organization workflows need authorization, item categories,
  sensitive-data screens, hazardous-item caveats, destination, and safety-path
  receipts.
- Junk removal workflows need quote, route, labor-safety, refrigerant,
  construction-debris, mattress/pest, e-waste/privacy, and disposal receipts.
- Donation workflows need charity eligibility, donor acknowledgement, item
  condition, tax-document caveat, route handoff, and communication receipts.
- Recycling, resale, and circular-commerce workflows need material stream,
  contamination, battery/e-waste, recall, condition disclosure, payment/refund,
  pickup safety, repair provenance, and impact diversion receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No EPA, CPSC, IRS, FTC, OSHA, CDC, Stripe, Square, Twilio, Google Routes,
  NIST, GS1, PCI, cloud resource, paid API, secret, browser, container, home
  organization system, junk removal platform, donation platform, recycling
  facility, resale marketplace, POS, payment processor, messaging system, route
  system, or production circular-commerce system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 92" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 92

Completed home organization, junk removal, donation pickup, recycling, resale,
and circular-commerce workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/home-organization-junk-removal-donation-recycling-resale-circular-commerce-worker-actions.md
```

New high-fit home organization, junk removal, donation, recycling, resale, and
circular-commerce candidates:

- `homeorg.room_inventory_declutter_plan_packet`
- `homeorg.keep_donate_recycle_discard_packet`
- `homeorg.sensitive_document_data_disposal_packet`
- `homeorg.household_hazardous_item_sort_packet`
- `junkremoval.volume_weight_quote_packet`
- `junkremoval.heavy_item_labor_safety_packet`
- `junkremoval.appliance_refrigerant_recycling_packet`
- `junkremoval.electronics_ewaste_data_wipe_packet`
- `donationpickup.charity_eligibility_receipt_packet`
- `donationpickup.tax_acknowledgement_8283_packet`
- `donationpickup.route_handoff_proof_packet`
- `recycling.material_stream_sort_packet`
- `recycling.battery_lithium_hazard_packet`
- `resale.item_listing_condition_disclosure_packet`
- `resale.recalled_product_block_packet`
- `resale.payment_refund_dispute_packet`
- `circularcommerce.repair_reuse_refurbish_packet`
- `circularcommerce.impact_diversion_receipt_packet`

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
