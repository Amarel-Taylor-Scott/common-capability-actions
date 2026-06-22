# Geriatric Pharmacy, Polypharmacy, Deprescribing, Fall-Risk, Benefits, Authorization, Dispensing, Adverse-Event, Caregiver Messaging, And Recall Worker Actions

Batch 137 completed: `2026-06-10T13:33:25Z`

This slice adds geriatric comprehensive medication reviews, goal-of-care
medication packets, high-risk medication reviews, duplicate therapy
reconciliation, prescribing cascade detection, medication burden scoring,
benzodiazepine taper reviews, anticholinergic burden review, long-term PPI
review, hypoglycemia risk review, medication-linked fall review, orthostatic
hypotension review, post-fall handoffs, large-print labels, blister-pack
med-sync, renal dose adjustments, authorized caregiver contact, medication
schedule messaging, dementia adherence handoffs, Part D MTM benefits, home
health medication support, high-risk medication authorizations, home
infusion/DME drug supply authorizations, older-adult adverse events, and
older-adult drug/device recall notices.

## Sources

- NIA Taking Medicines Safely As You Age: https://www.nia.nih.gov/health/medicines-and-medication-management/taking-medicines-safely-you-age
- MedlinePlus Older Adult Health: https://medlineplus.gov/olderadulthealth.html
- MedlinePlus Falls: https://medlineplus.gov/falls.html
- CDC STEADI: https://www.cdc.gov/steadi/
- CDC Older Adult Fall Prevention: https://www.cdc.gov/falls/
- ACL National Family Caregiver Support Program: https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicare Chronic Care Management: https://www.medicare.gov/coverage/chronic-care-management-services
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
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

- `geriatricpharmacy.comprehensive_medication_review_packet` (50/50): Prepare geriatric comprehensive medication reviews with active list/source scope, patient goals, caregiver authority, pharmacist review, and receipt.
- `geriatricpharmacy.caregiver_goal_of_care_medication_packet` (49/50): Route goal-of-care medication packets with caregiver/source scope, consent caveat, care-team review, and receipt.
- `geriatricpharmacy.high_risk_medication_review_packet` (50/50): Review high-risk geriatric medicines with drug/source scope, age/fall/cognition caveat, pharmacist review, and receipt.
- `polypharmacy.duplicate_therapy_reconciliation_packet` (49/50): Reconcile duplicate therapies with RxNorm/source scope, therapeutic-class caveat, pharmacist review, and receipt.
- `polypharmacy.prescribing_cascade_detection_packet` (49/50): Detect possible prescribing cascades with symptom/source scope, medication-start caveat, clinician review, and receipt.
- `polypharmacy.medication_burden_score_packet` (48/50): Prepare medication-burden score packets with active list/source scope, limitations caveat, pharmacist review, and receipt.
- `deprescribing.benzodiazepine_taper_review_packet` (50/50): Route benzodiazepine taper reviews with drug/source scope, withdrawal and fall-risk caveats, prescriber review, and receipt.
- `deprescribing.anticholinergic_burden_review_packet` (49/50): Review anticholinergic burden with medication/source scope, cognition/fall caveat, pharmacist review, and receipt.
- `deprescribing.ppi_long_term_review_packet` (48/50): Review long-term PPI therapy with indication/source scope, rebound and risk caveats, clinician review, and receipt.
- `deprescribing.diabetes_hypoglycemia_risk_review_packet` (49/50): Review older-adult diabetes therapy with hypoglycemia/source scope, fall-risk caveat, clinician review, and receipt.
- `fallrisk.medications_linked_to_falls_review_packet` (50/50): Review medications linked to falls with fall/source scope, timing caveat, pharmacist review, and receipt.
- `fallrisk.orthostatic_hypotension_medication_packet` (49/50): Review orthostatic hypotension medication risks with vital/source scope, dizziness caveat, clinician review, and receipt.
- `fallrisk.post_fall_medication_handoff_packet` (50/50): Prepare post-fall medication handoffs with fall/source scope, urgent boundary, care-team recipient, and receipt.
- `geriatricdispensing.large_print_label_packet` (48/50): Prepare large-print label requests with medication/source scope, accessibility caveat, pharmacy owner, and receipt.
- `geriatricdispensing.blister_pack_med_sync_packet` (49/50): Coordinate blister-pack med-sync with active list/source scope, schedule caveat, consent, pharmacy owner, and receipt.
- `geriatricdispensing.renal_dose_adjustment_packet` (50/50): Review renal dose adjustments with lab/source scope, age and medication caveat, pharmacist review, and receipt.
- `geriatriccaregivermessaging.authorized_caregiver_contact_packet` (50/50): Validate authorized caregiver contact with consent/source scope, no-sensitive-content message rule, opt-out, and receipt.
- `geriatriccaregivermessaging.medication_schedule_message_packet` (48/50): Prepare medication-schedule messages with authorized recipient, no-sensitive-content boundary, adherence caveat, and receipt.
- `dementia.medication_adherence_caregiver_handoff_packet` (49/50): Route dementia-context adherence handoffs with caregiver/source scope, capacity caveat, care-team review, and receipt.
- `geriatricbenefits.part_d_mtm_benefit_packet` (49/50): Prepare Part D medication therapy management benefit packets with plan/source scope, cost caveat, consent, and receipt.
- `geriatricbenefits.home_health_medication_support_packet` (48/50): Prepare home-health medication support benefit packets with service/source scope, payer caveat, care-plan owner, and receipt.
- `geriatricauth.high_risk_medication_prior_authorization_packet` (48/50): Prepare high-risk medication authorizations with drug/source scope, geriatric risk evidence, payer caveat, and receipt.
- `geriatricauth.home_infusion_dme_drug_supply_packet` (48/50): Prepare home infusion/DME drug supply authorizations with service/source scope, device and payer caveat, and receipt.
- `geriatricadverseevent.older_adult_drug_event_packet` (50/50): Route older-adult drug adverse events with product/source scope, fall/cognition severity caveat, FDA context, and receipt.
- `geriatricrecall.older_adult_drug_device_recall_notice_packet` (50/50): Prepare older-adult drug/device recall notices with product/device source scope, affected patient match, caregiver message, opt-out, and receipt.

