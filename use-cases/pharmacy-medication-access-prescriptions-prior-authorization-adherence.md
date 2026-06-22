# Pharmacy / Medication Access / Prescriptions / Prior Authorization / Adherence Use Cases

## Batch 102 Expansion

High-fit CapabilityAction families:

- Pharmacy operations: prescription intake, e-prescription matching, NDC/label
  lookup, DUR, allergy/contraindication handoff, compounding, shortages, and
  delivery temperature chain.
- Medication safety: Medication Guides, reconciliation, medication therapy
  management, disposal/take-back, adverse events, and controlled substances.
- Coverage and access: Part D, Medicaid, 340B, Extra Help, prior authorization,
  documentation, denial appeals, and step-therapy exceptions.
- Adherence: refill reminders, missed-dose follow-up, opt-in messaging, and
  escalation to pharmacist or prescriber review.

Representative Batch 102 action IDs:

- `pharmacy.prescription_intake_validation_packet`
- `pharmacy.e_prescription_patient_match_packet`
- `pharmacy.ndc_label_lookup_packet`
- `pharmacy.drug_utilization_review_handoff_packet`
- `pharmacy.allergy_contraindication_handoff_packet`
- `pharmacy.compounding_boundary_packet`
- `pharmacy.drug_shortage_substitution_handoff_packet`
- `pharmacy.delivery_temperature_chain_packet`
- `medication.medication_guide_counseling_packet`
- `medication.reconciliation_source_packet`
- `medication.therapy_management_followup_packet`
- `medication.safe_disposal_takeback_packet`
- `medication.adverse_event_medwatch_packet`
- `prescription.refill_renewal_request_packet`
- `prescription.transfer_request_packet`
- `prescription.controlled_substance_safety_packet`
- `prescription.generic_substitution_review_packet`
- `priorauth.coverage_requirement_packet`
- `priorauth.documentation_submission_packet`
- `priorauth.denial_appeal_packet`
- `priorauth.step_therapy_exception_packet`
- `adherence.refill_reminder_packet`
- `adherence.missed_dose_followup_packet`
- `formulary.part_d_coverage_compare_packet`
- `drugaccess.extra_help_patient_assistance_packet`

Primary Batch 102 report:

```text
/home/username/code_projects/common-capability-actions/reports/pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md
```
