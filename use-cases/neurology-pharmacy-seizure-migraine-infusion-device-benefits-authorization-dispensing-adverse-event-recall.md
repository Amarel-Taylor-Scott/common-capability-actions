# Neurology Pharmacy / Seizure / Migraine / Infusion / Device / Authorization / Dispensing / Adverse Event / Recall Use Cases

## Batch 128 Expansion

High-fit CapabilityAction families:

- Neurology pharmacy: seizure and migraine medication history, anti-seizure
  reconciliation, levetiracetam adherence, valproate monitoring, topiramate
  side-effect review, breakthrough seizure escalation, rescue medication
  handoffs, and pregnancy-risk review.
- Migraine pharmacy: triptan use review, CGRP injectable adherence,
  medication-overuse headache review, and preventive therapy handoffs.
- Device, infusion, dispensing, benefits, authorization, adverse event, and
  recall: VNS handoffs, neuromodulation benefits, infusion pump medication,
  anti-seizure dispensing, injectable cold chain, rescue storage, infusion-pump
  benefits, biologic benefits, prior authorizations, drug events, and recall
  notices.

Representative Batch 128 action IDs:

- `neurologypharmacy.seizure_medication_history_packet`
- `neurologypharmacy.migraine_medication_history_packet`
- `seizurepharmacy.antiepileptic_medication_reconciliation_packet`
- `seizurepharmacy.levetiracetam_adherence_packet`
- `seizurepharmacy.valproate_monitoring_packet`
- `seizurepharmacy.topiramate_cognitive_side_effect_packet`
- `seizurepharmacy.breakthrough_seizure_escalation_packet`
- `seizurepharmacy.rescue_medication_handoff_packet`
- `seizurepharmacy.pregnancy_teratogenic_risk_review_packet`
- `migrainepharmacy.triptan_use_review_packet`
- `migrainepharmacy.cgrp_injectable_adherence_packet`
- `migrainepharmacy.medication_overuse_headache_packet`
- `migrainepharmacy.preventive_therapy_handoff_packet`
- `neurologydevice.vagus_nerve_stimulator_handoff_packet`
- `neurologydevice.neuromodulation_device_benefit_packet`
- `neurologydevice.infusion_pump_neurology_medication_packet`
- `neurologydispensing.antiepileptic_dispense_education_packet`
- `neurologydispensing.migraine_injectable_cold_chain_packet`
- `neurologydispensing.seizure_rescue_medication_storage_packet`
- `neurologybenefits.infusion_pump_benefit_packet`
- `neurologybenefits.migraine_biologic_benefit_packet`
- `neurologyauth.antiepileptic_prior_authorization_packet`
- `neurologyauth.cgrp_prior_authorization_packet`
- `neurologyadverseevent.antiseizure_migraine_drug_event_packet`
- `neurologyrecall.neurology_drug_device_recall_notice_packet`

Primary Batch 128 report:

```text
/home/username/code_projects/common-capability-actions/reports/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
