# Local Commerce, Marketplace, Bookings, Memberships, Loyalty, And Merchant Worker Actions

Batch 82 completed: `2026-06-10T05:55:56Z`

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

- Google Business Profile APIs: https://developers.google.com/my-business
- Google Merchant API: https://developers.google.com/merchant/api
- Google Maps Places API: https://developers.google.com/maps/documentation/places/web-service
- Yelp Fusion API: https://docs.developer.yelp.com/docs/fusion-intro
- Yelp Respond to Reviews API: https://docs.developer.yelp.com/docs/respond-to-reviews-api
- Schema.org LocalBusiness: https://schema.org/LocalBusiness
- Schema.org Offer: https://schema.org/Offer
- Schema.org Review: https://schema.org/Review
- Schema.org Event: https://schema.org/Event
- Schema.org Reservation: https://schema.org/Reservation
- Schema.org MemberProgram: https://schema.org/MemberProgram
- Schema.org MerchantReturnPolicy: https://schema.org/MerchantReturnPolicy
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Loyalty API: https://developer.squareup.com/reference/square/loyalty-api
- Square Gift Cards API: https://developer.squareup.com/reference/square/gift-cards-api
- Square Merchants API: https://developer.squareup.com/reference/square/merchants-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Refunds API: https://developer.squareup.com/reference/square/refunds-api
- Stripe Connect Documentation: https://docs.stripe.com/connect
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Terminal: https://docs.stripe.com/terminal
- Stripe Subscriptions: https://docs.stripe.com/billing/subscriptions/overview
- Calendly Developer API: https://developer.calendly.com/
- Eventbrite API: https://www.eventbrite.com/platform/api
- Mailchimp Marketing API List Members: https://mailchimp.com/developer/marketing/api/list-members/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Meta Graph API: https://developers.facebook.com/docs/graph-api/
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsement Guides: https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking
- FTC Junk Fees Rule: https://www.ftc.gov/legal-library/browse/rules/junk-fees-rule
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## New Actions

