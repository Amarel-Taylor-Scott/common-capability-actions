# Specialty Pharmacy, Infusion Pharmacy, Pharmacogenomics, Home Delivery, Cold Chain, Benefits, Authorization, And Recall Worker Actions

Batch 113 completed: `2026-06-10T10:25:59Z`

This slice adds specialty patient onboarding, therapy-start readiness, REMS
limited-distribution verification, adverse-event monitoring, drug-shortage
continuity, biosimilar switch review, home infusion intake, infusion plans of
care, compounded sterile preparation, hazardous-drug handling, line-access
supplies, infusion reaction follow-up, pharmacogenomics test-order consent,
result interpretation, drug-label biomarker matching, genetic privacy/family
implication review, specialty delivery scheduling, signature/copay consent,
address-change privacy, specialty temperature lanes, excursion quarantine
review, returned-product disposition, specialty benefit investigation, clinical
prior authorization, and specialty product recall notices.

## Sources

- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- FDA Precision Medicine: https://www.fda.gov/medical-devices/in-vitro-diagnostics/precision-medicine
- FDA Table Of Pharmacogenomic Biomarkers In Drug Labeling: https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling
- MedlinePlus Genetic Testing: https://medlineplus.gov/genetictesting.html
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA Vaccines, Blood And Biologics: https://www.fda.gov/vaccines-blood-biologics
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- CDC Vaccine Storage And Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `specialtypharmacy.patient_onboarding_packet` (50/50): Prepare specialty pharmacy onboarding with therapy source, consent, counseling scope, access barriers, and receipt.
- `specialtypharmacy.therapy_start_readiness_packet` (49/50): Coordinate specialty therapy starts with REMS/source scope, training status, payer status, shipment readiness, and receipt.
- `specialtypharmacy.rems_limited_distribution_packet` (50/50): Verify REMS or limited-distribution requirements with drug/source scope, enrollment, prescriber/pharmacy status, and receipt.
- `specialtypharmacy.adverse_event_monitoring_packet` (50/50): Route specialty adverse-event monitoring with symptom/source scope, severity caveat, pharmacist review, and receipt.
- `specialtypharmacy.drug_shortage_continuity_packet` (49/50): Prepare shortage continuity packets with product/source scope, alternative caveat, prescriber/pharmacist review, and receipt.
- `specialtypharmacy.biosimilar_switch_review_packet` (49/50): Review biosimilar switch requests with biologic/source scope, payer caveat, prescriber approval, and receipt.
- `infusionpharmacy.home_infusion_intake_packet` (50/50): Prepare home-infusion intake with order/source scope, home setting, training needs, consent, and receipt.
- `infusionpharmacy.infusion_plan_of_care_packet` (50/50): Coordinate infusion plans of care with medication/source, administration schedule, monitoring scope, and receipt.
- `infusionpharmacy.compounded_sterile_preparation_packet` (49/50): Track compounded sterile preparation with order/source scope, preparation boundary, release status, and receipt.
- `infusionpharmacy.hazardous_drug_handling_packet` (49/50): Route hazardous-drug handling packets with drug/source scope, handling boundary, trained-user caveat, and receipt.
- `infusionpharmacy.line_access_supply_packet` (48/50): Coordinate infusion line-access supplies with order/source scope, delivery plan, patient training, and receipt.
- `infusionpharmacy.infusion_reaction_followup_packet` (50/50): Route infusion-reaction follow-up with reaction/source scope, severity caveat, clinician escalation, and receipt.
- `pharmacogenomics.test_order_consent_packet` (49/50): Prepare pharmacogenomics test-order consent with purpose/source scope, privacy caveat, ordering clinician, and receipt.
- `pharmacogenomics.result_interpretation_packet` (50/50): Route PGx result interpretation with variant/source scope, drug-label caveat, clinician review, and receipt.
- `pharmacogenomics.drug_label_biomarker_match_packet` (50/50): Match drug labels to pharmacogenomic biomarkers with normalized medication/source scope and receipt.
- `pharmacogenomics.privacy_family_implication_packet` (49/50): Track PGx privacy boundaries with genetic-data scope, family implication caveat, recipient authorization, and receipt.
- `homedelivery.specialty_delivery_scheduling_packet` (49/50): Schedule specialty delivery with product/source scope, authorized recipient, no-sensitive-content message, and receipt.
- `homedelivery.signature_copay_consent_packet` (48/50): Prepare signature and copay consent packets with shipment, cost, benefit caveat, authorized signer, and receipt.
- `homedelivery.address_change_privacy_packet` (48/50): Verify specialty delivery address changes with patient identity, privacy boundary, authorized message, and receipt.
- `coldchain.specialty_temperature_lane_packet` (50/50): Track specialty temperature lanes with product/source scope, logger requirement, release criteria, and receipt.
- `coldchain.excursion_quarantine_review_packet` (50/50): Review cold-chain excursions with temperature evidence, product/source scope, quarantine decision, and receipt.
- `coldchain.returned_product_disposition_packet` (49/50): Route returned specialty product disposition with product/source, custody, temperature, recall, and destruction/return receipt.
- `specialtybenefits.benefit_investigation_packet` (50/50): Prepare specialty benefit investigations with payer/source scope, therapy, site-of-care, copay caveat, and receipt.
- `specialtyauth.clinical_prior_authorization_packet` (50/50): Prepare specialty prior-authorization packets with diagnosis, therapy/source scope, criteria evidence, appeal caveat, and receipt.
- `specialtyrecall.specialty_product_recall_notice_packet` (50/50): Prepare specialty recall notices with product/source scope, patient fill or shipment match, pharmacist review, and receipt.

