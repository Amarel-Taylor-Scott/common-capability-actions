# Neurology Pharmacy, Seizure/Migraine Medications, Infusion And Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 128 completed: `2026-06-10T12:22:49Z`

This slice adds seizure medication history, migraine medication history,
anti-seizure medication reconciliation, levetiracetam adherence, valproate
monitoring, topiramate side-effect review, breakthrough seizure escalation,
seizure rescue-medication handoffs, pregnancy teratogenic-risk review, triptan
use review, CGRP injectable adherence, medication-overuse headache review,
migraine preventive therapy handoffs, VNS and neuromodulation device handoffs,
neurology infusion pump medication packets, anti-seizure dispensing education,
migraine injectable cold-chain checks, rescue-medication storage, infusion pump
and migraine biologic benefits, anti-seizure and CGRP prior authorizations,
neurology drug adverse-event packets, and neurology drug/device recall notices.

## Sources

- NINDS Epilepsy And Seizures: https://www.ninds.nih.gov/health-information/disorders/epilepsy-and-seizures
- NINDS Migraine: https://www.ninds.nih.gov/health-information/disorders/migraine
- CDC Epilepsy: https://www.cdc.gov/epilepsy/index.html
- MedlinePlus Epilepsy: https://medlineplus.gov/epilepsy.html
- MedlinePlus Migraine: https://medlineplus.gov/migraine.html
- MedlinePlus Levetiracetam: https://medlineplus.gov/druginfo/meds/a699059.html
- MedlinePlus Valproic Acid: https://medlineplus.gov/druginfo/meds/a682412.html
- MedlinePlus Topiramate: https://medlineplus.gov/druginfo/meds/a697012.html
- MedlinePlus Sumatriptan: https://medlineplus.gov/druginfo/meds/a601116.html
- MedlinePlus Erenumab-aooe Injection: https://medlineplus.gov/druginfo/meds/a618029.html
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
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `neurologypharmacy.seizure_medication_history_packet` (50/50): Prepare seizure medication-history packets with active anti-seizure medication scope, seizure-type caveat, neurology/pharmacist review, and receipt.
- `neurologypharmacy.migraine_medication_history_packet` (50/50): Prepare migraine medication-history packets with acute/preventive medication scope, red-flag caveat, reviewer, and receipt.
- `seizurepharmacy.antiepileptic_medication_reconciliation_packet` (50/50): Reconcile anti-seizure medications with source scope, serum-level caveat, adherence context, and pharmacist review receipt.
- `seizurepharmacy.levetiracetam_adherence_packet` (49/50): Route levetiracetam adherence packets with dose/source scope, missed-dose caveat, authorized message, and review receipt.
- `seizurepharmacy.valproate_monitoring_packet` (50/50): Track valproate monitoring with drug/source scope, pregnancy and liver-risk caveat, lab context, pharmacist review, and receipt.
- `seizurepharmacy.topiramate_cognitive_side_effect_packet` (49/50): Route topiramate cognitive or neurologic side-effect packets with symptom/source scope, severity caveat, and review receipt.
- `seizurepharmacy.breakthrough_seizure_escalation_packet` (50/50): Escalate breakthrough seizures with event/source scope, missed-dose caveat, urgent boundary, authorized recipient, and receipt.
- `seizurepharmacy.rescue_medication_handoff_packet` (49/50): Prepare seizure rescue-medication handoffs with action-plan/source scope, caregiver education, urgent boundary, and receipt.
- `seizurepharmacy.pregnancy_teratogenic_risk_review_packet` (50/50): Route pregnancy-related anti-seizure medication risk reviews with medication/source scope, pregnancy caveat, clinician review, and receipt.
- `migrainepharmacy.triptan_use_review_packet` (49/50): Review triptan use with migraine/source scope, cardiovascular and frequency caveat, pharmacist review, and receipt.
- `migrainepharmacy.cgrp_injectable_adherence_packet` (49/50): Route CGRP injectable adherence packets with product/source scope, injection schedule caveat, authorized message, and receipt.
- `migrainepharmacy.medication_overuse_headache_packet` (50/50): Review potential medication-overuse headache with acute-medication/source scope, frequency caveat, clinician review, and receipt.
- `migrainepharmacy.preventive_therapy_handoff_packet` (49/50): Prepare migraine preventive-therapy handoffs with headache-frequency/source scope, preventive medication caveat, and receipt.
- `neurologydevice.vagus_nerve_stimulator_handoff_packet` (49/50): Prepare VNS handoffs with device/source scope, seizure therapy caveat, authorized neurology recipient, and receipt.
- `neurologydevice.neuromodulation_device_benefit_packet` (48/50): Prepare neuromodulation device benefit packets with device/source scope, indication evidence, payer caveat, and receipt.
- `neurologydevice.infusion_pump_neurology_medication_packet` (48/50): Coordinate neurology infusion-pump medication packets with pump/drug source scope, dose caveat, supplier status, and receipt.
- `neurologydispensing.antiepileptic_dispense_education_packet` (49/50): Track anti-seizure medication dispensing with product/source scope, missed-dose and warning education, and receipt.
- `neurologydispensing.migraine_injectable_cold_chain_packet` (48/50): Check migraine injectable storage and cold-chain packets with product/source scope, temperature caveat, quarantine owner, and receipt.
- `neurologydispensing.seizure_rescue_medication_storage_packet` (48/50): Check seizure rescue-medication storage with product/source scope, expiry caveat, caregiver location, and receipt.
- `neurologybenefits.infusion_pump_benefit_packet` (49/50): Prepare neurology infusion-pump benefit packets with pump/drug source scope, supplier caveat, payer status, and receipt.
- `neurologybenefits.migraine_biologic_benefit_packet` (49/50): Prepare migraine biologic benefit packets with drug/source scope, headache-frequency evidence, payer caveat, and receipt.
- `neurologyauth.antiepileptic_prior_authorization_packet` (49/50): Prepare anti-seizure medication prior authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.
- `neurologyauth.cgrp_prior_authorization_packet` (50/50): Prepare CGRP migraine prior authorizations with drug/source scope, headache-frequency evidence, prior therapy caveat, and receipt.
- `neurologyadverseevent.antiseizure_migraine_drug_event_packet` (50/50): Route anti-seizure or migraine drug events with product/source scope, neurologic severity caveat, FDA context, and receipt.
- `neurologyrecall.neurology_drug_device_recall_notice_packet` (50/50): Prepare neurology drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `migrainepharmacy.medication_overuse_headache_packet` - Medication Overuse Headache Packet
- `neurologyadverseevent.antiseizure_migraine_drug_event_packet` - Anti-Seizure Migraine Drug Event Packet
- `neurologyauth.cgrp_prior_authorization_packet` - CGRP Prior Authorization Packet
- `neurologypharmacy.migraine_medication_history_packet` - Migraine Medication History Packet
- `neurologypharmacy.seizure_medication_history_packet` - Seizure Medication History Packet
- `neurologyrecall.neurology_drug_device_recall_notice_packet` - Neurology Drug Device Recall Notice Packet
- `seizurepharmacy.antiepileptic_medication_reconciliation_packet` - Anti-Seizure Medication Reconciliation Packet
- `seizurepharmacy.breakthrough_seizure_escalation_packet` - Breakthrough Seizure Escalation Packet
- `seizurepharmacy.pregnancy_teratogenic_risk_review_packet` - Pregnancy Teratogenic Risk Review Packet
- `seizurepharmacy.valproate_monitoring_packet` - Valproate Monitoring Packet
- `migrainepharmacy.cgrp_injectable_adherence_packet` - CGRP Injectable Adherence Packet
- `migrainepharmacy.preventive_therapy_handoff_packet` - Migraine Preventive Therapy Handoff Packet

## Teleon Takeaways

- Seizure medication workflows need patient, seizure type, medication,
  adherence, monitoring, pregnancy-risk, rescue-plan, event, urgency, and
  neurology/pharmacist-review receipts.
- Migraine workflows need acute/preventive medication, headache frequency,
  triptan use, CGRP schedule, medication-overuse, red-flag, care-team, and
  message receipts.
- Neurology device and infusion workflows need device, pump, product, supplier,
  indication, storage, caregiver education, coverage, and reviewer receipts.
- Neurology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity, affected
  patient match, authorized-recipient, opt-out, and clinician-review receipts.

## Honest Gaps

- No package was installed and no NINDS, CDC, MedlinePlus, DailyMed, RxNorm,
  FDA, Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, neurology EHR, pharmacy system, infusion platform,
  device platform, payer portal, authorization platform, device inventory
  system, messaging platform, or production neurology-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any neurology pharmacy, seizure/migraine
  medication, infusion, device, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
