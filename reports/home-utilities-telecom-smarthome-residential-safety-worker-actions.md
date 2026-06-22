# Home Services, Utilities, Telecom, Smart-Home, And Residential Safety Worker Actions

Batch 81 completed: `2026-06-10T05:47:31Z`

This slice adds home-service estimate authorization, lead-safe renovation,
mold/moisture triage, radon testing/mitigation, smoke-alarm testing,
carbon-monoxide/generator safety, home energy assessment, smart thermostat
rebate setup, power-outage safety, utility outage/credit, high-bill
investigation, payment arrangement/disconnect notice, meter access, broadband
consumer-label offer, broadband install access, speed-performance complaint,
equipment return billing, cable package change, CPNI account authentication,
number porting, emergency 911 outage escalation, smart-home IoT security,
camera/audio privacy handoff, appliance recall remedy, and home fire escape
plan workflows.

## Sources

- FCC Broadband Consumer Labels: https://www.fcc.gov/broadbandlabels
- FCC Consumer Complaint Center: https://consumercomplaints.fcc.gov/hc/en-us
- FCC Number Porting: https://www.fcc.gov/consumers/guides/porting-keeping-your-phone-number-when-you-change-providers
- FCC Customer Proprietary Network Information: https://www.fcc.gov/general/customer-proprietary-network-information
- FCC Cable Television Consumer Guide: https://www.fcc.gov/consumers/guides/cable-television
- FCC 911 and E911 Services: https://www.fcc.gov/general/911-and-e911-services
- FTC Cooling-Off Rule: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- EPA Renovation, Repair and Painting Program: https://www.epa.gov/lead/renovation-repair-and-painting-program
- EPA Mold: https://www.epa.gov/mold
- EPA Indoor Air Quality: https://www.epa.gov/indoor-air-quality-iaq
- EPA Radon: https://www.epa.gov/radon
- DOE Energy Saver Home Energy Assessments: https://www.energy.gov/energysaver/home-energy-assessments
- ENERGY STAR Smart Thermostats: https://www.energystar.gov/products/smart_thermostats
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- USFA Smoke Alarms: https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/smoke-alarms/
- USFA Escape Planning: https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/escape-planning/
- CPSC Carbon Monoxide Information Center: https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center
- CPSC Recalls: https://www.cpsc.gov/Recalls
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Control of Hazardous Energy: https://www.osha.gov/control-hazardous-energy
- NIST Cybersecurity for IoT Program: https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/

## New Actions

