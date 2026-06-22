# Laboratory Diagnostics / Imaging / Clinical Orders / Results / Referrals / Care Ops Use Cases

## Batch 103 Expansion

High-fit CapabilityAction families:

- Laboratory diagnostics: order medical necessity, specimen collection,
  accession, chain-of-custody, CLIA QC, reference ranges, critical values,
  sendouts, and patient result release.
- Imaging: appropriateness, prior authorization, contrast safety, radiation
  consent, MRI implant/device safety, incidental findings, and image release.
- Clinical orders: order validation, standing protocols, versioned
  change/cancellation, patient prep instructions, and downstream impact.
- Results, referrals, and care ops: abnormal result follow-up, corrections,
  FHIR exchange, specialist referral intake, closed-loop referral status, and
  care-gap recall.

Representative Batch 103 action IDs:

- `laboratory.order_medical_necessity_packet`
- `laboratory.specimen_collection_label_packet`
- `laboratory.accession_chain_of_custody_packet`
- `laboratory.clia_quality_control_exception_packet`
- `laboratory.reference_range_interpretation_packet`
- `laboratory.critical_value_escalation_packet`
- `laboratory.external_reference_lab_sendout_packet`
- `laboratory.patient_lab_result_release_packet`
- `imaging.order_appropriateness_packet`
- `imaging.priorauth_scheduling_packet`
- `imaging.contrast_allergy_kidney_screen_packet`
- `imaging.radiation_safety_consent_packet`
- `imaging.mri_implant_safety_packet`
- `imaging.incidental_finding_followup_packet`
- `imaging.image_record_release_packet`
- `clinicalorder.provider_order_validation_packet`
- `clinicalorder.standing_order_protocol_packet`
- `clinicalorder.order_change_cancellation_packet`
- `clinicalorder.patient_preparation_instruction_packet`
- `results.abnormal_result_followup_packet`
- `results.correction_addendum_packet`
- `results.fhir_exchange_packet`
- `referral.specialist_referral_intake_packet`
- `referral.closed_loop_status_packet`
- `careops.care_gap_diagnostic_recall_packet`

Primary Batch 103 report:

```text
/home/username/code_projects/common-capability-actions/reports/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md
```
