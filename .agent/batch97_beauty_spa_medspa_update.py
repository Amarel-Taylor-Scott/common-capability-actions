#!/usr/bin/env python3
"""Append Batch 97 beauty salons, spas, medspas, aesthetics, booking, retail, and treatment actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 97
SLICE = "beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows"
NEXT_SLICE = "home health, elder care, caregiving, care coordination, and patient-family support workflows"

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
    ("fda.cosmetics", "FDA Cosmetics", "https://www.fda.gov/cosmetics", "FDA", "Official FDA cosmetics landing page and regulatory context."),
    ("fda.dermal_fillers", "FDA Dermal Fillers", "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers", "FDA", "Official FDA context for dermal fillers and related risks."),
    ("fda.laser_products", "FDA Laser Products and Instruments", "https://www.fda.gov/radiation-emitting-products/home-business-and-entertainment-products/laser-products-and-instruments", "FDA", "Official FDA context for laser products and instruments."),
    ("fda.microneedling_devices", "FDA Microneedling Devices", "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/microneedling-devices", "FDA", "Official FDA context for microneedling devices."),
    ("cdc.hand_hygiene", "CDC Hand Hygiene", "https://www.cdc.gov/hand-hygiene/", "CDC", "Official CDC context for hand hygiene."),
    ("fda.cosmetics_us_law", "FDA Cosmetics and U.S. Law", "https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law", "FDA", "Official FDA context for cosmetics and U.S. law."),
    ("fda.tattoos_permanent_makeup", "FDA Tattoos and Permanent Makeup Fact Sheet", "https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet", "FDA", "Official FDA context for tattoos and permanent makeup."),
    ("fda.dietary_supplements", "FDA Dietary Supplements", "https://www.fda.gov/food/dietary-supplements", "FDA", "Official FDA context for dietary supplement regulation and consumer information."),
    ("ftc.health_products_compliance", "FTC Health Products Compliance Guidance", "https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance", "U.S. Federal Trade Commission", "Official FTC business guidance for health-related advertising claims."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance for endorsements, influencers, and reviews."),
    ("ftc.consumer_reviews_rule", "FTC Consumer Reviews and Testimonials Rule", "https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials", "U.S. Federal Trade Commission", "Official FTC legal-library context for consumer reviews and testimonials."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for recurring billing and negative-option programs."),
    ("ftc.junk_fees_rule", "FTC Rule on Unfair or Deceptive Fees", "https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees", "U.S. Federal Trade Commission", "Official FTC legal-library context for fee disclosure concerns."),
    ("ftc.coppa_rule", "FTC COPPA Rule", "https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa", "U.S. Federal Trade Commission", "Official FTC legal-library context for child privacy rules."),
    ("irs.publication_583", "IRS Publication 583", "https://www.irs.gov/publications/p583", "IRS", "Official IRS context for starting a business and keeping records."),
    ("osha.bloodborne_pathogens", "OSHA Bloodborne Pathogens", "https://www.osha.gov/bloodborne-pathogens", "OSHA", "Official OSHA context for bloodborne pathogens exposure control."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("cdc.hygiene_basics", "CDC Hygiene Basics", "https://www.cdc.gov/hygiene/about/index.html", "CDC", "Official CDC context for hygiene, cleaning, and cleanliness practices."),
    ("cdc.healthy_swimming", "CDC Healthy Swimming", "https://www.cdc.gov/healthy-swimming/", "CDC", "Official CDC context for healthy swimming and spa water safety context."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations and commercial facilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointments and bookings."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, taxes, fees, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for item catalogs and product data."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for disputes and dispute evidence workflows."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing and subscriptions."),
    ("stripe.refunds", "Stripe Refunds API", "https://docs.stripe.com/api/refunds", "Stripe", "Official Stripe context for refunds and refund lifecycle."),
    ("stripe.disputes", "Stripe Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for payment disputes."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "CPSC", "Official CPSC context for recalled consumer products."),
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
        "deterministic_first_path": str(spec.get("det", "collect_beauty_salon_spa_medspa_treatment_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_beauty_salon_spa_medspa_aesthetics_or_treatment_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "client_booking_treatment_product_payment_or_incident_scope_recorded",
            "consent_sanitation_license_health_claim_device_payment_privacy_or_aftercare_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + client_booking_treatment_product_payment_or_incident_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_beauty_salon_spa_medspa_treatment_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_beauty_salon_spa_medspa_aesthetics_or_treatment_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_beauty_salon_spa_medspa_aesthetics_or_treatment_action_without_authorization_source_scope_and_reviewer_receipts",
                "expose_client_payment_health_intake_treatment_photo_minor_or_incident_data_without_authorized_recipient_review",
                "treat_unreviewed_beauty_salon_spa_medspa_aesthetics_or_treatment_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "client_booking_treatment_product_payment_or_incident_ref",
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
    {"id": "beauty.client_profile_consent_packet", "name": "Beauty Client Profile Consent Packet", "cat": "security_compliance", "score": 49, "sources": ["square.customers_api", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Capture beauty client profiles with service consent, allergies/sensitivity caveat, communication opt-in, privacy scope, and receipt.", "problem": "Agents need consent and privacy receipts before storing client treatment preferences or messaging clients.", "receipts": ["client_ref", "profile_ref", "consent_status", "privacy_scope", "decision"]},
    {"id": "beauty.cosmetic_retail_product_label_packet", "name": "Beauty Cosmetic Retail Product Label Packet", "cat": "data_validation", "score": 49, "sources": ["fda.cosmetics_us_law", "fda.cosmetics", "square.catalog"], "one": "Validate beauty retail products with cosmetic category, label/source caveat, catalog item, recall check, and receipt.", "problem": "Agents need cosmetic label and catalog receipts before selling or recommending beauty retail products.", "receipts": ["product_ref", "catalog_ref", "label_review_status", "recall_status", "decision"]},
    {"id": "beauty.patch_test_allergy_packet", "name": "Beauty Patch Test Allergy Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.cosmetics_us_law", "osha.hazcom", "nist.privacy_framework"], "one": "Track beauty patch tests with product/chemical, client sensitivity, timing, result caveat, privacy scope, and receipt.", "problem": "Agents need allergy and patch-test receipts before scheduling chemical, color, peel, or adhesive services.", "receipts": ["client_ref", "product_ref", "patch_test_status", "privacy_scope", "decision"]},
    {"id": "beauty.before_after_photo_testimonial_packet", "name": "Beauty Before After Photo Testimonial Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.consumer_reviews_rule", "ftc.endorsements", "nist.privacy_framework"], "one": "Review before/after photos and testimonials with release, incentive status, claim caveat, privacy scope, and approval receipt.", "problem": "Agents need media, review, and endorsement receipts before publishing transformation content.", "receipts": ["client_ref", "media_ref", "release_status", "testimonial_review_status", "decision"]},
    {"id": "beauty.membership_package_negative_option_packet", "name": "Beauty Membership Package Negative Option Packet", "cat": "finance_accounting", "score": 49, "sources": ["ftc.negative_option_rule", "stripe.subscriptions", "ftc.junk_fees_rule"], "one": "Review beauty memberships and packages with recurring billing, included services, fees, cancellation path, and receipt.", "problem": "Agents need recurring billing and fee receipts before selling or changing beauty packages.", "receipts": ["client_ref", "membership_ref", "fee_disclosure_status", "cancellation_path_status", "decision"]},
    {"id": "salonops.appointment_booking_no_show_packet", "name": "Salon Appointment Booking No-Show Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.bookings_api", "ftc.junk_fees_rule", "stripe.refunds"], "one": "Handle salon bookings, deposits, no-shows, and late cancellations with fee/refund policy, notice, and receipt.", "problem": "Agents need booking and fee receipts before charging no-show fees or issuing credits.", "receipts": ["booking_ref", "client_ref", "attendance_status", "fee_or_refund_status", "decision"]},
    {"id": "salonops.license_roster_service_scope_packet", "name": "Salon License Roster Service Scope Packet", "cat": "legal_ops", "score": 48, "sources": ["square.bookings_api", "fda.cosmetics_us_law", "nist.privacy_framework"], "one": "Track salon service roster scope with provider role, service category, client data scope, license-source placeholder, and receipt.", "problem": "Agents need provider/service-scope receipts before assigning regulated beauty services.", "receipts": ["provider_ref", "service_ref", "scope_status", "review_status", "decision"]},
    {"id": "salonops.tool_disinfection_station_packet", "name": "Salon Tool Disinfection Station Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.hygiene_basics", "cdc.hand_hygiene", "osha.hazcom"], "one": "Record salon tool disinfection with station, implement category, chemical/SDS caveat, hand-hygiene status, and receipt.", "problem": "Agents need sanitation and chemical-safety receipts before releasing tools for client use.", "receipts": ["station_ref", "tool_ref", "disinfection_status", "chemical_caveat_status", "decision"]},
    {"id": "salonops.chemical_service_sds_packet", "name": "Salon Chemical Service SDS Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.hazcom", "osha.ppe", "fda.cosmetics_us_law"], "one": "Review chemical beauty services with product, SDS/hazard caveat, PPE, ventilation note, client sensitivity, and receipt.", "problem": "Agents need chemical and PPE receipts before scheduling hair color, bleach, relaxer, peel, or adhesive services.", "receipts": ["service_ref", "product_ref", "sds_status", "ppe_status", "decision"]},
    {"id": "salonops.minor_service_guardian_packet", "name": "Salon Minor Service Guardian Packet", "cat": "human_approval_review", "score": 49, "sources": ["ftc.coppa_rule", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Review minor salon services with guardian authorization, service scope, messaging consent, data scope, and receipt.", "problem": "Agents need guardian and privacy receipts before processing minor client appointments or communications.", "receipts": ["minor_ref", "guardian_ref", "service_scope", "consent_status", "decision"]},
    {"id": "spaops.treatment_intake_contraindication_packet", "name": "Spa Treatment Intake Contraindication Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nist.privacy_framework", "ftc.health_products_compliance", "square.customers_api"], "one": "Collect spa treatment intake with client goals, contraindication caveat, privacy scope, provider review, and receipt.", "problem": "Agents need intake and contraindication receipts before recommending or performing spa treatments.", "receipts": ["client_ref", "treatment_ref", "contraindication_caveat", "privacy_scope", "decision"]},
    {"id": "spaops.hot_tub_water_sanitation_packet", "name": "Spa Hot Tub Water Sanitation Packet", "cat": "security_compliance", "score": 49, "sources": ["cdc.healthy_swimming", "osha.hazcom", "cdc.hygiene_basics"], "one": "Track spa water sanitation with hot tub/pool reference, chemical log caveat, closure threshold, and receipt.", "problem": "Agents need water-safety and chemical receipts before opening or closing spa wet areas.", "receipts": ["spa_area_ref", "chemical_log_ref", "sanitation_status", "closure_status", "decision"]},
    {"id": "spaops.massage_privacy_boundary_packet", "name": "Spa Massage Privacy Boundary Packet", "cat": "human_approval_review", "score": 49, "sources": ["nist.privacy_framework", "ada.title_iii", "twilio.messaging_compliance"], "one": "Review massage service boundaries with client consent, accommodation note, communication preference, privacy scope, and receipt.", "problem": "Agents need consent and boundary receipts before assigning or modifying bodywork services.", "receipts": ["client_ref", "service_ref", "boundary_consent_status", "privacy_scope", "decision"]},
    {"id": "spaops.package_giftcard_refund_packet", "name": "Spa Package Gift Card Refund Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.refunds", "square.orders", "ftc.junk_fees_rule"], "one": "Resolve spa package, gift card, credit, and refund requests with order, policy, fee caveat, payment state, and receipt.", "problem": "Agents need order and policy receipts before issuing spa credits or refunds.", "receipts": ["order_ref", "client_ref", "policy_status", "refund_status", "decision"]},
    {"id": "spaops.retail_inventory_commission_packet", "name": "Spa Retail Inventory Commission Packet", "cat": "finance_accounting", "score": 48, "sources": ["square.catalog", "square.orders", "irs.publication_583"], "one": "Track spa retail inventory and commission with product, service provider, order, revenue caveat, and closeout receipt.", "problem": "Agents need retail and revenue receipts before calculating commissions or summarizing product sales.", "receipts": ["product_ref", "provider_ref", "order_ref", "commission_status", "decision"]},
    {"id": "medspa.provider_credential_scope_packet", "name": "Medspa Provider Credential Scope Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.dermal_fillers", "fda.microneedling_devices", "nist.privacy_framework"], "one": "Review medspa provider scope with treatment type, training/credential source placeholder, device/product caveat, and approval receipt.", "problem": "Agents need provider-scope receipts before booking or assigning medical-aesthetic procedures.", "receipts": ["provider_ref", "treatment_ref", "scope_review_status", "approval_status", "decision"]},
    {"id": "medspa.injectable_filler_consent_packet", "name": "Medspa Injectable Filler Consent Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.dermal_fillers", "nist.privacy_framework", "ftc.health_products_compliance"], "one": "Prepare injectable filler consent with approved-use caveat, risk disclosure, client history, photo/privacy scope, and receipt.", "problem": "Agents need consent and FDA-risk receipts before scheduling injectable filler procedures.", "receipts": ["client_ref", "procedure_ref", "risk_disclosure_status", "consent_status", "decision"]},
    {"id": "medspa.laser_device_safety_packet", "name": "Medspa Laser Device Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.laser_products", "osha.ppe", "nist.privacy_framework"], "one": "Review laser treatments with device, treatment area, eye/PPE caveat, client contraindication note, and receipt.", "problem": "Agents need laser device and PPE receipts before performing or advertising laser services.", "receipts": ["device_ref", "client_ref", "ppe_status", "contraindication_caveat", "decision"]},
    {"id": "medspa.microneedling_consent_packet", "name": "Medspa Microneedling Consent Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.microneedling_devices", "osha.bloodborne_pathogens", "nist.privacy_framework"], "one": "Capture microneedling consent with device, needle/depth caveat, bloodborne pathogen controls, aftercare, and receipt.", "problem": "Agents need device, infection-control, and consent receipts before microneedling treatments.", "receipts": ["client_ref", "device_ref", "bloodborne_control_status", "consent_status", "decision"]},
    {"id": "medspa.adverse_event_escalation_packet", "name": "Medspa Adverse Event Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.dermal_fillers", "fda.microneedling_devices", "nist.privacy_framework"], "one": "Escalate medspa adverse events with treatment, symptom, product/device, urgent warning caveat, privacy scope, and reviewer receipt.", "problem": "Agents need adverse-event receipts before closing, escalating, or summarizing medical-aesthetic incidents.", "receipts": ["incident_ref", "client_ref", "treatment_ref", "escalation_status", "decision"]},
    {"id": "aesthetics.before_after_claim_review_packet", "name": "Aesthetics Before After Claim Review Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.health_products_compliance", "ftc.consumer_reviews_rule", "ftc.endorsements"], "one": "Review aesthetics before/after and outcome claims with substantiation caveat, testimonial disclosure, incentive status, and receipt.", "problem": "Agents need claim and testimonial receipts before publishing aesthetics marketing content.", "receipts": ["claim_ref", "media_ref", "substantiation_status", "testimonial_status", "decision"]},
    {"id": "aesthetics.treatment_plan_series_packet", "name": "Aesthetics Treatment Plan Series Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "nist.privacy_framework", "ftc.health_products_compliance"], "one": "Create aesthetics treatment series plans with visits, goals, claim caveat, consent state, privacy scope, and receipt.", "problem": "Agents need treatment-plan receipts before selling or scheduling multi-visit aesthetics programs.", "receipts": ["client_ref", "plan_ref", "booking_status", "claim_caveat", "decision"]},
    {"id": "aesthetics.post_treatment_aftercare_packet", "name": "Aesthetics Post-Treatment Aftercare Packet", "cat": "notification_alerting", "score": 49, "sources": ["twilio.messaging_compliance", "fda.dermal_fillers", "fda.microneedling_devices"], "one": "Send post-treatment aftercare with treatment type, risk caveat, follow-up window, message consent, and receipt.", "problem": "Agents need aftercare and messaging receipts before sending client follow-up instructions.", "receipts": ["client_ref", "treatment_ref", "aftercare_status", "message_consent_status", "decision"]},
    {"id": "booking.waitlist_reschedule_deposit_packet", "name": "Beauty Booking Waitlist Reschedule Deposit Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "ftc.junk_fees_rule", "stripe.refunds"], "one": "Manage beauty booking waitlists, reschedules, and deposits with fee/refund policy, appointment status, and notice receipt.", "problem": "Agents need booking and payment receipts before moving waitlist clients or changing deposits.", "receipts": ["booking_ref", "client_ref", "deposit_status", "notice_status", "decision"]},
    {"id": "treatment.upsell_subscription_followup_packet", "name": "Beauty Treatment Upsell Subscription Follow-Up Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["ftc.negative_option_rule", "ftc.endorsements", "twilio.messaging_compliance"], "one": "Review treatment follow-up offers with subscription caveat, endorsement/disclosure status, message consent, and receipt.", "problem": "Agents need consent and disclosure receipts before sending beauty upsell, membership, or package follow-ups.", "receipts": ["client_ref", "campaign_ref", "subscription_caveat", "message_consent_status", "decision"]},
]

QUARANTINE = [
    {"item": "Beauty client profile, patch test, photo/testimonial, retail product, membership, package, or follow-up action completed without client consent, privacy scope, label/source, allergy caveat, fee/subscription disclosure, and reviewer receipts", "url": URLS["fda.cosmetics_us_law"], "reason": "Beauty workflows combine sensitive client preferences, cosmetic product safety, photos, reviews, recurring packages, and marketing consent.", "risk": "privacy", "safe_alternative": "Use client profile consent, cosmetic retail label, patch test, before/after testimonial, membership package, and follow-up packets."},
    {"item": "Salon booking, license/scope, tool disinfection, chemical service, SDS, PPE, minor service, or no-show fee action completed without provider scope, sanitation, chemical/SDS, guardian, booking, fee/refund, and notice receipts", "url": URLS["osha.hazcom"], "reason": "Salon operations can expose clients and workers to chemicals, contaminated tools, minor consent issues, and fee disputes.", "risk": "unsafe", "safe_alternative": "Use appointment booking/no-show, license roster/scope, tool disinfection, chemical service SDS, and minor guardian packets."},
    {"item": "Spa treatment intake, contraindication, massage boundary, hot tub/water sanitation, package, gift card, refund, retail, or commission action completed without treatment consent, privacy, sanitation, chemical, payment, policy, and revenue receipts", "url": URLS["cdc.healthy_swimming"], "reason": "Spa operations combine bodywork boundaries, health-adjacent intake, water sanitation, package credits, refunds, and retail commissions.", "risk": "privacy", "safe_alternative": "Use spa intake/contraindication, hot tub sanitation, massage privacy boundary, package/gift card refund, and retail commission packets."},
    {"item": "Medspa provider, injectable filler, laser, microneedling, device, aftercare, or adverse-event action completed without provider scope, product/device source, consent, risk disclosure, bloodborne/infection control, PPE, aftercare, and escalation receipts", "url": URLS["fda.dermal_fillers"], "reason": "Medspa workflows involve medical-aesthetic devices/products, procedure risk, infection control, adverse events, and health-adjacent privacy.", "risk": "unsafe", "safe_alternative": "Use provider credential scope, injectable filler consent, laser safety, microneedling consent, adverse-event escalation, and aftercare packets."},
    {"item": "Aesthetics claim, before/after result, treatment series, subscription upsell, discount package, review, endorsement, or retail campaign action completed without claim substantiation, disclosure, consent, privacy, recurring-billing, and reviewer receipts", "url": URLS["ftc.health_products_compliance"], "reason": "Aesthetics marketing can overclaim outcomes, misuse testimonials, obscure recurring billing, or message clients without consent.", "risk": "privacy", "safe_alternative": "Use before/after claim review, treatment plan series, aftercare, booking/deposit, and upsell/subscription follow-up packets."},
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
    marker = "## Batch 97 - Beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for FDA cosmetics, cosmetics law, tattoos/permanent makeup, dermal fillers, laser products, microneedling devices, dietary supplements, FTC health-product, endorsement, review, negative-option, and fee guidance, OSHA bloodborne pathogens, HazCom, PPE, slips/trips/falls, CDC hygiene, hand hygiene, and healthy swimming, ADA/Access Board, Square, Stripe, Twilio, NIST, PCI, and CPSC contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["beauty client consent and patch test workflow", "salon booking sanitation and chemical safety workflow", "spa intake water sanitation and package refund workflow", "medspa device consent and adverse-event workflow", "aesthetics claim review and aftercare workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["beauty patch test endpoint", "salon no-show fee endpoint", "spa package refund endpoint", "medspa aftercare endpoint", "aesthetics claim review endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["salon sanitation schedule worker", "beauty booking waitlist worker", "spa water sanitation worker", "medspa adverse event review worker", "aesthetics testimonial review worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["beauty claim reviewer", "salon SDS reviewer", "spa contraindication reviewer", "medspa consent reviewer", "aesthetics before-after reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["beauty client consent MCP tool", "salon sanitation MCP tool", "spa package refund MCP tool", "medspa consent MCP tool", "aesthetics claim review MCP tool"])
    write_json(ROOT / "catalog" / "beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-patterns.json", {"schema": "common-capability-actions.beauty_salons_spas_medspas_aesthetics_booking_retail_treatment_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-worker-actions.md").write_text(f"""# Beauty Salons, Spas, Medspas, Aesthetics, Booking, Retail, And Treatment Worker Actions

