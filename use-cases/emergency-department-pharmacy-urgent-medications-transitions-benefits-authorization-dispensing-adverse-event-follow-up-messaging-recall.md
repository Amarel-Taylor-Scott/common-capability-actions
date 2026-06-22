# Emergency Department Pharmacy / Urgent Medications / Transitions / Benefits / Authorization / Dispensing / Safety Use Cases

## Batch 140 Expansion

High-fit CapabilityAction families:

- ED medication intake and transfer: urgent medication history, best-possible
  medication history, critical allergy reconciliation, high-alert verification,
  and EMTALA medication transfer packets.
- Time-critical treatment: sepsis antibiotics, antibiotic de-escalation,
  antibiotic time-outs, overdose/naloxone follow-up, toxic exposure, warfarin
  and DOAC reversal, acute pain, asthma rescue, and COPD rescue packets.
- ED transition and access: discharge medication reconciliation, short-course
  antibiotic follow-up, prescription pickup barriers, take-home medications,
  starter packs, coverage review, and urgent authorization exceptions.
- ED safety notices: adverse-event packets and emergency drug/device recall
  notice packets.

Representative Batch 140 action IDs:

- `emergencypharmacy.urgent_medication_history_packet`
- `emergencypharmacy.best_possible_medication_history_packet`
- `emergencypharmacy.critical_allergy_reconciliation_packet`
- `emergencypharmacy.high_alert_medication_verification_packet`
- `emergencypharmacy.emtala_medication_transfer_packet`
- `sepsispharmacy.initial_antibiotic_bundle_packet`
- `sepsispharmacy.antibiotic_deescalation_followup_packet`
- `antibioticstewardship.ed_antibiotic_time_out_packet`
- `overdose.naloxone_administration_followup_packet`
- `overdose.opioid_discharge_harm_reduction_packet`
- `poisoncontrol.toxic_exposure_handoff_packet`
- `anticoagulation.warfarin_bleed_reversal_packet`
- `anticoagulation.doac_bleed_reversal_packet`
- `analgesia.acute_pain_opioid_nonopioid_review_packet`
- `respiratoryed.asthma_rescue_medication_packet`
- `respiratoryed.copd_rescue_medication_packet`
- `edtransition.discharge_medication_reconciliation_packet`
- `edtransition.short_course_antibiotic_followup_packet`
- `edtransition.prescription_pickup_barrier_packet`
- `eddispensing.take_home_medication_packet`
- `eddispensing.after_hours_starter_pack_packet`
- `edbenefits.emergency_department_drug_coverage_packet`
- `edauth.urgent_medication_prior_authorization_exception_packet`
- `edadverseevent.emergency_drug_event_packet`
- `edrecall.emergency_drug_device_recall_notice_packet`

Primary Batch 140 report:

```text
/home/username/code_projects/common-capability-actions/reports/emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall-worker-actions.md
```
