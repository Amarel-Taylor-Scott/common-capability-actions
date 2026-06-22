# Behavioral Health Pharmacy, Psychiatric Medications, Substance-Use Treatment Medications, Benefits, Authorization, Dispensing, Adverse-Event, Crisis Messaging, And Recall Worker Actions

Batch 139 completed: `2026-06-10T13:54:40Z`

This slice adds psychiatric medication histories, diagnosis-medication goal
reviews, antidepressant start monitoring, suicidality watch-period routing,
serotonin-syndrome interaction reviews, antipsychotic metabolic monitoring,
antipsychotic dementia-use boundary checks, clozapine ANC monitoring,
clozapine constipation/myocarditis/seizure safety routing, lithium level
monitoring, lithium toxicity escalation, valproate liver/pregnancy-risk
reviews, stimulant blood-pressure and misuse monitoring, benzodiazepine
short-term/taper review, OUD medication histories, buprenorphine follow-up,
methadone coordination, naloxone access education, alcohol-use-disorder
medication review, suicide-risk escalation, crisis-line message boundaries,
mental-health/substance-use coverage review, psychiatric medication prior
authorization, psychiatric drug adverse-event routing, and psychiatric
drug/device recall notices.

## Sources

- NIMH Mental Health Medications: https://www.nimh.nih.gov/health/topics/mental-health-medications
- NIMH Depression: https://www.nimh.nih.gov/health/topics/depression
- NIMH Suicide Prevention: https://www.nimh.nih.gov/health/topics/suicide-prevention
- MedlinePlus Mental Health: https://medlineplus.gov/mentalhealth.html
- MedlinePlus Substance Use Disorder: https://medlineplus.gov/substanceusedisorder.html
- MedlinePlus Clozapine: https://medlineplus.gov/druginfo/meds/a691001.html
- MedlinePlus Lithium: https://medlineplus.gov/druginfo/meds/a681039.html
- MedlinePlus Buprenorphine: https://medlineplus.gov/druginfo/meds/a605002.html
- MedlinePlus Methadone: https://medlineplus.gov/druginfo/meds/a682134.html
- MedlinePlus Naltrexone: https://medlineplus.gov/druginfo/meds/a685041.html
- SAMHSA Treatment Options For Substance Use Disorders: https://www.samhsa.gov/substance-use/treatment/options
- SAMHSA 988 Suicide And Crisis Lifeline: https://www.samhsa.gov/mental-health/988
- SAMHSA National Guidelines For Behavioral Health Crisis Care: https://www.samhsa.gov/mental-health/national-guidelines-crisis-care
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- DEA Controlled Substances: https://www.dea.gov/drug-information/csa
- HHS HIPAA Behavioral Health: https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html
- HHS Mental Health And Substance Use Insurance Help: https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html
- Medicare Outpatient Mental Health Coverage: https://www.medicare.gov/coverage/mental-health-care-outpatient
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `behavioralhealthpharmacy.psychiatric_medication_history_packet` (50/50): Prepare psychiatric medication histories with diagnosis/source scope, current and prior medication caveats, behavioral-health privacy boundary, and pharmacist review receipt.
- `behavioralhealthpharmacy.diagnosis_medication_goal_review_packet` (49/50): Route diagnosis-medication goal reviews with patient goal/source scope, treatment-response caveat, clinician/pharmacist review, and receipt.
- `psychiatricpharmacy.antidepressant_start_monitoring_packet` (50/50): Track antidepressant starts with medication/source scope, expected-onset caveat, side-effect watch, follow-up owner, and receipt.
- `antidepressant.suicidality_watch_period_packet` (50/50): Prepare antidepressant suicidality watch-period packets with symptom/source scope, urgent boundary, crisis resources, clinician review, and receipt.
- `antidepressant.serotonin_syndrome_interaction_packet` (50/50): Review serotonin-syndrome interaction packets with product/source scope, symptom caveat, interacting medication list, clinician/pharmacist review, and receipt.
- `antipsychotic.metabolic_monitoring_packet` (49/50): Coordinate antipsychotic metabolic-monitoring packets with product/source scope, lab/vital sign due dates, care-team owner, and receipt.
- `antipsychotic.dementia_use_boundary_packet` (49/50): Route antipsychotic dementia-use boundary packets with indication/source scope, warning caveat, prescriber review, and receipt.
- `clozapine.anc_monitoring_packet` (50/50): Track clozapine ANC monitoring with product/source scope, lab evidence, dispensing boundary, clinician/pharmacist review, and receipt.
- `clozapine.constipation_myocarditis_seizure_safety_packet` (50/50): Route clozapine constipation, myocarditis, or seizure-safety packets with symptom/source scope, urgent boundary, clinician review, and receipt.
- `moodstabilizer.lithium_level_monitoring_packet` (50/50): Coordinate lithium level-monitoring packets with product/source scope, lab timing, renal/thyroid caveat, prescriber/pharmacist owner, and receipt.
- `moodstabilizer.lithium_toxicity_escalation_packet` (50/50): Escalate lithium-toxicity concerns with symptom/source scope, level evidence if available, urgent boundary, clinician review, and receipt.
- `moodstabilizer.valproate_liver_pregnancy_risk_packet` (49/50): Review valproate liver and pregnancy-risk packets with product/source scope, lab or pregnancy caveat, prescriber review, and receipt.
- `adhdpharmacy.stimulant_bp_misuse_monitoring_packet` (49/50): Coordinate stimulant monitoring with product/source scope, blood-pressure or misuse-risk caveat, controlled-substance boundary, and receipt.
- `psychiatricpharmacy.benzodiazepine_short_term_taper_packet` (49/50): Route benzodiazepine short-term or taper packets with product/source scope, withdrawal/fall-risk caveat, controlled-substance boundary, and prescriber review receipt.
- `substanceusepharmacy.oud_medication_history_packet` (50/50): Prepare opioid-use-disorder medication histories with treatment/source scope, current medication status, privacy boundary, and pharmacist review receipt.
- `oudpharmacy.buprenorphine_followup_packet` (50/50): Coordinate buprenorphine follow-up with product/source scope, adherence and withdrawal caveats, controlled-substance boundary, prescriber/pharmacist owner, and receipt.
- `oudpharmacy.methadone_coordination_packet` (49/50): Coordinate methadone medication packets with treatment/source scope, program handoff caveat, interaction/sedation boundary, and receipt.
- `sudmedication.naloxone_access_education_packet` (50/50): Prepare naloxone access education with product/source scope, emergency-use caveat, authorized recipient, message boundary, and receipt.
- `sudmedication.alcohol_use_disorder_medication_packet` (49/50): Prepare alcohol-use-disorder medication packets with product/source scope, contraindication caveat, adherence plan, clinician/pharmacist review, and receipt.
- `crisismessaging.suicide_risk_escalation_packet` (50/50): Escalate suicide-risk messages with risk/source scope, emergency boundary, crisis-resource handoff, authorized recipient, and human-review receipt.
- `crisismessaging.crisis_line_message_boundary_packet` (50/50): Prepare crisis-line message-boundary packets with source scope, non-emergency caveat, authorized recipient, opt-out, escalation boundary, and receipt.
- `behavioralhealthbenefits.mental_health_substance_use_coverage_packet` (49/50): Prepare mental-health and substance-use coverage packets with benefit/source scope, parity caveat, service/medication scope, and receipt.
- `behavioralhealthauth.psychiatric_medication_prior_authorization_packet` (49/50): Prepare psychiatric-medication prior authorizations with medication/source scope, diagnosis and prior-therapy evidence, privacy boundary, and receipt.
- `behavioralhealthadverseevent.psychiatric_drug_event_packet` (50/50): Route psychiatric-drug adverse-event packets with product/source scope, symptom severity, behavioral-health privacy boundary, FDA context, and review receipt.
- `behavioralhealthrecall.psychiatric_drug_device_recall_notice_packet` (50/50): Prepare psychiatric drug/device recall notices with product or device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `antidepressant.serotonin_syndrome_interaction_packet` - Serotonin Syndrome Interaction Packet
- `antidepressant.suicidality_watch_period_packet` - Antidepressant Suicidality Watch Period Packet
- `behavioralhealthadverseevent.psychiatric_drug_event_packet` - Psychiatric Drug Event Packet
- `behavioralhealthpharmacy.psychiatric_medication_history_packet` - Psychiatric Medication History Packet
- `behavioralhealthrecall.psychiatric_drug_device_recall_notice_packet` - Psychiatric Drug Device Recall Notice Packet
- `clozapine.anc_monitoring_packet` - Clozapine ANC Monitoring Packet
- `clozapine.constipation_myocarditis_seizure_safety_packet` - Clozapine Constipation Myocarditis Seizure Safety Packet
- `crisismessaging.crisis_line_message_boundary_packet` - Crisis Line Message Boundary Packet
- `crisismessaging.suicide_risk_escalation_packet` - Suicide Risk Escalation Packet
- `moodstabilizer.lithium_level_monitoring_packet` - Lithium Level Monitoring Packet
- `moodstabilizer.lithium_toxicity_escalation_packet` - Lithium Toxicity Escalation Packet
- `oudpharmacy.buprenorphine_followup_packet` - Buprenorphine Follow-Up Packet

