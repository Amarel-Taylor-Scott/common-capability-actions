# Palliative Care Pharmacy, Hospice Medications, Symptom Control, Benefits, Authorization, Dispensing, Adverse-Event, Caregiver Messaging, And Recall Worker Actions

Batch 138 completed: `2026-06-10T13:40:16Z`

This slice adds serious-illness medication histories, goals-aligned medication
reviews, advance-care medication handoffs, comfort-kit reconciliation, pain
score reviews, breakthrough pain rescue-dose review, dyspnea handoffs,
nausea/vomiting antiemetic review, constipation bowel regimens,
delirium/agitation review, terminal secretion medication review, opioid
rotation, sedation/respiratory-depression escalation, naloxone caregiver
education, after-hours stat delivery, compounded liquid beyond-use checks,
authorized caregiver contact, symptom escalation messages, hospice medication
coverage, palliative service benefits, non-hospice medication authorizations,
home-infusion symptom medication authorizations, palliative drug adverse
events, recall notices, and end-of-life medication discontinuation.

## Sources

- MedlinePlus Palliative Care: https://medlineplus.gov/palliativecare.html
- MedlinePlus Hospice Care: https://medlineplus.gov/hospicecare.html
- NCI Palliative Care In Cancer: https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet
- NIA Providing Care And Comfort At The End Of Life: https://www.nia.nih.gov/health/end-life/providing-care-and-comfort-end-life
- Medicare Hospice Care: https://www.medicare.gov/coverage/hospice-care
- CMS Hospice: https://www.cms.gov/medicare/coverage/hospice
- MedlinePlus Pain: https://medlineplus.gov/pain.html
- MedlinePlus Constipation: https://medlineplus.gov/constipation.html
- MedlinePlus Nausea And Vomiting: https://medlineplus.gov/nauseaandvomiting.html
- MedlinePlus Delirium: https://medlineplus.gov/delirium.html
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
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

- `palliativepharmacy.serious_illness_medication_history_packet` (50/50): Prepare serious-illness medication histories with diagnosis/source scope, goals-of-care caveat, palliative pharmacist review, and receipt.
- `palliativepharmacy.goals_aligned_medication_review_packet` (50/50): Route goals-aligned medication reviews with patient goals/source scope, benefit-burden caveat, care-team review, and receipt.
- `palliativepharmacy.advance_care_plan_medication_handoff_packet` (49/50): Prepare medication handoffs with advance-care-plan source scope, authorized recipient, care-team review, and receipt.
- `palliativecomfortkit.medication_reconciliation_packet` (50/50): Reconcile palliative comfort-kit medications with product/source scope, indication and access caveats, pharmacist review, and receipt.
- `palliativesymptom.pain_score_medication_review_packet` (50/50): Review pain-score medication packets with symptom/source scope, opioid/nonopioid caveat, pharmacist review, and receipt.
- `palliativesymptom.breakthrough_pain_rescue_dose_review_packet` (50/50): Review breakthrough pain rescue-dose packets with opioid/source scope, sedation and frequency caveats, prescriber review, and receipt.
- `palliativesymptom.dyspnea_medication_handoff_packet` (50/50): Route dyspnea medication handoffs with symptom/source scope, urgent boundary, hospice or palliative-team recipient, and receipt.
- `palliativesymptom.nausea_vomiting_antiemetic_review_packet` (49/50): Review nausea/vomiting antiemetic packets with symptom/source scope, constipation/sedation caveat, pharmacist review, and receipt.
- `palliativesymptom.constipation_bowel_regimen_packet` (50/50): Prepare constipation bowel-regimen packets with symptom/source scope, opioid exposure caveat, pharmacist review, and receipt.
- `palliativesymptom.delirium_agitation_medication_review_packet` (50/50): Review delirium/agitation medication packets with symptom/source scope, reversible-cause caveat, clinician review, and receipt.
- `palliativesymptom.terminal_secretions_medication_review_packet` (48/50): Review terminal-secretion medication packets with end-of-life/source scope, caregiver education caveat, clinician review, and receipt.
- `opioidsafety.renal_hepatic_opioid_rotation_review_packet` (50/50): Review opioid rotation with renal/hepatic source scope, equianalgesic caveat, prescriber/pharmacist review, and receipt.
- `opioidsafety.sedation_respiratory_depression_escalation_packet` (50/50): Escalate sedation or respiratory-depression concerns with opioid/source scope, urgent boundary, clinician/caregiver recipient, and receipt.
- `opioidsafety.naloxone_caregiver_education_packet` (49/50): Prepare naloxone caregiver education with product/source scope, authorized recipient, emergency-use caveat, and receipt.
- `palliativedispensing.after_hours_stat_delivery_packet` (49/50): Coordinate after-hours stat delivery with medication/source scope, hospice benefit caveat, delivery owner, and receipt.
- `palliativedispensing.compounded_liquid_beyond_use_packet` (48/50): Track palliative compounded liquid beyond-use dates with product/source scope, storage caveat, pharmacy owner, and receipt.
- `palliativecaregivermessaging.authorized_caregiver_contact_packet` (50/50): Validate authorized caregiver contact with hospice/palliative source scope, no-sensitive-content rule, opt-out, and receipt.
- `palliativecaregivermessaging.symptom_escalation_message_packet` (50/50): Prepare symptom escalation messages with symptom/source scope, urgency boundary, authorized recipient, opt-out, and receipt.
- `palliativebenefits.hospice_medication_coverage_packet` (50/50): Prepare hospice medication coverage packets with benefit/source scope, relatedness caveat, payer status, and receipt.
- `palliativebenefits.palliative_care_service_benefit_packet` (48/50): Prepare palliative care service benefit packets with service/source scope, payer caveat, care-plan owner, and receipt.
- `palliativeauth.non_hospice_palliative_medication_authorization_packet` (48/50): Prepare non-hospice palliative medication authorizations with indication/source scope, prior therapy and payer evidence, and receipt.
- `palliativeauth.home_infusion_symptom_medication_authorization_packet` (48/50): Prepare home-infusion symptom medication authorizations with service/source scope, device and payer caveat, and receipt.
- `palliativeadverseevent.palliative_drug_event_packet` (50/50): Route palliative drug adverse events with product/source scope, sedation or symptom severity caveat, FDA context, and receipt.
- `palliativerecall.palliative_drug_device_recall_notice_packet` (50/50): Prepare palliative drug/device recall notices with product/device source scope, affected patient match, caregiver message, opt-out, and receipt.
- `endoflife.medication_discontinuation_reconciliation_packet` (49/50): Reconcile end-of-life medication discontinuation with goals/source scope, withdrawal and symptom caveats, care-team review, and receipt.