- `localcommerce.google_business_profile_location_sync_packet` (49/50): Synchronize local business profile data with location, name/address/phone, category, website, ownership, source freshness, and publication receipt.
- `localcommerce.hours_holiday_exception_packet` (48/50): Validate regular hours and holiday exceptions with location, date range, timezone, source channel, customer notice, and freshness receipt.
- `localcommerce.local_review_response_packet` (48/50): Draft and approve local review responses with review source, author/public context, rating, issue, disclosure caveat, privacy redaction, and response receipt.
- `localcommerce.duplicate_listing_claim_packet` (47/50): Detect duplicate local listings with place IDs, name/address/phone match, ownership claim, merge/suppress recommendation, and reviewer status.
- `localcommerce.local_offer_menu_service_disclosure_packet` (49/50): Review local offers, menus, services, fees, discounts, availability, expiration, and required disclosures before publication.
- `marketplace.seller_onboarding_kyc_tax_packet` (50/50): Onboard sellers with identity/business profile, payout account, platform terms, tax/verification status, privacy scope, and approval receipt.
- `marketplace.seller_listing_policy_readiness_packet` (49/50): Validate marketplace listing readiness with product/service, category, price, return policy, prohibited-claim screen, media, availability, and seller approval.
- `marketplace.buyer_seller_message_safety_packet` (48/50): Moderate buyer-seller messages with participant identity, consent/channel, listing context, payment-safety warning, prohibited content screen, and escalation.
- `classifieds.listing_identity_contact_safety_packet` (48/50): Screen classified listings with seller identity, contact method, location granularity, item/service description, safety caveat, and publication decision.
- `classifieds.prohibited_item_policy_screen_packet` (48/50): Screen classified or marketplace items against category, age/regulatory, payment, delivery, and platform policy restrictions with reviewer decision.
- `classifieds.meetup_payment_risk_notice_packet` (47/50): Prepare classified meetup or local pickup notices with location scope, payment route, safety warning, contact channel, cancellation path, and completion receipt.
- `bookings.service_availability_slot_packet` (49/50): Create booking slots with service, staff/resource, location, duration, timezone, availability, customer identity, and confirmation receipt.
- `bookings.deposit_cancellation_no_show_packet` (49/50): Review booking deposits, cancellation windows, no-show fees, payment authorization, reminder status, and refund/waiver decision.
- `bookings.waitlist_capacity_notification_packet` (47/50): Manage waitlists with customer, service/event, capacity, priority/order, contact consent, expiration, notification, and acceptance receipt.
- `bookings.event_ticket_refund_transfer_packet` (48/50): Coordinate event ticket refunds or transfers with event, ticket/order, attendee, refund/transfer policy, timing, payment route, and confirmation.
- `memberships.enrollment_consent_profile_packet` (49/50): Enroll members with program terms, identity/profile, benefits, data use, communication preferences, consent, and welcome receipt.
- `memberships.recurring_membership_billing_packet` (50/50): Validate recurring membership billing with material terms, price/frequency, renewal date, cancellation path, consent, invoice/charge status, and confirmation.
- `memberships.access_checkin_entitlement_packet` (48/50): Validate member check-ins with identity, membership tier, benefit entitlement, location/resource, guest policy, privacy caveat, and access decision.
- `loyalty.points_accrual_redemption_packet` (49/50): Reconcile loyalty points with member, order, earn/burn rules, reward, balance, expiration caveat, redemption, and audit receipt.
- `loyalty.promotion_coupon_stack_packet` (48/50): Validate coupon stacking with offer, eligibility, product/category, discount limits, expiration, exclusions, price impact, and customer disclosure.
- `loyalty.gift_card_balance_redemption_packet` (49/50): Validate gift card balances and redemptions with card/account reference, activation, activity, balance, order, partial redemption, and fraud/receipt status.
- `merchant.pos_catalog_price_sync_packet` (48/50): Synchronize POS and online catalog prices with item, variation, tax/fee, availability, channel, effective date, and approval receipt.
- `merchant.order_refund_dispute_packet` (49/50): Reconcile merchant refunds and disputes with order, payment, fulfillment, refund policy, customer reason, dispute state, evidence, and decision.
- `merchant.chargeback_evidence_packet` (50/50): Assemble chargeback evidence with dispute reason, order/payment, fulfillment, customer communication, refund state, documents, deadline, and submit/accept decision.
- `merchant.payout_reconciliation_packet` (49/50): Reconcile merchant payouts with seller/location, gross sales, fees, refunds, disputes, adjustments, payout timing, bank route status, and receipt.

## Highest-Fit Candidates

- `marketplace.seller_onboarding_kyc_tax_packet` - Marketplace Seller Onboarding KYC Tax Packet
- `memberships.recurring_membership_billing_packet` - Recurring Membership Billing Packet
- `merchant.chargeback_evidence_packet` - Merchant Chargeback Evidence Packet
- `bookings.deposit_cancellation_no_show_packet` - Deposit Cancellation No-Show Packet
- `bookings.service_availability_slot_packet` - Service Availability Slot Packet
- `localcommerce.google_business_profile_location_sync_packet` - Google Business Profile Location Sync Packet
- `localcommerce.local_offer_menu_service_disclosure_packet` - Local Offer Menu Service Disclosure Packet
- `loyalty.gift_card_balance_redemption_packet` - Gift Card Balance Redemption Packet
- `loyalty.points_accrual_redemption_packet` - Loyalty Points Accrual Redemption Packet
- `marketplace.seller_listing_policy_readiness_packet` - Marketplace Seller Listing Policy Readiness Packet
- `memberships.enrollment_consent_profile_packet` - Membership Enrollment Consent Profile Packet
- `merchant.order_refund_dispute_packet` - Merchant Order Refund Dispute Packet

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
