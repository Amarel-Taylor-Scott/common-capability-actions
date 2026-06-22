#!/usr/bin/env python3
"""Append Batch 90 laundry, dry cleaning, textile, uniform, locker, and pickup-delivery actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 90
SLICE = "laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows"
NEXT_SLICE = "personal storage, self-storage, moving services, packing, relocation, and local logistics workflows"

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
    ("ftc.care_labeling_rule", "FTC Care Labeling Rule", "https://www.ftc.gov/legal-library/browse/rules/care-labeling-textile-wearing-apparel-certain-piece-goods", "U.S. Federal Trade Commission", "Official FTC legal-library context for textile, wearing apparel, and piece-goods care labeling."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative option programs."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("cpsc.flammable_fabrics_act", "CPSC Flammable Fabrics Act", "https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Flammable-Fabrics-Act", "U.S. Consumer Product Safety Commission", "Official CPSC context for flammable fabrics requirements and textile fire-safety caveats."),
    ("cdc.laundry_bedding_infection_control", "CDC Laundry and Bedding Infection Control", "https://www.cdc.gov/infection-control/hcp/environmental-control/laundry-bedding.html", "CDC", "Official CDC environmental infection-control context for laundry and bedding in health-care settings."),
    ("osha.bloodborne_pathogens", "OSHA Bloodborne Pathogens", "https://www.osha.gov/bloodborne-pathogens", "OSHA", "Official OSHA context for bloodborne pathogen exposure controls."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("epa.safer_choice", "EPA Safer Choice", "https://www.epa.gov/saferchoice", "EPA", "Official EPA Safer Choice context for safer chemical product selection."),
    ("epa.npdes_industrial_stormwater", "EPA Stormwater Discharges from Industrial Activities", "https://www.epa.gov/npdes/stormwater-discharges-industrial-activities", "EPA", "Official EPA NPDES context for industrial stormwater discharges and permit-related concepts."),
    ("ecfr.40_cfr_63_subpart_m", "40 CFR Part 63 Subpart M Dry Cleaning Facilities", "https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-M", "eCFR", "Official eCFR context for perchloroethylene dry cleaning facility national emission standards."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for service orders, line items, taxes, fees, discounts, and fulfillment-adjacent records."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles, contact data, and merchant customer records."),
    ("square.inventory", "Square Inventory API", "https://developer.squareup.com/reference/square/inventory-api", "Square", "Official Square API context for inventory counts, changes, and inventory state."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for payment disputes and evidence records."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing and subscription memberships."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, payment collection, and invoice lifecycle."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("google.maps_routes", "Google Routes API", "https://developers.google.com/maps/documentation/routes", "Google", "Official Google Routes API context for route calculation and pickup/delivery workflows."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations, commercial facilities, and Title III responsibilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("gs1.epcis", "GS1 EPCIS and CBV", "https://ref.gs1.org/standards/epcis/", "GS1", "Official GS1 standard context for event-based visibility, chain-of-custody, and item lifecycle data."),
    ("gs1.digital_link", "GS1 Digital Link", "https://ref.gs1.org/standards/digital-link/", "GS1", "Official GS1 context for web-resolvable product and asset identifiers."),
    ("usps.returns", "USPS Returns", "https://www.usps.com/business/returns.htm", "USPS", "Official USPS context for business returns workflows."),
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
        "deterministic_first_path": str(spec.get("det", "collect_laundry_drycleaning_textile_uniform_locker_delivery_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_laundry_drycleaning_textile_uniform_locker_or_delivery_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "customer_item_order_route_locker_uniform_or_textile_scope_recorded",
            "care_label_safety_payment_privacy_claim_or_delivery_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_item_order_route_locker_uniform_or_claim_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_laundry_drycleaning_textile_uniform_locker_delivery_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_laundry_drycleaning_textile_uniform_locker_or_delivery_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_laundry_drycleaning_textile_uniform_locker_or_delivery_action_without_customer_authorization_source_scope_and_reviewer_receipts",
                "expose_customer_item_location_payment_healthcare_linen_or_uniform_data_without_authorized_recipient_review",
                "treat_unreviewed_laundry_drycleaning_textile_uniform_locker_or_delivery_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "customer_item_order_route_locker_uniform_or_claim_ref",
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
    {"id": "laundry.order_intake_care_label_packet", "name": "Laundry Order Intake Care Label Packet", "cat": "context_verification", "score": 49, "sources": ["ftc.care_labeling_rule", "square.orders", "nist.privacy_framework"], "one": "Capture laundry orders with customer, item count, care-label caveat, preferences, declared value, privacy scope, and receipt.", "problem": "Agents need care-label and intake receipts before accepting garments or quoting services.", "receipts": ["customer_ref", "order_ref", "care_label_status", "privacy_scope", "decision"]},
    {"id": "laundry.wash_fold_sorting_preference_packet", "name": "Wash Fold Sorting Preference Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ftc.care_labeling_rule", "cdc.laundry_bedding_infection_control", "square.customers_api"], "one": "Coordinate wash/fold sorting with color/fabric preference, allergen/fragrance note, household grouping, sanitation caveat, and closeout receipt.", "problem": "Agents need sorting and preference receipts before batching or returning wash/fold orders.", "receipts": ["customer_ref", "order_ref", "sorting_status", "preference_status", "decision"]},
    {"id": "laundry.stain_treatment_consent_packet", "name": "Laundry Stain Treatment Consent Packet", "cat": "human_approval_review", "score": 49, "sources": ["epa.safer_choice", "osha.hazcom", "osha.ppe"], "one": "Review stain treatment with fabric/care label, chemical/product, SDS/PPE, risk caveat, customer consent, and result receipt.", "problem": "Agents need chemical and consent receipts before attempting stain treatment.", "receipts": ["item_ref", "chemical_ref", "consent_status", "ppe_status", "decision"]},
    {"id": "laundry.lost_damaged_item_claim_packet", "name": "Laundry Lost Damaged Item Claim Packet", "cat": "human_approval_review", "score": 49, "sources": ["square.disputes_api", "stripe.refunds", "nist.privacy_framework"], "one": "Process lost or damaged item claims with order, item description, intake evidence, customer notice, refund/credit route, and reviewer receipt.", "problem": "Agents need evidence receipts before refunding, denying, or escalating item claims.", "receipts": ["claim_ref", "order_ref", "item_ref", "refund_status", "decision"]},
    {"id": "laundry.subscription_pickup_billing_packet", "name": "Laundry Subscription Pickup Billing Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.subscriptions", "ftc.negative_option_rule", "twilio.messaging_compliance"], "one": "Manage laundry subscriptions with customer, pickup cadence, recurring terms, cancellation path, reminder consent, invoice state, and receipt.", "problem": "Agents need recurring-billing and pickup receipts before activating or renewing laundry plans.", "receipts": ["customer_ref", "subscription_ref", "pickup_schedule_ref", "billing_status", "decision"]},
    {"id": "laundry.payment_refund_dispute_packet", "name": "Laundry Payment Refund Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["pci.dss_standards", "stripe.refunds", "square.disputes_api"], "one": "Handle laundry payment disputes with order, payment, item/claim evidence, refund/adjustment, PCI caveat, and decision receipt.", "problem": "Agents need payment and evidence receipts before refunding or disputing charges.", "receipts": ["payment_ref", "order_ref", "claim_ref", "pci_scope_status", "decision"]},
    {"id": "laundry.water_discharge_housekeeping_packet", "name": "Laundry Water Discharge Housekeeping Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.npdes_industrial_stormwater", "osha.slips_trips_falls", "osha.recordkeeping"], "one": "Track laundry housekeeping with wet-floor hazards, discharge/stormwater caveat, lint/debris controls, incident status, and closeout receipt.", "problem": "Agents need facility safety and discharge receipts before closing laundry housekeeping tasks.", "receipts": ["facility_ref", "housekeeping_ref", "hazard_status", "discharge_caveat_status", "decision"]},
    {"id": "drycleaning.garment_care_label_acceptance_packet", "name": "Dry Cleaning Garment Care Label Acceptance Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.care_labeling_rule", "ecfr.40_cfr_63_subpart_m", "osha.hazcom"], "one": "Accept dry-cleaning items with care-label method, solvent caveat, customer acknowledgement, risk note, and intake receipt.", "problem": "Agents need care-label and dry-cleaning method receipts before accepting specialty garments.", "receipts": ["customer_ref", "garment_ref", "care_method_status", "acknowledgement_status", "decision"]},
    {"id": "drycleaning.perc_solvent_air_rule_packet", "name": "Dry Cleaning Perc Solvent Air Rule Packet", "cat": "security_compliance", "score": 50, "sources": ["ecfr.40_cfr_63_subpart_m", "osha.hazcom", "epa.safer_choice"], "one": "Track dry-cleaning solvent controls with machine, solvent type, leak/inspection note, emissions rule caveat, staff owner, and receipt.", "problem": "Agents need solvent and emissions-rule receipts before closing dry-cleaning equipment tasks.", "receipts": ["machine_ref", "solvent_ref", "inspection_status", "rule_caveat_status", "decision"]},
    {"id": "drycleaning.spotting_chemical_sds_ppe_packet", "name": "Dry Cleaning Spotting Chemical SDS PPE Packet", "cat": "security_compliance", "score": 49, "sources": ["ecfr.40_cfr_63_subpart_m", "osha.hazcom", "osha.ppe"], "one": "Review spotting chemicals with garment, chemical/SDS, ventilation caveat, PPE, staff acknowledgement, customer risk note, and receipt.", "problem": "Agents need SDS/PPE receipts before applying spotting agents.", "receipts": ["garment_ref", "chemical_ref", "sds_status", "ppe_status", "decision"]},
    {"id": "drycleaning.preexisting_damage_discoloration_packet", "name": "Dry Cleaning Preexisting Damage Discoloration Packet", "cat": "context_verification", "score": 48, "sources": ["ftc.care_labeling_rule", "square.orders", "nist.privacy_framework"], "one": "Record preexisting garment damage with item photos/notes, stains, discoloration, care-label caveat, customer acknowledgement, and receipt.", "problem": "Agents need condition receipts before processing or adjudicating damage claims.", "receipts": ["garment_ref", "order_ref", "condition_status", "acknowledgement_status", "decision"]},
    {"id": "drycleaning.specialty_item_flammability_packet", "name": "Dry Cleaning Specialty Item Flammability Packet", "cat": "security_compliance", "score": 49, "sources": ["cpsc.flammable_fabrics_act", "ftc.care_labeling_rule"], "one": "Review specialty textiles with care label, fabric/fire caveat, embellishments, cleaning method, customer acknowledgement, and approval receipt.", "problem": "Agents need flammability and care-method receipts before handling specialty textile items.", "receipts": ["item_ref", "fabric_status", "care_method_status", "approval_status", "decision"]},
    {"id": "textile.healthcare_linen_infection_control_packet", "name": "Healthcare Linen Infection Control Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.laundry_bedding_infection_control", "osha.bloodborne_pathogens", "nist.privacy_framework"], "one": "Coordinate healthcare linen handling with source unit, soiled/clean separation, exposure caveat, bagging/transport, privacy scope, and receipt.", "problem": "Agents need infection-control receipts before routing or closing healthcare linen work.", "receipts": ["linen_batch_ref", "source_unit_ref", "infection_control_status", "privacy_scope", "decision"]},
    {"id": "textile.soiled_linen_biohazard_transport_packet", "name": "Soiled Linen Biohazard Transport Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.laundry_bedding_infection_control", "osha.bloodborne_pathogens", "twilio.messaging_compliance"], "one": "Track soiled linen transport with container/bagging, exposure flag, route, handler, notification, exception, and receipt.", "problem": "Agents need exposure and transport receipts before moving or closing soiled-linen batches.", "receipts": ["linen_batch_ref", "transport_ref", "exposure_status", "handler_status", "decision"]},
    {"id": "textile.repair_alteration_measurement_packet", "name": "Textile Repair Alteration Measurement Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ftc.care_labeling_rule", "square.orders"], "one": "Prepare alteration work with measurements, garment condition, care label, repair scope, customer approval, fitting schedule, and receipt.", "problem": "Agents need measurement and scope receipts before routing alteration work.", "receipts": ["garment_ref", "order_ref", "measurement_status", "approval_status", "decision"]},
    {"id": "textile.inventory_barcode_epcis_packet", "name": "Textile Inventory Barcode EPCIS Packet", "cat": "data_validation", "score": 49, "sources": ["gs1.epcis", "gs1.digital_link", "square.inventory", "nist.privacy_framework"], "one": "Track textile inventory with item ID, barcode/digital link, lifecycle event, location, custody, retention, and receipt.", "problem": "Agents need chain-of-custody receipts before moving, retiring, or billing textile assets.", "receipts": ["textile_asset_ref", "event_ref", "location_status", "custody_status", "decision"]},
    {"id": "uniforms.employee_issue_return_packet", "name": "Uniform Employee Issue Return Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.customers_api", "square.inventory", "nist.privacy_framework"], "one": "Issue and return uniforms with employee/customer, item ID, size, condition, deposit/charge caveat, return due date, and receipt.", "problem": "Agents need issue/return receipts before charging, replacing, or reassigning uniforms.", "receipts": ["employee_or_customer_ref", "uniform_ref", "issue_status", "return_status", "decision"]},
    {"id": "uniforms.ppe_flame_resistant_care_packet", "name": "Uniform PPE Flame-Resistant Care Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.ppe", "cpsc.flammable_fabrics_act", "ftc.care_labeling_rule"], "one": "Review PPE or flame-resistant uniform care with garment, assigned role, care limits, retirement criteria, contamination caveat, and receipt.", "problem": "Agents need PPE and care-limit receipts before washing, retiring, or reissuing protective uniforms.", "receipts": ["uniform_ref", "role_ref", "care_limit_status", "retirement_status", "decision"]},
    {"id": "uniforms.size_fit_role_assignment_packet", "name": "Uniform Size Fit Role Assignment Packet", "cat": "context_verification", "score": 48, "sources": ["osha.ppe", "nist.privacy_framework", "square.orders"], "one": "Assign uniforms with role, size/fit, safety/PPE caveat, accommodation/privacy scope, order, and approval receipt.", "problem": "Agents need size, role, and safety receipts before assigning uniforms.", "receipts": ["employee_or_customer_ref", "uniform_ref", "role_status", "fit_status", "decision"]},
    {"id": "uniforms.soiled_biohazard_return_packet", "name": "Uniform Soiled Biohazard Return Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.laundry_bedding_infection_control", "osha.bloodborne_pathogens"], "one": "Process soiled or biohazard uniform returns with contamination flag, bagging, handler PPE, cleaning route, exception, and receipt.", "problem": "Agents need contamination and handling receipts before routing or reissuing uniforms.", "receipts": ["uniform_ref", "return_ref", "contamination_status", "handler_status", "decision"]},
    {"id": "lockers.smart_locker_access_release_packet", "name": "Smart Locker Access Release Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.privacy_framework", "twilio.messaging_compliance", "square.orders"], "one": "Release locker orders with customer, order, locker ID, access code/token, expiration, pickup event, and privacy receipt.", "problem": "Agents need access and privacy receipts before sending locker pickup codes.", "receipts": ["customer_ref", "order_ref", "locker_ref", "access_status", "decision"]},
    {"id": "lockers.failed_pickup_exception_packet", "name": "Locker Failed Pickup Exception Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "stripe.refunds", "nist.privacy_framework"], "one": "Handle failed locker pickups with order, attempt, expiration, customer notice, refund/return/reschedule path, and exception receipt.", "problem": "Agents need exception receipts before rescheduling, refunding, or removing locker orders.", "receipts": ["order_ref", "locker_ref", "attempt_status", "exception_status", "decision"]},
    {"id": "lockers.accessibility_placement_packet", "name": "Locker Accessibility Placement Packet", "cat": "security_compliance", "score": 48, "sources": ["ada.title_iii", "access_board.ada_standards", "nist.privacy_framework"], "one": "Review locker placement with accessible route, reach range caveat, obstruction, signage, customer accommodation path, and receipt.", "problem": "Agents need accessibility receipts before deploying or assigning customer lockers.", "receipts": ["locker_ref", "site_ref", "accessibility_status", "remediation_status", "decision"]},
    {"id": "pickupdelivery.route_window_proof_packet", "name": "Pickup Delivery Route Window Proof Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "twilio.messaging_compliance", "nist.privacy_framework", "usps.returns"], "one": "Coordinate pickup/delivery routes with customer, address scope, route, time window, proof event, contact consent, and receipt.", "problem": "Agents need route and contact receipts before dispatching local pickup/delivery work.", "receipts": ["route_ref", "customer_ref", "address_scope", "proof_status", "decision"]},
    {"id": "pickupdelivery.driver_handoff_chain_packet", "name": "Pickup Delivery Driver Handoff Chain Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["google.maps_routes", "square.orders", "nist.privacy_framework"], "one": "Track pickup/delivery handoffs with order, driver, bag count, route stop, custody transfer, exception, and closeout receipt.", "problem": "Agents need chain-of-custody receipts before marking local pickup or delivery complete.", "receipts": ["order_ref", "driver_ref", "handoff_ref", "custody_status", "decision"]},
]

QUARANTINE = [
    {"item": "Laundry intake, sorting, wash/fold, subscription, refund, claim, or pickup action completed without customer, item count, care-label caveat, preferences, declared value, billing terms, and reviewer receipts", "url": URLS["ftc.care_labeling_rule"], "reason": "Laundry workflows can mis-handle garments, recurring billing, claims, and customer privacy without intake and care-label receipts.", "risk": "privacy", "safe_alternative": "Use laundry intake, wash/fold sorting, subscription billing, refund/dispute, and pickup route packets."},
    {"item": "Dry-cleaning care-label, solvent, spotting, chemical, preexisting damage, or specialty textile action completed without care method, solvent/air-rule caveat, SDS/PPE, customer acknowledgement, and condition receipts", "url": URLS["ecfr.40_cfr_63_subpart_m"], "reason": "Dry-cleaning workflows can create garment, solvent, emissions, worker-safety, and damage-claim risk.", "risk": "unsafe", "safe_alternative": "Use dry-cleaning care-label, perc solvent, spotting chemical, preexisting damage, and specialty item packets."},
    {"item": "Healthcare linen, soiled linen, biohazard transport, uniform contamination, or reissue action completed without infection-control source, bagging/transport status, exposure caveat, handler/PPE, and privacy receipts", "url": URLS["cdc.laundry_bedding_infection_control"], "reason": "Healthcare linen and contaminated uniform workflows require infection-control and exposure-boundary evidence.", "risk": "unsafe", "safe_alternative": "Use healthcare linen infection-control, soiled linen transport, and soiled biohazard uniform return packets."},
    {"item": "Uniform issue, return, PPE/flame-resistant care, fit, role assignment, or textile inventory action completed without employee/customer, item ID, size/fit, role, care limits, retirement criteria, custody, and approval receipts", "url": URLS["osha.ppe"], "reason": "Uniform and textile inventory workflows affect worker safety, chain of custody, fit, deposits, and replacement decisions.", "risk": "unsafe", "safe_alternative": "Use uniform issue/return, PPE flame-resistant care, size/fit assignment, and textile EPCIS packets."},
    {"item": "Smart locker, failed pickup, access code, route window, proof, driver handoff, contactless delivery, or local delivery action completed without order, customer, address/location scope, access token, expiration, proof event, and authorized recipient receipts", "url": URLS["nist.privacy_framework"], "reason": "Locker and pickup-delivery workflows expose customer location, access credentials, order contents, and custody events.", "risk": "privacy", "safe_alternative": "Use smart locker access, failed pickup exception, locker accessibility, route proof, and driver handoff chain packets."},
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
    marker = "## Batch 90 - Laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for FTC care labeling and negative-option/fee contexts; CPSC flammable fabrics; CDC laundry/bedding infection control; OSHA bloodborne pathogens, HazCom, PPE, slips/trips/falls, and recordkeeping; EPA Safer Choice and NPDES industrial stormwater; eCFR dry-cleaning perchloroethylene standards; Square, Stripe, PCI, Google Routes, Twilio, NIST, ADA, Access Board, GS1, and USPS operational contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["laundry care-label intake and claim workflow", "dry cleaning solvent and garment-condition workflow", "healthcare linen infection-control workflow", "uniform issue return and PPE care workflow", "smart locker pickup delivery chain workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["laundry order intake endpoint", "dry cleaning chemical SDS endpoint", "linen biohazard transport endpoint", "uniform issue return endpoint", "smart locker access code endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["wash fold sorting worker", "dry cleaning solvent inspection worker", "textile inventory EPCIS worker", "locker failed pickup exception worker", "pickup delivery route proof worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["care label caveat reviewer", "garment damage evidence reviewer", "biohazard linen handling reviewer", "uniform PPE retirement reviewer", "locker pickup privacy reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["laundry intake MCP tool", "dry cleaning solvent MCP tool", "textile inventory MCP tool", "uniform issue MCP tool", "locker pickup MCP tool"])
    write_json(ROOT / "catalog" / "laundry-drycleaning-textile-uniform-locker-pickupdelivery-patterns.json", {"schema": "common-capability-actions.laundry_drycleaning_textile_uniform_locker_pickupdelivery_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md").write_text(f"""# Laundry, Dry Cleaning, Textile Services, Uniforms, Lockers, And Local Pickup-Delivery Worker Actions

