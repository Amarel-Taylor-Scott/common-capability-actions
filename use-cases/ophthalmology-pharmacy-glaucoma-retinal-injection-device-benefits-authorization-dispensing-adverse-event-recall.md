# Ophthalmology Pharmacy / Glaucoma / Retina / Injection / Device / Authorization / Dispensing / Adverse Event / Recall Use Cases

## Batch 131 Expansion

High-fit CapabilityAction families:

- Ophthalmology pharmacy: glaucoma and retinal medication histories, latanoprost
  adherence, timolol safety, eye-drop technique, glaucoma test follow-up, and
  dilated retinal exam follow-up.
- Retinal injection operations: anti-VEGF injection histories, AMD and diabetic
  retinopathy handoffs, post-injection escalation, ranibizumab prior-dose
  review, aflibercept interval review, and intravitreal cold-chain checks.
- Device, benefits, authorization, adverse event, and recall: OCT handoffs,
  home tonometry validation, glaucoma/retinal benefits, glaucoma and anti-VEGF
  authorizations, eye-drop/injection events, and recall notices.

Representative Batch 131 action IDs:

- `ophthalmologypharmacy.glaucoma_medication_history_packet`
- `ophthalmologypharmacy.retinal_medication_history_packet`
- `glaucomapharmacy.latanoprost_adherence_packet`
- `glaucomapharmacy.timolol_safety_review_packet`
- `glaucomapharmacy.eye_drop_technique_check_packet`
- `glaucomapharmacy.glaucoma_test_followup_packet`
- `retinapharmacy.anti_vegf_injection_history_packet`
- `retinapharmacy.amd_injection_handoff_packet`
- `retinapharmacy.diabetic_retinopathy_injection_handoff_packet`
- `retinapharmacy.post_injection_symptom_escalation_packet`
- `retinapharmacy.dilated_exam_retinal_followup_packet`
- `ophthalmologyinjection.ranibizumab_prior_dose_packet`
- `ophthalmologyinjection.aflibercept_interval_review_packet`
- `ophthalmologydevice.oct_device_result_handoff_packet`
- `ophthalmologydevice.home_tonometry_device_packet`
- `ophthalmologydispensing.glaucoma_drop_dispense_education_packet`
- `ophthalmologydispensing.ophthalmic_drop_storage_packet`
- `ophthalmologydispensing.intravitreal_drug_cold_chain_packet`
- `ophthalmologybenefits.glaucoma_test_benefit_packet`
- `ophthalmologybenefits.retinal_injection_benefit_packet`
- `ophthalmologyauth.glaucoma_drop_prior_authorization_packet`
- `ophthalmologyauth.anti_vegf_prior_authorization_packet`
- `ophthalmologyadverseevent.eye_drop_adverse_event_packet`
- `ophthalmologyadverseevent.intravitreal_injection_event_packet`
- `ophthalmologyrecall.ophthalmic_drug_device_recall_notice_packet`

Primary Batch 131 report:

```text
/home/username/code_projects/common-capability-actions/reports/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
