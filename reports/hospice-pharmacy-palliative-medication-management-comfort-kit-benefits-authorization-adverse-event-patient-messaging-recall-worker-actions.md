# Hospice Pharmacy, Palliative Medication Management, Comfort-Kit Operations, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 148 completed: `2026-06-10T15:08:48Z`

This slice adds hospice election medication-scope, initial medication
reconciliation, related/unrelated drug determination, palliative symptom goal
alignment, pain opioid rotation, dyspnea,
agitation/delirium, nausea/vomiting, secretions, seizure emergency medication,
comfort-kit readiness, STAT delivery, caregiver open instructions,
end-of-life deprescribing, swallowing/route conversion, controlled-substance
disposal, refill timing, hospice medication coverage, revocation transition,
nonformulary comfort-medication authorization, oversedation/respiratory
concerns, after-hours medication errors, caregiver symptom check-ins,
bereavement medication-return notices, and comfort-medication recall notices.

## Sources

- Medicare Hospice Care: https://www.medicare.gov/coverage/hospice-care
- CMS Hospices: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/hospices
- CMS Hospice Quality Reporting Program: https://www.cms.gov/medicare/quality/hospice
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- NCI Palliative Care In Cancer: https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet
- NCI End-Of-Life Care: https://www.cancer.gov/about-cancer/advanced-cancer/caregivers/planning/end-of-life-pdq
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- FDA Drug Safety And Availability: https://www.fda.gov/drugs/drug-safety-and-availability
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `hospice.episode_election_medication_scope_packet` (50/50): Prepare hospice election medication-scope packets with episode/source scope, terminal diagnosis context, related-medication caveat, and receipt.
- `hospice.initial_medication_reconciliation_packet` (50/50): Prepare hospice initial medication reconciliation with active list, deprescribing candidates, comfort-medication scope, and pharmacist/nurse review receipt.
- `hospice.related_unrelated_drug_determination_packet` (50/50): Prepare related/unrelated hospice drug determination packets with terminal-condition source scope, drug indication, payer caveat, and appeal boundary receipt.
- `palliative.symptom_medication_goal_alignment_packet` (50/50): Align palliative symptom medications with patient goals using symptom/source scope, medication burden caveat, and clinician/pharmacist receipt.
- `palliative.pain_opioid_rotation_packet` (50/50): Route palliative opioid-rotation packets with pain/source scope, current opioid, tolerance caveat, bowel-regimen status, and review receipt.
- `palliative.dyspnea_medication_packet` (49/50): Route palliative dyspnea medication packets with symptom/source scope, medication option caveat, severity, and review receipt.
- `palliative.agitation_delirium_medication_packet` (49/50): Route agitation/delirium medication packets with symptom/source scope, reversible-cause caveat, medication risk, and reviewer receipt.
- `palliative.nausea_vomiting_medication_packet` (49/50): Prepare palliative nausea/vomiting medication packets with symptom/source scope, suspected cause, route caveat, and review receipt.
- `palliative.secretions_medication_packet` (49/50): Route palliative secretion medication packets with symptom/source scope, anticholinergic-risk caveat, caregiver education status, and receipt.
- `palliative.seizure_emergency_medication_packet` (50/50): Prepare palliative seizure emergency medication packets with indication/source scope, route, caregiver instruction, escalation boundary, and receipt.
- `comfortkit.kit_readiness_audit_packet` (50/50): Audit comfort-kit readiness with patient/source scope, medication list, expiration, storage, seal/access status, and pharmacist receipt.
- `comfortkit.stat_delivery_triage_packet` (49/50): Coordinate comfort-kit STAT delivery with symptom/source scope, authorized recipient, delivery urgency, privacy boundary, and receipt.
- `comfortkit.caregiver_open_instruction_packet` (48/50): Prepare caregiver comfort-kit open instructions with nurse authorization, medication/source scope, no-sensitive-content boundary, opt-out, and receipt.
- `endoflife.deprescribing_goal_concordance_packet` (50/50): Prepare end-of-life deprescribing goal-concordance packets with medication/source scope, patient goals, symptom risk, and clinician/pharmacist receipt.
- `endoflife.swallowing_route_conversion_packet` (49/50): Route swallowing/route-conversion packets with medication/source scope, formulation caveat, aspiration or administration boundary, and receipt.
- `hospicepharmacy.controlled_substance_disposal_packet` (50/50): Track hospice controlled-substance disposal with patient/source scope, medication count, witness status, documentation, and receipt.
- `hospicepharmacy.refill_timing_symptom_burden_packet` (49/50): Coordinate hospice medication refills with symptom-burden/source scope, supply remaining, caregiver availability, message boundary, and receipt.
- `hospicebenefits.hospice_medication_coverage_packet` (49/50): Prepare hospice medication coverage packets with drug/source scope, relatedness determination, payer boundary, and appeal caveat receipt.
- `hospicebenefits.revocation_transition_medication_packet` (48/50): Prepare hospice revocation medication transition packets with episode/source scope, active medication list, payer transition caveat, and receipt.
- `hospiceauth.nonformulary_comfort_med_authorization_packet` (49/50): Prepare nonformulary comfort-medication authorization packets with drug/source scope, symptom evidence, formulary caveat, and receipt.
- `hospiceadverseevent.oversedation_respiratory_concern_packet` (50/50): Route oversedation or respiratory-concern packets with medication/source scope, symptom severity, caregiver observation, escalation owner, and receipt.
- `hospiceadverseevent.medication_error_after_hours_packet` (50/50): Route hospice after-hours medication-error packets with product/source scope, error type, harm caveat, on-call owner, and receipt.
- `hospicemessaging.caregiver_symptom_checkin_packet` (48/50): Prepare hospice caregiver symptom check-ins with authorized caregiver, symptom/source scope, no-sensitive-content boundary, opt-out, and receipt.
- `hospicemessaging.bereavement_medication_return_notice_packet` (48/50): Prepare bereavement medication-return notices with authorized representative, medication-safety scope, privacy boundary, opt-out, and receipt.
- `hospicerecall.comfort_medication_recall_notice_packet` (50/50): Prepare hospice comfort-medication recall notices with FDA source scope, patient exposure match, kit inventory match, authorized recipient, and receipt.

