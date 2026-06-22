# Ambulatory / Primary Care / Transitions / Remote Monitoring / Benefits / Authorization / Recall Use Cases

## Batch 116 Expansion

High-fit CapabilityAction families:

- Ambulatory pharmacy: medication review, collaborative protocols, outpatient
  stewardship, lab follow-up, and immunization medication screening.
- Primary care: chronic-care medication management, diabetes/hypertension
  follow-up, deprescribing, and adherence care planning.
- Transitions: post-discharge med-rec, discharge calls, ED-to-primary-care
  handoffs, and referral prescription handoffs.
- Remote monitoring and clinic dispensing: BP/glucose alerts, device-data
  medication review, telehealth check-ins, sample logs, and clinic-administered
  medications.
- Benefits and recall: Part B/Part D site-of-care review, CCM consent,
  outpatient prior authorization, quantity-limit exceptions, and recall notices.

Representative Batch 116 action IDs:

- `ambulatorypharmacy.clinic_medication_review_packet`
- `ambulatorypharmacy.collaborative_practice_protocol_packet`
- `ambulatorypharmacy.outpatient_antibiotic_stewardship_packet`
- `ambulatorypharmacy.lab_followup_medication_packet`
- `ambulatorypharmacy.immunization_medication_screening_packet`
- `primarycarepharmacy.chronic_care_management_medication_packet`
- `primarycarepharmacy.diabetes_medication_followup_packet`
- `primarycarepharmacy.hypertension_medication_followup_packet`
- `primarycarepharmacy.polypharmacy_deprescribing_packet`
- `primarycarepharmacy.adherence_care_plan_packet`
- `transitionpharmacy.post_discharge_med_rec_packet`
- `transitionpharmacy.discharge_followup_call_medication_packet`
- `transitionpharmacy.ed_to_primarycare_medication_packet`
- `transitionpharmacy.referral_prescription_handoff_packet`
- `remotemonitoring.bp_medication_alert_packet`
- `remotemonitoring.glucose_medication_alert_packet`
- `remotemonitoring.device_data_medication_review_packet`
- `remotemonitoring.telehealth_medication_checkin_packet`
- `ambulatorydispensing.sample_medication_log_packet`
- `ambulatorydispensing.clinic_administered_medication_packet`
- `ambulatorybenefits.part_b_part_d_site_of_care_packet`
- `ambulatorybenefits.chronic_care_management_consent_packet`
- `ambulatoryauth.outpatient_prior_authorization_packet`
- `ambulatoryauth.quantity_limit_exception_packet`
- `ambulatoryrecall.outpatient_medication_recall_notice_packet`

Primary Batch 116 report:

```text
/home/username/code_projects/common-capability-actions/reports/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md
```