Batch 90 completed: `{NOW}`

This slice adds laundry order intake and care-label review, wash/fold sorting,
stain-treatment consent, lost/damaged item claims, subscription pickup billing,
payment/refund disputes, water discharge housekeeping, dry-cleaning care-label
acceptance, perc solvent controls, spotting chemical SDS/PPE, preexisting damage
condition capture, specialty flammability review, healthcare linen infection
control, soiled linen biohazard transport, textile alterations, textile EPCIS
inventory, uniform issue/return, PPE/flame-resistant
uniform care, size/fit role assignment, biohazard uniform returns, smart locker
access release, failed pickup exceptions, locker accessibility placement, route
window proof, and driver handoff chain workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Laundry and dry-cleaning workflows need customer, item, care-label, condition,
  chemical, solvent, SDS/PPE, consent, pricing, claim, and refund receipts.
- Textile and healthcare linen workflows need infection-control, biohazard,
  chain-of-custody, inventory, repair, and privacy receipts.
- Uniform workflows need employee/customer, item ID, size/fit, role, PPE/care
  limits, contamination, retirement, issue/return, and approval receipts.
- Locker and pickup-delivery workflows need access-token, expiration, address
  scope, route, proof, driver handoff, authorized recipient, and privacy
  receipts.

## Honest Gaps