## Highest-Fit Candidates

- `comfortkit.kit_readiness_audit_packet` - Comfort Kit Readiness Audit Packet
- `endoflife.deprescribing_goal_concordance_packet` - End-Of-Life Deprescribing Goal Concordance Packet
- `hospice.episode_election_medication_scope_packet` - Hospice Election Medication Scope Packet
- `hospice.initial_medication_reconciliation_packet` - Hospice Initial Medication Reconciliation Packet
- `hospice.related_unrelated_drug_determination_packet` - Hospice Related / Unrelated Drug Determination Packet
- `hospiceadverseevent.medication_error_after_hours_packet` - Hospice Medication Error After-Hours Packet
- `hospiceadverseevent.oversedation_respiratory_concern_packet` - Hospice Oversedation Respiratory Concern Packet
- `hospicepharmacy.controlled_substance_disposal_packet` - Hospice Controlled Substance Disposal Packet
- `hospicerecall.comfort_medication_recall_notice_packet` - Hospice Comfort Medication Recall Notice Packet
- `palliative.pain_opioid_rotation_packet` - Palliative Pain Opioid Rotation Packet
- `palliative.seizure_emergency_medication_packet` - Palliative Seizure Emergency Medication Packet
- `palliative.symptom_medication_goal_alignment_packet` - Palliative Symptom Medication Goal Alignment Packet

## Teleon Takeaways

- Hospice pharmacy workflows need episode, terminal-condition, relatedness,
  medication list, payer, revocation, authorization, and pharmacist/nurse
  review receipts.
- Palliative medication workflows need patient goals, symptom severity,
  route/formulation, medication risk, caregiver instruction, escalation, and
  clinician/pharmacist review receipts.
- Comfort-kit workflows need kit inventory, medication list, expiration,
  storage, access, delivery, caregiver authorization, controlled-substance
  count, witness, and review receipts.
- Messaging, adverse-event, medication-error, and recall workflows need
  authorized caregiver or representative, privacy boundary, opt-out, product
  exposure, FDA source, severity, on-call owner, and review receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, NCI, AHRQ, CDC, FDA, DailyMed,
  RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, hospice pharmacy system, EHR, hospice agency
  platform, payer portal, authorization platform, messaging platform, or
  production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any hospice pharmacy, palliative
  medication, comfort-kit, benefit, authorization, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