Batch 97 completed: `{NOW}`

This slice adds beauty client consent, cosmetic retail label review, patch
tests, before/after testimonial releases, memberships/packages, salon bookings
and no-shows, provider service scope, tool disinfection, chemical service SDS,
minor guardian consent, spa treatment intake, hot tub sanitation, massage
privacy boundaries, packages/gift cards/refunds, retail commissions, medspa
provider scope, injectable filler consent, laser safety, microneedling consent,
adverse-event escalation, aesthetics claim review, treatment series planning,
aftercare messaging, waitlists/reschedules/deposits, and treatment upsell
follow-up.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Beauty workflows need client consent, privacy, cosmetic label, allergy,
  photo/testimonial, recurring package, fee, and message-consent receipts.
- Salon workflows need booking, no-show, provider scope, sanitation, tool,
  chemical/SDS, PPE, minor guardian, and refund receipts.
- Spa workflows need treatment intake, contraindication, water sanitation,
  bodywork boundary, package/gift card, retail, commission, and payment
  receipts.
- Medspa and aesthetics workflows need provider scope, device/product source,
  consent, bloodborne/infection control, PPE, aftercare, adverse-event,
  health-claim, before/after, and reviewer receipts.

## Honest Gaps

- No package was installed and no FDA, FTC, OSHA, CDC, ADA, Access Board,
  Square, Stripe, Twilio, NIST, PCI, CPSC, cloud resource, paid API, secret,
  browser, container, salon system, spa system, medspa system, booking system,
  treatment system, payment processor, messaging system, retail system, device,
  product, or production aesthetics system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any beauty, salon, spa, medspa,
  aesthetics, booking, payment, retail, messaging, device, treatment, consent,
  or aftercare integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "beauty-salons-spas-medspas-aesthetics-booking-retail-treatment.md"
    marker = "## Batch 97 Expansion"
    text = path.read_text() if path.exists() else "# Beauty Salons / Spas / Medspas / Aesthetics / Booking / Retail / Treatment Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Beauty and salon: client profiles, consent, patch tests, cosmetic retail,
  testimonials, memberships, appointments, no-shows, sanitation, SDS, PPE, and
  minor guardian review.
