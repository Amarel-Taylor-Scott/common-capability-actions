#!/usr/bin/env python3
"""Append Batch 91 self-storage, moving, packing, relocation, and local logistics actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 91
SLICE = "personal storage, self-storage, moving services, packing, relocation, and local logistics workflows"
NEXT_SLICE = "home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows"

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
    ("selfstorage.association", "Self Storage Association", "https://www.selfstorage.org/", "Self Storage Association", "Primary industry context for self-storage facilities, operators, and customer storage workflows."),
    ("fmcsa.protect_your_move", "FMCSA Protect Your Move", "https://www.fmcsa.dot.gov/protect-your-move", "FMCSA", "Official FMCSA consumer-protection context for interstate household-goods moves."),
    ("fmcsa.registered_mover_search", "FMCSA Registered Mover Search", "https://www.fmcsa.dot.gov/protect-your-move/search-mover", "FMCSA", "Official FMCSA context for checking registered household-goods movers."),
    ("fmcsa.household_goods_complaints", "FMCSA File a Household Goods Complaint", "https://www.fmcsa.dot.gov/protect-your-move/file-a-complaint", "FMCSA", "Official FMCSA context for household-goods mover complaints and escalation."),
    ("fmcsa.cargo_securement", "FMCSA Cargo Securement Rules", "https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules", "FMCSA", "Official FMCSA context for cargo securement principles."),
    ("usps.change_of_address", "USPS Change of Address", "https://moversguide.usps.com/", "USPS", "Official USPS context for change-of-address and mail-forwarding workflows."),
    ("usps.returns", "USPS Returns", "https://www.usps.com/business/returns.htm", "USPS", "Official USPS context for business returns workflows."),
    ("osha.materials_handling_storage", "OSHA Materials Handling and Storage", "https://www.osha.gov/materials-handling-storage", "OSHA", "Official OSHA context for materials handling, storage, and manual material movement safety."),
    ("osha.powered_industrial_trucks", "OSHA Powered Industrial Trucks", "https://www.osha.gov/powered-industrial-trucks", "OSHA", "Official OSHA context for forklifts and powered industrial truck safety."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("epa.used_oil_management", "EPA Managing, Reusing, and Recycling Used Oil", "https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil", "EPA", "Official EPA context for used oil management, reuse, recycling, and disposal pathways."),
    ("epa.mold", "EPA Mold", "https://www.epa.gov/mold", "EPA", "Official EPA context for mold, moisture, cleanup, and prevention guidance."),
    ("epa.bed_bugs", "EPA Bed Bugs", "https://www.epa.gov/bedbugs", "EPA", "Official EPA context for bed bug prevention and control."),
    ("fema.ready_business", "FEMA Ready Business", "https://www.ready.gov/business", "FEMA", "Official Ready Business context for continuity and preparedness planning."),
    ("ready.power_outages", "Ready.gov Power Outages", "https://www.ready.gov/power-outages", "Ready.gov", "Official Ready.gov context for power outage preparedness and response."),
    ("nfpa.life_safety_code", "NFPA 101 Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101", "NFPA", "Primary NFPA context for life-safety code requirements and occupancy safety."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations, commercial facilities, and Title III responsibilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative option programs."),
    ("ftc.cooling_off_rule", "FTC Cooling-Off Rule", "https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations", "U.S. Federal Trade Commission", "Official FTC legal-library context for certain off-premises sales cancellation rights."),
    ("cfpb.consumer_complaints", "CFPB Consumer Complaint Database", "https://www.consumerfinance.gov/data-research/consumer-complaints/", "CFPB", "Official CFPB context for consumer complaint data."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing and subscription memberships."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, payment collection, and invoice lifecycle."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for service orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles, contact data, and merchant customer records."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/reference/square/inventory-api", "Square", "Official Square API context for inventory counts, changes, and inventory state."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and pickup/delivery workflows."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("gs1.epcis", "GS1 EPCIS and CBV", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 standard context for event-based visibility, chain-of-custody, and item lifecycle data."),
    ("gs1.digital_link", "GS1 Digital Link", "https://ref.gs1.org/standards/digital-link/", "GS1", "Official GS1 context for web-resolvable product and asset identifiers."),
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
        "deterministic_first_path": str(spec.get("det", "collect_selfstorage_moving_packing_relocation_logistics_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_selfstorage_moving_packing_relocation_or_logistics_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "customer_unit_order_route_item_asset_or_move_scope_recorded",
            "authorization_safety_payment_privacy_claim_or_custody_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_unit_move_order_route_item_asset_or_claim_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_selfstorage_moving_packing_relocation_logistics_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_selfstorage_moving_packing_relocation_or_logistics_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_selfstorage_moving_packing_relocation_or_logistics_action_without_customer_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_address_unit_gate_payment_inventory_or_route_data_without_authorized_recipient_review",
                "treat_unreviewed_selfstorage_moving_packing_relocation_or_logistics_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "customer_unit_move_order_route_item_asset_or_claim_ref",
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
    {"id": "selfstorage.rental_agreement_unit_access_packet", "name": "Self-Storage Rental Agreement Unit Access Packet", "cat": "legal_ops", "score": 49, "sources": ["selfstorage.association", "stripe.subscriptions", "ftc.junk_fees_rule", "nist.privacy_framework"], "one": "Create self-storage rental packets with tenant, unit, term, access rules, rate/fees, recurring billing, cancellation, and privacy receipt.", "problem": "Agents need rental and access receipts before activating self-storage units.", "receipts": ["tenant_ref", "unit_ref", "rental_terms_status", "access_status", "decision"]},
    {"id": "selfstorage.tenant_identity_gate_code_packet", "name": "Self-Storage Tenant Identity Gate Code Packet", "cat": "security_compliance", "score": 49, "sources": ["selfstorage.association", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Issue storage access credentials with tenant identity, unit, gate code/token, expiration, authorized users, notification consent, and receipt.", "problem": "Agents need identity and access-token receipts before sending gate or unit access codes.", "receipts": ["tenant_ref", "unit_ref", "access_token_status", "authorized_user_status", "decision"]},
    {"id": "selfstorage.prohibited_items_hazmat_packet", "name": "Self-Storage Prohibited Items Hazmat Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.hazcom", "epa.used_oil_management", "selfstorage.association"], "one": "Screen storage contents for prohibited items with hazardous material caveat, customer acknowledgement, exception, and remediation receipt.", "problem": "Agents need prohibited-item receipts before accepting or renewing stored contents.", "receipts": ["tenant_ref", "unit_ref", "hazmat_screen_status", "acknowledgement_status", "decision"]},
    {"id": "selfstorage.climate_control_moisture_packet", "name": "Self-Storage Climate Control Moisture Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.mold", "ready.power_outages", "nist.privacy_framework"], "one": "Review climate-controlled units with humidity/moisture alert, power outage caveat, customer notice, inspection owner, and receipt.", "problem": "Agents need moisture and outage receipts before closing climate-control incidents or claims.", "receipts": ["unit_ref", "facility_ref", "moisture_status", "customer_notice_status", "decision"]},
    {"id": "selfstorage.delinquency_lien_auction_packet", "name": "Self-Storage Delinquency Lien Auction Packet", "cat": "human_approval_review", "score": 50, "sources": ["selfstorage.association", "stripe.invoicing", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Prepare delinquency and lien-auction packets with tenant, unit, balance, notices, cure window, hold reason, reviewer, and decision receipt.", "problem": "Agents need notice and reviewer receipts before escalating delinquent units or auctions.", "receipts": ["tenant_ref", "unit_ref", "delinquency_status", "notice_status", "decision"]},
    {"id": "selfstorage.move_in_inventory_condition_packet", "name": "Self-Storage Move-In Inventory Condition Packet", "cat": "context_verification", "score": 48, "sources": ["square.inventory", "gs1.epcis", "nist.privacy_framework"], "one": "Capture move-in condition with unit, inventory summary, photos/notes, lock/seal status, customer acknowledgement, and custody receipt.", "problem": "Agents need condition and custody receipts before later claims or move-out reconciliation.", "receipts": ["unit_ref", "inventory_ref", "condition_status", "custody_status", "decision"]},
    {"id": "selfstorage.unit_lock_cut_access_exception_packet", "name": "Self-Storage Unit Lock Cut Access Exception Packet", "cat": "security_compliance", "score": 49, "sources": ["selfstorage.association", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Review lock-cut or access exceptions with tenant, unit, reason, notice, authorized staff, evidence, and approval receipt.", "problem": "Agents need exception and authorization receipts before approving lock cuts or emergency access.", "receipts": ["unit_ref", "tenant_ref", "exception_reason", "approval_status", "decision"]},
    {"id": "selfstorage.insurance_declared_value_packet", "name": "Self-Storage Insurance Declared Value Packet", "cat": "finance_accounting", "score": 48, "sources": ["selfstorage.association", "stripe.invoicing", "nist.privacy_framework"], "one": "Record insurance or declared-value selections with tenant, unit, coverage choice, exclusions caveat, invoice state, and acknowledgement receipt.", "problem": "Agents need coverage receipts before claims, billing, or value representations.", "receipts": ["tenant_ref", "unit_ref", "coverage_status", "acknowledgement_status", "decision"]},
    {"id": "selfstorage.facility_safety_fire_access_packet", "name": "Self-Storage Facility Safety Fire Access Packet", "cat": "security_compliance", "score": 49, "sources": ["nfpa.life_safety_code", "fema.ready_business", "ada.title_iii", "access_board.ada_standards"], "one": "Inspect facility safety with egress, fire/life-safety caveat, accessible route, emergency plan, obstruction, and remediation receipt.", "problem": "Agents need facility safety receipts before opening areas or closing inspections.", "receipts": ["facility_ref", "inspection_ref", "egress_status", "accessibility_status", "decision"]},
    {"id": "selfstorage.pest_mold_bedbug_claim_packet", "name": "Self-Storage Pest Mold Bedbug Claim Packet", "cat": "human_approval_review", "score": 49, "sources": ["epa.mold", "epa.bed_bugs", "nist.privacy_framework"], "one": "Review pest, mold, or bedbug claims with unit, evidence, inspection, customer notice, remediation plan, privacy scope, and decision receipt.", "problem": "Agents need evidence and remediation receipts before accepting, denying, or closing storage claims.", "receipts": ["claim_ref", "unit_ref", "inspection_status", "remediation_status", "decision"]},
    {"id": "moving.mover_registration_estimate_packet", "name": "Moving Mover Registration Estimate Packet", "cat": "legal_ops", "score": 50, "sources": ["fmcsa.protect_your_move", "fmcsa.registered_mover_search", "ftc.junk_fees_rule"], "one": "Prepare moving estimates with mover registration check, customer, origin/destination, inventory scope, fees, valuation caveat, and receipt.", "problem": "Agents need mover and estimate receipts before quoting or booking moves.", "receipts": ["customer_ref", "mover_ref", "estimate_ref", "registration_status", "decision"]},
    {"id": "moving.household_goods_bill_lading_inventory_packet", "name": "Household Goods Bill of Lading Inventory Packet", "cat": "logistics_trade_customs", "score": 50, "sources": ["fmcsa.protect_your_move", "gs1.epcis", "square.orders"], "one": "Assemble household-goods move packets with inventory, bill of lading reference, pickup/delivery windows, valuation, custody events, and receipt.", "problem": "Agents need inventory and bill-of-lading receipts before releasing or closing moves.", "receipts": ["move_ref", "inventory_ref", "bill_of_lading_status", "custody_status", "decision"]},
    {"id": "moving.packing_fragile_high_value_packet", "name": "Moving Packing Fragile High Value Packet", "cat": "context_verification", "score": 49, "sources": ["fmcsa.protect_your_move", "gs1.digital_link", "nist.privacy_framework"], "one": "Track fragile and high-value items with declared value, packing method, photos, exception, customer acknowledgement, and custody receipt.", "problem": "Agents need high-value and fragile-item receipts before packing or claim review.", "receipts": ["move_ref", "item_ref", "declared_value_status", "packing_status", "decision"]},
    {"id": "moving.damage_loss_claim_packet", "name": "Moving Damage Loss Claim Packet", "cat": "human_approval_review", "score": 50, "sources": ["fmcsa.household_goods_complaints", "stripe.refunds", "nist.privacy_framework"], "one": "Process moving damage or loss claims with item, inventory evidence, delivery exception, customer notice, refund/adjustment path, and reviewer receipt.", "problem": "Agents need evidence and review receipts before accepting, denying, or escalating moving claims.", "receipts": ["claim_ref", "move_ref", "item_ref", "evidence_status", "decision"]},
    {"id": "moving.delivery_window_address_change_packet", "name": "Moving Delivery Window Address Change Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["google.maps_routes", "twilio.messaging_compliance", "usps.change_of_address", "nist.privacy_framework"], "one": "Manage delivery windows and address changes with route, new address, customer authorization, ETA, notice, and privacy receipt.", "problem": "Agents need address and route receipts before rerouting or notifying moving crews.", "receipts": ["move_ref", "route_ref", "address_change_status", "notification_status", "decision"]},
    {"id": "moving.local_route_crew_dispatch_packet", "name": "Moving Local Route Crew Dispatch Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "osha.materials_handling_storage", "twilio.messaging_compliance"], "one": "Dispatch moving crews with route, crew, job scope, customer contact consent, access notes, time window, and completion receipt.", "problem": "Agents need route and crew receipts before dispatching local moving work.", "receipts": ["job_ref", "crew_ref", "route_ref", "dispatch_status", "decision"]},
    {"id": "moving.heavy_item_stairs_elevator_risk_packet", "name": "Moving Heavy Item Stairs Elevator Risk Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.materials_handling_storage", "osha.ppe", "ada.title_iii"], "one": "Review heavy-item moves with item weight/size, stairs/elevator/access path, PPE/equipment, building rules, risk caveat, and approval receipt.", "problem": "Agents need physical-risk receipts before scheduling heavy-item movement.", "receipts": ["job_ref", "item_ref", "access_path_status", "ppe_status", "decision"]},
    {"id": "moving.storage_in_transit_release_packet", "name": "Moving Storage-In-Transit Release Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fmcsa.protect_your_move", "selfstorage.association", "square.orders"], "one": "Release storage-in-transit goods with move, storage location, balance, custody events, delivery authorization, exception, and receipt.", "problem": "Agents need custody and payment receipts before releasing stored household goods.", "receipts": ["move_ref", "storage_ref", "custody_status", "release_status", "decision"]},
    {"id": "packing.materials_box_label_hazmat_packet", "name": "Packing Materials Box Label Hazmat Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.hazcom", "fmcsa.cargo_securement", "gs1.digital_link"], "one": "Prepare packing materials and labels with box type, contents class, fragile/hazmat caveat, seal/label, and receipt.", "problem": "Agents need label and hazmat receipts before releasing packed boxes to movers.", "receipts": ["box_ref", "item_class_ref", "label_status", "hazmat_caveat_status", "decision"]},
    {"id": "packing.inventory_photo_manifest_packet", "name": "Packing Inventory Photo Manifest Packet", "cat": "data_validation", "score": 49, "sources": ["gs1.epcis", "square.inventory", "nist.privacy_framework"], "one": "Build packing manifests with photo evidence, item IDs, box IDs, room, custody event, sensitive-item caveat, and receipt.", "problem": "Agents need manifest and custody receipts before moving, storing, or claim handling.", "receipts": ["manifest_ref", "box_ref", "item_ref", "custody_status", "decision"]},
    {"id": "relocation.change_address_mail_forwarding_packet", "name": "Relocation Change Address Mail Forwarding Packet", "cat": "context_verification", "score": 48, "sources": ["usps.change_of_address", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Coordinate relocation address changes with old/new address, mail-forwarding status, customer authorization, notification, and privacy receipt.", "problem": "Agents need address authorization receipts before assisting relocation or mail-forwarding work.", "receipts": ["customer_ref", "old_address_ref", "new_address_ref", "authorization_status", "decision"]},
    {"id": "relocation.accessibility_accommodation_moving_packet", "name": "Relocation Accessibility Accommodation Moving Packet", "cat": "human_approval_review", "score": 48, "sources": ["ada.title_iii", "access_board.ada_standards", "nist.privacy_framework"], "one": "Review relocation accommodations with customer request, access path, building/service constraints, privacy scope, staff instructions, and approval receipt.", "problem": "Agents need accommodation receipts before assigning crews or changing move plans.", "receipts": ["customer_ref", "move_ref", "accommodation_status", "approval_status", "decision"]},
    {"id": "locallogistics.pickup_delivery_proof_packet", "name": "Local Logistics Pickup Delivery Proof Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "usps.returns", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Capture local logistics proof with pickup/delivery stop, address scope, item count, photo/signature/PIN, contact consent, and receipt.", "problem": "Agents need proof and privacy receipts before marking local jobs complete.", "receipts": ["route_ref", "stop_ref", "proof_status", "privacy_scope", "decision"]},
    {"id": "locallogistics.route_dispatch_access_instruction_packet", "name": "Local Logistics Route Dispatch Access Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["google.maps_routes", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Dispatch local logistics routes with access instructions, time window, driver, customer notice, location scope, and exception receipt.", "problem": "Agents need route and access receipts before dispatching drivers or sending notices.", "receipts": ["route_ref", "driver_ref", "access_instruction_status", "notification_status", "decision"]},
    {"id": "locallogistics.item_chain_of_custody_exception_packet", "name": "Local Logistics Item Chain of Custody Exception Packet", "cat": "human_approval_review", "score": 49, "sources": ["gs1.epcis", "square.orders", "nist.privacy_framework"], "one": "Resolve local logistics custody exceptions with item, order, scan/event history, exception type, authorized recipient, and decision receipt.", "problem": "Agents need custody exception receipts before refunding, rerouting, or closing item disputes.", "receipts": ["item_ref", "order_ref", "exception_status", "authorized_recipient_status", "decision"]},
]

QUARANTINE = [
    {"item": "Self-storage rental, unit access, gate code, delinquency, lien auction, lock cut, insurance, or facility access action completed without tenant identity, unit, terms, notices, authorization, access token, and reviewer receipts", "url": URLS["selfstorage.association"], "reason": "Self-storage workflows combine property access, recurring billing, unit custody, notices, delinquency, and privacy risk.", "risk": "privacy", "safe_alternative": "Use rental agreement, tenant identity/gate code, delinquency/lien, lock-cut, insurance, and facility safety packets."},
    {"item": "Self-storage prohibited item, hazmat, climate, mold, bedbug, moisture, power outage, fire, or facility safety action completed without source caveat, inspection evidence, customer notice, remediation owner, and safety receipts", "url": URLS["osha.hazcom"], "reason": "Storage facilities can contain hazardous materials, moisture, pests, fire/life-safety risks, and customer-property claims.", "risk": "unsafe", "safe_alternative": "Use prohibited item/hazmat, climate/moisture, facility safety/fire/access, and pest/mold/bedbug claim packets."},
    {"item": "Mover estimate, registration, bill of lading, inventory, high-value item, valuation, damage claim, delivery window, or address change action completed without mover registration/source, customer authorization, inventory, fees, valuation, custody, and claim receipts", "url": URLS["fmcsa.protect_your_move"], "reason": "Moving workflows have high consumer-protection, custody, valuation, address, and damage/loss risk.", "risk": "unsafe", "safe_alternative": "Use mover registration/estimate, bill of lading/inventory, fragile/high-value, damage/loss claim, and delivery window packets."},
    {"item": "Packing, heavy item, stairs/elevator, crew dispatch, route, storage-in-transit, or material handling action completed without item weight/size, access path, PPE/equipment, label, custody, dispatch, and release receipts", "url": URLS["osha.materials_handling_storage"], "reason": "Packing and moving tasks can injure workers or lose chain-of-custody without physical-risk and manifest evidence.", "risk": "unsafe", "safe_alternative": "Use heavy item/stairs/elevator, packing materials/labels, inventory photo manifest, local route crew dispatch, and storage-in-transit packets."},
    {"item": "Relocation, local logistics, pickup/delivery proof, driver access instruction, address/mail forwarding, or custody exception action completed without customer authorization, address/location scope, route, driver, proof event, authorized recipient, and privacy receipts", "url": URLS["nist.privacy_framework"], "reason": "Relocation and local logistics workflows expose customer addresses, access notes, routes, item contents, and recipient data.", "risk": "privacy", "safe_alternative": "Use relocation change-address, accessibility accommodation, pickup/delivery proof, route dispatch, and item chain-of-custody exception packets."},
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
    marker = "## Batch 91 - Personal storage, self-storage, moving services, packing, relocation, and local logistics workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Self Storage Association context, FMCSA Protect Your Move, registered mover search, household-goods complaints, cargo securement, USPS change-of-address and returns, OSHA materials handling, powered industrial trucks, slips/trips/falls, HazCom, PPE, EPA used-oil, mold, and bed bug contexts, FEMA/Ready, NFPA life safety, ADA/Access Board, FTC fee/negative-option/cooling-off, CFPB complaints, Stripe, PCI, Square, Google Routes, Twilio, NIST, and GS1 contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["self-storage rental access and delinquency workflow", "moving estimate inventory claim workflow", "packing manifest chain-of-custody workflow", "relocation address accommodation workflow", "local logistics route proof workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["self-storage gate code endpoint", "mover registration estimate endpoint", "packing photo manifest endpoint", "relocation mail forwarding endpoint", "local delivery proof endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["storage delinquency notice worker", "storage climate moisture alert worker", "moving custody exception worker", "packing manifest reconciliation worker", "local logistics route dispatch worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["self-storage lien notice reviewer", "moving estimate disclosure reviewer", "fragile high-value packing reviewer", "relocation privacy reviewer", "local logistics proof reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["self-storage unit access MCP tool", "moving inventory MCP tool", "packing manifest MCP tool", "relocation address MCP tool", "local logistics proof MCP tool"])
    write_json(ROOT / "catalog" / "selfstorage-moving-packing-relocation-local-logistics-patterns.json", {"schema": "common-capability-actions.selfstorage_moving_packing_relocation_local_logistics_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "selfstorage-moving-packing-relocation-local-logistics-worker-actions.md").write_text(f"""# Self-Storage, Moving, Packing, Relocation, And Local Logistics Worker Actions

