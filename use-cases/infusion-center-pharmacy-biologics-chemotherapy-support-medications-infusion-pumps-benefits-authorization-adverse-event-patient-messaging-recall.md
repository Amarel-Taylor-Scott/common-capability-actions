# Infusion Center Pharmacy / Biologics / Chemotherapy Support / Pumps / Benefits / Safety Use Cases

## Batch 145 Expansion

High-fit CapabilityAction families:

- Regimen and chemotherapy support: regimen intake, premedication, lab gates,
  dose checks, cycle delays, antiemetics, growth factors, extravasation-kit
  readiness, and oncology REMS verification.
- Biologics and reactions: first-dose observation, immune-related adverse
  events, biosimilar interchangeability, acute infusion reactions, and delayed
  reaction follow-up.
- Access, pump, and sterile preparation: central-line patency, line infection,
  pump programming, USP 797 sterile prep, and USP 800 hazardous
  drug handling.
- Infusion operations: chemotherapy coverage, pump/supply coverage, biologic
  authorization, treatment-day instructions, adverse events, and
  drug/pump/supply recalls.

Representative Batch 145 action IDs:

- `infusioncenter.regimen_intake_reconciliation_packet`
- `infusioncenter.premedication_order_check_packet`
- `infusioncenter.treatment_day_lab_gate_packet`
- `chemotherapyinfusion.dose_surface_area_weight_check_packet`
- `chemotherapyinfusion.cycle_delay_reschedule_packet`
- `chemosupport.antiemetic_protocol_packet`
- `chemosupport.growth_factor_timing_packet`
- `chemosupport.extravasation_kit_readiness_packet`
- `biologicinfusion.first_dose_observation_packet`
- `biologicinfusion.immune_related_adverse_event_packet`
- `biosimilar.interchangeability_authorization_packet`
- `oncologyinfusion.rems_enrollment_verification_packet`
- `infusionreaction.acute_reaction_response_packet`
- `infusionreaction.delayed_reaction_followup_packet`
- `infusionaccess.central_line_patency_packet`
- `infusionaccess.line_infection_escalation_packet`
- `infusionpump.pump_programming_verification_packet`
- `sterileinfusion.usp797_compounded_prep_packet`
- `sterileinfusion.usp800_hazardous_drug_packet`
- `infusionbenefits.chemotherapy_infusion_coverage_packet`
- `infusionbenefits.infusion_pump_supply_coverage_packet`
- `infusionauth.biologic_prior_authorization_packet`
- `infusionadverseevent.infusion_drug_device_event_packet`
- `infusionmessaging.treatment_day_instruction_packet`
- `infusionrecall.infusion_drug_pump_supply_recall_notice_packet`

Primary Batch 145 report:

```text
/home/username/code_projects/common-capability-actions/reports/infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md
```
