# Dermatology Pharmacy, Psoriasis/Acne Medications, Biologic And Light-Therapy Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 130 completed: `2026-06-10T12:37:54Z`

This slice adds psoriasis and acne medication histories, topical steroid
counseling, calcipotriene dispensing, psoriasis biologic adherence, psoriasis
flare handoffs, topical retinoid starts, clindamycin/benzoyl peroxide support,
isotretinoin REMS readiness, isotretinoin lab monitoring, acne antibiotic
stewardship, dermatology biologic handoffs and infection-risk screens,
phototherapy referrals, home UVB device training, topical dispensing, biologic
cold-chain checks, phototherapy and biologic benefits, isotretinoin and
psoriasis biologic authorizations, isotretinoin pregnancy-risk events, and
dermatology drug/device recall notices.

## Sources

- NIAMS Psoriasis: https://www.niams.nih.gov/health-topics/psoriasis
- NIAMS Acne: https://www.niams.nih.gov/health-topics/acne
- MedlinePlus Psoriasis: https://medlineplus.gov/psoriasis.html
- MedlinePlus Acne: https://medlineplus.gov/acne.html
- MedlinePlus Isotretinoin: https://medlineplus.gov/druginfo/meds/a681043.html
- MedlinePlus Tretinoin Topical: https://medlineplus.gov/druginfo/meds/a682437.html
- MedlinePlus Clindamycin And Benzoyl Peroxide Topical: https://medlineplus.gov/druginfo/meds/a603021.html
- MedlinePlus Calcipotriene Topical: https://medlineplus.gov/druginfo/meds/a608018.html
- MedlinePlus Adalimumab Injection: https://medlineplus.gov/druginfo/meds/a603010.html
- MedlinePlus Secukinumab Injection: https://medlineplus.gov/druginfo/meds/a615011.html
- MedlinePlus Ustekinumab Injection: https://medlineplus.gov/druginfo/meds/a611013.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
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