Batch 91 completed: `{NOW}`

This slice adds self-storage rental/access, tenant gate-code identity, prohibited
items/hazmat, climate-control moisture alerts, delinquency/lien auction review,
move-in inventory condition, lock-cut access exceptions, insurance/declared
value, facility safety/fire/access, pest/mold/bedbug claims, mover
registration/estimates, household-goods bill of lading and inventory, fragile
high-value packing, moving damage/loss claims, delivery-window address changes,
local route crew dispatch, heavy-item stairs/elevator risk, storage-in-transit
release, packing material labels and hazmat caveats, inventory photo manifests,
relocation mail forwarding, accessibility accommodations, pickup/delivery proof,
route dispatch access instructions, and item custody exceptions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Self-storage workflows need tenant, unit, terms, gate/access, prohibited item,
  billing, notice, lock-cut, insurance, fire/life-safety, and claim receipts.
- Moving workflows need mover registration, estimate, bill of lading,
  household-goods inventory, valuation, high-value item, route, delivery window,
  storage-in-transit, and damage/loss receipts.
- Packing workflows need item IDs, boxes, labels, photos, fragile/hazmat
  caveats, custody events, and customer acknowledgement receipts.
- Relocation and local logistics workflows need address authorization,
  accommodation, route, driver, access instruction, proof, recipient, and
  privacy receipts.