- No package was installed and no FTC, CPSC, CDC, OSHA, EPA, eCFR, Square,
  Stripe, PCI, Google Routes, Twilio, NIST, ADA, Access Board, GS1, USPS,
  cloud resource, paid API, secret, browser, container, laundry system,
  dry-cleaning system, textile plant, uniform platform, smart locker system,
  delivery platform, POS, payment processor, or production garment/textile
  system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any laundry, dry-cleaning, textile,
  uniform, locker, pickup-delivery, payment, inventory, or notification
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "laundry-drycleaning-textile-uniform-locker-pickupdelivery.md"
    marker = "## Batch 90 Expansion"
    text = path.read_text() if path.exists() else "# Laundry / Dry Cleaning / Textile / Uniform / Locker / Pickup-Delivery Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Laundry and dry cleaning: care labels, intake, wash/fold preferences, stain
  treatment, subscriptions, claims, payment disputes, solvent controls,
  chemical SDS/PPE, and preexisting-condition capture.
- Textile services: healthcare linen, biohazard transport,
  repair/alterations, chain-of-custody, and barcode/EPCIS inventory.
- Uniforms: issue/return, PPE and flame-resistant care, fit and role
  assignment, soiled/biohazard returns, retirement, and contamination routing.
- Lockers and pickup-delivery: access codes, failed pickup exceptions,
  accessibility placement, route windows, proof events, driver handoff, and
  custody receipts.

