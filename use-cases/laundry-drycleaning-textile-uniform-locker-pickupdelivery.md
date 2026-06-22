# Laundry / Dry Cleaning / Textile / Uniform / Locker / Pickup-Delivery Use Cases

## Batch 90 Expansion

High-fit CapabilityAction families:

- Laundry and dry cleaning: care labels, intake, wash/fold preferences, stain
  treatment, subscriptions, claims, payment disputes, solvent controls,
  chemical SDS/PPE, and preexisting-condition capture.
- Textile services: healthcare linen, biohazard transport,
  repair/alterations, chain-of-custody, and barcode/EPCIS inventory.
- Uniforms: issue/return, PPE and flame-resistant care, fit and role
  assignment, soiled/biohazard returns, retirement, and contamination routing.
- Lockers and pickup-delivery: access codes, failed pickup exceptions,
  accessibility placement, route windows, proof events, driver handoff, and
  custody receipts.

Representative Batch 90 action IDs:

- `laundry.order_intake_care_label_packet`
- `laundry.wash_fold_sorting_preference_packet`
- `laundry.stain_treatment_consent_packet`
- `laundry.lost_damaged_item_claim_packet`
- `laundry.subscription_pickup_billing_packet`
- `laundry.payment_refund_dispute_packet`
- `laundry.water_discharge_housekeeping_packet`
- `drycleaning.garment_care_label_acceptance_packet`
- `drycleaning.perc_solvent_air_rule_packet`
- `drycleaning.spotting_chemical_sds_ppe_packet`
- `drycleaning.preexisting_damage_discoloration_packet`
- `drycleaning.specialty_item_flammability_packet`
- `textile.healthcare_linen_infection_control_packet`
- `textile.soiled_linen_biohazard_transport_packet`
- `textile.repair_alteration_measurement_packet`
- `textile.inventory_barcode_epcis_packet`
- `uniforms.employee_issue_return_packet`
- `uniforms.ppe_flame_resistant_care_packet`
- `uniforms.size_fit_role_assignment_packet`
- `uniforms.soiled_biohazard_return_packet`
- `lockers.smart_locker_access_release_packet`
- `lockers.failed_pickup_exception_packet`
- `lockers.accessibility_placement_packet`
- `pickupdelivery.route_window_proof_packet`
- `pickupdelivery.driver_handoff_chain_packet`

Primary Batch 90 report:

```text
/home/username/code_projects/common-capability-actions/reports/laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md
```