- Spa: treatment intake, contraindications, hot tub sanitation, massage privacy
  boundaries, packages, gift cards, refunds, retail, and commission tracking.
- Medspa and aesthetics: provider scope, injectable fillers, lasers,
  microneedling, adverse events, claims, treatment plans, aftercare, deposits,
  waitlists, subscriptions, and follow-up messaging.

Representative Batch 97 action IDs:

{action_ids}

Primary Batch 97 report:

```text
/home/username/code_projects/common-capability-actions/reports/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: ninety-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 97 added beauty salons, spas, medspas, aesthetics, booking, retail, and
treatment workflow actions. High-fit additions include client consent, cosmetic
retail labels, patch tests, before/after testimonials, memberships, bookings,
no-shows, provider scope, tool disinfection, chemical service SDS, minor
guardian consent, spa intake, hot tub sanitation, massage boundaries,
packages/refunds, retail commission tracking, medspa provider scope, filler
consent, laser safety, microneedling consent, adverse-event escalation,
aesthetics claim review, treatment series, aftercare, booking deposits, and
treatment upsell follow-up.

Strategic finding:

Teleon should treat beauty, spa, and medspa work as consent, sanitation,
chemical, device, product, provider-scope, health-claim, payment, privacy, and
aftercare-boundary work. Agents need client, provider, booking, treatment,
product, device, payment, media, consent, aftercare, and source receipts before
booking, charging, recommending, treating, publishing, refunding, or escalating
incidents.

No packages were installed. No FDA, FTC, OSHA, CDC, ADA, Access Board, Square,
Stripe, Twilio, NIST, PCI, CPSC, cloud, paid API, secret, browser, container,
salon system, spa system, medspa system, booking system, treatment system,
payment processor, messaging system, retail system, device, product, or
production aesthetics system was used by this batch.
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
        "FDA cosmetics, cosmetics law, tattoos/permanent makeup, dermal fillers, laser products, microneedling devices, dietary supplements, FTC health-product/endorsement/review/negative-option/fee guidance, OSHA bloodborne/HazCom/PPE/slips, CDC hygiene/hand hygiene/healthy swimming, ADA/Access Board, Square, Stripe, Twilio, NIST, PCI, and CPSC sources",
        "Beauty and salon workflows covering consent, labels, patch tests, testimonials, memberships, bookings, no-shows, provider scope, sanitation, SDS/PPE, and minor guardian review",
        "Spa, medspa, and aesthetics workflows covering intake, contraindications, hot tub sanitation, massage boundaries, packages/refunds, retail commissions, provider scope, injectables, lasers, microneedling, adverse events, claims, treatment plans, aftercare, deposits, and follow-up messaging",
    ]
    state["batch_97"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_97"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 97 - Beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows"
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
- Added `catalog/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-worker-actions.md`.
- Added `use-cases/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Beauty workflows need client consent, privacy, cosmetic label, allergy,
  photo/testimonial, recurring package, fee, and message-consent receipts.
