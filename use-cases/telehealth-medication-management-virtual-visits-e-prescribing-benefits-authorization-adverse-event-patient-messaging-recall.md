# Telehealth / Virtual Visit / E-Prescribing / Medication / Benefits / Safety Use Cases

## Batch 151 Expansion

High-fit CapabilityAction families:

- Telehealth setup and privacy: medication intake, identity/location, and
  audio/video platform privacy.
- Virtual visit medication management: reconciliation, symptom triage, chronic
  follow-up, controlled-substance review, counseling, and MTM action plans.
- E-prescribing: payload validation, drug/allergy review, identity proofing,
  pharmacy routing failures, refill renewal, change/cancel, and error
  correction.
- Benefits and safety: coverage, copay estimate, prior authorization,
  formulary exception, adverse drug event, remote prescribing medication error,
  aftercare messages, pickup/delivery messages, and drug recall notices.

Representative Batch 151 action IDs:

- `telehealth.visit_medication_intake_packet`
- `telehealth.patient_identity_location_packet`
- `telehealth.audio_video_platform_privacy_packet`
- `virtualvisit.medication_reconciliation_packet`
- `virtualvisit.symptom_medication_triage_packet`
- `virtualvisit.chronic_medication_followup_packet`
- `virtualvisit.controlled_substance_prescribing_review_packet`
- `eprescribing.prescription_payload_validation_packet`
- `eprescribing.drug_allergy_interaction_review_packet`
- `eprescribing.controlled_substance_identity_proofing_packet`
- `eprescribing.pharmacy_routing_failure_packet`
- `eprescribing.refill_renewal_request_packet`
- `eprescribing.prescription_change_cancel_packet`
- `eprescribing.medication_error_correction_packet`
- `telepharmacy.virtual_pharmacist_counseling_packet`
- `telepharmacy.virtual_mtm_action_plan_packet`
- `telehealthbenefits.telehealth_medication_visit_coverage_packet`
- `telehealthbenefits.virtual_visit_copay_estimate_packet`
- `telehealthauth.virtual_medication_prior_authorization_packet`
- `telehealthauth.e_prescribing_formulary_exception_packet`
- `telehealthadverseevent.virtual_visit_adverse_drug_event_packet`
- `telehealthadverseevent.remote_prescribing_medication_error_packet`
- `telehealthmessaging.virtual_visit_aftercare_instruction_packet`
- `telehealthmessaging.prescription_ready_pickup_delivery_packet`
- `telehealthrecall.e_prescribed_drug_recall_notice_packet`

Primary Batch 151 report:

```text
/home/username/code_projects/common-capability-actions/reports/telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md
```
