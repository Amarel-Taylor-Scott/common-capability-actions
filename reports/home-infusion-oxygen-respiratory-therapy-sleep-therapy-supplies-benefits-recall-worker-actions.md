# Home Infusion, Oxygen, Respiratory Therapy, Sleep Therapy, Supplies, Benefits, And Recall Worker Actions

Batch 108 completed: `2026-06-10T09:44:01Z`

This slice adds home-infusion intake, medication compounding/delivery, line-care
training, adverse-event escalation, nursing visit coordination, infusion supply
reorder, oxygen medical-necessity, oxygen concentrator setup, portable oxygen
travel, oxygen safety/fire-risk, nebulizer orders, ventilator home care,
tracheostomy supplies, pulse-ox monitoring, CPAP setup, PAP adherence follow-up,
mask fit/resupply, sleep-study referral, sleep-device recall notices, Medicare
oxygen, Medicare CPAP, Medicaid EPSDT respiratory, Marketplace respiratory
benefits, respiratory-device recall notices, and respiratory supply reorder
messages.

## Sources

- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Oxygen Equipment And Supplies: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- Medicare CPAP Coverage: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Medicare Nebulizers And Nebulizer Medications: https://www.medicare.gov/coverage/nebulizers-nebulizer-medications
- Medicare Ventilators: https://www.medicare.gov/coverage/ventilators
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Medical Devices: https://www.fda.gov/medical-devices
- CDC COPD: https://www.cdc.gov/copd/
- CDC Asthma: https://www.cdc.gov/asthma/
- MedlinePlus Oxygen Therapy: https://medlineplus.gov/oxygentherapy.html
- MedlinePlus Sleep Apnea: https://medlineplus.gov/sleepapnea.html
- MedlinePlus Tracheostomy: https://medlineplus.gov/tracheostomy.html
- MedlinePlus COPD: https://medlineplus.gov/copd.html
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `homeinfusion.intake_order_packet` (50/50): Prepare home-infusion intake with therapy order, drug/supply scope, patient consent, privacy boundary, and receipt.
- `homeinfusion.medication_compounding_delivery_packet` (49/50): Coordinate infusion medication preparation and delivery with drug/supply scope, cold-chain/security caveat, and receipt.
- `homeinfusion.line_care_training_packet` (49/50): Prepare line-care training packets with access-device scope, caregiver training status, safety caveat, and receipt.
- `homeinfusion.adverse_event_escalation_packet` (50/50): Escalate infusion adverse events with symptom/device scope, urgency caveat, clinician contact, and receipt.
- `homeinfusion.nursing_visit_coordination_packet` (49/50): Coordinate home-infusion nursing visits with therapy schedule, authorized recipient, appointment scope, and message receipt.
- `homeinfusion.supplies_reorder_packet` (48/50): Send infusion supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.
- `oxygen.prescription_medical_necessity_packet` (50/50): Prepare oxygen prescription packets with qualifying order/source scope, medical-necessity caveat, and clinician receipt.
- `oxygen.concentrator_delivery_setup_packet` (49/50): Coordinate oxygen concentrator delivery/setup with device source, home setup scope, safety instructions, and receipt.
- `oxygen.portable_oxygen_travel_packet` (48/50): Prepare portable oxygen travel packets with prescription/device scope, supplier coordination, travel caveat, and receipt.
- `oxygen.safety_fire_risk_packet` (50/50): Prepare home oxygen safety packets with fire-risk caveat, device/source scope, caregiver instructions, and receipt.
- `respiratory.nebulizer_order_packet` (49/50): Prepare nebulizer order packets with medication/device scope, condition context, caregiver instruction, and receipt.
- `respiratory.ventilator_home_care_packet` (50/50): Route home ventilator care with device/source scope, backup plan, caregiver training, clinician review, and receipt.
- `respiratory.tracheostomy_supplies_packet` (49/50): Prepare tracheostomy supply packets with device/supply schedule, caregiver instruction, emergency caveat, and receipt.
- `respiratory.pulse_ox_monitor_packet` (48/50): Track pulse-oximeter monitoring with device source, reading context, non-diagnostic caveat, escalation boundary, and receipt.
- `sleeptherapy.cpap_setup_packet` (49/50): Prepare CPAP setup packets with device source, mask/tubing scope, sleep-therapy caveat, and receipt.
- `sleeptherapy.pap_adherence_followup_packet` (49/50): Track PAP adherence follow-up with usage/status scope, payer caveat, authorized message boundary, and receipt.
- `sleeptherapy.mask_fit_resupply_packet` (48/50): Route PAP mask fit/resupply with mask type, fit issue, supply schedule, message boundary, and receipt.
- `sleeptherapy.sleep_study_referral_packet` (49/50): Prepare sleep-study referrals with symptom/source scope, records, patient consent, and receipt.
- `sleeptherapy.recall_safety_notice_packet` (50/50): Send PAP/sleep-device recall notices with device match, FDA source, authorized recipient, opt-out boundary, and receipt.
- `respiratorybenefits.medicare_oxygen_packet` (49/50): Summarize Medicare oxygen benefits with equipment/supply scope, prescription caveat, supplier status, and receipt.
- `respiratorybenefits.medicare_cpap_packet` (49/50): Review Medicare CPAP coverage with trial/adherence caveat, device/supply scope, and receipt.
- `respiratorybenefits.medicaid_epsdt_packet` (48/50): Summarize Medicaid respiratory equipment context with EPSDT source, pediatric treatment scope, eligibility caveat, and receipt.
- `respiratorybenefits.marketplace_benefit_packet` (48/50): Prepare Marketplace respiratory-benefit packets with plan/source scope, equipment caveat, service boundary, and receipt.
- `respiratoryrecall.device_recall_notice_packet` (50/50): Send respiratory-device recall notices with device match, FDA source, authorized recipient, opt-out, and receipt.
- `respiratoryrecall.supply_reorder_message_packet` (48/50): Send respiratory supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.

