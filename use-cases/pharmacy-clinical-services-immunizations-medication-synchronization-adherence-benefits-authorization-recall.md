# Pharmacy Clinical Services / Immunizations / Medication Sync / Adherence / Benefits / Authorization / Recall Use Cases

## Batch 112 Expansion

High-fit CapabilityAction families:

- Pharmacy clinical services: comprehensive medication review, MTM, chronic
  medication follow-up, point-of-care testing referral, immunization
  assessment, and REMS verification.
- Immunizations: adult and pediatric schedule gaps, VIS delivery, VFC
  eligibility, storage/handling, and VAERS adverse-event routing.
- Medication synchronization: enrollment, refill alignment, short-fill bridge,
  pickup/delivery coordination, and shortage-aware sync.
- Adherence: PDC review, barrier interventions, and nonadherence escalation.
- Benefits and recall: Part D, Extra Help/LIS, Medicaid formulary,
  step-therapy exceptions, prior-authorization renewal, and drug recall notices.

Representative Batch 112 action IDs:

- `pharmacyclinical.comprehensive_medication_review_packet`
- `pharmacyclinical.medication_therapy_management_packet`
- `pharmacyclinical.chronic_disease_medication_followup_packet`
- `pharmacyclinical.point_of_care_testing_referral_packet`
- `pharmacyclinical.immunization_assessment_packet`
- `pharmacyclinical.rems_enrollment_verification_packet`
- `immunization.adult_schedule_gap_packet`
- `immunization.child_adolescent_schedule_gap_packet`
- `immunization.vis_delivery_consent_packet`
- `immunization.vfc_eligibility_packet`
- `immunization.vaccine_storage_handling_packet`
- `immunization.vaers_adverse_event_packet`
- `medsync.medication_synchronization_enrollment_packet`
- `medsync.refill_alignment_packet`
- `medsync.short_fill_bridge_packet`
- `medsync.pickup_delivery_coordination_packet`
- `adherence.proportion_days_covered_review_packet`
- `adherence.barrier_intervention_packet`
- `adherence.nonadherence_risk_escalation_packet`
- `pharmacybenefits.part_d_coverage_review_packet`
- `pharmacybenefits.extra_help_lis_packet`
- `pharmacybenefits.medicaid_formulary_packet`
- `pharmacyauth.step_therapy_exception_packet`
- `pharmacyauth.prior_authorization_renewal_packet`
- `pharmacyrecall.drug_recall_patient_notice_packet`

Primary Batch 112 report:

```text
/home/username/code_projects/common-capability-actions/reports/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md
```