## Teleon Takeaways

- Behavioral-health pharmacy workflows need diagnosis, medication history,
  treatment goal, privacy, controlled-substance, lab, symptom, and
  clinician/pharmacist-review receipts.
- Psychiatric medication safety workflows need antidepressant watch periods,
  suicidality boundaries, serotonin interaction, metabolic monitoring,
  clozapine ANC and serious-symptom routing, lithium levels/toxicity, valproate
  risk, stimulant monitoring, and benzodiazepine taper receipts.
- Substance-use medication workflows need OUD/AUD treatment, buprenorphine,
  methadone, naloxone, naltrexone, controlled-substance, program handoff,
  caregiver-recipient, and pharmacist/prescriber-review receipts.
- Crisis, benefit, authorization, adverse-event, and recall workflows need
  emergency boundaries, 988/crisis-resource handoff, authorized recipients,
  opt-out, parity/coverage, evidence, FDA product/device context,
  affected-patient matching, and human-review receipts.

## Honest Gaps

- No package was installed and no NIMH, MedlinePlus, SAMHSA, FDA, DEA, HHS,
  Medicare, DailyMed, RxNorm, HealthCare.gov, CMS, Twilio, cloud resource,
  paid API, secret, browser, container, behavioral-health EHR, pharmacy system,
  crisis-line platform, payer portal, authorization platform, messaging
  platform, controlled-substance system, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any behavioral health pharmacy,
  psychiatric medication, substance-use treatment medication, benefit,
  authorization, dispensing, adverse-event, crisis messaging, recall, or
  production care integration is configured or healthy.
