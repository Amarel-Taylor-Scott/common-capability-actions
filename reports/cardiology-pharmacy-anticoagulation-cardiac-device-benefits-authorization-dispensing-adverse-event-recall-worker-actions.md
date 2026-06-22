# Cardiology Pharmacy, Anticoagulation Medications, Cardiac Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 124 completed: `2026-06-10T11:52:03Z`

This slice adds cardiac medication history, heart-failure medication
reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke-prevention
support, hypertension therapy follow-up, warfarin INR monitoring, DOAC
adherence, dual antiplatelet therapy, periprocedural anticoagulation handoffs,
bleeding-risk escalation, thromboembolism symptom escalation, pacemaker and ICD
medication handoffs, cardiac stent antiplatelet support, heart-valve
anticoagulation, anticoagulant dispense education, cardiac medication
storage/expiry, home BP monitor medication receipts, anticoagulant bleeding
events, antiarrhythmic adverse events, cardiac device-medication events, cardiac
rehab medication benefits, anticoagulant prior authorization, and cardiac
drug/device recall notices.

## Sources

- NHLBI Atrial Fibrillation: https://www.nhlbi.nih.gov/health/atrial-fibrillation
- NHLBI Heart Failure: https://www.nhlbi.nih.gov/health/heart-failure
- NHLBI Coronary Heart Disease: https://www.nhlbi.nih.gov/health/coronary-heart-disease
- NHLBI High Blood Pressure: https://www.nhlbi.nih.gov/health/high-blood-pressure
- MedlinePlus Stroke: https://medlineplus.gov/stroke.html
- MedlinePlus Warfarin: https://medlineplus.gov/druginfo/meds/a682277.html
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
- Medicare Cardiac Rehabilitation Programs: https://www.medicare.gov/coverage/cardiac-rehabilitation-programs
- Medicare Cardiovascular Disease Screenings: https://www.medicare.gov/coverage/cardiovascular-disease-screenings
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `cardiologypharmacy.cardiac_medication_history_packet` (50/50): Prepare cardiac medication-history packets with active medication scope, condition caveat, cardiology/pharmacist review, and receipt.
- `cardiologypharmacy.heart_failure_medication_reconciliation_packet` (50/50): Reconcile heart-failure medications with active list, symptom/source scope, renal/electrolyte caveat, and receipt.
- `cardiologypharmacy.heart_failure_diuretic_monitoring_packet` (50/50): Route heart-failure diuretic monitoring with weight/symptom source scope, medication caveat, authorized message, and review receipt.
- `cardiologypharmacy.antiarrhythmic_medication_review_packet` (50/50): Review antiarrhythmic medications with rhythm/source scope, adverse-event caveat, cardiology/pharmacist review, and receipt.
- `cardiologypharmacy.atrial_fibrillation_stroke_prevention_packet` (50/50): Prepare AF stroke-prevention medication packets with stroke-risk/source scope, anticoagulation caveat, reviewer, and receipt.
- `cardiologypharmacy.hypertension_therapy_followup_packet` (49/50): Coordinate hypertension therapy follow-up with blood-pressure/source scope, medication caveat, authorized message, and receipt.
- `anticoagulationpharmacy.warfarin_inr_monitoring_packet` (50/50): Track warfarin INR monitoring with lab/source scope, dose caveat, bleeding risk, pharmacist review, and receipt.
- `anticoagulationpharmacy.doac_adherence_packet` (49/50): Route DOAC adherence packets with indication/source scope, missed-dose caveat, authorized message, and pharmacist review receipt.
- `anticoagulationpharmacy.antiplatelet_dual_therapy_packet` (49/50): Prepare dual-antiplatelet therapy packets with stent/ACS source scope, bleeding caveat, cardiology/pharmacist review, and receipt.
- `anticoagulationpharmacy.periprocedural_anticoagulation_handoff_packet` (50/50): Prepare periprocedural anticoagulation handoffs with procedure/source scope, hold/resume caveat, care-team recipient, and receipt.
- `anticoagulationpharmacy.bleeding_risk_escalation_packet` (50/50): Escalate anticoagulant bleeding concerns with symptom/source scope, urgent caveat, clinician contact, and receipt.
- `anticoagulationpharmacy.thromboembolism_symptom_escalation_packet` (50/50): Escalate thromboembolism warning symptoms with stroke/source scope, anticoagulation context, urgent caveat, and receipt.
- `cardiacdevice.pacemaker_medication_handoff_packet` (49/50): Prepare pacemaker medication handoffs with device/source scope, rhythm-medication caveat, authorized recipient, and receipt.
- `cardiacdevice.icd_medication_handoff_packet` (49/50): Prepare ICD medication handoffs with implanted-device/source scope, heart-failure/rhythm caveat, and recipient receipt.
- `cardiacdevice.cardiac_stent_antiplatelet_packet` (50/50): Route cardiac-stent antiplatelet support with stent/source scope, adherence/bleeding caveat, cardiology/pharmacist review, and receipt.
- `cardiacdevice.heart_valve_anticoagulation_packet` (50/50): Prepare heart-valve anticoagulation packets with valve/device source scope, anticoagulation caveat, reviewer, and receipt.
- `cardiacdispensing.anticoagulant_dispense_education_packet` (49/50): Track anticoagulant dispensing with drug/source scope, bleeding education, Medication Guide boundary, and receipt.
- `cardiacdispensing.cardiac_medication_storage_expiry_packet` (48/50): Check cardiac medication storage and expiry with product/source scope, recall caveat, quarantine/restock owner, and receipt.
- `cardiacdispensing.home_bp_monitor_medication_packet` (48/50): Validate home blood-pressure monitor medication receipts with device/source scope, reading context, privacy boundary, and review status.
- `cardiologyadverseevent.anticoagulant_bleeding_event_packet` (50/50): Route anticoagulant bleeding events with drug/source scope, severity caveat, FDA reporting context, and cardiology/pharmacist receipt.
- `cardiologyadverseevent.antiarrhythmic_adverse_event_packet` (50/50): Route antiarrhythmic adverse events with rhythm/drug source scope, severity caveat, FDA reporting context, and review receipt.
- `cardiologyadverseevent.cardiac_device_medication_event_packet` (49/50): Route cardiac device plus medication events with device/drug source scope, severity caveat, cardiology review, and receipt.
- `cardiologybenefits.cardiac_rehab_medication_benefit_packet` (48/50): Prepare cardiac rehab medication benefit packets with service/source scope, eligibility caveat, medication support context, and receipt.
- `cardiologyauth.anticoagulant_prior_authorization_packet` (49/50): Prepare anticoagulant prior-authorizations with drug/source scope, indication evidence, payer caveat, and receipt.
- `cardiologyrecall.cardiac_drug_device_recall_notice_packet` (50/50): Prepare cardiac drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and review receipt.