## Highest-Fit Candidates

- `coldchain.excursion_quarantine_review_packet` - Cold Chain Excursion Quarantine Review Packet
- `coldchain.specialty_temperature_lane_packet` - Specialty Temperature Lane Packet
- `infusionpharmacy.home_infusion_intake_packet` - Home Infusion Intake Packet
- `infusionpharmacy.infusion_plan_of_care_packet` - Infusion Plan Of Care Packet
- `infusionpharmacy.infusion_reaction_followup_packet` - Infusion Reaction Follow-Up Packet
- `pharmacogenomics.drug_label_biomarker_match_packet` - Drug Label Biomarker Match Packet
- `pharmacogenomics.result_interpretation_packet` - Pharmacogenomics Result Interpretation Packet
- `specialtyauth.clinical_prior_authorization_packet` - Specialty Clinical Prior Authorization Packet
- `specialtybenefits.benefit_investigation_packet` - Specialty Benefit Investigation Packet
- `specialtypharmacy.adverse_event_monitoring_packet` - Specialty Adverse Event Monitoring Packet
- `specialtypharmacy.patient_onboarding_packet` - Specialty Pharmacy Patient Onboarding Packet
- `specialtypharmacy.rems_limited_distribution_packet` - REMS Limited Distribution Packet

## Teleon Takeaways

- Specialty pharmacy workflows need therapy, REMS, limited-distribution,
  adverse-event, shortage, biosimilar, pharmacist, prescriber, and counseling
  receipts.
- Home infusion workflows need order, plan-of-care, compounding, hazardous
  handling, line supply, training, reaction, clinician-escalation, and release
  receipts.
- Pharmacogenomics workflows need consent, biomarker, drug-label, genetic
  privacy, family implication, and clinician-review receipts.
- Home-delivery and cold-chain workflows need identity, authorized-recipient,
  product, temperature, chain-of-custody, returned-product, and disposition
  receipts.
- Specialty benefits, authorization, and recall workflows need payer/source,
  therapy/product scope, evidence, appeal, fill/shipment match, financial
  consent, pharmacist review, and message receipts.

## Honest Gaps

- No package was installed and no CMS, FDA, DailyMed, RxNorm, Medicare,
  Medicaid, HealthCare.gov, CDC, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, specialty pharmacy system, infusion pharmacy
  system, EHR, e-prescribing network, payer portal, authorization platform,
  cold-chain logger, courier system, genetic testing system, messaging platform,
  or production pharmacy system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any specialty pharmacy, infusion,
  pharmacogenomics, home delivery, cold-chain, benefit, authorization,
  messaging, recall, or production care integration is configured or healthy.
