# Respiratory Pharmacy, Asthma/COPD Medications, Nebulizer And Oxygen Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 126 completed: `2026-06-10T12:07:45Z`

This slice adds asthma medication history, COPD medication reconciliation,
rescue-inhaler overuse escalation, controller adherence, inhaled corticosteroid
counseling, asthma action-plan handoffs, COPD maintenance adherence,
exacerbation handoffs, acute steroid/antibiotic follow-up, cessation-medication
handoffs, inhaler technique checks, spacer training, nebulizer medication setup
and cleaning, home oxygen recertification, ambulatory oxygen equipment, oxygen
fire-safety reminders, inhaler dispensing, nebulizer solution storage,
nebulizer benefits, inhaler and asthma-biologic authorizations, inhaler adverse
events, oxygen device events, and inhaler/nebulizer recall notices.

## Sources

- NHLBI Asthma: https://www.nhlbi.nih.gov/health/asthma
- NHLBI COPD: https://www.nhlbi.nih.gov/health/copd
- CDC Asthma: https://www.cdc.gov/asthma/
- CDC COPD: https://www.cdc.gov/copd/
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- MedlinePlus COPD: https://medlineplus.gov/copd.html
- MedlinePlus Albuterol Oral Inhalation: https://medlineplus.gov/druginfo/meds/a682145.html
- MedlinePlus Budesonide Oral Inhalation: https://medlineplus.gov/druginfo/meds/a608007.html
- MedlinePlus Oxygen Therapy: https://medlineplus.gov/oxygentherapy.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- Medicare Nebulizers And Nebulizer Medications: https://www.medicare.gov/coverage/nebulizers-nebulizer-medications
- Medicare Oxygen Equipment, Accessories, And Supplies: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `respiratorypharmacy.asthma_medication_history_packet` (50/50): Prepare asthma medication-history packets with active medication scope, severity/control caveat, pharmacist review, and receipt.
- `respiratorypharmacy.copd_medication_reconciliation_packet` (50/50): Reconcile COPD medications with active list, exacerbation/source scope, oxygen caveat, pharmacist review, and receipt.
- `asthmapharmacy.rescue_inhaler_overuse_packet` (50/50): Escalate rescue-inhaler overuse with symptom/source scope, albuterol caveat, authorized message, and care-team receipt.
- `asthmapharmacy.controller_inhaler_adherence_packet` (49/50): Route controller-inhaler adherence with product/source scope, refill caveat, authorized message, and pharmacist review receipt.
- `asthmapharmacy.inhaled_corticosteroid_counseling_packet` (49/50): Prepare inhaled corticosteroid counseling packets with product/source scope, technique/rinse caveat, reviewer, and receipt.
- `asthmapharmacy.asthma_action_plan_handoff_packet` (50/50): Prepare asthma action-plan handoffs with zone/source scope, medication caveat, authorized care-team recipient, and receipt.
- `copdpharmacy.lama_laba_adherence_packet` (49/50): Route LAMA/LABA adherence packets with COPD/source scope, inhaler schedule caveat, authorized message, and receipt.
- `copdpharmacy.exacerbation_medication_handoff_packet` (50/50): Prepare COPD exacerbation medication handoffs with symptom/source scope, urgent caveat, care-team recipient, and receipt.
- `copdpharmacy.oral_steroid_antibiotic_followup_packet` (49/50): Track COPD oral steroid/antibiotic follow-up with course/source scope, adverse-event caveat, and pharmacist review receipt.
- `copdpharmacy.smoking_cessation_medication_handoff_packet` (48/50): Prepare smoking-cessation medication handoffs with COPD/asthma source scope, medication caveat, recipient, and receipt.
- `inhaler.technique_check_packet` (50/50): Validate inhaler technique checks with device/source scope, spacer/mouthpiece caveat, pharmacist review, and receipt.
- `inhaler.spacer_device_training_packet` (48/50): Coordinate spacer-device training with device/source scope, age/caregiver caveat, education status, and receipt.
- `nebulizer.nebulizer_medication_setup_packet` (49/50): Coordinate nebulizer medication setup with drug/device source scope, prescription caveat, education, and receipt.
- `nebulizer.nebulizer_cleaning_adherence_packet` (48/50): Track nebulizer cleaning adherence with device/source scope, infection-control caveat, authorized message, and receipt.
- `oxygen.home_oxygen_recertification_packet` (49/50): Prepare home oxygen recertification packets with prescription/source scope, equipment caveat, supplier status, and receipt.
- `oxygen.ambulatory_oxygen_equipment_packet` (48/50): Coordinate ambulatory oxygen equipment with device/source scope, flow-rate caveat, travel/use boundary, and receipt.
- `oxygen.no_smoking_home_safety_packet` (50/50): Route home oxygen no-smoking safety reminders with source scope, household-recipient caveat, opt-out, and receipt.
- `respiratorydispensing.inhaler_dispense_education_packet` (49/50): Track inhaler dispensing with product/source scope, technique education, Medication Guide boundary, and receipt.
- `respiratorydispensing.nebulizer_solution_storage_packet` (48/50): Check nebulizer solution storage and expiry with product/source scope, recall caveat, quarantine owner, and receipt.
- `respiratorybenefits.nebulizer_medication_benefit_packet` (49/50): Prepare nebulizer medication benefit packets with equipment/drug source scope, payer caveat, supplier status, and receipt.
- `respiratoryauth.inhaler_prior_authorization_packet` (49/50): Prepare inhaler prior authorizations with drug/source scope, diagnosis evidence, payer caveat, and receipt.
- `respiratoryauth.asthma_biologic_prior_authorization_packet` (49/50): Prepare asthma biologic prior-authorizations with disease/source scope, prior therapy evidence, payer caveat, and receipt.
- `respiratoryadverseevent.inhaler_adverse_event_packet` (50/50): Route inhaler adverse events with drug/source scope, severity caveat, FDA reporting context, and review receipt.
- `respiratoryadverseevent.oxygen_device_event_packet` (49/50): Route oxygen-device events with equipment/source scope, severity caveat, FDA reporting context, and review receipt.
- `respiratoryrecall.inhaler_nebulizer_device_recall_notice_packet` (50/50): Prepare inhaler/nebulizer recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `asthmapharmacy.asthma_action_plan_handoff_packet` - Asthma Action Plan Handoff Packet
- `asthmapharmacy.rescue_inhaler_overuse_packet` - Rescue Inhaler Overuse Packet
- `copdpharmacy.exacerbation_medication_handoff_packet` - COPD Exacerbation Medication Handoff Packet
- `inhaler.technique_check_packet` - Inhaler Technique Check Packet
- `oxygen.no_smoking_home_safety_packet` - Home Oxygen No-Smoking Safety Packet
- `respiratoryadverseevent.inhaler_adverse_event_packet` - Inhaler Adverse Event Packet
- `respiratorypharmacy.asthma_medication_history_packet` - Asthma Medication History Packet
- `respiratorypharmacy.copd_medication_reconciliation_packet` - COPD Medication Reconciliation Packet
- `respiratoryrecall.inhaler_nebulizer_device_recall_notice_packet` - Inhaler Nebulizer Device Recall Notice Packet
- `asthmapharmacy.controller_inhaler_adherence_packet` - Controller Inhaler Adherence Packet
- `asthmapharmacy.inhaled_corticosteroid_counseling_packet` - Inhaled Corticosteroid Counseling Packet
- `copdpharmacy.lama_laba_adherence_packet` - LAMA LABA Adherence Packet

## Teleon Takeaways

- Respiratory medication workflows need patient, condition, medication, symptom,
  rescue-use, maintenance-adherence, acute-course, care-team review, and message
  receipts.
- Inhaler, nebulizer, and oxygen workflows need device, technique, education,
  oxygen/fire-safety, caregiver, supplier, and reviewer receipts.
- Respiratory benefits and authorization workflows need payer/source, equipment,
  medication, diagnosis evidence, supplier, prior-therapy, and financial-consent
  receipts.
- Respiratory adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  or pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NHLBI, CDC, MedlinePlus, DailyMed, RxNorm,
  FDA, Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, respiratory EHR, pharmacy system, nebulizer
  platform, oxygen supplier system, payer portal, authorization platform, device
  inventory system, messaging platform, or production respiratory-care system
  was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any respiratory pharmacy, asthma/COPD
  medication, inhaler, nebulizer, oxygen, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
