# Rare Disease Specialty Pharmacy, Orphan Drugs, Genetic Testing Benefits, Authorization, Dispensing, Adverse-Event, Access Support, And Recall Worker Actions

Batch 135 completed: `2026-06-10T13:19:09Z`

This slice adds rare disease diagnosis context, orphan drug medication
histories, patient support resources, clinical trial referral context, orphan
designation status checks, approval/label alignment, REMS/safety programs,
shortage access, orphan-drug cold-chain delivery, specialty pharmacy onboarding,
manufacturer assistance, copay/grant support, genetic test order context, GTR
listing review, genetic testing prior authorization, sample-kit tracking,
genetic result counseling handoffs, variant reclassification notices, orphan
drug and genetic testing benefit packets, orphan drug prior authorization,
step-therapy exceptions, orphan drug adverse events, orphan drug/device recall
notices, expanded access context, and humanitarian-use device access.

## Sources

- NIH Genetic And Rare Diseases Information Center: https://rarediseases.info.nih.gov/
- FDA Developing Products For Rare Diseases And Conditions: https://www.fda.gov/industry/developing-products-rare-diseases-conditions
- FDA Office Of Orphan Products Development: https://www.fda.gov/about-fda/office-clinical-policy-and-programs/office-orphan-products-development
- FDA Orphan Drug Designations And Approvals: https://www.accessdata.fda.gov/scripts/opdlisting/oopd/
- FDA Expanded Access: https://www.fda.gov/news-events/public-health-focus/expanded-access
- MedlinePlus Genetic Testing: https://medlineplus.gov/genetictesting.html
- NCBI Genetic Testing Registry: https://www.ncbi.nlm.nih.gov/gtr/
- ClinicalTrials.gov Data API: https://clinicaltrials.gov/data-api/about-api
- ClinicalTrials.gov Search: https://clinicaltrials.gov/
- FDA Pharmacogenomic Biomarkers In Drug Labeling: https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling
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

- `rarediseasepharmacy.rare_disease_diagnosis_context_packet` (50/50): Prepare rare-disease diagnosis context packets with source scope, phenotype caveat, specialty reviewer, and receipt.
- `rarediseasepharmacy.orphan_drug_medication_history_packet` (50/50): Prepare orphan-drug medication histories with disease/source scope, product status caveat, specialty pharmacist review, and receipt.
- `rarediseasepharmacy.patient_support_resource_packet` (48/50): Prepare rare-disease support resource packets with source scope, no-diagnosis-substitution caveat, authorized recipient, and receipt.
- `rarediseasepharmacy.clinical_trial_referral_context_packet` (49/50): Prepare rare-disease clinical-trial referral context with trial/source scope, eligibility caveat, clinician review, and receipt.
- `orphandrug.designation_status_check_packet` (49/50): Check orphan drug designation status with FDA/source scope, approval-not-equivalence caveat, and receipt.
- `orphandrug.approval_label_alignment_packet` (50/50): Align orphan-drug approval and label context with product/source scope, indication caveat, and receipt.
- `orphandrug.rems_or_safety_program_packet` (49/50): Review orphan-drug REMS or safety-program context with product/source scope, dispensing boundary, reviewer, and receipt.
- `orphandrug.shortage_access_packet` (50/50): Coordinate orphan-drug shortage access with FDA/source scope, continuity caveat, authorized message, and receipt.
- `raredispensing.orphan_drug_cold_chain_delivery_packet` (49/50): Coordinate orphan-drug cold-chain delivery with product/source scope, temperature and delivery owner, and receipt.
- `raredispensing.specialty_pharmacy_onboarding_packet` (49/50): Prepare specialty pharmacy onboarding with disease/source scope, consent and medication access caveats, and receipt.
- `rareaccess.manufacturer_patient_assistance_packet` (48/50): Prepare manufacturer patient-assistance packets with product/source scope, consent, financial-data boundary, and receipt.
- `rareaccess.copay_foundation_grant_packet` (48/50): Prepare rare-disease copay/grant packets with benefit/source scope, eligibility caveat, financial consent, and receipt.
- `genetictesting.rare_disease_test_order_context_packet` (50/50): Prepare genetic-test order context with disease/source scope, genetic-counseling caveat, ordering clinician review, and receipt.
- `genetictesting.gtr_test_listing_review_packet` (49/50): Review Genetic Testing Registry listings with test/source scope, listing-not-validation caveat, reviewer, and receipt.
- `genetictesting.prior_authorization_packet` (49/50): Prepare genetic-testing authorizations with disease/source scope, medical-necessity evidence, payer caveat, and receipt.
- `genetictesting.sample_collection_kit_tracking_packet` (48/50): Track genetic-testing sample kits with test/source scope, chain-of-custody and privacy boundary, authorized message, and receipt.
- `genetictesting.result_handoff_genetic_counseling_packet` (50/50): Route genetic-test result handoffs with result/source scope, counseling boundary, authorized clinician recipient, and receipt.
- `genomicmedicine.variant_reclassification_notice_packet` (49/50): Prepare variant reclassification notices with result/source scope, counseling caveat, authorized recipient, opt-out, and receipt.
- `rarebenefits.orphan_drug_benefit_packet` (49/50): Prepare orphan-drug benefit packets with product/source scope, indication and payer caveats, coverage status, and receipt.
- `rarebenefits.genetic_testing_benefit_packet` (49/50): Prepare genetic-testing benefit packets with test/source scope, medical-necessity caveat, payer status, and receipt.
- `rareauth.orphan_drug_prior_authorization_packet` (50/50): Prepare orphan-drug prior authorizations with diagnosis/source scope, indication and prior therapy evidence, payer, and receipt.
- `rareauth.step_therapy_exception_packet` (48/50): Prepare rare-disease step-therapy exceptions with disease/source scope, evidence caveat, payer status, and receipt.
- `rareadverseevent.orphan_drug_adverse_event_packet` (50/50): Route orphan-drug adverse events with product/source scope, severity caveat, FDA context, and receipt.
- `rarerecall.orphan_drug_device_recall_notice_packet` (50/50): Prepare orphan drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.
- `rareprogram.expanded_access_context_packet` (49/50): Prepare expanded-access context packets with product/source scope, investigational-use caveat, physician review, and receipt.

