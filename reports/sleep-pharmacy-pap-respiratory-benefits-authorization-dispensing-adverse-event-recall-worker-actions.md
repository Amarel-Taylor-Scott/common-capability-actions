# Sleep Medicine Pharmacy, PAP Equipment Medication Support, Respiratory Sleep Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 121 completed: `2026-06-10T11:28:19Z`

This slice adds sleep-apnea medication history, sedative risk review, opioid
respiratory-depression review, insomnia medication/PAP interaction review,
nocturnal hypoxemia medication handoffs, PAP order medication context,
humidification and dryness support, congestion/mouth-dryness support, mask skin
irritation support, PAP cleaning supply safety, CPAP and BiPAP dispensing, PAP
mask/tubing/filter resupply, PAP remote-monitoring receipts, Medicare CPAP
trial context, PAP supplies benefits, sleep-study coverage, PAP prior
authorization, PAP adherence documentation, PAP pressure intolerance, PAP skin
breakdown, PAP device safety events, PAP recall notices, and nocturnal oxygen
safety support.

## Sources

- MedlinePlus Sleep Apnea: https://medlineplus.gov/sleepapnea.html
- MedlinePlus Oxygen Therapy: https://medlineplus.gov/oxygentherapy.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- Medicare CPAP Coverage: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicare Oxygen Equipment And Supplies: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- Medicare Ventilators: https://www.medicare.gov/coverage/ventilators
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `sleeppharmacy.sleep_apnea_medication_history_packet` (50/50): Prepare sleep-apnea medication-history packets with active medication scope, respiratory/sedation caveat, sleep-clinician/pharmacist review, and receipt.
- `sleeppharmacy.sedative_risk_review_packet` (50/50): Route sedative-risk review with sleep-apnea/source scope, medication caveat, prescriber/pharmacist review, and receipt.
- `sleeppharmacy.opioid_respiratory_depression_review_packet` (50/50): Prepare opioid respiratory-depression review packets with medication/source scope, sleep-breathing caveat, prescriber escalation, and receipt.
- `sleeppharmacy.insomnia_medication_pap_interaction_packet` (49/50): Review insomnia-medication and PAP interaction concerns with drug/source scope, adherence caveat, clinician review, and receipt.
- `sleeppharmacy.nocturnal_hypoxemia_medication_handoff_packet` (49/50): Prepare nocturnal hypoxemia medication handoffs with oxygen/sleep source scope, medication caveat, care-team recipient, and receipt.
- `pappharmacy.pap_order_medication_context_packet` (49/50): Prepare PAP order medication-context packets with device/order source scope, medication caveat, setup owner, and receipt.
- `pappharmacy.pap_humidification_dryness_support_packet` (48/50): Prepare PAP humidification/dryness support with device/source scope, symptom caveat, cleaning/safety boundary, and receipt.
- `pappharmacy.pap_congestion_mouth_dryness_packet` (48/50): Route PAP congestion or mouth-dryness support with symptom/source scope, medication-product caveat, authorized message, and receipt.
- `pappharmacy.pap_mask_skin_irritation_support_packet` (49/50): Route PAP mask skin-irritation support with device/source scope, severity caveat, fit/material review, and receipt.
- `pappharmacy.pap_cleaning_supply_safety_packet` (49/50): Prepare PAP cleaning supply safety packets with device/product source scope, cleaning caveat, storage boundary, and receipt.
- `papdispensing.cpap_device_dispense_packet` (50/50): Track CPAP device dispensing with order/source scope, setup education, supplier status, and receipt.
- `papdispensing.bipap_device_dispense_packet` (49/50): Track BiPAP device dispensing with device/source scope, respiratory support caveat, setup education, and receipt.
- `papdispensing.pap_mask_resupply_packet` (48/50): Route PAP mask resupply with mask type, replacement schedule, authorized recipient, opt-out, and receipt.
- `papdispensing.pap_tubing_filter_resupply_packet` (48/50): Route PAP tubing/filter resupply with device compatibility, replacement schedule, supplier owner, and receipt.
- `papdispensing.pap_remote_monitoring_receipt_packet` (49/50): Validate PAP remote-monitoring receipts with device/source scope, usage-data boundary, privacy/security controls, and review status.
- `sleepbenefits.medicare_cpap_trial_packet` (50/50): Prepare Medicare CPAP trial packets with device/source scope, trial/adherence caveat, supplier documentation, and receipt.
- `sleepbenefits.pap_supplies_benefit_packet` (48/50): Prepare PAP supplies benefit packets with supply/source scope, plan caveat, replacement schedule, and receipt.
- `sleepbenefits.sleep_study_coverage_packet` (48/50): Prepare sleep-study coverage packets with symptom/source scope, payer caveat, referral documentation, and receipt.
- `sleepauth.pap_prior_authorization_packet` (49/50): Prepare PAP prior-authorizations with device/source scope, clinical evidence, payer caveat, and receipt.
- `sleepauth.pap_adherence_documentation_packet` (49/50): Prepare PAP adherence documentation packets with usage/source scope, privacy caveat, payer submission status, and receipt.
- `sleepadverseevent.pap_pressure_intolerance_event_packet` (49/50): Route PAP pressure-intolerance events with device/source scope, severity caveat, clinician review, and receipt.
- `sleepadverseevent.pap_skin_breakdown_event_packet` (49/50): Route PAP skin-breakdown events with mask/device scope, severity caveat, care-team review, and receipt.
- `sleepadverseevent.pap_device_safety_event_packet` (50/50): Route PAP device safety events with device/source scope, FDA reporting context, severity caveat, and reviewer receipt.
- `sleeprecall.pap_device_recall_notice_packet` (50/50): Prepare PAP device recall notices with device/source scope, affected patient match, authorized message, opt-out, and review receipt.
- `respiratorysleep.nocturnal_oxygen_safety_packet` (49/50): Prepare nocturnal oxygen safety packets with prescription/device scope, sleep-therapy caveat, fire-risk education, and receipt.

