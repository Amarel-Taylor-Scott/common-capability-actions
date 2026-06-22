#!/usr/bin/env python3
"""Append Batch 82 local commerce, marketplace, booking, membership, loyalty, and merchant actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:55:56Z"
BATCH = 82
SLICE = "local commerce, marketplace services, classifieds, bookings, memberships, loyalty, and merchant operations workflows"
NEXT_SLICE = "small business licensing, local permits, inspections, tax registration, storefront compliance, and economic-development workflows"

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
    ("google.business_profile_apis", "Google Business Profile APIs", "https://developers.google.com/my-business", "Google", "Official Google Business Profile API context for locations, local business data, reviews, posts, and local merchant profile operations."),
    ("google.merchant_api", "Google Merchant API", "https://developers.google.com/merchant/api", "Google", "Official Google Merchant API context for product, account, offer, and merchant catalog operations."),
    ("google.maps_places_api", "Google Maps Places API", "https://developers.google.com/maps/documentation/places/web-service", "Google", "Official Google Maps Platform context for place data, business locations, and local search signals."),
    ("yelp.fusion_api", "Yelp Fusion API", "https://docs.developer.yelp.com/docs/fusion-intro", "Yelp", "Official Yelp Fusion API context for local business search, business details, reviews, and categories."),
    ("yelp.respond_to_reviews_api", "Yelp Respond to Reviews API", "https://docs.developer.yelp.com/docs/respond-to-reviews-api", "Yelp", "Official Yelp context for responding to business reviews through supported APIs."),
    ("schema.local_business", "Schema.org LocalBusiness", "https://schema.org/LocalBusiness", "Schema.org", "Official Schema.org vocabulary context for local business structured data."),
    ("schema.offer", "Schema.org Offer", "https://schema.org/Offer", "Schema.org", "Official Schema.org vocabulary context for offers, price, availability, and commerce claims."),
    ("schema.review", "Schema.org Review", "https://schema.org/Review", "Schema.org", "Official Schema.org vocabulary context for review metadata and rating-like evidence."),
    ("schema.event", "Schema.org Event", "https://schema.org/Event", "Schema.org", "Official Schema.org vocabulary context for events, ticketing, time, location, offers, and attendance metadata."),
    ("schema.reservation", "Schema.org Reservation", "https://schema.org/Reservation", "Schema.org", "Official Schema.org vocabulary context for bookings and reservation records."),
    ("schema.member_program", "Schema.org MemberProgram", "https://schema.org/MemberProgram", "Schema.org", "Official Schema.org vocabulary context for membership program structure and benefits."),
    ("schema.merchant_return_policy", "Schema.org MerchantReturnPolicy", "https://schema.org/MerchantReturnPolicy", "Schema.org", "Official Schema.org vocabulary context for merchant return policy statements."),
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointment, booking, team member, service, and availability workflows."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for customer profiles, contact data, and merchant customer records."),
    ("square.loyalty_api", "Square Loyalty API", "https://developer.squareup.com/reference/square/loyalty-api", "Square", "Official Square API context for loyalty accounts, programs, points, and rewards."),
    ("square.gift_cards_api", "Square Gift Cards API", "https://developer.squareup.com/reference/square/gift-cards-api", "Square", "Official Square API context for gift card creation, activities, balances, and redemption evidence."),
    ("square.merchants_api", "Square Merchants API", "https://developer.squareup.com/reference/square/merchants-api", "Square", "Official Square API context for merchant accounts, locations, and business identity data."),
    ("square.disputes_api", "Square Disputes API", "https://developer.squareup.com/reference/square/disputes-api", "Square", "Official Square API context for payment disputes, evidence, and dispute states."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for catalog objects, items, variations, modifiers, taxes, discounts, and pricing data."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for orders, line items, tenders, taxes, discounts, and fulfillment-adjacent order records."),
    ("square.refunds", "Square Refunds API", "https://developer.squareup.com/reference/square/refunds-api", "Square", "Official Square API context for payment refund workflows and refund state."),
    ("stripe.connect", "Stripe Connect Documentation", "https://docs.stripe.com/connect", "Stripe", "Official Stripe Connect context for connected accounts, onboarding, platform payouts, and marketplace payment flows."),
    ("stripe.disputes", "Stripe Disputes", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for disputes, evidence submission, chargebacks, and dispute lifecycle."),
    ("stripe.terminal", "Stripe Terminal", "https://docs.stripe.com/terminal", "Stripe", "Official Stripe context for in-person point-of-sale payments, readers, and Terminal integrations."),
    ("stripe.subscriptions", "Stripe Subscriptions", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring subscription and membership billing workflows."),
    ("calendly.api", "Calendly Developer API", "https://developer.calendly.com/", "Calendly", "Official Calendly developer context for scheduling, event types, invitees, and booking automation."),
    ("eventbrite.api", "Eventbrite API", "https://www.eventbrite.com/platform/api", "Eventbrite", "Official Eventbrite API context for event, ticket, attendee, and organizer workflows."),
    ("mailchimp.members", "Mailchimp Marketing API List Members", "https://mailchimp.com/developer/marketing/api/list-members/", "Mailchimp", "Official Mailchimp context for audience members, subscription status, and marketing consent-like contact records."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant messaging, sender registration, opt-in, and messaging policy concepts."),
    ("meta.graph_api", "Meta Graph API", "https://developers.facebook.com/docs/graph-api/", "Meta", "Official Meta Graph API context for page, business, marketplace-adjacent, and messaging integration primitives."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising, claims, disclosures, and consumer-facing offers."),
    ("ftc.endorsements", "FTC Endorsement Guides", "https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking", "U.S. Federal Trade Commission", "Official FTC business guidance for endorsements, reviews, testimonials, and review disclosure practices."),
    ("ftc.junk_fees_rule", "FTC Junk Fees Rule", "https://www.ftc.gov/legal-library/browse/rules/junk-fees-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for required fee disclosure practices."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for negative-option programs, subscriptions, recurring billing, disclosures, and cancellation practices."),
    ("ftc.mail_order_rule", "FTC Mail, Internet, or Telephone Order Merchandise Rule", "https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for shipment promises, delay notices, cancellation, and refunds for remote orders."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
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
        "deterministic_first_path": str(spec.get("det", "collect_local_commerce_marketplace_booking_membership_loyalty_merchant_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_local_commerce_marketplace_booking_membership_loyalty_or_merchant_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "merchant_listing_booking_member_loyalty_order_or_payment_scope_recorded", "policy_billing_privacy_or_customer_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + merchant_customer_listing_booking_membership_loyalty_order_or_payment_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_local_commerce_marketplace_booking_membership_loyalty_merchant_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_local_commerce_marketplace_booking_membership_loyalty_or_merchant_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "publish_charge_refund_message_book_or_change_local_commerce_action_without_source_scope_terms_and_approval_receipts",
                "expose_customer_merchant_account_payment_location_contact_review_or_membership_data_without_authorized_recipient_review",
                "treat_unreviewed_local_commerce_marketplace_booking_membership_loyalty_or_merchant_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "merchant_customer_listing_booking_membership_loyalty_order_or_payment_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "localcommerce.google_business_profile_location_sync_packet", "name": "Google Business Profile Location Sync Packet", "cat": "api_connector", "score": 49, "sources": ["google.business_profile_apis", "schema.local_business", "google.maps_places_api"], "one": "Synchronize local business profile data with location, name/address/phone, category, website, ownership, source freshness, and publication receipt.", "problem": "Agents need profile receipts before changing public local business data.", "receipts": ["merchant_ref", "location_ref", "nap_status", "ownership_status", "decision"], "forbidden": ["publish_or_sync_business_profile_without_ownership_location_nap_category_and_source_receipts", "overwrite_verified_profile_with_unreviewed_data", "hide_stale_or_conflicting_place_data"]},
    {"id": "localcommerce.hours_holiday_exception_packet", "name": "Local Hours Holiday Exception Packet", "cat": "context_freshness", "score": 48, "sources": ["google.business_profile_apis", "yelp.fusion_api", "schema.local_business"], "one": "Validate regular hours and holiday exceptions with location, date range, timezone, source channel, customer notice, and freshness receipt.", "problem": "Agents need hours receipts before updating listings, booking windows, or customer notifications.", "receipts": ["merchant_ref", "location_ref", "date_range", "timezone", "decision"], "forbidden": ["publish_or_notify_hours_without_location_date_timezone_source_and_customer_notice_receipts", "mix_old_holiday_hours_with_current_listing", "change_booking_availability_from_unverified_hours"]},
    {"id": "localcommerce.local_review_response_packet", "name": "Local Review Response Packet", "cat": "customer_support", "score": 48, "sources": ["google.business_profile_apis", "yelp.respond_to_reviews_api", "ftc.endorsements", "schema.review"], "one": "Draft and approve local review responses with review source, author/public context, rating, issue, disclosure caveat, privacy redaction, and response receipt.", "problem": "Agents need review and privacy receipts before replying publicly to local customers.", "receipts": ["merchant_ref", "review_ref", "rating_status", "redaction_status", "decision"], "forbidden": ["publish_review_response_without_review_source_privacy_redaction_disclosure_and_approval_receipts", "reveal_private_customer_or_order_details", "incentivize_or_suppress_reviews_without_policy_review"]},
    {"id": "localcommerce.duplicate_listing_claim_packet", "name": "Duplicate Listing Claim Packet", "cat": "data_validation", "score": 47, "sources": ["google.business_profile_apis", "yelp.fusion_api", "google.maps_places_api"], "one": "Detect duplicate local listings with place IDs, name/address/phone match, ownership claim, merge/suppress recommendation, and reviewer status.", "problem": "Agents need duplicate-listing receipts before claiming, merging, or suppressing public profiles.", "receipts": ["merchant_ref", "candidate_listing_refs", "match_score", "claim_status", "decision"], "forbidden": ["claim_merge_or_suppress_listing_without_place_identity_nap_match_ownership_and_review_receipts", "merge_distinct_businesses_from_name_only_match", "hide_conflicting_public_sources"]},
    {"id": "localcommerce.local_offer_menu_service_disclosure_packet", "name": "Local Offer Menu Service Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["schema.offer", "google.business_profile_apis", "ftc.advertising_marketing_internet", "ftc.junk_fees_rule"], "one": "Review local offers, menus, services, fees, discounts, availability, expiration, and required disclosures before publication.", "problem": "Agents need offer and fee receipts before posting local promotions or menus.", "receipts": ["merchant_ref", "offer_ref", "price_fee_status", "availability_status", "decision"], "forbidden": ["publish_local_offer_menu_or_service_without_price_fee_availability_expiration_and_disclosure_receipts", "hide_mandatory_fee_or_condition", "reuse_expired_offer"]},
    {"id": "marketplace.seller_onboarding_kyc_tax_packet", "name": "Marketplace Seller Onboarding KYC Tax Packet", "cat": "security_compliance", "score": 50, "sources": ["stripe.connect", "square.merchants_api", "nist.privacy_framework"], "one": "Onboard sellers with identity/business profile, payout account, platform terms, tax/verification status, privacy scope, and approval receipt.", "problem": "Agents need seller onboarding receipts before enabling marketplace payouts or public listings.", "receipts": ["seller_ref", "business_profile_ref", "verification_status", "payout_status", "decision"], "forbidden": ["activate_seller_or_payouts_without_identity_business_payout_terms_tax_and_privacy_receipts", "store_payout_credentials_in_notes", "skip_manual_review_for_high_risk_seller"]},
    {"id": "marketplace.seller_listing_policy_readiness_packet", "name": "Marketplace Seller Listing Policy Readiness Packet", "cat": "data_validation", "score": 49, "sources": ["google.merchant_api", "schema.merchant_return_policy", "ftc.advertising_marketing_internet"], "one": "Validate marketplace listing readiness with product/service, category, price, return policy, prohibited-claim screen, media, availability, and seller approval.", "problem": "Agents need listing-policy receipts before publishing marketplace inventory or service listings.", "receipts": ["seller_ref", "listing_ref", "policy_screen_status", "return_policy_status", "decision"], "forbidden": ["publish_marketplace_listing_without_category_price_policy_media_availability_and_seller_approval_receipts", "hide_return_or_fee_policy", "publish_prohibited_or_unsupported_item"]},
    {"id": "marketplace.buyer_seller_message_safety_packet", "name": "Marketplace Buyer Seller Message Safety Packet", "cat": "human_approval_review", "score": 48, "sources": ["twilio.messaging_compliance", "meta.graph_api", "nist.privacy_framework"], "one": "Moderate buyer-seller messages with participant identity, consent/channel, listing context, payment-safety warning, prohibited content screen, and escalation.", "problem": "Agents need message-safety receipts before sending transactional marketplace messages or escalating disputes.", "receipts": ["listing_ref", "buyer_ref", "seller_ref", "channel_consent_status", "decision"], "forbidden": ["send_or_route_buyer_seller_message_without_identity_channel_consent_listing_context_and_safety_screen_receipts", "share_private_contact_data_without_authorization", "encourage_off_platform_or_unsafe_payment"]},
    {"id": "classifieds.listing_identity_contact_safety_packet", "name": "Classified Listing Identity Contact Safety Packet", "cat": "security_compliance", "score": 48, "sources": ["schema.local_business", "ftc.advertising_marketing_internet", "nist.privacy_framework"], "one": "Screen classified listings with seller identity, contact method, location granularity, item/service description, safety caveat, and publication decision.", "problem": "Agents need identity and contact receipts before publishing or responding to classified listings.", "receipts": ["listing_ref", "seller_ref", "contact_method_status", "location_scope_status", "decision"], "forbidden": ["publish_or_reply_to_classified_without_seller_identity_contact_location_scope_description_and_safety_receipts", "expose_home_address_or_private_contact_unnecessarily", "publish_misleading_or_unsubstantiated_claim"]},
    {"id": "classifieds.prohibited_item_policy_screen_packet", "name": "Classified Prohibited Item Policy Screen Packet", "cat": "security_compliance", "score": 48, "sources": ["google.merchant_api", "square.catalog", "ftc.advertising_marketing_internet"], "one": "Screen classified or marketplace items against category, age/regulatory, payment, delivery, and platform policy restrictions with reviewer decision.", "problem": "Agents need prohibited-item receipts before public listing or buyer messaging.", "receipts": ["listing_ref", "category_ref", "policy_screen_status", "review_status", "decision"], "forbidden": ["publish_or_promote_prohibited_or_restricted_item_without_category_policy_payment_delivery_and_review_receipts", "misclassify_item_to_avoid_policy", "hide_age_or_regulatory_restriction"]},
    {"id": "classifieds.meetup_payment_risk_notice_packet", "name": "Classified Meetup Payment Risk Notice Packet", "cat": "notification_alerting", "score": 47, "sources": ["pci.dss_standards", "stripe.terminal", "nist.privacy_framework"], "one": "Prepare classified meetup or local pickup notices with location scope, payment route, safety warning, contact channel, cancellation path, and completion receipt.", "problem": "Agents need safety and payment receipts before coordinating local pickup or meetup transactions.", "receipts": ["listing_ref", "buyer_ref", "seller_ref", "payment_route_status", "decision"], "forbidden": ["coordinate_meetup_or_payment_without_listing_parties_location_scope_payment_route_and_safety_notice_receipts", "collect_card_or_bank_details_in_message", "expose_home_or_work_address_without_review"]},
    {"id": "bookings.service_availability_slot_packet", "name": "Service Availability Slot Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "calendly.api", "schema.reservation"], "one": "Create booking slots with service, staff/resource, location, duration, timezone, availability, customer identity, and confirmation receipt.", "problem": "Agents need availability receipts before booking or rescheduling local services.", "receipts": ["booking_ref", "service_ref", "resource_ref", "timezone", "decision"], "forbidden": ["book_or_reschedule_without_service_resource_location_duration_timezone_availability_and_customer_receipts", "double_book_resource", "ignore_buffer_or_holiday_exception"]},
    {"id": "bookings.deposit_cancellation_no_show_packet", "name": "Deposit Cancellation No-Show Packet", "cat": "legal_ops", "score": 49, "sources": ["square.bookings_api", "ftc.junk_fees_rule", "stripe.terminal"], "one": "Review booking deposits, cancellation windows, no-show fees, payment authorization, reminder status, and refund/waiver decision.", "problem": "Agents need fee and cancellation receipts before charging deposits, no-show fees, or waivers.", "receipts": ["booking_ref", "customer_ref", "fee_terms_status", "authorization_status", "decision"], "forbidden": ["charge_deposit_cancellation_or_no_show_fee_without_terms_authorization_reminder_and_decision_receipts", "hide_mandatory_fee_or_cancel_window", "store_card_details_outside_payment_processor"]},
    {"id": "bookings.waitlist_capacity_notification_packet", "name": "Waitlist Capacity Notification Packet", "cat": "notification_alerting", "score": 47, "sources": ["square.bookings_api", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Manage waitlists with customer, service/event, capacity, priority/order, contact consent, expiration, notification, and acceptance receipt.", "problem": "Agents need consent and capacity receipts before notifying waitlisted customers.", "receipts": ["waitlist_ref", "customer_ref", "capacity_status", "contact_consent_status", "decision"], "forbidden": ["notify_or_promote_waitlist_slot_without_capacity_priority_contact_consent_expiration_and_acceptance_receipts", "skip_waitlist_order_without_review", "notify_unapproved_channel"]},
    {"id": "bookings.event_ticket_refund_transfer_packet", "name": "Event Ticket Refund Transfer Packet", "cat": "finance_accounting", "score": 48, "sources": ["eventbrite.api", "schema.event", "ftc.mail_order_rule"], "one": "Coordinate event ticket refunds or transfers with event, ticket/order, attendee, refund/transfer policy, timing, payment route, and confirmation.", "problem": "Agents need event and ticket receipts before refunding, transferring, or denying ticket requests.", "receipts": ["event_ref", "ticket_ref", "attendee_ref", "refund_or_transfer_status", "decision"], "forbidden": ["refund_transfer_or_deny_ticket_without_event_ticket_attendee_policy_timing_and_payment_receipts", "hide_fee_or_deadline", "transfer_ticket_to_unverified_recipient"]},
    {"id": "memberships.enrollment_consent_profile_packet", "name": "Membership Enrollment Consent Profile Packet", "cat": "security_compliance", "score": 49, "sources": ["schema.member_program", "square.customers_api", "nist.privacy_framework"], "one": "Enroll members with program terms, identity/profile, benefits, data use, communication preferences, consent, and welcome receipt.", "problem": "Agents need consent and profile receipts before adding customers to memberships.", "receipts": ["member_ref", "program_ref", "profile_status", "consent_status", "decision"], "forbidden": ["enroll_member_without_program_terms_identity_profile_data_use_contact_preferences_and_consent_receipts", "infer_consent_from_purchase_only", "store_sensitive_profile_data_without_scope"]},
    {"id": "memberships.recurring_membership_billing_packet", "name": "Recurring Membership Billing Packet", "cat": "finance_accounting", "score": 50, "sources": ["ftc.negative_option_rule", "stripe.subscriptions", "schema.member_program"], "one": "Validate recurring membership billing with material terms, price/frequency, renewal date, cancellation path, consent, invoice/charge status, and confirmation.", "problem": "Agents need negative-option and subscription receipts before billing memberships.", "receipts": ["member_ref", "subscription_ref", "billing_terms_status", "consent_status", "decision"], "forbidden": ["activate_or_charge_recurring_membership_without_terms_price_frequency_cancel_path_consent_and_charge_receipts", "hide_renewal_or_cancellation_terms", "bill_after_cancel_or_revoked_consent"]},
    {"id": "memberships.access_checkin_entitlement_packet", "name": "Membership Access Check-In Entitlement Packet", "cat": "data_validation", "score": 48, "sources": ["schema.member_program", "square.customers_api", "nist.privacy_framework"], "one": "Validate member check-ins with identity, membership tier, benefit entitlement, location/resource, guest policy, privacy caveat, and access decision.", "problem": "Agents need entitlement receipts before granting access, benefits, or guest privileges.", "receipts": ["member_ref", "program_ref", "benefit_ref", "checkin_status", "decision"], "forbidden": ["grant_or_deny_member_access_without_identity_tier_entitlement_location_guest_policy_and_review_receipts", "expose_member_status_to_unauthorized_staff", "override_lapsed_membership_without approval"]},
    {"id": "loyalty.points_accrual_redemption_packet", "name": "Loyalty Points Accrual Redemption Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.loyalty_api", "schema.member_program", "square.orders"], "one": "Reconcile loyalty points with member, order, earn/burn rules, reward, balance, expiration caveat, redemption, and audit receipt.", "problem": "Agents need loyalty balance receipts before awarding, redeeming, or adjusting points.", "receipts": ["member_ref", "order_ref", "loyalty_account_ref", "points_balance_status", "decision"], "forbidden": ["award_redeem_or_adjust_points_without_member_order_rule_balance_and_audit_receipts", "hide_expiration_or_reward_terms", "redeem_points_against_wrong_account"]},
    {"id": "loyalty.promotion_coupon_stack_packet", "name": "Promotion Coupon Stack Packet", "cat": "data_validation", "score": 48, "sources": ["square.loyalty_api", "google.merchant_api", "ftc.advertising_marketing_internet"], "one": "Validate coupon stacking with offer, eligibility, product/category, discount limits, expiration, exclusions, price impact, and customer disclosure.", "problem": "Agents need promotion receipts before applying discounts or publishing coupons.", "receipts": ["promotion_ref", "customer_ref", "eligibility_status", "discount_status", "decision"], "forbidden": ["apply_or_publish_coupon_without_eligibility_product_discount_limit_expiration_exclusion_and_disclosure_receipts", "stack_discounts_against_policy", "hide_final_price_or_required_condition"]},
    {"id": "loyalty.gift_card_balance_redemption_packet", "name": "Gift Card Balance Redemption Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.gift_cards_api", "pci.dss_standards", "square.orders"], "one": "Validate gift card balances and redemptions with card/account reference, activation, activity, balance, order, partial redemption, and fraud/receipt status.", "problem": "Agents need balance and activity receipts before redeeming, reversing, or adjusting gift cards.", "receipts": ["gift_card_ref", "order_ref", "activity_ref", "balance_status", "decision"], "forbidden": ["redeem_reverse_or_adjust_gift_card_without_card_activity_balance_order_and_fraud_review_receipts", "expose_full_card_number_or_secret", "allow_duplicate_redemption"]},
    {"id": "merchant.pos_catalog_price_sync_packet", "name": "Merchant POS Catalog Price Sync Packet", "cat": "api_connector", "score": 48, "sources": ["square.catalog", "google.merchant_api", "schema.offer"], "one": "Synchronize POS and online catalog prices with item, variation, tax/fee, availability, channel, effective date, and approval receipt.", "problem": "Agents need catalog and price receipts before syncing POS, listings, and merchant feeds.", "receipts": ["merchant_ref", "item_ref", "channel_ref", "effective_date", "decision"], "forbidden": ["sync_catalog_or_price_without_item_variation_tax_fee_channel_effective_date_and_approval_receipts", "overwrite_live_price_from_stale_feed", "hide_channel_specific_fee_or_availability"]},
    {"id": "merchant.order_refund_dispute_packet", "name": "Merchant Order Refund Dispute Packet", "cat": "finance_accounting", "score": 49, "sources": ["square.orders", "square.refunds", "stripe.disputes", "ftc.mail_order_rule"], "one": "Reconcile merchant refunds and disputes with order, payment, fulfillment, refund policy, customer reason, dispute state, evidence, and decision.", "problem": "Agents need order/payment receipts before refunding, denying, or escalating disputes.", "receipts": ["merchant_ref", "order_ref", "payment_ref", "refund_or_dispute_status", "decision"], "forbidden": ["refund_deny_or_escalate_order_dispute_without_order_payment_fulfillment_policy_reason_and_evidence_receipts", "store_card_details_in_case_notes", "ignore_prior_refund_or_fulfillment_status"]},
    {"id": "merchant.chargeback_evidence_packet", "name": "Merchant Chargeback Evidence Packet", "cat": "human_approval_review", "score": 50, "sources": ["square.disputes_api", "stripe.disputes", "square.orders"], "one": "Assemble chargeback evidence with dispute reason, order/payment, fulfillment, customer communication, refund state, documents, deadline, and submit/accept decision.", "problem": "Agents need evidence receipts before submitting chargeback responses or accepting losses.", "receipts": ["merchant_ref", "dispute_ref", "order_ref", "evidence_status", "decision"], "forbidden": ["submit_or_accept_chargeback_without_dispute_reason_order_payment_fulfillment_communication_refund_deadline_and_review_receipts", "fabricate_or_overstate_evidence", "miss_deadline_without_escalation"]},
    {"id": "merchant.payout_reconciliation_packet", "name": "Merchant Payout Reconciliation Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.connect", "square.merchants_api", "square.orders"], "one": "Reconcile merchant payouts with seller/location, gross sales, fees, refunds, disputes, adjustments, payout timing, bank route status, and receipt.", "problem": "Agents need payout receipts before explaining balances, releasing payouts, or escalating merchant support.", "receipts": ["merchant_ref", "payout_ref", "sales_period", "adjustment_status", "decision"], "forbidden": ["release_explain_or_adjust_payout_without_merchant_location_sales_fees_refunds_disputes_adjustments_and_bank_route_receipts", "expose_bank_details_without_auth", "ignore_pending_dispute_or_refund"]},
]

QUARANTINE = [
    {"item": "Local business profile, hours, menu, offer, review response, duplicate listing, or public location change completed without ownership, source, name/address/phone, fee/price, disclosure, privacy, and reviewer receipts", "url": URLS["google.business_profile_apis"], "reason": "Local-commerce automation changes public merchant facts and consumer-facing claims.", "risk": "privacy", "safe_alternative": "Use business-profile sync, hours exception, review response, duplicate listing, and local offer disclosure packets."},
    {"item": "Marketplace or classified listing, buyer-seller message, prohibited item screen, meetup, or local pickup action completed without seller identity, item/category, contact channel, safety notice, platform policy, payment route, and approval receipts", "url": URLS["ftc.advertising_marketing_internet"], "reason": "Marketplace and classifieds workflows can expose contact data, enable unsafe transactions, or publish restricted listings.", "risk": "unsafe", "safe_alternative": "Use seller onboarding, listing readiness, message safety, classified identity/contact, prohibited-item, and meetup/payment-risk packets."},
    {"item": "Booking, waitlist, event ticket, deposit, cancellation, no-show, refund, or transfer action completed without service/event, slot/capacity, timezone, customer identity, fee terms, payment authorization, refund/transfer policy, and communication receipts", "url": URLS["square.bookings_api"], "reason": "Booking automation creates customer commitments and fee/refund exposure.", "risk": "unsafe", "safe_alternative": "Use availability-slot, deposit/cancellation/no-show, waitlist, and event ticket refund/transfer packets."},
    {"item": "Membership, recurring billing, check-in, benefit entitlement, loyalty points, coupon, promotion, or gift-card action completed without member identity, program terms, consent, balance, eligibility, expiration, redemption, and audit receipts", "url": URLS["schema.member_program"], "reason": "Membership and loyalty workflows can create unauthorized charges, benefit leakage, or incorrect balances.", "risk": "privacy", "safe_alternative": "Use membership enrollment, recurring membership billing, entitlement check-in, loyalty points, coupon stack, and gift-card packets."},
    {"item": "Merchant POS, catalog price sync, order refund, dispute, chargeback, payout, or in-person payment action completed without merchant/location, order/payment, item/price/tax, fulfillment, refund policy, dispute evidence, payout route, PCI boundary, and reviewer receipts", "url": URLS["pci.dss_standards"], "reason": "Merchant operations touch payment, payout, refund, and dispute systems where unreviewed changes can create financial or privacy harm.", "risk": "unsafe", "safe_alternative": "Use POS catalog price sync, order refund dispute, chargeback evidence, and payout reconciliation packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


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
    marker = "## Batch 82 - Local commerce, marketplace, bookings, memberships, loyalty, and merchant operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Google Business Profile, Google Merchant, Google Maps Places, Yelp Fusion/review response, Schema.org commerce vocabulary, Square Bookings/Customers/Loyalty/Gift Cards/Merchants/Disputes/Catalog/Orders/Refunds, Stripe Connect/Disputes/Terminal/Subscriptions, Calendly, Eventbrite, Mailchimp, Twilio, Meta Graph, FTC advertising/endorsement/junk-fee/negative-option/mail-order, PCI DSS, and NIST Privacy Framework contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["local business profile sync workflow", "marketplace seller onboarding workflow", "classified listing safety workflow", "booking deposit and waitlist workflow", "merchant payout and dispute workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["local hours freshness endpoint", "marketplace listing policy endpoint", "booking slot availability endpoint", "loyalty balance redemption endpoint", "merchant chargeback evidence endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["merchant payout reconciliation worker", "chargeback evidence assembly worker", "local listing duplicate detection worker", "gift card balance reconciliation worker", "event ticket refund transfer worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["local offer disclosure reviewer", "review response privacy redactor", "classified safety caveat reviewer", "membership billing terms reviewer", "chargeback evidence checklist reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["local commerce profile MCP tool", "marketplace listing MCP tool", "booking availability MCP tool", "loyalty redemption MCP tool", "merchant dispute MCP tool"])
    write_json(ROOT / "catalog" / "local-commerce-marketplace-bookings-memberships-loyalty-merchant-patterns.json", {"schema": "common-capability-actions.local_commerce_marketplace_bookings_memberships_loyalty_merchant_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md").write_text(f"""# Local Commerce, Marketplace, Bookings, Memberships, Loyalty, And Merchant Worker Actions

