# Hospital Inpatient Pharmacy / Medication Administration / Sterile Compounding / Formulary / Transitions / Safety Use Cases

## Batch 141 Expansion

High-fit CapabilityAction families:

- Inpatient medication reconciliation and monitoring: admission, transfer,
  discharge, renal dosing, and therapeutic drug monitoring.
- Medication administration: barcode exceptions, high-alert double checks,
  missed-dose variances, PRN effectiveness, smart-pump library guardrails, and
  infusion rate/dose exceptions.
- Sterile compounding and IV room controls: USP 797 batch records, beyond-use
  dates, environmental excursions, hazardous-drug handling, and aseptic
  observation.
- Formulary, benefit, authorization, and safety: nonformulary requests,
  therapeutic interchange, shortage substitution, inpatient coverage,
  authorizations, adverse events, patient messages, recalls, and DSCSA lot
  verification.

Representative Batch 141 action IDs:

- `inpatientpharmacy.admission_medication_reconciliation_packet`
- `inpatientpharmacy.transfer_medication_handoff_packet`
- `inpatientpharmacy.discharge_medication_reconciliation_packet`
- `inpatientpharmacy.renal_dose_review_packet`
- `inpatientpharmacy.therapeutic_drug_monitoring_followup_packet`
- `medicationadministration.barcode_admin_exception_packet`
- `medicationadministration.high_alert_double_check_packet`
- `medicationadministration.missed_dose_variance_packet`
- `medicationadministration.prn_indication_effectiveness_packet`
- `smartpump.infusion_library_guardrail_packet`
- `smartpump.infusion_rate_dose_exception_packet`
- `sterilecompounding.usp797_batch_record_packet`
- `sterilecompounding.beyond_use_date_assignment_packet`
- `sterilecompounding.environmental_monitoring_excursion_packet`
- `sterilecompounding.hazardous_drug_handling_packet`
- `ivroom.aseptic_technique_observation_packet`
- `hospitalformulary.nonformulary_request_packet`
- `hospitalformulary.therapeutic_interchange_packet`
- `hospitalformulary.drug_shortage_substitution_packet`
- `inpatientbenefits.inpatient_drug_coverage_packet`
- `inpatientauth.specialty_inpatient_medication_authorization_packet`
- `inpatientadverseevent.medication_administration_event_packet`
- `inpatientmessaging.discharge_medication_instruction_packet`
- `inpatientrecall.bedside_medication_device_recall_notice_packet`
- `inpatienttrace.dscsa_lot_product_verification_packet`

Primary Batch 141 report:

```text
/home/username/code_projects/common-capability-actions/reports/hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md
```