## Honest Gaps

- No package was installed and no Self Storage Association, FMCSA, USPS, OSHA,
  EPA, FEMA, Ready.gov, NFPA, ADA, Access Board, FTC, CFPB, Stripe, PCI,
  Square, Google Routes, Twilio, NIST, GS1, cloud resource, paid API, secret,
  browser, container, self-storage system, mover platform, packing system,
  relocation system, local logistics system, POS, payment processor, or
  production moving/storage system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any storage, moving, packing, relocation,
  local logistics, payment, routing, or notification integration is configured
  or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "selfstorage-moving-packing-relocation-local-logistics.md"
    marker = "## Batch 91 Expansion"
    text = path.read_text() if path.exists() else "# Self-Storage / Moving / Packing / Relocation / Local Logistics Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Self-storage: rental agreements, gate codes, prohibited items, climate
  moisture, delinquency/lien review, move-in inventory, lock cuts, insurance,
  facility safety, and pest/mold/bedbug claims.
- Moving: mover registration, estimates, household-goods inventory, bill of
  lading, fragile/high-value packing, damage/loss claims, address changes,
  crew dispatch, heavy-item risk, and storage-in-transit release.
- Packing and manifests: box labels, hazmat caveats, photos, declared value,
  EPCIS-style custody events, and customer acknowledgement.
