# Consumer Services, Field Service, Repair Dispatch, Appointments, Subscriptions, Warranties, And Returns Worker Actions

Batch 80 completed: `2026-06-10T05:33:29Z`

This slice adds appointment booking/reschedule, service identity privacy intake,
contact preference consent, complaint escalation, remote support privacy,
dispatch skill/parts/routing, arrival-window ETA exceptions, lockout/tagout,
electrical service safety, HazCom/PPE material handling, refrigerant Section
608 service, work completion signoff, repair estimate authorization, device
data privacy, repair restriction warranty review, parts serial recall screening,
negative-option disclosure, ROSCA enrollment consent, trial conversion notice,
cancel/save offer review, recurring billing dispute, Magnuson-Moss warranty
coverage, warranty RMA entitlement, mail-order delay/refund, and product recall
remedy workflows.

## Sources

- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- FTC Businessperson's Guide to Federal Warranty Law: https://www.ftc.gov/business-guidance/resources/businesspersons-guide-federal-warranty-law
- Magnuson-Moss Warranty Act: https://www.ftc.gov/legal-library/browse/statutes/magnuson-moss-warranty-federal-trade-commission-improvements-act
- Nixing the Fix FTC Report: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- Restore Online Shoppers' Confidence Act: https://www.ftc.gov/legal-library/browse/statutes/restore-online-shoppers-confidence-act
- FTC Cooling-Off Rule: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Refunds: https://www.ftc.gov/enforcement/refunds
- CPSC Recalls: https://www.cpsc.gov/Recalls
- SaferProducts.gov: https://www.saferproducts.gov/
- CPSC Business Education: https://www.cpsc.gov/Business--Manufacturing/Business-Education
- NHTSA Recalls: https://www.nhtsa.gov/recalls
- EPA Section 608 Technician Certification: https://www.epa.gov/section608
- EPA Section 608 Technician Certification Requirements: https://www.epa.gov/section608/section-608-technician-certification
- OSHA Control of Hazardous Energy: https://www.osha.gov/control-hazardous-energy
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FCC Stop Unwanted Robocalls and Texts: https://www.fcc.gov/consumers/guides/stop-unwanted-robocalls-and-texts
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- USPS Returns: https://www.usps.com/business/returns.htm
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## New Actions

