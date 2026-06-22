# Renal Pharmacy, Dialysis Medications, ESRD Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 122 completed: `2026-06-10T11:35:33Z`

This slice adds kidney-failure medication history, dialysis medication
reconciliation, renal dose adjustment review, hyperkalemia medication review,
CKD anemia medication support, CKD mineral-bone medication support,
hemodialysis medication timing, intradialytic anticoagulation review, dialysis
hypotension medication review, dialysis access infection antibiotics,
peritoneal dialysis solution orders, PD peritonitis antibiotics, PD catheter
exit-site medication support, phosphate binder adherence, ESA monitoring,
transplant immunosuppression adherence, transplant drug-interaction review,
dialysate solution storage/expiry, home dialysis supply dispensing, renal
adverse-event packets, Medicare dialysis services context, ESRD medication
prior authorization, and dialysis drug/device recall notices.

## Sources

- NIDDK Kidney Failure: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- NIDDK Hemodialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis
- NIDDK Peritoneal Dialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis
- NIDDK Kidney Transplant: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant
- NIDDK Anemia In Chronic Kidney Disease: https://www.niddk.nih.gov/health-information/kidney-disease/anemia
- NIDDK Mineral And Bone Disorder In CKD: https://www.niddk.nih.gov/health-information/kidney-disease/mineral-bone-disorder
- MedlinePlus Dialysis: https://medlineplus.gov/dialysis.html
- MedlinePlus Kidney Failure: https://medlineplus.gov/kidneyfailure.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- Medicare Dialysis Services And Supplies: https://www.medicare.gov/coverage/dialysis-services-supplies
- Medicare End-Stage Renal Disease: https://www.medicare.gov/basics/end-stage-renal-disease
- Medicare Kidney Transplants: https://www.medicare.gov/coverage/kidney-transplants
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `renalpharmacy.kidney_failure_medication_history_packet` (50/50): Prepare kidney-failure medication-history packets with active medication scope, renal-risk caveat, nephrology/pharmacist review, and receipt.
- `renalpharmacy.dialysis_medication_reconciliation_packet` (50/50): Reconcile dialysis medications with treatment modality, active list, dose/timing caveat, dialysis-team/pharmacist review, and receipt.
- `renalpharmacy.renal_dose_adjustment_review_packet` (50/50): Route renal-dose adjustment reviews with kidney-function/source scope, drug caveat, prescriber/pharmacist review, and receipt.
- `renalpharmacy.hyperkalemia_medication_review_packet` (49/50): Review hyperkalemia-related medications with lab/source scope, urgent caveat, prescriber escalation, and receipt.
- `renalpharmacy.anemia_ckd_medication_packet` (49/50): Prepare CKD anemia medication packets with iron/ESA source scope, lab caveat, nephrology/pharmacist review, and receipt.
- `renalpharmacy.mineral_bone_disorder_medication_packet` (49/50): Route CKD mineral-bone medication support with phosphorus/calcium/source scope, medication caveat, reviewer, and receipt.
- `dialysispharmacy.hemodialysis_medication_timing_packet` (49/50): Coordinate hemodialysis medication timing with treatment schedule, drug/source caveat, authorized reminder boundary, and receipt.
- `dialysispharmacy.intradialytic_anticoagulation_review_packet` (50/50): Route intradialytic anticoagulation reviews with treatment/source scope, bleeding/clotting caveat, clinician review, and receipt.
- `dialysispharmacy.dialysis_hypotension_medication_review_packet` (49/50): Review dialysis hypotension medication context with session/source scope, blood-pressure caveat, care-team review, and receipt.
- `dialysispharmacy.dialysis_access_infection_antibiotic_packet` (50/50): Prepare dialysis-access infection antibiotic packets with access/source scope, infection caveat, nephrology/pharmacist review, and receipt.
- `dialysispharmacy.peritoneal_dialysis_solution_order_packet` (50/50): Prepare peritoneal dialysis solution order packets with dialysate/source scope, exchange schedule, storage caveat, and receipt.
- `dialysispharmacy.peritoneal_dialysis_peritonitis_antibiotic_packet` (50/50): Route PD peritonitis antibiotic packets with symptom/source scope, urgent caveat, dialysis-team review, and receipt.
- `dialysispharmacy.pd_catheter_exit_site_medication_packet` (49/50): Prepare PD catheter exit-site medication support with site/source scope, infection caveat, reviewer, and receipt.
- `esrdpharmacy.phosphate_binder_adherence_packet` (49/50): Route phosphate-binder adherence packets with medication/source scope, meal-timing caveat, authorized message, and receipt.
- `esrdpharmacy.erythropoiesis_stimulating_agent_monitoring_packet` (50/50): Monitor ESA workflows with anemia/lab/source scope, adverse-event caveat, nephrology/pharmacist review, and receipt.
- `kidneypharmacy.transplant_immunosuppression_adherence_packet` (50/50): Route transplant immunosuppression adherence with transplant/source scope, rejection-risk caveat, authorized message, and receipt.
- `kidneypharmacy.transplant_drug_interaction_packet` (50/50): Prepare transplant drug-interaction packets with immunosuppressant/source scope, interaction caveat, transplant-team/pharmacist review, and receipt.
- `dialysisdispensing.dialysate_solution_storage_expiry_packet` (49/50): Check dialysate solution storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.
- `dialysisdispensing.home_dialysis_supply_dispense_packet` (49/50): Track home dialysis supply dispensing with modality/source scope, shipment schedule, patient education, and receipt.
- `renaladverseevent.dialysis_medication_adverse_event_packet` (50/50): Route dialysis medication adverse events with drug/session source scope, severity caveat, FDA reporting context, and review receipt.
- `renaladverseevent.pd_solution_reaction_packet` (49/50): Route PD solution reactions with product/source scope, symptom caveat, dialysis-team review, and receipt.
- `renaladverseevent.transplant_immunosuppressant_event_packet` (50/50): Route transplant immunosuppressant events with drug/source scope, rejection/infection caveat, specialist review, and receipt.
- `renalbenefits.medicare_dialysis_services_packet` (49/50): Prepare Medicare dialysis services packets with modality/source scope, service/supply caveat, patient financial consent, and receipt.
- `renalauth.esrd_medication_prior_authorization_packet` (49/50): Prepare ESRD medication prior-authorizations with drug/source scope, dialysis/transplant evidence, payer caveat, and receipt.
- `renalrecall.dialysis_drug_device_recall_notice_packet` (50/50): Prepare dialysis drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and review receipt.

