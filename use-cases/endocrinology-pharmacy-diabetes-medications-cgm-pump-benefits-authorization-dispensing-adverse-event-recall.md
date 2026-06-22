# Endocrinology Pharmacy / Diabetes Medications / CGM / Pump Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases

## Batch 125 Expansion

High-fit CapabilityAction families:

- Endocrinology pharmacy: diabetes medication history, insulin regimen
  reconciliation, noninsulin diabetes medication review, hypoglycemia
  escalation, and hyperglycemia/ketone escalation.
- Diabetes pharmacy: insulin titration handoffs, missed-insulin follow-up,
  metformin tolerability, GLP-1 adherence, sulfonylurea hypoglycemia, and
  sick-day medication handoffs.
- CGM and pump operations: CGM sensor training, alert review, data upload
  review, supply reorder, pump infusion-set change, and automated-insulin
  delivery handoffs.
- Dispensing, benefits, authorization, adverse event, and recall: insulin
  storage, monitoring supplies, glucagon education, CGM DME benefits, DSMES
  benefits, GLP-1 authorization, diabetes drug/device events, and recall
  notices.

Representative Batch 125 action IDs:

- `endocrinologypharmacy.diabetes_medication_history_packet`
- `endocrinologypharmacy.insulin_regimen_reconciliation_packet`
- `endocrinologypharmacy.noninsulin_medication_review_packet`
- `endocrinologypharmacy.hypoglycemia_risk_escalation_packet`
- `endocrinologypharmacy.hyperglycemia_ketone_escalation_packet`
- `diabetespharmacy.insulin_titration_handoff_packet`
- `diabetespharmacy.missed_insulin_dose_followup_packet`
- `diabetespharmacy.metformin_tolerability_packet`
- `diabetespharmacy.glp1_adherence_packet`
- `diabetespharmacy.sulfonylurea_hypoglycemia_packet`
- `diabetespharmacy.sick_day_medication_handoff_packet`
- `cgm.sensor_start_training_packet`
- `cgm.alert_setting_review_packet`
- `cgm.data_upload_review_packet`
- `cgm.sensor_supply_reorder_packet`
- `insulinpump.infusion_set_change_packet`
- `insulinpump.automated_insulin_delivery_handoff_packet`
- `diabetesdispensing.insulin_cold_chain_storage_packet`
- `diabetesdispensing.test_strip_lancet_supply_packet`
- `diabetesdispensing.glucagon_dispense_education_packet`
- `diabetesbenefits.cgm_dme_benefit_packet`
- `diabetesbenefits.dsmes_referral_benefit_packet`
- `diabetesauth.glp1_prior_authorization_packet`
- `diabetesadverseevent.diabetes_drug_device_event_packet`
- `diabetesrecall.diabetes_drug_device_recall_notice_packet`

Primary Batch 125 report:

```text
/home/username/code_projects/common-capability-actions/reports/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