Batch 82 completed: `{NOW}`

This slice adds local business profile sync, hours/holiday exceptions, review
responses, duplicate listing claims, local offer/menu/service disclosures,
marketplace seller onboarding, listing policy readiness, buyer-seller message
safety, classified identity/contact safety, prohibited item screening, meetup
payment-risk notices, service availability booking slots, deposit/cancellation
and no-show fee review, waitlist notifications, event ticket refund/transfer,
membership enrollment, recurring membership billing, entitlement check-in,
loyalty points, promotion/coupon stacking, gift-card redemption, POS catalog
price sync, order refund/dispute reconciliation, chargeback evidence, and
merchant payout reconciliation workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Local-commerce workflows need ownership, location, profile, hours,
  name/address/phone, review, price/fee, availability, disclosure, and
  publication receipts.
- Marketplace and classified workflows need seller identity, listing/category,
  prohibited-item screen, contact channel, buyer/seller message scope, payment
  safety, and approval receipts.
- Booking and event workflows need service/event, slot/capacity, timezone,
  customer, fee/deposit/no-show/refund terms, payment authorization, and
  communication receipts.
- Membership, loyalty, gift-card, POS, refund, dispute, chargeback, and payout
  workflows need member/customer, merchant/location, order/payment, consent,
  terms, balance, evidence, PCI boundary, and reviewer receipts.