Representative Batch 90 action IDs:

{action_ids}

Primary Batch 90 report:

```text
/home/username/code_projects/common-capability-actions/reports/laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 90 added laundry, dry cleaning, textile services, uniforms, lockers, and
local pickup-delivery workflow actions. High-fit additions include laundry
intake/care labels, wash/fold sorting, stain-treatment consent, lost/damaged
item claims, subscription pickup billing, payment/refund disputes, facility
housekeeping, dry-cleaning care-label acceptance, perc solvent controls,
spotting chemical SDS/PPE, preexisting-damage capture, flammability review,
healthcare linen infection control, soiled-linen transport, alterations, EPCIS
inventory, uniform issue/return, PPE/flame-resistant care,
fit/role assignment, biohazard uniform return, smart locker access, failed
pickup exceptions, locker accessibility, route proof, and driver handoff chain
packets.

Strategic finding:

Teleon should treat garment and textile operations as care-label, chemical,
infection-control, custody, claim, recurring-billing, access-token, route, and
privacy-boundary work. Agents need customer, item, order, garment, care label,
chemical, linen batch, uniform, locker, route, driver, payment, claim, and
source receipts before washing, dry cleaning, reissuing, refunding, unlocking,
delivering, or closing work.

No packages were installed. No FTC, CPSC, CDC, OSHA, EPA, eCFR, Square, Stripe,
PCI, Google Routes, Twilio, NIST, ADA, Access Board, GS1, USPS, cloud, paid
API, secret, browser, container, laundry system, dry-cleaning system, textile
plant, uniform platform, smart locker system, delivery platform, POS, payment
processor, or production garment/textile system was used by this batch.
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
        "FTC care labeling and negative-option/fee contexts; CPSC flammable fabrics; CDC laundry/bedding infection control; OSHA bloodborne pathogens, HazCom, PPE, slips/trips/falls, and recordkeeping; EPA Safer Choice and NPDES industrial stormwater; eCFR dry-cleaning perchloroethylene standards; Square, Stripe, PCI, Google Routes, Twilio, NIST, ADA, Access Board, GS1, and USPS operational sources",
        "Laundry and dry-cleaning workflows covering care labels, intake, wash/fold, stain treatment, subscriptions, claims, payment disputes, discharge housekeeping, solvent controls, spotting chemicals, condition capture, and flammability review",
        "Textile, uniform, locker, and pickup-delivery workflows covering healthcare linen, biohazard transport, alterations, EPCIS inventory, uniform issue/return, PPE care, fit/role assignment, smart lockers, failed pickups, accessibility, route proof, and driver handoffs",
    ]
    state["batch_90"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_90"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 90 - Laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows"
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
- Added `catalog/laundry-drycleaning-textile-uniform-locker-pickupdelivery-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md`.
- Added `use-cases/laundry-drycleaning-textile-uniform-locker-pickupdelivery.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Laundry and dry-cleaning workflows need customer, item, care-label, condition,
  chemical, solvent, SDS/PPE, consent, price, claim, and refund receipts.
