# Menopause And Reproductive Endocrinology Pharmacy, Hormone/Fertility Device Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 133 completed: `2026-06-10T13:05:12Z`

This slice adds menopause medication histories, systemic hormone therapy
eligibility, vaginal estrogen education, progestin endometrial-protection
review, fezolinetant liver monitoring, nonhormonal hot-flash therapy review,
estrogen risk review, progesterone adherence, compounded hormone review,
postmenopausal bleeding escalation, infertility medication histories,
clomiphene cycle safety and counseling, letrozole reproductive-use review,
ovulation induction lab timing, fertility injection training, OHSS symptom
escalation, home ovulation-test validation, embryo-storage chain of custody,
ART cycle data handoffs, hormone dispensing education, fertility benefits,
hormone therapy authorizations, hormone/fertility adverse events, and
hormone/fertility drug-device recall notices.

## Sources

- Women's Health Menopause Treatment: https://www.womenshealth.gov/menopause/menopause-treatment
- MedlinePlus Menopause: https://medlineplus.gov/menopause.html
- MedlinePlus Infertility: https://medlineplus.gov/infertility.html
- NICHD Infertility: https://www.nichd.nih.gov/health/topics/infertility
- NICHD Assisted Reproductive Technology: https://www.nichd.nih.gov/health/topics/infertility/conditioninfo/treatments/art
- CDC Assisted Reproductive Technology: https://www.cdc.gov/art/
- FDA Menopause Medicines To Help You: https://www.fda.gov/consumers/free-publications-women/menopause-medicines-help-you
- FDA Fezolinetant Liver Injury Warning: https://www.fda.gov/drugs/drug-safety-and-availability/fda-adds-warning-about-rare-occurrence-serious-liver-injury-use-veozah-fezolinetant-hot-flashes
- FDA Birth Control: https://www.fda.gov/consumers/free-publications-women/birth-control
- MedlinePlus Estrogens: https://medlineplus.gov/druginfo/meds/a682922.html
- MedlinePlus Progesterone: https://medlineplus.gov/druginfo/meds/a604017.html
- MedlinePlus Clomiphene: https://medlineplus.gov/druginfo/meds/a682704.html
- MedlinePlus Letrozole: https://medlineplus.gov/druginfo/meds/a698004.html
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
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `menopausepharmacy.menopause_symptom_medication_history_packet` (50/50): Prepare menopause symptom medication histories with symptom/source scope, hormone/nonhormone caveat, reviewer, and receipt.
- `menopausepharmacy.systemic_hormone_therapy_eligibility_packet` (50/50): Review systemic hormone therapy eligibility with hormone/source scope, risk caveat, clinician review, and receipt.
- `menopausepharmacy.vaginal_estrogen_dispense_education_packet` (49/50): Track vaginal estrogen dispensing with product/source scope, local-use caveat, education status, and receipt.
- `menopausepharmacy.progestin_endometrial_protection_packet` (49/50): Review progestin endometrial-protection packets with uterus/source scope, estrogen exposure caveat, pharmacist review, and receipt.
- `menopausepharmacy.fezolinetant_liver_monitoring_packet` (50/50): Route fezolinetant liver-monitoring packets with product/source scope, warning caveat, lab follow-up owner, and receipt.
- `menopausepharmacy.nonhormonal_hot_flash_therapy_packet` (48/50): Review nonhormonal hot-flash therapy packets with symptom/source scope, medication class caveat, reviewer, and receipt.
- `hormonepharmacy.estrogen_risk_review_packet` (50/50): Review estrogen risk packets with drug/source scope, route and duration caveat, clinician review, and receipt.
- `hormonepharmacy.progesterone_adherence_packet` (48/50): Route progesterone adherence packets with dose/source scope, sedation caveat, authorized message, and receipt.
- `hormonepharmacy.compounded_bioidentical_hormone_review_packet` (49/50): Review compounded hormone requests with product/source scope, FDA-label caveat, prescriber/pharmacist review, and receipt.
- `hormonepharmacy.postmenopausal_bleeding_escalation_packet` (50/50): Escalate postmenopausal bleeding reports with symptom/source scope, urgent boundary, clinician recipient, and receipt.
- `reproendopharmacy.infertility_medication_history_packet` (50/50): Prepare infertility medication histories with diagnosis/source scope, cycle caveat, reproductive-endocrinology review, and receipt.
- `fertilitypharmacy.clomiphene_cycle_safety_packet` (50/50): Review clomiphene cycle safety with drug/source scope, cycle-count caveat, clinician review, and receipt.
- `fertilitypharmacy.clomiphene_multiple_pregnancy_counseling_packet` (49/50): Route clomiphene counseling packets with drug/source scope, multiple-pregnancy caveat, patient education, and receipt.
- `fertilitypharmacy.letrozole_reproductive_use_review_packet` (49/50): Review reproductive-endocrinology letrozole use with drug/source scope, pregnancy-risk caveat, prescriber review, and receipt.
- `fertilitypharmacy.ovulation_induction_lab_timing_packet` (48/50): Coordinate ovulation-induction lab timing with cycle/source scope, medication caveat, clinic recipient, and receipt.
- `fertilitypharmacy.gonadotropin_injection_training_packet` (49/50): Route fertility injection training packets with medication/source scope, storage and administration caveat, educator review, and receipt.
- `fertilitypharmacy.ohss_symptom_escalation_packet` (50/50): Escalate ovarian-hyperstimulation symptoms with ART/source scope, urgent boundary, clinic recipient, and receipt.
- `fertilitydevice.home_ovulation_test_result_packet` (48/50): Validate home ovulation-test results with device/source scope, cycle-day caveat, privacy boundary, and receipt.
- `fertilitydevice.embryo_storage_chain_of_custody_packet` (50/50): Prepare embryo-storage chain-of-custody packets with ART/source scope, consent boundary, storage owner, and receipt.
- `fertilitydevice.art_cycle_data_handoff_packet` (49/50): Prepare ART cycle data handoffs with clinic/source scope, cycle stage caveat, authorized recipient, and receipt.
- `reprodispensing.hormone_medication_dispense_education_packet` (49/50): Track hormone medication dispensing with product/source scope, route and warning education, and receipt.
- `reprobenefits.fertility_treatment_benefit_packet` (49/50): Prepare fertility-treatment benefit packets with service/source scope, ART caveat, payer status, and receipt.
- `reproauth.hormone_therapy_prior_authorization_packet` (48/50): Prepare hormone-therapy prior authorizations with diagnosis/source scope, prior therapy evidence, payer caveat, and receipt.
- `reproadverseevent.hormone_fertility_drug_event_packet` (50/50): Route hormone/fertility drug adverse events with product/source scope, severity caveat, FDA context, and receipt.
- `reprorecall.hormone_fertility_drug_device_recall_notice_packet` (50/50): Prepare hormone/fertility drug-device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `fertilitydevice.embryo_storage_chain_of_custody_packet` - Embryo Storage Chain Of Custody Packet
- `fertilitypharmacy.clomiphene_cycle_safety_packet` - Clomiphene Cycle Safety Packet
- `fertilitypharmacy.ohss_symptom_escalation_packet` - OHSS Symptom Escalation Packet
- `hormonepharmacy.estrogen_risk_review_packet` - Estrogen Risk Review Packet
- `hormonepharmacy.postmenopausal_bleeding_escalation_packet` - Postmenopausal Bleeding Escalation Packet
- `menopausepharmacy.fezolinetant_liver_monitoring_packet` - Fezolinetant Liver Monitoring Packet
- `menopausepharmacy.menopause_symptom_medication_history_packet` - Menopause Symptom Medication History Packet
- `menopausepharmacy.systemic_hormone_therapy_eligibility_packet` - Systemic Hormone Therapy Eligibility Packet
- `reproadverseevent.hormone_fertility_drug_event_packet` - Hormone Fertility Drug Event Packet
- `reproendopharmacy.infertility_medication_history_packet` - Infertility Medication History Packet
- `reprorecall.hormone_fertility_drug_device_recall_notice_packet` - Hormone Fertility Drug Device Recall Notice Packet
- `fertilitydevice.art_cycle_data_handoff_packet` - ART Cycle Data Handoff Packet

## Teleon Takeaways

- Menopause workflows need symptom, hormone product, route, duration, risk,
  lab-monitoring, bleeding, adherence, education, and clinician/pharmacist
  review receipts.
- Fertility medication workflows need infertility diagnosis, cycle, medication,
  lab timing, injection training, pregnancy-risk, multiple-pregnancy, OHSS, and
  reproductive-endocrinology review receipts.
- ART and fertility-device workflows need device identity, cycle day, clinic
  source, consent, custody, storage owner, authorized recipient, and privacy
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  product/device, prior therapy, service scope, severity, affected-patient
  match, authorized-recipient, opt-out, and human-review receipts.

## Honest Gaps

- No package was installed and no OWH, MedlinePlus, NICHD, CDC, FDA, DailyMed,
  RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, reproductive endocrinology EHR, pharmacy system, fertility
  clinic system, ART lab, device platform, payer portal, authorization platform,
  inventory system, messaging platform, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any menopause, reproductive
  endocrinology, hormone therapy, fertility medication, ART, device, benefit,
  authorization, dispensing, adverse-event, messaging, recall, or production
  care integration is configured or healthy.