## Honest Gaps

- No package was installed and no Google, Yelp, Schema.org, Square, Stripe,
  Calendly, Eventbrite, Mailchimp, Twilio, Meta, FTC, PCI, NIST, cloud resource,
  paid API, secret, browser, container, marketplace, booking platform, loyalty
  system, POS, payment processor, or production merchant system was executed or
  called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local-commerce, marketplace,
  booking, membership, loyalty, POS, dispute, payout, review, or merchant
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "local-commerce-marketplace-bookings-memberships-loyalty-merchant.md"
    marker = "## Batch 82 Expansion"
    text = path.read_text() if path.exists() else "# Local Commerce / Marketplace / Bookings / Memberships / Loyalty / Merchant Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Local commerce: profile sync, hours/holiday exceptions, review responses,
  duplicate listing claims, and offer/menu/service disclosures.
- Marketplace and classifieds: seller onboarding, listing policy readiness,
  buyer-seller message safety, identity/contact safety, prohibited-item screens,
  and meetup/payment-risk notices.
- Bookings and events: availability slots, deposits/cancellation/no-show fees,
  waitlist capacity notifications, and event ticket refund/transfer.
- Memberships, loyalty, gift cards, and merchant operations: enrollment,
  recurring billing, check-in entitlements, points, coupons, gift cards, POS
  price sync, refunds/disputes, chargebacks, and payout reconciliation.