- `dermatologypharmacy.psoriasis_medication_history_packet` (50/50): Prepare psoriasis medication-history packets with topical/systemic/biologic scope, severity caveat, dermatology/pharmacist review, and receipt.
- `dermatologypharmacy.acne_medication_history_packet` (49/50): Prepare acne medication-history packets with topical/oral/isotretinoin scope, pregnancy-risk caveat, reviewer, and receipt.
- `psoriasispharmacy.topical_steroid_counseling_packet` (48/50): Prepare topical steroid counseling with site/source scope, potency caveat, duration boundary, and receipt.
- `psoriasispharmacy.calcipotriene_dispense_monitoring_packet` (48/50): Track calcipotriene dispensing with product/source scope, site and dose caveat, pharmacist review, and receipt.
- `psoriasispharmacy.psoriasis_biologic_adherence_packet` (49/50): Route psoriasis biologic adherence packets with product/source scope, injection schedule caveat, authorized message, and receipt.
- `psoriasispharmacy.psoriasis_flare_handoff_packet` (49/50): Prepare psoriasis flare handoffs with symptom/source scope, infection or joint-symptom caveat, care-team recipient, and receipt.
- `acnepharmacy.topical_retinoid_start_packet` (48/50): Coordinate topical retinoid starts with product/source scope, irritation and sun-sensitivity caveat, education status, and receipt.
- `acnepharmacy.clindamycin_benzoyl_peroxide_packet` (48/50): Prepare clindamycin/benzoyl peroxide packets with product/source scope, irritation and bleaching caveat, adherence context, and receipt.
- `acnepharmacy.isotretinoin_rems_readiness_packet` (50/50): Prepare isotretinoin REMS readiness packets with patient/source scope, pregnancy-prevention caveat, REMS status, and receipt.
- `acnepharmacy.isotretinoin_lab_monitoring_packet` (49/50): Track isotretinoin lab monitoring with drug/source scope, pregnancy and lipid/liver caveat, due-date context, and receipt.
- `acnepharmacy.acne_antibiotic_stewardship_packet` (48/50): Review acne antibiotic stewardship with product/source scope, duration caveat, topical combination context, and receipt.
- `dermatologybiologic.adalimumab_psoriasis_handoff_packet` (49/50): Prepare adalimumab psoriasis handoffs with drug/source scope, infection-risk caveat, care-team recipient, and receipt.
- `dermatologybiologic.secukinumab_injection_handoff_packet` (49/50): Prepare secukinumab injection handoffs with product/source scope, infection and injection caveat, care-team recipient, and receipt.
- `dermatologybiologic.ustekinumab_infusion_injection_handoff_packet` (49/50): Prepare ustekinumab infusion/injection handoffs with product/source scope, schedule caveat, site-of-care recipient, and receipt.
- `dermatologybiologic.biologic_infection_risk_screen_packet` (50/50): Screen dermatology biologic infection risk with product/source scope, immunosuppression caveat, vaccination/TB context, and receipt.
- `lighttherapy.phototherapy_referral_packet` (49/50): Prepare phototherapy referrals with diagnosis/source scope, photosensitivity and medication caveat, clinic recipient, and receipt.
- `lighttherapy.home_uvb_device_training_packet` (48/50): Coordinate home UVB device training with device/source scope, burn-risk caveat, caregiver boundary, and receipt.
- `dermatologydispensing.topical_medication_dispense_education_packet` (48/50): Track topical dermatology dispensing with product/source scope, site and application education, and receipt.
- `dermatologydispensing.biologic_cold_chain_packet` (49/50): Check dermatology biologic cold-chain packets with product/source scope, temperature caveat, delivery status, and receipt.
- `dermatologybenefits.phototherapy_benefit_packet` (48/50): Prepare phototherapy benefit packets with diagnosis/source scope, setting caveat, payer status, and receipt.
- `dermatologybenefits.psoriasis_biologic_benefit_packet` (49/50): Prepare psoriasis biologic benefit packets with drug/source scope, benefit-channel caveat, payer status, and receipt.
- `dermatologyauth.isotretinoin_prior_authorization_packet` (49/50): Prepare isotretinoin prior authorizations with acne/source scope, REMS status, prior therapy evidence, payer caveat, and receipt.
- `dermatologyauth.psoriasis_biologic_prior_authorization_packet` (50/50): Prepare psoriasis biologic prior authorizations with disease/source scope, prior therapy evidence, payer caveat, and receipt.
- `dermatologyadverseevent.isotretinoin_pregnancy_event_packet` (50/50): Route isotretinoin pregnancy-risk events with drug/source scope, REMS caveat, urgent reviewer, and receipt.
- `dermatologyrecall.dermatology_drug_device_recall_notice_packet` (50/50): Prepare dermatology drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `acnepharmacy.isotretinoin_rems_readiness_packet` - Isotretinoin REMS Readiness Packet
- `dermatologyadverseevent.isotretinoin_pregnancy_event_packet` - Isotretinoin Pregnancy Event Packet
- `dermatologyauth.psoriasis_biologic_prior_authorization_packet` - Psoriasis Biologic Prior Authorization Packet
- `dermatologybiologic.biologic_infection_risk_screen_packet` - Dermatology Biologic Infection Risk Screen Packet
- `dermatologypharmacy.psoriasis_medication_history_packet` - Psoriasis Medication History Packet
- `dermatologyrecall.dermatology_drug_device_recall_notice_packet` - Dermatology Drug Device Recall Notice Packet
- `acnepharmacy.isotretinoin_lab_monitoring_packet` - Isotretinoin Lab Monitoring Packet
- `dermatologyauth.isotretinoin_prior_authorization_packet` - Isotretinoin Prior Authorization Packet
- `dermatologybenefits.psoriasis_biologic_benefit_packet` - Psoriasis Biologic Benefit Packet
- `dermatologybiologic.adalimumab_psoriasis_handoff_packet` - Adalimumab Psoriasis Handoff Packet
- `dermatologybiologic.secukinumab_injection_handoff_packet` - Secukinumab Injection Handoff Packet
- `dermatologybiologic.ustekinumab_infusion_injection_handoff_packet` - Ustekinumab Infusion Injection Handoff Packet

## Teleon Takeaways

- Dermatology medication workflows need patient, diagnosis, site, topical,
  systemic, isotretinoin, REMS, pregnancy-risk, lab, education, and reviewer
  receipts.
- Biologic workflows need product, injection/infusion route, schedule,
  infection-risk, cold-chain, delivery, and reviewer receipts.
- Light-therapy workflows need diagnosis, photosensitivity, device/source,
  burn-risk, setting, payer, and training receipts.
- Dermatology authorization, adverse-event, and recall workflows need payer,
  prior therapy, REMS, product/device, severity, affected-patient match,
  authorized-recipient, opt-out, and clinician/pharmacist-review receipts.

## Honest Gaps

- No package was installed and no NIAMS, MedlinePlus, DailyMed, RxNorm, FDA,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, dermatology EHR, pharmacy system, REMS system, phototherapy system,
  biologic delivery platform, payer portal, authorization platform, inventory
  system, messaging platform, or production dermatology-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any dermatology pharmacy, psoriasis/acne
  medication, biologic, light therapy, benefit, authorization, dispensing,
  adverse-event, messaging, recall, or production care integration is configured
  or healthy.