- `home.service_estimate_scope_authorization_packet` (49/50): Validate home-service estimates with scope, address, price/fees, cancellation/cooling-off caveat, access window, change authorization, and customer approval.
- `home.lead_safe_renovation_rrp_packet` (50/50): Prepare renovation evidence with property age, disturbed surface, lead-safe/RRP applicability, contractor certification, occupant notice, containment plan, and closeout.
- `home.mold_moisture_cleanup_triage_packet` (48/50): Triage mold and moisture service requests with source of moisture, area, material, occupant concern, cleanup/remediation path, ventilation caveat, and review status.
- `home.radon_test_mitigation_packet` (49/50): Track radon workflows with property, test kit/lab or device, sampling period, result, mitigation threshold caveat, contractor referral, and follow-up receipt.
- `home.smoke_alarm_installation_test_packet` (49/50): Validate smoke alarm placement, device age, battery/power status, interconnect caveat, test date, occupant acknowledgement, and replacement/follow-up decision.
- `home.carbon_monoxide_generator_safety_packet` (50/50): Review carbon monoxide and generator safety with CO alarm status, fuel-burning appliance/generator context, placement, ventilation warning, outage plan, and escalation.
- `home.energy_assessment_retrofit_packet` (48/50): Convert home energy assessment findings into retrofit candidates with building context, usage data caveat, measures, savings caveat, priority, rebate hint, and homeowner approval.
- `home.smart_thermostat_rebate_setup_packet` (48/50): Validate smart thermostat setup with model, compatibility, utility/rebate terms, owner account, privacy/security baseline, scheduling consent, and completion receipt.
- `home.disaster_power_outage_home_safety_packet` (49/50): Prepare outage safety notifications with household, emergency contacts, medical/equipment caveat, generator/CO warnings, communication plan, and post-outage follow-up.
- `utilities.outage_notification_restoration_credit_packet` (48/50): Track utility outage cases with account/service address, outage start, restoration estimate, notifications, spoilage/credit policy caveat, complaint path, and closure.
- `utilities.high_bill_usage_investigation_packet` (48/50): Investigate high utility bills with account, meter/read history, weather/usage context, rate/fee caveat, appliance/load clues, dispute path, and response.
- `utilities.payment_arrangement_disconnect_notice_packet` (49/50): Review utility payment arrangements and disconnect notices with account, arrears, notice date, assistance/arrangement terms, payment status, communication receipt, and approval.
- `utilities.meter_access_service_order_packet` (47/50): Coordinate meter access with service address, access permission, safety/electrical caveat, appointment window, technician identity, privacy scope, and closeout.
- `telecom.broadband_consumer_label_offer_packet` (50/50): Validate broadband offers with label, plan price, speed, fees, data terms, promo/end date, taxes caveat, and customer acknowledgement.
- `telecom.broadband_install_premise_access_packet` (48/50): Coordinate broadband installation with account, service address, premise access, equipment, technician window, wiring/electrical caveat, customer notice, and closeout.
- `telecom.speed_performance_complaint_packet` (48/50): Analyze broadband speed/performance complaints with plan label, device/test context, outage/congestion caveat, service ticket, customer response, and escalation path.
- `telecom.equipment_return_billing_packet` (48/50): Reconcile telecom equipment returns with device serial, return label, receipt scan, billing adjustment, non-return fee caveat, dispute status, and closeout.
- `telecom.cable_tv_billing_package_change_packet` (48/50): Review cable package changes with account, channel/tier, price/fee impact, promo term, customer authorization, notice, billing effective date, and confirmation.
- `telecom.cpni_account_auth_packet` (50/50): Validate telecom account access with customer identity, account role, CPNI scope, authentication method, disclosure purpose, audit log, and denial/approval.
- `telecom.number_porting_unlock_packet` (49/50): Coordinate phone number porting with account, number, authorization/PIN, lock status, carrier handoff, timing caveat, customer notice, and completion receipt.
- `telecom.emergency_911_outage_escalation_packet` (50/50): Escalate telecom emergency-service outages with affected area/account, 911/E911 impact, outage start, alternate-contact notice, restoration status, and incident receipt.
- `smarthome.iot_device_security_setup_packet` (49/50): Set up smart-home devices with owner, device identity, firmware/security baseline, network/access permissions, cloud account, data collection caveat, and approval.
- `smarthome.camera_audio_privacy_handoff_packet` (49/50): Review camera/audio handoff with device, location, recording mode, access users, sharing policy, notification/signage caveat, retention, and owner approval.
- `residential.recall_appliance_remedy_packet` (49/50): Coordinate appliance recall remedies with product, model/serial, hazard, notice, stop-use instruction, household contact, repair/refund/replacement route, and completion.
- `residential.home_fire_escape_plan_packet` (48/50): Create home fire escape plans with floor/room context, exits, meeting place, occupant needs, smoke alarm test link, drill status, and review receipt.

## Highest-Fit Candidates

- `home.carbon_monoxide_generator_safety_packet` - Carbon Monoxide Generator Safety Packet
- `home.lead_safe_renovation_rrp_packet` - Lead Safe Renovation RRP Packet
- `telecom.broadband_consumer_label_offer_packet` - Broadband Consumer Label Offer Packet
- `telecom.cpni_account_auth_packet` - CPNI Account Auth Packet
- `telecom.emergency_911_outage_escalation_packet` - Emergency 911 Outage Escalation Packet
- `home.disaster_power_outage_home_safety_packet` - Disaster Power Outage Home Safety Packet
- `home.radon_test_mitigation_packet` - Radon Test Mitigation Packet
- `home.service_estimate_scope_authorization_packet` - Home Service Estimate Scope Authorization Packet
- `home.smoke_alarm_installation_test_packet` - Smoke Alarm Installation Test Packet
- `residential.recall_appliance_remedy_packet` - Residential Recall Appliance Remedy Packet
- `smarthome.camera_audio_privacy_handoff_packet` - Smart Home Camera Audio Privacy Handoff Packet
- `smarthome.iot_device_security_setup_packet` - Smart Home IoT Device Security Setup Packet

## Teleon Takeaways

- Home-service workflows need service address, scope, estimate, fee,
  cancellation/cooling-off caveat, property access, hazard context, and customer
  approval receipts.
- Utility workflows need account, service address, outage/meter/bill evidence,
  notice window, payment or credit status, source policy, and communication
  receipts.
- Telecom workflows need account identity, CPNI scope, broadband label, service
  address, equipment serial, plan terms, porting authorization, and emergency
  communication receipts.
- Smart-home and residential safety workflows need device identity, owner
  account, firmware/security baseline, recording/privacy status, recall/remedy
  state, hazard/test evidence, and user approval receipts.

## Honest Gaps

- No package was installed and no FCC, FTC, EPA, DOE, ENERGY STAR, Ready.gov,
  USFA, CPSC, OSHA, NIST, PCI, CFPB, cloud resource, paid API, secret, browser,
  container, utility, telecom provider, broadband provider, contractor platform,
  smart-home account, payment processor, or production residential-safety system
  was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local utility, telecom, broadband,
  home-service, smart-home, or residential-safety integration is configured or
  healthy.
