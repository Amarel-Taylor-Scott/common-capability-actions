# Urology Pharmacy, BPH/OAB Medications, Catheter And Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 132 completed: `2026-06-10T12:58:17Z`

This slice adds BPH and overactive-bladder medication histories, tamsulosin
adherence, finasteride monitoring, alpha-blocker fall-risk review, urinary
retention escalation, oxybutynin and mirabegron safety review, urge
incontinence and UTI-ruleout follow-up, intermittent and Foley catheter supply
and care workflows, catheter-associated UTI escalation, drainage-bag supplies,
prostatic device and bladder-scan handoffs, BPH/OAB dispensing education,
catheter storage/expiry, catheter and BPH device benefits, mirabegron and BPH
combination authorizations, urology drug/device adverse events, and urology
drug/device recall notices.

## Sources

- NIDDK Benign Prostatic Hyperplasia: https://www.niddk.nih.gov/health-information/urologic-diseases/prostate-problems/enlarged-prostate-benign-prostatic-hyperplasia
- NIDDK Bladder Control Problems: https://www.niddk.nih.gov/health-information/urologic-diseases/bladder-control-problems
- NIDDK Urinary Retention: https://www.niddk.nih.gov/health-information/urologic-diseases/urinary-retention
- MedlinePlus Urinary Incontinence: https://medlineplus.gov/urinaryincontinence.html
- MedlinePlus Urinary Catheters: https://medlineplus.gov/ency/article/003981.htm
- MedlinePlus Tamsulosin: https://medlineplus.gov/druginfo/meds/a698012.html
- MedlinePlus Finasteride: https://medlineplus.gov/druginfo/meds/a698016.html
- MedlinePlus Oxybutynin: https://medlineplus.gov/druginfo/meds/a682141.html
- MedlinePlus Mirabegron: https://medlineplus.gov/druginfo/meds/a612038.html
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
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `urologypharmacy.bph_medication_history_packet` (50/50): Prepare BPH medication histories with prostate/source scope, alpha-blocker or 5-alpha-reductase caveat, reviewer, and receipt.
- `urologypharmacy.overactive_bladder_medication_history_packet` (50/50): Prepare OAB medication histories with bladder-control source scope, urgency/incontinence caveat, pharmacist review, and receipt.
- `bphpharmacy.tamsulosin_adherence_packet` (49/50): Route tamsulosin adherence packets with dose/source scope, dizziness caveat, authorized message, and receipt.
- `bphpharmacy.finasteride_monitoring_packet` (49/50): Review finasteride monitoring packets with drug/source scope, pregnancy-handling and adverse-effect caveats, and receipt.
- `bphpharmacy.alpha_blocker_fall_risk_packet` (49/50): Route alpha-blocker fall-risk packets with medication/source scope, dizziness boundary, care-team handoff, and receipt.
- `bphpharmacy.urinary_retention_escalation_packet` (50/50): Escalate urinary-retention reports with symptom/source scope, urgent boundary, authorized recipient, and receipt.
- `oabpharmacy.oxybutynin_anticholinergic_safety_packet` (49/50): Review oxybutynin safety with drug/source scope, anticholinergic caveat, pharmacist review, and receipt.
- `oabpharmacy.mirabegron_blood_pressure_packet` (49/50): Review mirabegron blood-pressure packets with drug/source scope, vital-sign caveat, pharmacist review, and receipt.
- `oabpharmacy.urge_incontinence_followup_packet` (48/50): Coordinate urge-incontinence follow-up with symptom/source scope, medication caveat, care-team recipient, and receipt.
- `oabpharmacy.uti_symptom_ruleout_handoff_packet` (48/50): Route UTI-symptom rule-out handoffs with symptom/source scope, urgent boundary, clinician recipient, and receipt.
- `catheter.intermittent_catheter_supply_reorder_packet` (49/50): Prepare intermittent-catheter reorders with catheter/source scope, quantity caveat, supplier status, and receipt.
- `catheter.foley_catheter_care_packet` (49/50): Route Foley catheter care packets with device/source scope, care-instruction caveat, review status, and receipt.
- `catheter.catheter_associated_uti_escalation_packet` (50/50): Escalate catheter-associated UTI concerns with symptom/source scope, urgent boundary, clinician recipient, and receipt.
- `catheter.catheter_drainage_bag_supply_packet` (48/50): Prepare drainage-bag supply packets with device/source scope, compatibility caveat, payer/supplier status, and receipt.
- `urologydevice.prostatic_urethral_lift_device_handoff_packet` (48/50): Prepare prostatic-urethral-lift device handoffs with procedure/source scope, device caveat, care-team recipient, and receipt.
- `urologydevice.bladder_scan_device_result_packet` (48/50): Validate bladder-scan device results with device/source scope, reading date, retention caveat, reviewer, and receipt.
- `urologydispensing.bph_medication_dispense_education_packet` (49/50): Track BPH medication dispensing with drug/source scope, safety education, pharmacist review, and receipt.
- `urologydispensing.oab_medication_dispense_education_packet` (49/50): Track OAB medication dispensing with drug/source scope, anticholinergic or blood-pressure caveat, education, and receipt.
- `urologydispensing.catheter_storage_expiry_packet` (48/50): Check catheter storage and expiry with device/source scope, lot caveat, quarantine owner, and receipt.
- `urologybenefits.urinary_catheter_benefit_packet` (49/50): Prepare urinary-catheter benefit packets with DME/source scope, supply quantity caveat, payer status, and receipt.
- `urologybenefits.bph_procedure_device_benefit_packet` (48/50): Prepare BPH procedure/device benefit packets with diagnosis/source scope, device caveat, payer status, and receipt.
- `urologyauth.mirabegron_prior_authorization_packet` (49/50): Prepare mirabegron prior authorizations with OAB/source scope, prior therapy and blood-pressure caveats, payer, and receipt.
- `urologyauth.bph_combo_therapy_authorization_packet` (48/50): Prepare BPH combination-therapy authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.
- `urologyadverseevent.urology_drug_device_event_packet` (50/50): Route urology drug/device adverse events with product/source scope, severity caveat, FDA context, and receipt.
- `urologyrecall.urology_drug_device_recall_notice_packet` (50/50): Prepare urology drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `bphpharmacy.urinary_retention_escalation_packet` - Urinary Retention Escalation Packet
- `catheter.catheter_associated_uti_escalation_packet` - Catheter Associated UTI Escalation Packet
- `urologyadverseevent.urology_drug_device_event_packet` - Urology Drug Device Event Packet
- `urologypharmacy.bph_medication_history_packet` - BPH Medication History Packet
- `urologypharmacy.overactive_bladder_medication_history_packet` - Overactive Bladder Medication History Packet
- `urologyrecall.urology_drug_device_recall_notice_packet` - Urology Drug Device Recall Notice Packet
- `bphpharmacy.alpha_blocker_fall_risk_packet` - Alpha Blocker Fall Risk Packet
- `bphpharmacy.finasteride_monitoring_packet` - Finasteride Monitoring Packet
- `bphpharmacy.tamsulosin_adherence_packet` - Tamsulosin Adherence Packet
- `catheter.foley_catheter_care_packet` - Foley Catheter Care Packet
- `catheter.intermittent_catheter_supply_reorder_packet` - Intermittent Catheter Supply Reorder Packet
- `oabpharmacy.mirabegron_blood_pressure_packet` - Mirabegron Blood Pressure Packet

## Teleon Takeaways

- BPH workflows need diagnosis, medication, prostate/source, retention,
  dizziness/fall-risk, adherence, and pharmacist/urology-review receipts.
- Overactive-bladder workflows need symptom, incontinence, anticholinergic,
  blood-pressure, UTI-ruleout, authorized-recipient, and care-team receipts.
- Catheter and device workflows need device identity, catheter type, quantity,
  compatibility, storage, lot/expiry, infection-symptom, supplier, and reviewer
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  DME/device, product, prior therapy, severity, affected-patient match,
  authorized-recipient, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  Medicare, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, urology EHR, pharmacy system, catheter supplier, device
  platform, payer portal, authorization platform, inventory system, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any urology pharmacy, BPH/OAB medication,
  catheter/device, benefit, authorization, dispensing, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