## Highest-Fit Candidates

- `homeinfusion.adverse_event_escalation_packet` - Home Infusion Adverse Event Escalation Packet
- `homeinfusion.intake_order_packet` - Home Infusion Intake Order Packet
- `oxygen.prescription_medical_necessity_packet` - Oxygen Prescription Medical Necessity Packet
- `oxygen.safety_fire_risk_packet` - Oxygen Safety Fire Risk Packet
- `respiratory.ventilator_home_care_packet` - Home Ventilator Care Packet
- `respiratoryrecall.device_recall_notice_packet` - Respiratory Device Recall Notice Packet
- `sleeptherapy.recall_safety_notice_packet` - Sleep Therapy Recall Safety Notice Packet
- `homeinfusion.line_care_training_packet` - Home Infusion Line Care Training Packet
- `homeinfusion.medication_compounding_delivery_packet` - Home Infusion Medication Compounding Delivery Packet
- `homeinfusion.nursing_visit_coordination_packet` - Home Infusion Nursing Visit Coordination Packet
- `oxygen.concentrator_delivery_setup_packet` - Oxygen Concentrator Delivery Setup Packet
- `respiratory.nebulizer_order_packet` - Nebulizer Order Packet

## Teleon Takeaways

- Home-infusion workflows need therapy order, drug/supply, access-device,
  nursing visit, delivery, adverse-event, and patient privacy receipts.
- Oxygen and respiratory workflows need prescription, medical necessity, setup,
  safety, caregiver instruction, device, monitoring, emergency, and clinician
  review receipts.
- Sleep-therapy workflows need device, mask/supply, adherence, referral, recall,
  payer, and messaging receipts.
- Benefits and recall workflows need payer/source, device/service/supply scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, Medicaid, HealthCare.gov, FDA,
  CDC, MedlinePlus, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, home-infusion pharmacy, respiratory DME supplier, EHR,
  oxygen supplier, ventilator monitoring system, PAP adherence system, payer
  portal, benefits platform, medical-device recall feed, logistics system,
  messaging system, or production respiratory/home-infusion system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any home infusion, oxygen, respiratory,
  sleep therapy, benefits, recall, messaging, payer, supplier, or production
  care integration is configured or healthy.
