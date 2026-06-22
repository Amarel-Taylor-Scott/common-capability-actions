# Endocrinology Pharmacy, Diabetes Medications, CGM And Pump Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 125 completed: `2026-06-10T12:00:11Z`

This slice adds diabetes medication history, insulin reconciliation, noninsulin
medication review, hypoglycemia and hyperglycemia escalation, insulin titration,
missed-dose follow-up, metformin tolerability, GLP-1 adherence, sulfonylurea
hypoglycemia, sick-day medication handoffs, CGM training, alerts, uploads and
supply reorders, insulin pump infusion-set and automated-delivery handoffs,
insulin cold-chain storage, monitoring-supply dispensing, glucagon education,
CGM DME benefits, DSMES benefits, GLP-1 prior authorization, diabetes
drug/device adverse-event packets, and diabetes drug/device recall notices.

## Sources

- NIDDK Diabetes Overview: https://www.niddk.nih.gov/health-information/diabetes/overview
- NIDDK Insulin, Medicines, And Other Diabetes Treatments: https://www.niddk.nih.gov/health-information/diabetes/overview/insulin-medicines-treatments
- NIDDK Continuous Glucose Monitoring: https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/continuous-glucose-monitoring
- NIDDK Artificial Pancreas: https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/artificial-pancreas
- CDC Living With Diabetes: https://www.cdc.gov/diabetes/living-with/index.html
- MedlinePlus Insulin Human Injection: https://medlineplus.gov/druginfo/meds/a682611.html
- MedlinePlus Metformin: https://medlineplus.gov/druginfo/meds/a696005.html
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
- FDA Safety Communication On Unauthorized Glucose Smartwatches And Rings: https://www.fda.gov/medical-devices/safety-communications/do-not-use-smartwatches-or-smart-rings-measure-blood-glucose-levels-fda-safety-communication
- Medicare Continuous Glucose Monitors: https://www.medicare.gov/coverage/continuous-glucose-monitors
- Medicare Diabetes Self-Management Training: https://www.medicare.gov/coverage/diabetes-self-management-training
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `endocrinologypharmacy.diabetes_medication_history_packet` (50/50): Prepare diabetes medication-history packets with active medication scope, diabetes type caveat, care-team review, and receipt.
- `endocrinologypharmacy.insulin_regimen_reconciliation_packet` (50/50): Reconcile insulin regimens with product/source scope, basal/bolus caveat, hypoglycemia boundary, pharmacist review, and receipt.
- `endocrinologypharmacy.noninsulin_medication_review_packet` (49/50): Review noninsulin diabetes medications with indication/source scope, contraindication caveat, pharmacist review, and receipt.
- `endocrinologypharmacy.hypoglycemia_risk_escalation_packet` (50/50): Escalate hypoglycemia risk with glucose/source scope, medication context, urgent caveat, authorized message, and receipt.
- `endocrinologypharmacy.hyperglycemia_ketone_escalation_packet` (50/50): Escalate hyperglycemia or ketone concerns with symptom/source scope, urgent caveat, care-team recipient, and receipt.
- `diabetespharmacy.insulin_titration_handoff_packet` (50/50): Prepare insulin titration handoffs with glucose/source scope, dose-change caveat, clinician reviewer, and receipt.
- `diabetespharmacy.missed_insulin_dose_followup_packet` (49/50): Route missed-insulin follow-up with dose/source scope, high/low glucose caveat, authorized message, and receipt.
- `diabetespharmacy.metformin_tolerability_packet` (48/50): Track metformin tolerability with symptom/source scope, medication caveat, pharmacist review, and receipt.
- `diabetespharmacy.glp1_adherence_packet` (49/50): Route GLP-1 adherence packets with product/source scope, missed-dose caveat, authorized message, and pharmacist review receipt.
- `diabetespharmacy.sulfonylurea_hypoglycemia_packet` (49/50): Route sulfonylurea hypoglycemia packets with drug/source scope, glucose-event caveat, pharmacist review, and receipt.
- `diabetespharmacy.sick_day_medication_handoff_packet` (50/50): Prepare sick-day diabetes medication handoffs with illness/source scope, medication caveat, care-team recipient, and receipt.
- `cgm.sensor_start_training_packet` (49/50): Coordinate CGM sensor-start training with device/source scope, insertion education, caregiver boundary, and receipt.
- `cgm.alert_setting_review_packet` (50/50): Review CGM alert settings with device/source scope, urgent-alert caveat, authorized recipient, and receipt.
- `cgm.data_upload_review_packet` (49/50): Validate CGM data-upload packets with source scope, date range, privacy boundary, reviewer, and receipt.
- `cgm.sensor_supply_reorder_packet` (48/50): Prepare CGM sensor reorder packets with device/supply scope, payer caveat, prescription status, and receipt.
- `insulinpump.infusion_set_change_packet` (49/50): Coordinate infusion-set changes with pump/source scope, site-change caveat, care-team review, and receipt.
- `insulinpump.automated_insulin_delivery_handoff_packet` (50/50): Prepare automated-insulin-delivery handoffs with pump/CGM/source scope, algorithm caveat, clinician reviewer, and receipt.
- `diabetesdispensing.insulin_cold_chain_storage_packet` (49/50): Check insulin storage and cold-chain packets with product/source scope, temperature caveat, quarantine owner, and receipt.
- `diabetesdispensing.test_strip_lancet_supply_packet` (48/50): Prepare test-strip and lancet supply packets with monitoring/source scope, payer caveat, quantity limit, and receipt.
- `diabetesdispensing.glucagon_dispense_education_packet` (48/50): Track glucagon dispensing and education with product/source scope, caregiver education boundary, and receipt.
- `diabetesbenefits.cgm_dme_benefit_packet` (50/50): Prepare CGM DME benefit packets with eligibility/source scope, prescription caveat, supplier assignment, and receipt.
- `diabetesbenefits.dsmes_referral_benefit_packet` (49/50): Prepare DSMES referral benefit packets with diagnosis/source scope, provider order caveat, hours/coverage boundary, and receipt.
- `diabetesauth.glp1_prior_authorization_packet` (49/50): Prepare GLP-1 prior-authorization packets with drug/source scope, indication evidence, payer caveat, and receipt.
- `diabetesadverseevent.diabetes_drug_device_event_packet` (50/50): Route diabetes drug/device events with product/source scope, glucose-severity caveat, FDA reporting context, and review receipt.
- `diabetesrecall.diabetes_drug_device_recall_notice_packet` (50/50): Prepare diabetes drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `cgm.alert_setting_review_packet` - CGM Alert Setting Review Packet
- `diabetesadverseevent.diabetes_drug_device_event_packet` - Diabetes Drug Device Event Packet
- `diabetesbenefits.cgm_dme_benefit_packet` - CGM DME Benefit Packet
- `diabetespharmacy.insulin_titration_handoff_packet` - Insulin Titration Handoff Packet
- `diabetespharmacy.sick_day_medication_handoff_packet` - Sick-Day Diabetes Medication Handoff Packet
- `diabetesrecall.diabetes_drug_device_recall_notice_packet` - Diabetes Drug Device Recall Notice Packet
- `endocrinologypharmacy.diabetes_medication_history_packet` - Diabetes Medication History Packet
- `endocrinologypharmacy.hyperglycemia_ketone_escalation_packet` - Hyperglycemia Ketone Escalation Packet
- `endocrinologypharmacy.hypoglycemia_risk_escalation_packet` - Hypoglycemia Risk Escalation Packet
- `endocrinologypharmacy.insulin_regimen_reconciliation_packet` - Insulin Regimen Reconciliation Packet
- `insulinpump.automated_insulin_delivery_handoff_packet` - Automated Insulin Delivery Handoff Packet
- `cgm.data_upload_review_packet` - CGM Data Upload Review Packet

## Teleon Takeaways

- Diabetes medication workflows need patient, diabetes type, medication,
  glucose event, insulin product, care-team review, and message receipts.
- CGM and insulin pump workflows need device, data range, alert, caregiver,
  prescription, supplier, privacy, and clinician-review receipts.
- Diabetes dispensing workflows need insulin storage, monitoring supply,
  product, education, quantity, payer, and authorized-recipient receipts.
- Diabetes benefits and authorization workflows need payer/source, DME,
  DSMES, drug, indication evidence, supplier, provider order, and financial
  consent receipts.
- Diabetes adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, glucose-severity caveat, authorized recipient,
  opt-out, and clinician/pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIDDK, CDC, MedlinePlus, DailyMed, RxNorm,
  FDA, Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, endocrinology EHR, pharmacy system, CGM platform,
  insulin pump platform, payer portal, authorization platform, device inventory
  system, messaging platform, or production diabetes-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any endocrinology pharmacy, diabetes
  medication, CGM, pump, benefit, authorization, dispensing, adverse-event,
  messaging, recall, or production care integration is configured or healthy.