## Highest-Fit Candidates

- `genetictesting.rare_disease_test_order_context_packet` - Rare Disease Genetic Test Order Context Packet
- `genetictesting.result_handoff_genetic_counseling_packet` - Genetic Test Result Handoff Counseling Packet
- `orphandrug.approval_label_alignment_packet` - Orphan Drug Approval Label Alignment Packet
- `orphandrug.shortage_access_packet` - Orphan Drug Shortage Access Packet
- `rareadverseevent.orphan_drug_adverse_event_packet` - Orphan Drug Adverse Event Packet
- `rareauth.orphan_drug_prior_authorization_packet` - Orphan Drug Prior Authorization Packet
- `rarediseasepharmacy.orphan_drug_medication_history_packet` - Orphan Drug Medication History Packet
- `rarediseasepharmacy.rare_disease_diagnosis_context_packet` - Rare Disease Diagnosis Context Packet
- `rarerecall.orphan_drug_device_recall_notice_packet` - Orphan Drug Device Recall Notice Packet
- `genetictesting.gtr_test_listing_review_packet` - GTR Test Listing Review Packet
- `genetictesting.prior_authorization_packet` - Rare Disease Genetic Testing Prior Authorization Packet
- `genomicmedicine.variant_reclassification_notice_packet` - Variant Reclassification Notice Packet

## Teleon Takeaways

- Rare disease workflows need diagnosis, phenotype, product, indication,
  designation, approval/label, trial, shortage, access, consent, and reviewer
  receipts.
- Genetic testing workflows need test, registry, sample custody, result,
  variant, counseling, authorized-recipient, and privacy receipts.
- Access and benefit workflows need product/device, investigational-use,
  humanitarian-use, eligibility, payer, financial-consent, physician/reviewer,
  and coverage receipts.
- Adverse-event and recall workflows need FDA/source, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

## Honest Gaps

- No package was installed and no NIH/GARD, FDA, MedlinePlus, NCBI GTR,
  ClinicalTrials.gov, DailyMed, RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud
  resource, paid API, secret, browser, container, specialty pharmacy system,
  genetics clinic system, lab system, payer portal, authorization platform,
  trial matching platform, manufacturer assistance system, messaging platform,
  or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any rare disease specialty pharmacy,
  orphan drug, genetic testing, benefit, authorization, dispensing,
  adverse-event, access support, messaging, recall, or production care
  integration is configured or healthy.