- Textile and healthcare linen workflows need infection-control, biohazard,
  chain-of-custody, inventory, repair, and privacy receipts.
- Uniform workflows need employee/customer, item ID, size/fit, role, PPE/care
  limits, contamination, retirement, issue/return, and approval receipts.
- Locker and pickup-delivery workflows need access-token, expiration, address
  scope, route, proof, driver handoff, authorized recipient, and privacy
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FTC, CPSC, CDC, OSHA, EPA, eCFR, Square, Stripe, PCI, Google Routes,
  Twilio, NIST, ADA, Access Board, GS1, USPS, cloud resource, paid API,
  secret, browser, container, laundry system, dry-cleaning system, textile
  plant, uniform platform, smart locker system, delivery platform, POS, payment
  processor, or production garment/textile system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 90" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 90

Completed laundry, dry cleaning, textile services, uniforms, lockers, and local
pickup-delivery workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md
```

New high-fit laundry, dry-cleaning, textile, uniform, locker, and pickup-delivery
candidates:

- `laundry.order_intake_care_label_packet`
- `laundry.stain_treatment_consent_packet`
- `laundry.lost_damaged_item_claim_packet`
- `laundry.subscription_pickup_billing_packet`
- `drycleaning.garment_care_label_acceptance_packet`
- `drycleaning.perc_solvent_air_rule_packet`
- `drycleaning.spotting_chemical_sds_ppe_packet`
- `textile.healthcare_linen_infection_control_packet`
- `textile.soiled_linen_biohazard_transport_packet`
- `textile.inventory_barcode_epcis_packet`
- `uniforms.employee_issue_return_packet`
- `uniforms.ppe_flame_resistant_care_packet`
- `uniforms.soiled_biohazard_return_packet`
- `lockers.smart_locker_access_release_packet`
- `lockers.failed_pickup_exception_packet`
- `lockers.accessibility_placement_packet`
- `pickupdelivery.route_window_proof_packet`
- `pickupdelivery.driver_handoff_chain_packet`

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
