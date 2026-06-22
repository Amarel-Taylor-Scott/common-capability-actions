# Hospital / Emergency / Perioperative / Medication Reconciliation / Dispensing / Benefits / Authorization / Recall Use Cases

## Batch 115 Expansion

High-fit CapabilityAction families:

- Hospital pharmacy: admission histories, stewardship, renal dosing,
  therapeutic monitoring, high-alert verification, and shortage substitution.
- ED pharmacy: emergency orders, sepsis antibiotic timing, overdose reversal,
  and EMTALA transfer medication handoff.
- Perioperative pharmacy: anticoagulant holds, antibiotic prophylaxis,
  anesthesia med-rec, and postoperative pain transitions.
- Medication reconciliation and dispensing: admission/transfer/discharge
  med-rec, BPMH, unit-dose dispensing, ADC override, and IV batch preparation.
- Benefits and recall: inpatient Part A, outpatient Part B, nonformulary
  exceptions, and inpatient recall sweeps.

Representative Batch 115 action IDs:

- `hospitalpharmacy.admission_medication_history_packet`
- `hospitalpharmacy.antimicrobial_stewardship_review_packet`
- `hospitalpharmacy.renal_dose_adjustment_packet`
- `hospitalpharmacy.therapeutic_drug_monitoring_packet`
- `hospitalpharmacy.high_alert_order_verification_packet`
- `hospitalpharmacy.inpatient_drug_shortage_substitution_packet`
- `edpharmacy.emergency_medication_order_packet`
- `edpharmacy.sepsis_antibiotic_time_critical_packet`
- `edpharmacy.overdose_reversal_medication_packet`
- `edpharmacy.emtala_transfer_medication_packet`
- `perioperativepharmacy.preop_anticoagulant_hold_packet`
- `perioperativepharmacy.surgical_antibiotic_prophylaxis_packet`
- `perioperativepharmacy.anesthesia_medication_reconciliation_packet`
- `perioperativepharmacy.postop_pain_transition_packet`
- `medreconciliation.admission_med_rec_packet`
- `medreconciliation.transfer_med_rec_packet`
- `medreconciliation.discharge_med_rec_packet`
- `medreconciliation.best_possible_medication_history_packet`
- `inpatientdispensing.unit_dose_profile_dispense_packet`
- `inpatientdispensing.adc_override_review_packet`
- `inpatientdispensing.iv_batch_preparation_packet`
- `hospitalbenefits.inpatient_part_a_drug_coverage_packet`
- `hospitalbenefits.outpatient_part_b_drug_coverage_packet`
- `hospitalauth.nonformulary_inpatient_exception_packet`
- `hospitalrecall.inpatient_medication_recall_sweep_packet`

Primary Batch 115 report:

```text
/home/username/code_projects/common-capability-actions/reports/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md
```
