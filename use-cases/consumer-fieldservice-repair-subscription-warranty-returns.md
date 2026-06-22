# Consumer / Field Service / Repair / Subscription / Warranty / Returns Use Cases

## Batch 80 Expansion

High-fit CapabilityAction families:

- Consumer service: appointment booking, reschedule, identity/privacy intake,
  contact consent, complaint escalation, and remote support privacy.
- Field service: skill/parts dispatch, ETA exceptions, lockout/tagout,
  electrical safety, HazCom/PPE, refrigerant Section 608, and work completion.
- Repair and warranty: repair estimates, device data privacy, repair restriction
  review, parts recall screening, Magnuson-Moss coverage, warranty RMA, and
  remedy workflows.
- Subscriptions and returns: negative option, ROSCA enrollment, trial
  conversion, cancellation/save offers, recurring billing disputes, mail-order
  delay/refund, and product recall remedies.

Representative Batch 80 action IDs:

- `consumer.appointment_booking_reschedule_packet`
- `consumer.service_identity_privacy_intake_packet`
- `consumer.contact_preference_consent_packet`
- `consumer.complaint_resolution_escalation_packet`
- `consumer.remote_support_session_privacy_packet`
- `fieldservice.dispatch_skill_parts_route_packet`
- `fieldservice.arrival_window_eta_exception_packet`
- `fieldservice.lockout_tagout_safety_packet`
- `fieldservice.electrical_service_safety_packet`
- `fieldservice.hazcom_ppe_material_packet`
- `fieldservice.refrigerant_section608_service_packet`
- `fieldservice.work_completion_customer_signoff_packet`
- `repair.repair_estimate_authorization_packet`
- `repair.device_data_privacy_packet`
- `repair.repair_restriction_warranty_review_packet`
- `repair.parts_serial_recall_screen_packet`
- `subscription.negative_option_disclosure_packet`
- `subscription.rosca_enrollment_consent_packet`
- `subscription.trial_conversion_notice_packet`
- `subscription.cancel_save_offer_review_packet`
- `subscription.recurring_billing_dispute_packet`
- `warranty.magnuson_moss_coverage_packet`
- `warranty.claim_entitlement_rma_packet`
- `returns.mail_order_delay_refund_packet`
- `returns.product_recall_remedy_packet`

Primary Batch 80 report:

```text
/home/username/code_projects/common-capability-actions/reports/consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md
```