- `consumer.appointment_booking_reschedule_packet` (48/50): Manage service appointment booking and rescheduling with customer, time window, location, service scope, fee/cancellation terms, consented contact channel, and decision.
- `consumer.service_identity_privacy_intake_packet` (49/50): Collect consumer service intake with identity check, purpose, minimal data, payment separation, household/contact scope, retention, and reviewer status.
- `consumer.contact_preference_consent_packet` (49/50): Validate customer contact preference with phone/email/SMS channel, consent source, opt-out status, transactional purpose, time window, and audit receipt.
- `consumer.complaint_resolution_escalation_packet` (48/50): Route consumer complaints with issue, product/service, evidence, desired resolution, escalation clock, regulator/source caveat, response, and closeout.
- `consumer.remote_support_session_privacy_packet` (48/50): Review remote support evidence with session purpose, device/account scope, screen-share consent, recording status, payment redaction, session log, and closure.
- `fieldservice.dispatch_skill_parts_route_packet` (49/50): Match field-service dispatch with work order, technician skill, hazard/PPE flags, parts/tools readiness, route, appointment window, and customer confirmation.
- `fieldservice.arrival_window_eta_exception_packet` (47/50): Track ETA exceptions with appointment, technician route, delay reason, customer contact preference, revised window, fee impact, and notification receipt.
- `fieldservice.lockout_tagout_safety_packet` (50/50): Validate servicing safety with hazardous energy sources, lockout/tagout steps, authorized employee, verification, affected people, incident caveat, and release decision.
- `fieldservice.electrical_service_safety_packet` (49/50): Review electrical service safety with asset, voltage/energy hazard, qualified worker status, PPE, test instrument, de-energized/energized status, and approval.
- `fieldservice.hazcom_ppe_material_packet` (48/50): Prepare hazardous-material service evidence with chemical/product, SDS, label status, exposure route, PPE, disposal/cleanup note, and technician acknowledgement.
- `fieldservice.refrigerant_section608_service_packet` (49/50): Track refrigeration/AC service evidence with appliance, refrigerant, technician certification, leak/repair activity, recovery equipment, service record, and compliance status.
- `fieldservice.work_completion_customer_signoff_packet` (48/50): Close work orders with completed task, replaced parts, warranty effect, safety check, customer signoff, payment/authorization status, and follow-up route.
- `repair.repair_estimate_authorization_packet` (49/50): Review repair estimate with diagnosis, labor, parts, fees, warranty effect, decline/approve path, expiration, customer authorization, and decision.
- `repair.device_data_privacy_packet` (49/50): Prepare device repair data privacy evidence with device, unlock/access scope, backup/wipe status, sensitive-data warning, technician access, and closeout.
- `repair.repair_restriction_warranty_review_packet` (48/50): Assess repair restriction or warranty denial evidence with product, warranty terms, authorized/independent repair, tie-in caveat, parts availability, and reviewer decision.
- `repair.parts_serial_recall_screen_packet` (49/50): Screen parts and serialized products against recall/remedy evidence with model, serial, lot/date, safety notice, remedy status, and customer action.
- `subscription.negative_option_disclosure_packet` (50/50): Validate subscription offer disclosures with recurring charge, billing frequency, material terms, cancellation method, consent capture, channel, and approval.
- `subscription.rosca_enrollment_consent_packet` (49/50): Review online subscription enrollment with seller, post-transaction offer, billing terms, express informed consent, payment source, confirmation, and audit trail.
- `subscription.trial_conversion_notice_packet` (48/50): Track free trial conversion evidence with trial start/end, price after trial, reminder/notice status, consent, cancellation path, and charge decision.
- `subscription.cancel_save_offer_review_packet` (47/50): Review cancellation flow with customer intent, retention offer, contact consent, friction points, effective cancellation date, confirmation, and refund/credit caveat.
- `subscription.recurring_billing_dispute_packet` (48/50): Reconcile recurring billing disputes with subscription, authorization, charge date, cancellation status, payment route, evidence, provisional credit/refund, and decision.
- `warranty.magnuson_moss_coverage_packet` (50/50): Validate warranty coverage with product, purchase date, written warranty, implied/service contract caveats, remedy, exclusions, repair history, and reviewer decision.
- `warranty.claim_entitlement_rma_packet` (49/50): Create warranty RMA evidence with entitlement, serial/lot, proof of purchase, defect claim, remedy route, shipping label, inspection plan, and customer notice.
- `returns.mail_order_delay_refund_packet` (49/50): Review remote-order delay/refund evidence with promised ship date, delay notice, customer consent, cancellation, payment/refund route, and closeout.
- `returns.product_recall_remedy_packet` (49/50): Coordinate recall remedy with product, serial/lot/VIN, recall notice, customer contact, stop-use instruction, repair/refund/replacement option, and completion receipt.

## Highest-Fit Candidates

- `fieldservice.lockout_tagout_safety_packet` - Lockout Tagout Safety Packet
- `subscription.negative_option_disclosure_packet` - Negative Option Disclosure Packet
- `warranty.magnuson_moss_coverage_packet` - Magnuson-Moss Warranty Coverage Packet
- `consumer.contact_preference_consent_packet` - Contact Preference Consent Packet
- `consumer.service_identity_privacy_intake_packet` - Service Identity Privacy Intake Packet
- `fieldservice.dispatch_skill_parts_route_packet` - Dispatch Skill Parts Route Packet
- `fieldservice.electrical_service_safety_packet` - Electrical Service Safety Packet
- `fieldservice.refrigerant_section608_service_packet` - Refrigerant Section 608 Service Packet
- `repair.device_data_privacy_packet` - Device Data Privacy Packet
- `repair.parts_serial_recall_screen_packet` - Parts Serial Recall Screen Packet
- `repair.repair_estimate_authorization_packet` - Repair Estimate Authorization Packet
- `returns.mail_order_delay_refund_packet` - Mail Order Delay Refund Packet

## Teleon Takeaways

- Consumer-service workflows need customer identity, purpose, consent/contact
  channel, time window, service scope, fee/cancellation caveat, and reviewer
  receipts.
- Field-service workflows need work order, asset, route, qualified technician,
  hazard/PPE/certification, safety control, completion, and customer signoff
  receipts.
- Repair and warranty workflows need diagnosis, estimate, authorization,
  product/serial, proof of purchase, warranty terms, recall status, remedy, and
  privacy receipts.
- Subscription and returns workflows need material terms, recurring charge,
  consent, cancellation path, order/shipment promise, delay notice, refund,
  charge, RMA, and remedy receipts.

## Honest Gaps

- No package was installed and no FTC, CPSC, NHTSA, EPA, OSHA, FCC, CFPB, USPS,
  NIST, PCI, cloud resource, paid API, secret, browser, container, field service
  platform, subscription billing system, repair system, payment processor, RMA
  system, or production consumer-service system was executed or called by this
  batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local consumer service, field
  service, subscription, repair, warranty, returns, recall, payment, or safety
  integration is configured or healthy.