## Highest-Fit Candidates

- `papdispensing.cpap_device_dispense_packet` - CPAP Device Dispense Packet
- `sleepadverseevent.pap_device_safety_event_packet` - PAP Device Safety Event Packet
- `sleepbenefits.medicare_cpap_trial_packet` - Medicare CPAP Trial Packet
- `sleeppharmacy.opioid_respiratory_depression_review_packet` - Opioid Respiratory Depression Review Packet
- `sleeppharmacy.sedative_risk_review_packet` - Sedative Risk Review Packet
- `sleeppharmacy.sleep_apnea_medication_history_packet` - Sleep Apnea Medication History Packet
- `sleeprecall.pap_device_recall_notice_packet` - PAP Device Recall Notice Packet
- `papdispensing.bipap_device_dispense_packet` - BiPAP Device Dispense Packet
- `papdispensing.pap_remote_monitoring_receipt_packet` - PAP Remote Monitoring Receipt Packet
- `pappharmacy.pap_cleaning_supply_safety_packet` - PAP Cleaning Supply Safety Packet
- `pappharmacy.pap_mask_skin_irritation_support_packet` - PAP Mask Skin Irritation Support Packet
- `pappharmacy.pap_order_medication_context_packet` - PAP Order Medication Context Packet

## Teleon Takeaways

- Sleep medicine pharmacy workflows need medication, sedation, respiratory
  depression, nocturnal oxygen, adherence, and sleep-clinician/pharmacist review
  receipts.
- PAP support workflows need order, setup, mask, humidification, dryness,
  congestion, cleaning-product, compatibility, usage-data, privacy, and supplier
  receipts.
- CPAP/BiPAP dispensing and resupply workflows need device, accessory,
  replacement schedule, education, supplier, and message receipts.
- Sleep benefits and authorization workflows need payer/source, trial,
  adherence, sleep-study, clinical-evidence, financial-consent, and submission
  receipts.
- PAP adverse-event and recall workflows need device/source, severity, FDA
  reporting context, affected-patient match, authorized-recipient, opt-out, and
  clinician review receipts.

## Honest Gaps

- No package was installed and no MedlinePlus, DailyMed, RxNorm, FDA, Medicare,
  Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, sleep-lab system, PAP vendor system, DME supplier system,
  respiratory therapy system, pharmacy system, payer portal, authorization
  platform, device-monitoring platform, inventory system, messaging platform,
  or production sleep/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any sleep medicine pharmacy, PAP,
  respiratory sleep benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
