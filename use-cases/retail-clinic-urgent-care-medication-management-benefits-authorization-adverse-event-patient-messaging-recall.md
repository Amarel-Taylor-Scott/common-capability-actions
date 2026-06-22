# Retail Clinic / Urgent Care / Medication / Benefits / Safety Use Cases

## Batch 152 Expansion

High-fit CapabilityAction families:

- Retail clinic front door: intake, point-of-care results, medication history,
  vaccine screening, antibiotic stewardship, respiratory protocols, and
  minor-injury medication review.
- Urgent-care safety: triage, sepsis warning escalation, allergy/interaction
  review, short-course prescription review, discharge medication instructions,
  and referral handoffs.
- Walk-in medication context: pediatric dosing, pregnancy/lactation caution,
  and pharmacist/prescriber collaboration.
- Coverage and follow-up: urgent-care coverage, FQHC/retail-clinic coverage,
  medication prior authorization, referral/imaging/lab authorization, adverse
  events, patient messages, and recall notices.

Representative Batch 152 action IDs:

- `retailclinic.visit_intake_scope_packet`
- `retailclinic.point_of_care_test_order_result_packet`
- `retailclinic.medication_history_reconciliation_packet`
- `retailclinic.vaccine_screening_vis_consent_packet`
- `retailclinic.antibiotic_stewardship_packet`
- `retailclinic.strep_flu_covid_respiratory_protocol_packet`
- `retailclinic.minor_injury_medication_packet`
- `urgentcare.triage_acuity_red_flag_packet`
- `urgentcare.sepsis_warning_escalation_packet`
- `urgentcare.medication_allergy_interaction_packet`
- `urgentcare.short_course_prescription_review_packet`
- `urgentcare.discharge_medication_instruction_packet`
- `urgentcare.followup_referral_handoff_packet`
- `walkinclinic.pediatric_medication_dosing_packet`
- `walkinclinic.pregnancy_lactation_medication_caution_packet`
- `retailpharmacyclinic.pharmacist_prescriber_collaboration_packet`
- `urgentcarebenefits.urgent_care_coverage_packet`
- `urgentcarebenefits.fqhc_retail_clinic_coverage_packet`
- `urgentcareauth.point_of_care_medication_prior_authorization_packet`
- `urgentcareauth.referral_imaging_lab_authorization_packet`
- `urgentcareadverseevent.medication_reaction_report_packet`
- `urgentcareadverseevent.vaccine_adverse_event_packet`
- `urgentcaremessaging.after_visit_summary_message_packet`
- `urgentcaremessaging.test_result_followup_message_packet`
- `urgentcarerecall.clinic_dispensed_medication_recall_packet`

Primary Batch 152 report:

```text
/home/username/code_projects/common-capability-actions/reports/retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md
```
