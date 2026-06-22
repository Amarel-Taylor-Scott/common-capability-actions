# Rheumatology Pharmacy, Autoimmune Medications, Infusion And Injection Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 129 completed: `2026-06-10T12:30:02Z`

This slice adds RA medication history, autoimmune medication reconciliation,
DMARD lab monitoring, methotrexate weekly-dose safety, hydroxychloroquine eye
monitoring, lupus flare handoffs, biologic infection-risk screens, vaccine and
immunosuppression handoffs, RA treat-to-target follow-up, psoriatic arthritis
biologic adherence, ankylosing spondylitis biologic handoffs, infliximab
infusion handoffs, infusion reaction escalation, adalimumab injection training,
etanercept storage, DMARD dispensing education, biologic cold-chain checks,
infliximab infusion benefits, biologic injection benefits, methotrexate,
biologic and site-of-care authorizations, DMARD/biologic adverse events,
hydroxychloroquine vision events, and autoimmune drug/device recall notices.

## Sources

- NIAMS Rheumatoid Arthritis: https://www.niams.nih.gov/health-topics/rheumatoid-arthritis
- NIAMS Lupus: https://www.niams.nih.gov/health-topics/lupus
- NIAMS Psoriatic Arthritis: https://www.niams.nih.gov/health-topics/psoriatic-arthritis
- NIAMS Ankylosing Spondylitis: https://www.niams.nih.gov/health-topics/ankylosing-spondylitis
- MedlinePlus Rheumatoid Arthritis: https://medlineplus.gov/rheumatoidarthritis.html
- MedlinePlus Lupus: https://medlineplus.gov/lupus.html
- MedlinePlus Psoriatic Arthritis: https://medlineplus.gov/psoriaticarthritis.html
- MedlinePlus Ankylosing Spondylitis: https://medlineplus.gov/ankylosingspondylitis.html
- MedlinePlus Methotrexate: https://medlineplus.gov/druginfo/meds/a682019.html
- MedlinePlus Hydroxychloroquine: https://medlineplus.gov/druginfo/meds/a601240.html
- MedlinePlus Adalimumab Injection: https://medlineplus.gov/druginfo/meds/a603010.html
- MedlinePlus Etanercept Injection: https://medlineplus.gov/druginfo/meds/a602013.html
- MedlinePlus Infliximab Injection: https://medlineplus.gov/druginfo/meds/a604023.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `rheumatologypharmacy.rheumatoid_arthritis_medication_history_packet` (50/50): Prepare RA medication-history packets with DMARD/biologic scope, flare caveat, rheumatology/pharmacist review, and receipt.
- `rheumatologypharmacy.autoimmune_medication_reconciliation_packet` (50/50): Reconcile autoimmune medications with diagnosis/source scope, immunosuppression caveat, monitoring context, and receipt.
- `rheumatologypharmacy.dmard_laboratory_monitoring_packet` (50/50): Track DMARD lab monitoring with drug/source scope, liver/blood-count caveat, due-date context, and pharmacist review receipt.
- `autoimmunepharmacy.methotrexate_weekly_dose_safety_packet` (50/50): Route methotrexate weekly-dose safety packets with dose/source scope, daily-dose hazard caveat, authorized message, and receipt.
- `autoimmunepharmacy.hydroxychloroquine_eye_monitoring_packet` (49/50): Track hydroxychloroquine eye-monitoring packets with drug/source scope, retinal-risk caveat, specialist handoff, and receipt.
- `autoimmunepharmacy.lupus_flare_medication_handoff_packet` (50/50): Prepare lupus flare medication handoffs with symptom/source scope, organ-involvement caveat, urgent boundary, and receipt.
- `autoimmunepharmacy.biologic_infection_risk_screen_packet` (50/50): Screen biologic infection risk with drug/source scope, immunosuppression caveat, vaccination/TB context, and review receipt.
- `autoimmunepharmacy.vaccine_immunosuppression_handoff_packet` (49/50): Prepare vaccine/immunosuppression handoffs with medication/source scope, live-vaccine caveat, clinician recipient, and receipt.
- `rheumatoidpharmacy.ra_treat_to_target_followup_packet` (49/50): Coordinate RA treat-to-target follow-up with disease-activity/source scope, medication caveat, care-team recipient, and receipt.
- `psoriaticpharmacy.psoriatic_arthritis_biologic_adherence_packet` (49/50): Route psoriatic arthritis biologic adherence with product/source scope, injection schedule caveat, authorized message, and receipt.
- `spondyloarthritispharmacy.ankylosing_spondylitis_biologic_handoff_packet` (49/50): Prepare ankylosing spondylitis biologic handoffs with disease/source scope, injection caveat, care-team recipient, and receipt.
- `rheumatologyinfusion.infliximab_infusion_handoff_packet` (50/50): Prepare infliximab infusion handoffs with drug/source scope, infusion schedule caveat, site-of-care recipient, and receipt.
- `rheumatologyinfusion.infusion_reaction_escalation_packet` (50/50): Escalate rheumatology infusion reactions with symptom/source scope, severity caveat, authorized recipient, and receipt.
- `rheumatologyinjection.adalimumab_injection_training_packet` (49/50): Coordinate adalimumab injection training with product/source scope, injection-site caveat, caregiver boundary, and receipt.
- `rheumatologyinjection.etanercept_injection_storage_packet` (48/50): Check etanercept injection storage with product/source scope, cold-chain caveat, quarantine owner, and receipt.
- `rheumatologydispensing.dmard_dispense_education_packet` (49/50): Track DMARD dispensing with product/source scope, monitoring education, Medication Guide boundary, and receipt.
- `rheumatologydispensing.biologic_cold_chain_packet` (49/50): Check rheumatology biologic cold-chain packets with product/source scope, temperature caveat, delivery status, and receipt.
- `rheumatologybenefits.infliximab_infusion_benefit_packet` (49/50): Prepare infliximab infusion benefit packets with drug/source scope, site-of-care caveat, payer status, and receipt.
- `rheumatologybenefits.biologic_injection_benefit_packet` (49/50): Prepare biologic injection benefit packets with product/source scope, pharmacy-versus-medical benefit caveat, payer status, and receipt.
- `rheumatologyauth.methotrexate_prior_authorization_packet` (48/50): Prepare methotrexate prior-authorizations with diagnosis/source scope, monitoring evidence, payer caveat, and receipt.
- `rheumatologyauth.biologic_prior_authorization_packet` (50/50): Prepare rheumatology biologic prior authorizations with disease/source scope, prior DMARD evidence, payer caveat, and receipt.
- `rheumatologyauth.infusion_site_of_care_authorization_packet` (49/50): Prepare infusion site-of-care authorizations with drug/source scope, site evidence, payer caveat, and receipt.
- `rheumatologyadverseevent.dmard_biologic_adverse_event_packet` (50/50): Route DMARD/biologic adverse events with product/source scope, immunosuppression severity caveat, FDA context, and receipt.
- `rheumatologyadverseevent.hydroxychloroquine_vision_event_packet` (49/50): Route hydroxychloroquine vision events with symptom/source scope, retinal-risk caveat, ophthalmology recipient, and receipt.
- `rheumatologyrecall.autoimmune_drug_device_recall_notice_packet` (50/50): Prepare autoimmune drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `autoimmunepharmacy.biologic_infection_risk_screen_packet` - Biologic Infection Risk Screen Packet
- `autoimmunepharmacy.lupus_flare_medication_handoff_packet` - Lupus Flare Medication Handoff Packet
- `autoimmunepharmacy.methotrexate_weekly_dose_safety_packet` - Methotrexate Weekly Dose Safety Packet
- `rheumatologyadverseevent.dmard_biologic_adverse_event_packet` - DMARD Biologic Adverse Event Packet
- `rheumatologyauth.biologic_prior_authorization_packet` - Rheumatology Biologic Prior Authorization Packet
- `rheumatologyinfusion.infliximab_infusion_handoff_packet` - Infliximab Infusion Handoff Packet
- `rheumatologyinfusion.infusion_reaction_escalation_packet` - Rheumatology Infusion Reaction Escalation Packet
- `rheumatologypharmacy.autoimmune_medication_reconciliation_packet` - Autoimmune Medication Reconciliation Packet
- `rheumatologypharmacy.dmard_laboratory_monitoring_packet` - DMARD Laboratory Monitoring Packet
- `rheumatologypharmacy.rheumatoid_arthritis_medication_history_packet` - Rheumatoid Arthritis Medication History Packet
- `rheumatologyrecall.autoimmune_drug_device_recall_notice_packet` - Autoimmune Drug Device Recall Notice Packet
- `autoimmunepharmacy.hydroxychloroquine_eye_monitoring_packet` - Hydroxychloroquine Eye Monitoring Packet

## Teleon Takeaways

- Rheumatology medication workflows need patient, diagnosis, medication,
  immunosuppression, lab, flare, pregnancy, infection-risk, eye-monitoring, and
  rheumatology/pharmacist-review receipts.
- Infusion and injection workflows need biologic product, site-of-care,
  injection training, cold-chain, storage, infusion reaction, supplier, and
  reviewer receipts.
- Rheumatology benefit and authorization workflows need payer/source, diagnosis,
  prior DMARD evidence, benefit channel, site-of-care, product, and
  financial-consent receipts.
- Rheumatology adverse-event and recall workflows need FDA source, product or
  device, affected-patient match, severity, authorized-recipient, opt-out, and
  clinician/pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIAMS, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, rheumatology EHR, pharmacy system, infusion platform,
  injection training system, payer portal, authorization platform, inventory
  system, messaging platform, or production rheumatology-care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any rheumatology pharmacy, autoimmune
  medication, infusion, injection, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