## Highest-Fit Candidates

- `deprescribing.benzodiazepine_taper_review_packet` - Benzodiazepine Taper Review Packet
- `fallrisk.medications_linked_to_falls_review_packet` - Medications Linked To Falls Review Packet
- `fallrisk.post_fall_medication_handoff_packet` - Post-Fall Medication Handoff Packet
- `geriatricadverseevent.older_adult_drug_event_packet` - Older Adult Drug Event Packet
- `geriatriccaregivermessaging.authorized_caregiver_contact_packet` - Authorized Geriatric Caregiver Contact Packet
- `geriatricdispensing.renal_dose_adjustment_packet` - Geriatric Renal Dose Adjustment Packet
- `geriatricpharmacy.comprehensive_medication_review_packet` - Geriatric Comprehensive Medication Review Packet
- `geriatricpharmacy.high_risk_medication_review_packet` - Geriatric High Risk Medication Review Packet
- `geriatricrecall.older_adult_drug_device_recall_notice_packet` - Older Adult Drug Device Recall Notice Packet
- `dementia.medication_adherence_caregiver_handoff_packet` - Dementia Medication Adherence Caregiver Handoff Packet
- `deprescribing.anticholinergic_burden_review_packet` - Anticholinergic Burden Review Packet
- `deprescribing.diabetes_hypoglycemia_risk_review_packet` - Diabetes Hypoglycemia Risk Review Packet

## Teleon Takeaways

- Geriatric medication workflows need active-list, age, lab, symptom, timeline,
  risk, goal-of-care, caregiver authority, and pharmacist/care-team review
  receipts.
- Polypharmacy and deprescribing workflows need source, drug/class, indication,
  duplicate therapy, withdrawal, fall/cognition, and prescriber-review receipts.
- Fall-risk workflows need fall event, timing, vitals, orthostasis,
  hypoglycemia, urgency, recipient, and post-fall handoff receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need plan/source, payer, product/device, severity, affected-patient
  match, caregiver authority, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no NIA, MedlinePlus, CDC, ACL, Medicare,
  DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, geriatric EHR, pharmacy system, caregiver
  portal, payer portal, authorization platform, home-health system, inventory
  system, messaging platform, or production care system was executed or called
  by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any geriatric pharmacy, polypharmacy,
  deprescribing, fall-risk, benefit, authorization, dispensing, adverse-event,
  caregiver messaging, recall, or production care integration is configured or
  healthy.