## Highest-Fit Candidates

- `dialysispharmacy.dialysis_access_infection_antibiotic_packet` - Dialysis Access Infection Antibiotic Packet
- `dialysispharmacy.intradialytic_anticoagulation_review_packet` - Intradialytic Anticoagulation Review Packet
- `dialysispharmacy.peritoneal_dialysis_peritonitis_antibiotic_packet` - Peritoneal Dialysis Peritonitis Antibiotic Packet
- `dialysispharmacy.peritoneal_dialysis_solution_order_packet` - Peritoneal Dialysis Solution Order Packet
- `esrdpharmacy.erythropoiesis_stimulating_agent_monitoring_packet` - Erythropoiesis Stimulating Agent Monitoring Packet
- `kidneypharmacy.transplant_drug_interaction_packet` - Transplant Drug Interaction Packet
- `kidneypharmacy.transplant_immunosuppression_adherence_packet` - Transplant Immunosuppression Adherence Packet
- `renaladverseevent.dialysis_medication_adverse_event_packet` - Dialysis Medication Adverse Event Packet
- `renaladverseevent.transplant_immunosuppressant_event_packet` - Transplant Immunosuppressant Event Packet
- `renalpharmacy.dialysis_medication_reconciliation_packet` - Dialysis Medication Reconciliation Packet
- `renalpharmacy.kidney_failure_medication_history_packet` - Kidney Failure Medication History Packet
- `renalpharmacy.renal_dose_adjustment_review_packet` - Renal Dose Adjustment Review Packet

## Teleon Takeaways

- Renal pharmacy workflows need medication, kidney-function, lab, renal-dose,
  electrolyte, anemia, mineral-bone, and nephrology/pharmacist review receipts.
- Dialysis medication workflows need modality, session, access, antibiotic,
  anticoagulation, hypotension, peritonitis, solution, catheter, and urgency
  receipts.
- ESRD and transplant workflows need phosphate binder, ESA, transplant,
  immunosuppression, drug-interaction, storage, supply, and reviewer receipts.
- Renal adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Renal benefit and authorization workflows need payer/source, modality/service,
  product, clinical evidence, financial-consent, and authorization receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, Medicaid, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, dialysis clinic system, nephrology EHR,
  transplant system, pharmacy system, payer portal, authorization platform,
  device inventory system, supply logistics system, messaging platform, or
  production renal/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any renal pharmacy, dialysis, ESRD,
  authorization, dispensing, adverse-event, messaging, recall, or production
  care integration is configured or healthy.