Representative Batch 82 action IDs:

{action_ids}

Primary Batch 82 report:

```text
/home/username/code_projects/common-capability-actions/reports/local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 82 added local commerce, marketplace services, classifieds, bookings,
memberships, loyalty, and merchant operations workflow actions. High-fit
additions include local business profile sync, hours/holiday exceptions, review
responses, duplicate listing claims, offer/menu/service disclosures, seller
onboarding, listing readiness, buyer-seller message safety, classified
identity/contact safety, prohibited-item screens, meetup/payment notices,
booking availability, deposit/cancellation/no-show review, waitlists, event
ticket refund/transfer, membership enrollment, recurring membership billing,
member check-in entitlements, loyalty points, promotion/coupon stacking, gift
cards, POS price sync, order refunds/disputes, chargeback evidence, and payout
reconciliation packets.

Strategic finding:

Teleon should treat local commerce and merchant operations as a mixed public
facts, consumer commitment, payment, membership, messaging, review, and dispute
control layer. Agents need merchant, location, seller, listing, customer,
booking, member, loyalty, order, payment, refund, dispute, payout, policy,
consent, and source receipts before changing public business profiles,
publishing listings, charging fees, awarding benefits, messaging customers,
submitting chargeback evidence, or reconciling payouts.

No packages were installed. No Google, Yelp, Schema.org, Square, Stripe,
Calendly, Eventbrite, Mailchimp, Twilio, Meta, FTC, PCI, NIST, cloud, paid API,
secret, browser, container, marketplace, booking platform, loyalty system, POS,
payment processor, or production merchant system was used by this batch.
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
        "Google Business Profile, Google Merchant, Google Maps Places, Yelp Fusion/review response, Schema.org LocalBusiness/Offer/Review/Event/Reservation/MemberProgram/MerchantReturnPolicy, Square Bookings/Customers/Loyalty/Gift Cards/Merchants/Disputes/Catalog/Orders/Refunds, Stripe Connect/Disputes/Terminal/Subscriptions, Calendly, Eventbrite, Mailchimp, Twilio, Meta Graph, FTC advertising/endorsement/junk-fee/negative-option/mail-order, PCI DSS, and NIST Privacy Framework sources",
        "Local commerce workflows covering business profile sync, hours/holiday exceptions, review responses, duplicate listing claims, local offers, menus, services, fees, and disclosures",
        "Marketplace, classified, booking, event, membership, loyalty, gift-card, POS, refund, dispute, chargeback, payout, and merchant support workflows",
    ]
    state["batch_82"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_82"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 82 - Local commerce, marketplace, bookings, memberships, loyalty, and merchant operations workflows"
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
- Added `catalog/local-commerce-marketplace-bookings-memberships-loyalty-merchant-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md`.
- Added `use-cases/local-commerce-marketplace-bookings-memberships-loyalty-merchant.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Local-commerce workflows need ownership, location, profile, hours,
  name/address/phone, review, price/fee, availability, disclosure, and
  publication receipts.
