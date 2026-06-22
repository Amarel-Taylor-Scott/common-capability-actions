# Transplant Pharmacy, Immunosuppressants, Specialty Benefits, Authorization, Dispensing, Adverse-Event, Infection-Risk, And Recall Worker Actions

Batch 134 completed: `2026-06-10T13:11:49Z`

This slice adds transplant immunosuppressant histories, transplant-team
medication handoffs, tacrolimus trough follow-up, tacrolimus and cyclosporine
formulation-switch guardrails, tacrolimus interaction and nephrotoxicity
monitoring, cyclosporine monitoring, mycophenolate pregnancy-risk and
CBC/infection monitoring, sirolimus and everolimus monitoring, infection
symptom escalation, live-vaccine review, skin-cancer/sun-safety counseling,
immunosuppressant refill continuity, specialty delivery, medication education,
immunosuppressive drug and kidney-transplant benefits, tacrolimus and
mycophenolate authorizations, immunosuppressant adverse events, opportunistic
infection handoffs, and immunosuppressant drug/device recall notices.

## Sources

- NIDDK Kidney Transplant: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant
- Medicare Kidney Transplants: https://www.medicare.gov/coverage/kidney-transplants
- OrganDonor.gov Transplant Process: https://www.organdonor.gov/learn/process/transplant-process
- OPTN: https://optn.transplant.hrsa.gov/
- MedlinePlus Kidney Transplant: https://medlineplus.gov/kidneytransplantation.html
- MedlinePlus Tacrolimus: https://medlineplus.gov/druginfo/meds/a601117.html
- MedlinePlus Cyclosporine: https://medlineplus.gov/druginfo/meds/a601207.html
- MedlinePlus Mycophenolate: https://medlineplus.gov/druginfo/meds/a601081.html
- MedlinePlus Sirolimus: https://medlineplus.gov/druginfo/meds/a602026.html
- MedlinePlus Everolimus: https://medlineplus.gov/druginfo/meds/a609032.html
- MedlinePlus Prednisone: https://medlineplus.gov/druginfo/meds/a601102.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `transplantpharmacy.immunosuppressant_medication_history_packet` (50/50): Prepare transplant immunosuppressant histories with organ/source scope, regimen caveat, transplant-team review, and receipt.
- `transplantpharmacy.transplant_team_medication_handoff_packet` (50/50): Prepare transplant medication handoffs with transplant/source scope, organ and center caveat, authorized recipient, and receipt.
- `tacrolimus.trough_level_followup_packet` (50/50): Route tacrolimus trough follow-up with medication/source scope, lab timing caveat, transplant-team review, and receipt.
- `tacrolimus.formulation_switch_guardrail_packet` (50/50): Guard tacrolimus formulation switches with product/source scope, substitution caveat, prescriber review, and receipt.
- `tacrolimus.grapefruit_interaction_review_packet` (49/50): Route tacrolimus interaction counseling with drug/source scope, grapefruit caveat, authorized message, and receipt.
- `tacrolimus.nephrotoxicity_monitoring_packet` (50/50): Review tacrolimus kidney-toxicity monitoring with drug/source scope, renal-lab caveat, clinician review, and receipt.
- `cyclosporine.formulation_switch_guardrail_packet` (50/50): Guard cyclosporine formulation switches with product/source scope, substitution caveat, prescriber review, and receipt.
- `cyclosporine.blood_pressure_kidney_monitoring_packet` (49/50): Review cyclosporine blood-pressure and kidney-monitoring packets with drug/source scope, clinician review, and receipt.
- `mycophenolate.pregnancy_risk_counseling_packet` (50/50): Route mycophenolate pregnancy-risk counseling with drug/source scope, reproductive-risk caveat, reviewer, and receipt.
- `mycophenolate.cbc_infection_monitoring_packet` (49/50): Review mycophenolate CBC and infection-monitoring packets with drug/source scope, lab caveat, and receipt.
- `sirolimus.wound_healing_lipid_monitoring_packet` (49/50): Review sirolimus wound-healing and lipid-monitoring packets with drug/source scope, clinician review, and receipt.
- `everolimus.immunosuppressant_monitoring_packet` (48/50): Review everolimus monitoring packets with drug/source scope, infection and lab caveat, clinician review, and receipt.
- `immunosuppression.infection_symptom_escalation_packet` (50/50): Escalate infection symptoms for transplant patients with symptom/source scope, urgent boundary, transplant-team recipient, and receipt.
- `immunosuppression.live_vaccine_review_packet` (49/50): Review live-vaccine questions with immunosuppressant/source scope, transplant-team caveat, pharmacist review, and receipt.
- `immunosuppression.skin_cancer_sun_safety_packet` (48/50): Route skin-cancer and sun-safety counseling with immunosuppressant/source scope, education boundary, and receipt.
- `transplantdispensing.immunosuppressant_refill_continuity_packet` (50/50): Coordinate immunosuppressant refill continuity with transplant/source scope, missed-dose caveat, pharmacy owner, and receipt.
- `transplantdispensing.specialty_delivery_coordination_packet` (49/50): Coordinate transplant specialty delivery with medication/source scope, authorized recipient, no-sensitive-content message, and receipt.
- `transplantdispensing.medication_therapy_education_packet` (49/50): Track transplant medication education with regimen/source scope, warning education, pharmacist review, and receipt.
- `transplantbenefits.immunosuppressive_drug_coverage_packet` (50/50): Prepare immunosuppressive drug coverage packets with transplant/source scope, payer caveat, coverage status, and receipt.
- `transplantbenefits.kidney_transplant_service_benefit_packet` (48/50): Prepare kidney-transplant service benefit packets with transplant/source scope, service caveat, payer status, and receipt.
- `transplantauth.tacrolimus_prior_authorization_packet` (49/50): Prepare tacrolimus authorizations with transplant/source scope, formulation and prior therapy evidence, payer caveat, and receipt.
- `transplantauth.mycophenolate_prior_authorization_packet` (49/50): Prepare mycophenolate authorizations with transplant/source scope, pregnancy-risk evidence caveat, payer status, and receipt.
- `transplantadverseevent.immunosuppressant_adverse_event_packet` (50/50): Route immunosuppressant adverse events with product/source scope, severity caveat, FDA context, and receipt.
- `transplantinfection.opportunistic_infection_handoff_packet` (50/50): Prepare opportunistic-infection handoffs with immunosuppressant/source scope, symptom severity, transplant-team recipient, and receipt.
- `transplantrecall.immunosuppressant_drug_device_recall_notice_packet` (50/50): Prepare immunosuppressant drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `cyclosporine.formulation_switch_guardrail_packet` - Cyclosporine Formulation Switch Guardrail Packet
- `immunosuppression.infection_symptom_escalation_packet` - Immunosuppression Infection Symptom Escalation Packet
- `mycophenolate.pregnancy_risk_counseling_packet` - Mycophenolate Pregnancy Risk Counseling Packet
- `tacrolimus.formulation_switch_guardrail_packet` - Tacrolimus Formulation Switch Guardrail Packet
- `tacrolimus.nephrotoxicity_monitoring_packet` - Tacrolimus Nephrotoxicity Monitoring Packet
- `tacrolimus.trough_level_followup_packet` - Tacrolimus Trough Level Follow-Up Packet
- `transplantadverseevent.immunosuppressant_adverse_event_packet` - Immunosuppressant Adverse Event Packet
- `transplantbenefits.immunosuppressive_drug_coverage_packet` - Immunosuppressive Drug Coverage Packet
- `transplantdispensing.immunosuppressant_refill_continuity_packet` - Immunosuppressant Refill Continuity Packet
- `transplantinfection.opportunistic_infection_handoff_packet` - Opportunistic Infection Handoff Packet
- `transplantpharmacy.immunosuppressant_medication_history_packet` - Immunosuppressant Medication History Packet
- `transplantpharmacy.transplant_team_medication_handoff_packet` - Transplant Team Medication Handoff Packet

## Teleon Takeaways

- Transplant immunosuppressant workflows need patient, organ, regimen, center,
  product/formulation, lab timing, therapeutic monitoring, reviewer, and
  transplant-team receipts.
- Infection-risk workflows need symptom, immunosuppression, urgency,
  vaccine/live-vaccine boundary, education, authorized recipient, and escalation
  receipts.
- Specialty dispensing workflows need refill continuity, delivery, missed-dose,
  product, owner, authorized recipient, no-sensitive-content message, and
  pharmacist-review receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  transplant scope, product/formulation, prior therapy, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, Medicare, HRSA, OPTN,
  DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, transplant EHR, specialty pharmacy system,
  transplant center system, lab system, payer portal, authorization platform,
  inventory system, messaging platform, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any transplant pharmacy,
  immunosuppressant, specialty dispensing, benefit, authorization, adverse-event,
  infection-risk, messaging, recall, or production care integration is
  configured or healthy.
