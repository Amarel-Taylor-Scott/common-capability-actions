# Local Commerce / Marketplace / Bookings / Memberships / Loyalty / Merchant Use Cases

## Batch 82 Expansion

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

- `localcommerce.google_business_profile_location_sync_packet`
- `localcommerce.hours_holiday_exception_packet`
- `localcommerce.local_review_response_packet`
- `localcommerce.duplicate_listing_claim_packet`
- `localcommerce.local_offer_menu_service_disclosure_packet`
- `marketplace.seller_onboarding_kyc_tax_packet`
- `marketplace.seller_listing_policy_readiness_packet`
- `marketplace.buyer_seller_message_safety_packet`
- `classifieds.listing_identity_contact_safety_packet`
- `classifieds.prohibited_item_policy_screen_packet`
- `classifieds.meetup_payment_risk_notice_packet`
- `bookings.service_availability_slot_packet`
- `bookings.deposit_cancellation_no_show_packet`
- `bookings.waitlist_capacity_notification_packet`
- `bookings.event_ticket_refund_transfer_packet`
- `memberships.enrollment_consent_profile_packet`
- `memberships.recurring_membership_billing_packet`
- `memberships.access_checkin_entitlement_packet`
- `loyalty.points_accrual_redemption_packet`
- `loyalty.promotion_coupon_stack_packet`
- `loyalty.gift_card_balance_redemption_packet`
- `merchant.pos_catalog_price_sync_packet`
- `merchant.order_refund_dispute_packet`
- `merchant.chargeback_evidence_packet`
- `merchant.payout_reconciliation_packet`

Primary Batch 82 report:

```text
/home/username/code_projects/common-capability-actions/reports/local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md
```