## Highest-Fit Candidates

- `anticoagulationpharmacy.bleeding_risk_escalation_packet` - Bleeding Risk Escalation Packet
- `anticoagulationpharmacy.periprocedural_anticoagulation_handoff_packet` - Periprocedural Anticoagulation Handoff Packet
- `anticoagulationpharmacy.thromboembolism_symptom_escalation_packet` - Thromboembolism Symptom Escalation Packet
- `anticoagulationpharmacy.warfarin_inr_monitoring_packet` - Warfarin INR Monitoring Packet
- `cardiacdevice.cardiac_stent_antiplatelet_packet` - Cardiac Stent Antiplatelet Packet
- `cardiacdevice.heart_valve_anticoagulation_packet` - Heart Valve Anticoagulation Packet
- `cardiologyadverseevent.antiarrhythmic_adverse_event_packet` - Antiarrhythmic Adverse Event Packet
- `cardiologyadverseevent.anticoagulant_bleeding_event_packet` - Anticoagulant Bleeding Event Packet
- `cardiologypharmacy.antiarrhythmic_medication_review_packet` - Antiarrhythmic Medication Review Packet
- `cardiologypharmacy.atrial_fibrillation_stroke_prevention_packet` - Atrial Fibrillation Stroke Prevention Packet
- `cardiologypharmacy.cardiac_medication_history_packet` - Cardiac Medication History Packet
- `cardiologypharmacy.heart_failure_diuretic_monitoring_packet` - Heart Failure Diuretic Monitoring Packet

## Teleon Takeaways

- Cardiology pharmacy workflows need cardiac condition, medication, lab,
  symptom, stroke-risk, blood-pressure, and cardiology/pharmacist review
  receipts.
- Anticoagulation workflows need indication, INR/lab, procedure, missed-dose,
  bleeding, thromboembolism, urgent escalation, and message receipts.
- Cardiac device workflows need pacemaker, ICD, stent, valve, home-use monitor,
  device/source, antithrombotic, and care-team handoff receipts.
- Cardiology adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Cardiology benefit and authorization workflows need payer/source, service,
  medication/device, clinical evidence, financial-consent, and authorization
  receipts.

## Honest Gaps

- No package was installed and no NHLBI, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, cardiology EHR, anticoagulation clinic system, cardiac
  device system, pharmacy system, payer portal, authorization platform, device
  inventory system, monitoring platform, messaging platform, or production
  cardiology/pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any cardiology pharmacy, anticoagulation,
  cardiac device, authorization, dispensing, adverse-event, messaging, recall,
  or production care integration is configured or healthy.