- Relocation and local logistics: mail forwarding, accessibility
  accommodations, pickup/delivery proof, route access instructions, and
  item chain-of-custody exceptions.

Representative Batch 91 action IDs:

{action_ids}

Primary Batch 91 report:

```text
/home/username/code_projects/common-capability-actions/reports/selfstorage-moving-packing-relocation-local-logistics-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 91 added personal storage, self-storage, moving services, packing,
relocation, and local logistics workflow actions. High-fit additions include
self-storage rental/access, tenant gate-code identity, prohibited items/hazmat,
climate moisture, delinquency/lien auction review, move-in inventory condition,
lock-cut exceptions, insurance/declared value, facility safety/fire/access,
pest/mold/bedbug claims, mover registration/estimates, household-goods bill of
lading and inventory, fragile/high-value packing, damage/loss claims, delivery
window address changes, local route dispatch, heavy-item access risk,
storage-in-transit release, packing labels, photo manifests, mail forwarding,
accessibility accommodations, pickup/delivery proof, route access instructions,
and custody exceptions.

Strategic finding:

Teleon should treat storage and moving work as custody, access, estimate,
valuation, notice, safety, route, address, claim, and privacy-boundary work.
Agents need tenant, customer, unit, gate token, item, box, inventory, mover,
crew, route, address, vehicle, claim, payment, notice, and source receipts
before granting access, packing, moving, storing, billing, auctioning, releasing,
rerouting, refunding, or closing work.

No packages were installed. No Self Storage Association, FMCSA, USPS, OSHA,
EPA, FEMA, Ready.gov, NFPA, ADA, Access Board, FTC, CFPB, Stripe, PCI, Square,
Google Routes, Twilio, NIST, GS1, cloud, paid API, secret, browser, container,
self-storage system, mover platform, packing system, relocation system, local
logistics system, POS, payment processor, or production moving/storage system
was used by this batch.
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
        "Self Storage Association context, FMCSA Protect Your Move, registered mover search, household-goods complaints, cargo securement, USPS change-of-address/returns, OSHA materials handling, powered industrial trucks, slips/trips/falls, HazCom, PPE, EPA used-oil/mold/bed bugs, FEMA/Ready, NFPA life safety, ADA/Access Board, FTC fee/negative-option/cooling-off, CFPB complaints, Stripe, PCI, Square, Google Routes, Twilio, NIST, and GS1 sources",
        "Self-storage workflows covering rental agreements, gate codes, prohibited items, climate moisture, delinquency/lien review, move-in inventory, lock cuts, insurance, facility safety, and pest/mold/bedbug claims",
        "Moving, packing, relocation, and local logistics workflows covering mover registration, estimates, bill of lading, household inventory, fragile/high-value packing, claims, address changes, dispatch, heavy-item risk, storage-in-transit, box labels, photo manifests, mail forwarding, accessibility, proof, and custody exceptions",
    ]
    state["batch_91"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/selfstorage-moving-packing-relocation-local-logistics-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_91"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 91 - Personal storage, self-storage, moving services, packing, relocation, and local logistics workflows"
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
- Added `catalog/selfstorage-moving-packing-relocation-local-logistics-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/selfstorage-moving-packing-relocation-local-logistics-worker-actions.md`.
- Added `use-cases/selfstorage-moving-packing-relocation-local-logistics.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Self-storage workflows need tenant, unit, terms, gate/access, prohibited item,
  billing, notice, lock-cut, insurance, fire/life-safety, and claim receipts.
