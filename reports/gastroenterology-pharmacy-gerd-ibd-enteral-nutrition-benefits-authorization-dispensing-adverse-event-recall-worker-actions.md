# Gastroenterology Pharmacy, GERD/IBD Medications, Enteral Nutrition Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 127 completed: `2026-06-10T12:15:23Z`

This slice adds GERD medication history, IBD medication reconciliation, PPI
step-down review, H2-blocker transition, GERD alarm-symptom escalation,
mesalamine adherence, IBD biologic infusion handoffs, immunosuppression safety
screens, IBD flare medication handoffs, steroid taper monitoring, enteral
formula orders, tube-feeding supply reorders, feeding-tube device handoffs,
short-bowel nutrition handoffs, PPI dispensing, mesalamine dispensing, enteral
formula storage/expiry, enteral nutrition benefits, IBD biologic benefits, PPI
prior authorization, IBD biologic prior authorization, enteral formula
authorization, PPI adverse events, IBD biologic infection events, enteral
device events, and GI drug/enteral-device recall notices.

## Sources

- NIDDK Acid Reflux, GER And GERD In Adults: https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-adults
- NIDDK Crohn's Disease: https://www.niddk.nih.gov/health-information/digestive-diseases/crohns-disease
- NIDDK Ulcerative Colitis: https://www.niddk.nih.gov/health-information/digestive-diseases/ulcerative-colitis
- NIDDK Short Bowel Syndrome: https://www.niddk.nih.gov/health-information/digestive-diseases/short-bowel-syndrome
- MedlinePlus GERD: https://medlineplus.gov/gerd.html
- MedlinePlus Crohn's Disease: https://medlineplus.gov/crohnsdisease.html
- MedlinePlus Ulcerative Colitis: https://medlineplus.gov/ulcerativecolitis.html
- MedlinePlus Omeprazole: https://medlineplus.gov/druginfo/meds/a693050.html
- MedlinePlus Mesalamine: https://medlineplus.gov/druginfo/meds/a688021.html
- MedlinePlus Infliximab Injection: https://medlineplus.gov/druginfo/meds/a604023.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Food Labeling And Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- CMS Medicare Coverage Database Enteral Nutrition LCD: https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=38955
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `gastroenterologypharmacy.gerd_medication_history_packet` (50/50): Prepare GERD medication-history packets with active acid-suppression scope, alarm-symptom caveat, pharmacist review, and receipt.
- `gastroenterologypharmacy.ibd_medication_reconciliation_packet` (50/50): Reconcile IBD medications with Crohn's/UC source scope, flare caveat, immunosuppression boundary, and receipt.
- `gerdpharmacy.ppi_stepdown_review_packet` (49/50): Review PPI step-down candidates with GERD/source scope, alarm-symptom caveat, prescriber/pharmacist review, and receipt.
- `gerdpharmacy.alarm_symptom_escalation_packet` (50/50): Escalate GERD alarm symptoms with symptom/source scope, urgent caveat, authorized message, and care-team receipt.
- `ibdpharmacy.mesalamine_adherence_packet` (49/50): Route mesalamine adherence packets with IBD/source scope, refill caveat, authorized message, and pharmacist review receipt.
- `ibdpharmacy.biologic_infusion_handoff_packet` (50/50): Prepare IBD biologic infusion handoffs with drug/source scope, schedule caveat, infusion-site recipient, and receipt.
- `ibdpharmacy.immunosuppression_safety_screen_packet` (50/50): Screen IBD immunosuppression safety with infection/vaccine/source scope, medication caveat, clinician review, and receipt.
- `ibdpharmacy.flare_medication_handoff_packet` (50/50): Prepare IBD flare medication handoffs with symptom/source scope, steroid/urgent caveat, GI care-team recipient, and receipt.
- `ibdpharmacy.steroid_taper_monitoring_packet` (49/50): Track IBD steroid taper monitoring with dose/source scope, symptom caveat, authorized message, and review receipt.
- `enteralnutrition.enteral_formula_order_packet` (50/50): Prepare enteral formula orders with diagnosis/source scope, route/quantity caveat, supplier recipient, and receipt.
- `enteralnutrition.tube_feeding_supply_reorder_packet` (49/50): Prepare tube-feeding supply reorders with device/supply source scope, quantity caveat, supplier status, and receipt.
- `enteralnutrition.feeding_tube_device_handoff_packet` (49/50): Coordinate feeding-tube device handoffs with tube/device source scope, caregiver education, supply caveat, and receipt.
- `enteralnutrition.short_bowel_nutrition_handoff_packet` (49/50): Prepare short-bowel nutrition handoffs with diagnosis/source scope, hydration caveat, clinician recipient, and receipt.
- `gastrodispensing.ppi_dispense_education_packet` (48/50): Track PPI dispensing with product/source scope, administration education, Medication Guide boundary, and receipt.
- `gastrodispensing.mesalamine_dispense_monitoring_packet` (49/50): Track mesalamine dispensing with product/source scope, lab/adverse-event caveat, pharmacist review, and receipt.
- `gastrodispensing.enteral_formula_storage_expiry_packet` (48/50): Check enteral formula storage and expiry with product/source scope, recall caveat, quarantine owner, and receipt.
- `gastrobenefits.enteral_nutrition_benefit_packet` (50/50): Prepare enteral nutrition benefit packets with diagnosis/source scope, formula/supply caveat, supplier status, and receipt.
- `gastrobenefits.ibd_biologic_benefit_packet` (49/50): Prepare IBD biologic benefit packets with drug/source scope, site-of-care caveat, payer status, and receipt.
- `gastroauth.ppi_prior_authorization_packet` (48/50): Prepare PPI prior authorizations with GERD/source scope, duration evidence, payer caveat, and receipt.
- `gastroauth.ibd_biologic_prior_authorization_packet` (50/50): Prepare IBD biologic prior-authorizations with disease/source scope, prior therapy evidence, payer caveat, and receipt.
- `gastroauth.enteral_formula_authorization_packet` (50/50): Prepare enteral formula authorizations with diagnosis/source scope, formula quantity evidence, payer caveat, and receipt.
- `gastroadverseevent.ppi_adverse_event_packet` (49/50): Route PPI adverse events with drug/source scope, severity caveat, FDA reporting context, and review receipt.
- `gastroadverseevent.ibd_biologic_infection_event_packet` (50/50): Route IBD biologic infection events with drug/source scope, immunosuppression caveat, FDA context, and receipt.
- `gastroadverseevent.enteral_device_event_packet` (49/50): Route enteral device events with tube/device source scope, severity caveat, FDA reporting context, and review receipt.
- `gastrorecall.gi_drug_enteral_device_recall_notice_packet` (50/50): Prepare GI drug/enteral-device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `enteralnutrition.enteral_formula_order_packet` - Enteral Formula Order Packet
- `gastroadverseevent.ibd_biologic_infection_event_packet` - IBD Biologic Infection Event Packet
- `gastroauth.enteral_formula_authorization_packet` - Enteral Formula Authorization Packet
- `gastroauth.ibd_biologic_prior_authorization_packet` - IBD Biologic Prior Authorization Packet
- `gastrobenefits.enteral_nutrition_benefit_packet` - Enteral Nutrition Benefit Packet
- `gastroenterologypharmacy.gerd_medication_history_packet` - GERD Medication History Packet
- `gastroenterologypharmacy.ibd_medication_reconciliation_packet` - IBD Medication Reconciliation Packet
- `gastrorecall.gi_drug_enteral_device_recall_notice_packet` - GI Drug Enteral Device Recall Notice Packet
- `gerdpharmacy.alarm_symptom_escalation_packet` - GERD Alarm Symptom Escalation Packet
- `ibdpharmacy.biologic_infusion_handoff_packet` - IBD Biologic Infusion Handoff Packet
- `ibdpharmacy.flare_medication_handoff_packet` - IBD Flare Medication Handoff Packet
- `ibdpharmacy.immunosuppression_safety_screen_packet` - IBD Immunosuppression Safety Screen Packet

## Teleon Takeaways

- GERD and IBD medication workflows need patient, diagnosis, symptom, flare,
  medication, immunosuppression, care-team review, and message receipts.
- Enteral nutrition workflows need diagnosis, route, formula, quantity, feeding
  tube, supplier, caregiver education, payer, and reviewer receipts.
- GI dispensing, benefits, and authorization workflows need product, diagnosis,
  prior therapy, duration, formula/supply, site-of-care, financial-consent, and
  payer receipts.
- GI adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  or pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  CMS, HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, gastroenterology EHR, pharmacy system, infusion platform, enteral
  nutrition supplier system, payer portal, authorization platform, device
  inventory system, messaging platform, or production GI-care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any gastroenterology pharmacy, GERD/IBD
  medication, enteral nutrition, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
