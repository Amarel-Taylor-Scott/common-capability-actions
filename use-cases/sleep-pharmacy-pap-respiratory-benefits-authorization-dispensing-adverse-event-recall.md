# Sleep Pharmacy / PAP / Respiratory Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases

## Batch 121 Expansion

High-fit CapabilityAction families:

- Sleep pharmacy: sleep-apnea medication history, sedative risk, opioid
  respiratory-depression risk, insomnia medication/PAP interaction, and
  nocturnal hypoxemia handoff.
- PAP equipment support: order medication context, humidification, congestion,
  mouth dryness, mask irritation, and cleaning supply safety.
- PAP dispensing and monitoring: CPAP/BiPAP dispense, mask resupply,
  tubing/filter resupply, and remote-monitoring receipts.
- Benefits and authorization: Medicare CPAP trials, PAP supplies benefit,
  sleep-study coverage, prior authorization, and adherence documentation.
- Adverse event and recall: pressure intolerance, skin breakdown, device safety
  events, device recall notices, and nocturnal oxygen safety.

Representative Batch 121 action IDs:

- `sleeppharmacy.sleep_apnea_medication_history_packet`
- `sleeppharmacy.sedative_risk_review_packet`
- `sleeppharmacy.opioid_respiratory_depression_review_packet`
- `sleeppharmacy.insomnia_medication_pap_interaction_packet`
- `sleeppharmacy.nocturnal_hypoxemia_medication_handoff_packet`
- `pappharmacy.pap_order_medication_context_packet`
- `pappharmacy.pap_humidification_dryness_support_packet`
- `pappharmacy.pap_congestion_mouth_dryness_packet`
- `pappharmacy.pap_mask_skin_irritation_support_packet`
- `pappharmacy.pap_cleaning_supply_safety_packet`
- `papdispensing.cpap_device_dispense_packet`
- `papdispensing.bipap_device_dispense_packet`
- `papdispensing.pap_mask_resupply_packet`
- `papdispensing.pap_tubing_filter_resupply_packet`
- `papdispensing.pap_remote_monitoring_receipt_packet`
- `sleepbenefits.medicare_cpap_trial_packet`
- `sleepbenefits.pap_supplies_benefit_packet`
- `sleepbenefits.sleep_study_coverage_packet`
- `sleepauth.pap_prior_authorization_packet`
- `sleepauth.pap_adherence_documentation_packet`
- `sleepadverseevent.pap_pressure_intolerance_event_packet`
- `sleepadverseevent.pap_skin_breakdown_event_packet`
- `sleepadverseevent.pap_device_safety_event_packet`
- `sleeprecall.pap_device_recall_notice_packet`
- `respiratorysleep.nocturnal_oxygen_safety_packet`

Primary Batch 121 report:

```text
/home/username/code_projects/common-capability-actions/reports/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