- Moving workflows need mover registration, estimate, bill of lading, inventory,
  valuation, high-value item, route, delivery window, storage-in-transit, and
  damage/loss receipts.
- Packing workflows need item IDs, boxes, labels, photos, fragile/hazmat
  caveats, custody events, and customer acknowledgement receipts.
- Relocation and local logistics workflows need address authorization,
  accommodation, route, driver, access instruction, proof, recipient, and
  privacy receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Self Storage Association, FMCSA, USPS, OSHA, EPA, FEMA, Ready.gov, NFPA,
  ADA, Access Board, FTC, CFPB, Stripe, PCI, Square, Google Routes, Twilio,
  NIST, GS1, cloud resource, paid API, secret, browser, container,
  self-storage system, mover platform, packing system, relocation system, local
  logistics system, POS, payment processor, or production moving/storage system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 91" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 91

Completed personal storage, self-storage, moving services, packing, relocation,
and local logistics workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/selfstorage-moving-packing-relocation-local-logistics-worker-actions.md
```

New high-fit self-storage, moving, packing, relocation, and local logistics
candidates:

- `selfstorage.rental_agreement_unit_access_packet`
- `selfstorage.tenant_identity_gate_code_packet`
- `selfstorage.prohibited_items_hazmat_packet`
- `selfstorage.delinquency_lien_auction_packet`
- `selfstorage.move_in_inventory_condition_packet`
- `selfstorage.unit_lock_cut_access_exception_packet`
- `selfstorage.facility_safety_fire_access_packet`
- `moving.mover_registration_estimate_packet`
- `moving.household_goods_bill_lading_inventory_packet`
- `moving.packing_fragile_high_value_packet`
- `moving.damage_loss_claim_packet`
- `moving.delivery_window_address_change_packet`
- `moving.heavy_item_stairs_elevator_risk_packet`
- `packing.inventory_photo_manifest_packet`
- `relocation.change_address_mail_forwarding_packet`
- `relocation.accessibility_accommodation_moving_packet`
- `locallogistics.pickup_delivery_proof_packet`
- `locallogistics.item_chain_of_custody_exception_packet`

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