## Highest-Fit Candidates

- `opioidsafety.renal_hepatic_opioid_rotation_review_packet` - Renal Hepatic Opioid Rotation Review Packet
- `opioidsafety.sedation_respiratory_depression_escalation_packet` - Sedation Respiratory Depression Escalation Packet
- `palliativeadverseevent.palliative_drug_event_packet` - Palliative Drug Event Packet
- `palliativebenefits.hospice_medication_coverage_packet` - Hospice Medication Coverage Packet
- `palliativecaregivermessaging.authorized_caregiver_contact_packet` - Palliative Authorized Caregiver Contact Packet
- `palliativecaregivermessaging.symptom_escalation_message_packet` - Palliative Symptom Escalation Message Packet
- `palliativecomfortkit.medication_reconciliation_packet` - Palliative Comfort Kit Medication Reconciliation Packet
- `palliativepharmacy.goals_aligned_medication_review_packet` - Goals-Aligned Medication Review Packet
- `palliativepharmacy.serious_illness_medication_history_packet` - Serious Illness Medication History Packet
- `palliativerecall.palliative_drug_device_recall_notice_packet` - Palliative Drug Device Recall Notice Packet
- `palliativesymptom.breakthrough_pain_rescue_dose_review_packet` - Breakthrough Pain Rescue Dose Review Packet
- `palliativesymptom.constipation_bowel_regimen_packet` - Constipation Bowel Regimen Packet

## Teleon Takeaways

- Palliative medication workflows need diagnosis, goals of care, symptom,
  product, benefit-burden, caregiver, and care-team/pharmacist review receipts.
- Symptom-control workflows need pain, dyspnea, nausea, constipation, delirium,
  terminal secretions, opioid exposure, urgency, and reviewer receipts.
- Opioid safety workflows need dose, frequency, renal/hepatic context,
  sedation/respiratory risk, naloxone education, caregiver recipient, and
  prescriber/pharmacist review receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need hospice relatedness, service scope, payer, product/device,
  severity, affected-patient match, caregiver authority, opt-out, and
  human-review receipts.

## Honest Gaps

- No package was installed and no MedlinePlus, NCI, NIA, Medicare, CMS, FDA,
  DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, palliative EHR, hospice system, pharmacy system,
  caregiver portal, payer portal, authorization platform, home-infusion system,
  inventory system, messaging platform, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any palliative care pharmacy, hospice
  medication, symptom-control, benefit, authorization, dispensing,
  adverse-event, caregiver messaging, recall, or production care integration is
  configured or healthy.