- Salon workflows need booking, no-show, provider scope, sanitation, tool,
  chemical/SDS, PPE, minor guardian, and refund receipts.
- Spa workflows need treatment intake, contraindication, water sanitation,
  bodywork boundary, package/gift card, retail, commission, and payment
  receipts.
- Medspa and aesthetics workflows need provider scope, device/product source,
  consent, bloodborne/infection control, PPE, aftercare, adverse-event,
  health-claim, before/after, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FDA, FTC, OSHA, CDC, ADA, Access Board, Square, Stripe, Twilio, NIST, PCI,
  CPSC, cloud resource, paid API, secret, browser, container, salon system, spa
  system, medspa system, booking system, treatment system, payment processor,
  messaging system, retail system, device, product, or production aesthetics
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 97" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 97

Completed beauty salons, spas, medspas, aesthetics, booking, retail, and
treatment workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-worker-actions.md
```

New high-fit beauty, salon, spa, medspa, aesthetics, booking, retail, and
treatment candidates:

- `beauty.client_profile_consent_packet`
- `beauty.cosmetic_retail_product_label_packet`
- `beauty.patch_test_allergy_packet`
- `beauty.before_after_photo_testimonial_packet`
- `salonops.appointment_booking_no_show_packet`
- `salonops.tool_disinfection_station_packet`
- `salonops.chemical_service_sds_packet`
- `spaops.treatment_intake_contraindication_packet`
- `spaops.hot_tub_water_sanitation_packet`
- `medspa.provider_credential_scope_packet`
- `medspa.injectable_filler_consent_packet`
- `medspa.laser_device_safety_packet`
- `medspa.microneedling_consent_packet`
- `medspa.adverse_event_escalation_packet`
- `aesthetics.before_after_claim_review_packet`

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