- Marketplace and classified workflows need seller identity, listing/category,
  prohibited-item screen, contact channel, buyer/seller message scope, payment
  safety, and approval receipts.
- Booking and event workflows need service/event, slot/capacity, timezone,
  customer, fee/deposit/no-show/refund terms, payment authorization, and
  communication receipts.
- Membership, loyalty, gift-card, POS, refund, dispute, chargeback, and payout
  workflows need member/customer, merchant/location, order/payment, consent,
  terms, balance, evidence, PCI boundary, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Google, Yelp, Schema.org, Square, Stripe, Calendly, Eventbrite, Mailchimp,
  Twilio, Meta, FTC, PCI, NIST, cloud resource, paid API, secret, browser,
  container, marketplace, booking platform, loyalty system, POS, payment
  processor, or production merchant system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 82" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 82

Completed local commerce, marketplace services, classifieds, bookings,
memberships, loyalty, and merchant operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md
```

New high-fit local commerce, marketplace, booking, membership, loyalty, and
merchant candidates:

- `localcommerce.google_business_profile_location_sync_packet`
- `localcommerce.hours_holiday_exception_packet`
- `localcommerce.local_review_response_packet`
- `localcommerce.local_offer_menu_service_disclosure_packet`
- `marketplace.seller_onboarding_kyc_tax_packet`
- `marketplace.seller_listing_policy_readiness_packet`
- `marketplace.buyer_seller_message_safety_packet`
- `classifieds.listing_identity_contact_safety_packet`
- `classifieds.prohibited_item_policy_screen_packet`
- `bookings.service_availability_slot_packet`
- `bookings.deposit_cancellation_no_show_packet`
- `bookings.event_ticket_refund_transfer_packet`
- `memberships.recurring_membership_billing_packet`
- `loyalty.points_accrual_redemption_packet`
- `loyalty.gift_card_balance_redemption_packet`
- `merchant.chargeback_evidence_packet`
- `merchant.payout_reconciliation_packet`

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
