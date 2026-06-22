# Gastroenterology Pharmacy / GERD / IBD / Enteral Nutrition / Authorization / Dispensing / Adverse Event / Recall Use Cases

## Batch 127 Expansion

High-fit CapabilityAction families:

- Gastroenterology pharmacy: GERD medication history, IBD medication
  reconciliation, PPI step-down, H2 transition, alarm-symptom escalation,
  mesalamine adherence, biologic infusion handoffs, immunosuppression screens,
  flare handoffs, and steroid taper monitoring.
- Enteral nutrition operations: formula orders, tube-feeding supply reorders,
  feeding-tube device handoffs, and short-bowel nutrition handoffs.
- Dispensing, benefits, authorization, adverse event, and recall: PPI and
  mesalamine dispensing, formula storage/expiry, enteral nutrition benefits,
  IBD biologic benefits, PPI/biologic/formula authorization, drug/device events,
  and recall notices.

Representative Batch 127 action IDs:

- `gastroenterologypharmacy.gerd_medication_history_packet`
- `gastroenterologypharmacy.ibd_medication_reconciliation_packet`
- `gerdpharmacy.ppi_stepdown_review_packet`
- `gerdpharmacy.alarm_symptom_escalation_packet`
- `ibdpharmacy.mesalamine_adherence_packet`
- `ibdpharmacy.biologic_infusion_handoff_packet`
- `ibdpharmacy.immunosuppression_safety_screen_packet`
- `ibdpharmacy.flare_medication_handoff_packet`
- `ibdpharmacy.steroid_taper_monitoring_packet`
- `enteralnutrition.enteral_formula_order_packet`
- `enteralnutrition.tube_feeding_supply_reorder_packet`
- `enteralnutrition.feeding_tube_device_handoff_packet`
- `enteralnutrition.short_bowel_nutrition_handoff_packet`
- `gastrodispensing.ppi_dispense_education_packet`
- `gastrodispensing.mesalamine_dispense_monitoring_packet`
- `gastrodispensing.enteral_formula_storage_expiry_packet`
- `gastrobenefits.enteral_nutrition_benefit_packet`
- `gastrobenefits.ibd_biologic_benefit_packet`
- `gastroauth.ppi_prior_authorization_packet`
- `gastroauth.ibd_biologic_prior_authorization_packet`
- `gastroauth.enteral_formula_authorization_packet`
- `gastroadverseevent.ppi_adverse_event_packet`
- `gastroadverseevent.ibd_biologic_infection_event_packet`
- `gastroadverseevent.enteral_device_event_packet`
- `gastrorecall.gi_drug_enteral_device_recall_notice_packet`

Primary Batch 127 report:

```text
/home/username/code_projects/common-capability-actions/reports/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
