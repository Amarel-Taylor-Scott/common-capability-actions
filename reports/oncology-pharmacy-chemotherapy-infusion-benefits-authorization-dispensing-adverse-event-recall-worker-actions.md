# Oncology Pharmacy, Chemotherapy Support Medications, Infusion Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 123 completed: `2026-06-10T11:42:26Z`

This slice adds cancer medication history, oral anticancer adherence,
antiemetic support, neutropenia/infection-risk medication support,
anemia/thrombocytopenia support, peripheral neuropathy medication review,
chemotherapy regimen verification, cycle timing, chemotherapy premedication,
hazardous-drug handling receipts, vesicant/extravasation escalation, oncology
infusion order intake, port/catheter access safety, infusion reaction
management, home-infusion chemotherapy coordination, immunotherapy adverse
events, targeted-therapy drug interactions, hormone-therapy adherence, oral
oncology dispensing, cold-chain oncology drug checks, chemotherapy adverse
events, immune-related events, Medicare chemotherapy coverage, chemotherapy
prior authorization, and oncology drug/device recall notices.

## Sources

- NCI Chemotherapy To Treat Cancer: https://www.cancer.gov/about-cancer/treatment/types/chemotherapy
- NCI Side Effects Of Cancer Treatment: https://www.cancer.gov/about-cancer/treatment/side-effects
- NCI Immunotherapy To Treat Cancer: https://www.cancer.gov/about-cancer/treatment/types/immunotherapy
- NCI Hormone Therapy To Treat Cancer: https://www.cancer.gov/about-cancer/treatment/types/hormone-therapy
- NCI Cancer Drugs: https://www.cancer.gov/about-cancer/treatment/drugs
- NIOSH Antineoplastic And Other Hazardous Drugs: https://www.cdc.gov/niosh/docs/2016-161/default.html
- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Chemotherapy Coverage: https://www.medicare.gov/coverage/chemotherapy
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `oncologypharmacy.cancer_medication_history_packet` (50/50): Prepare cancer medication-history packets with active regimen scope, supportive medications, oncology/pharmacist review, and receipt.
- `oncologypharmacy.oral_anticancer_adherence_packet` (50/50): Route oral anticancer adherence packets with drug/source scope, schedule caveat, authorized message, and oncology/pharmacist receipt.
- `oncologypharmacy.antiemetic_support_packet` (49/50): Prepare antiemetic support packets with regimen/source scope, nausea/vomiting caveat, medication review, and receipt.
- `oncologypharmacy.neutropenia_infection_risk_medication_packet` (50/50): Route neutropenia/infection-risk medication support with regimen/source scope, urgent caveat, clinician review, and receipt.
- `oncologypharmacy.anemia_thrombocytopenia_support_packet` (49/50): Prepare anemia/thrombocytopenia support packets with lab/source scope, medication caveat, bleeding/fatigue escalation, and receipt.
- `oncologypharmacy.peripheral_neuropathy_medication_review_packet` (49/50): Review peripheral-neuropathy medication support with symptom/source scope, regimen caveat, oncology/pharmacist review, and receipt.
- `chemotherapypharmacy.chemo_regimen_verification_packet` (50/50): Verify chemotherapy regimens with drug/source scope, cycle intent, REMS boundary when relevant, oncology/pharmacist review, and receipt.
- `chemotherapypharmacy.chemo_cycle_timing_packet` (49/50): Coordinate chemotherapy cycle timing with regimen/source scope, rest-period caveat, authorized reminder boundary, and receipt.
- `chemotherapypharmacy.chemo_premedication_packet` (50/50): Prepare chemotherapy premedication packets with regimen/source scope, allergy/reaction caveat, oncology/pharmacist review, and receipt.
- `chemotherapypharmacy.hazardous_drug_handling_receipt_packet` (50/50): Track hazardous-drug handling receipts with product/source scope, compounding/dispensing boundary, staff-safety caveat, and receipt.
- `chemotherapypharmacy.vesicant_extravasation_escalation_packet` (50/50): Escalate vesicant/extravasation concerns with infusion/source scope, urgent caveat, oncology-team contact, and receipt.
- `infusiononcology.infusion_order_intake_packet` (50/50): Prepare oncology infusion order intake with regimen/source scope, route, site-of-care, consent, and receipt.
- `infusiononcology.port_catheter_access_safety_packet` (49/50): Route port/catheter access safety packets with device/source scope, infection caveat, oncology-team review, and receipt.
- `infusiononcology.infusion_reaction_management_packet` (50/50): Route infusion-reaction management packets with drug/source scope, severity caveat, oncology-team review, and receipt.
- `infusiononcology.home_infusion_chemo_coordination_packet` (49/50): Coordinate home-infusion chemotherapy with regimen/source scope, pump/supply boundary, nursing owner, and receipt.
- `cancersupport.immunotherapy_adverse_event_packet` (50/50): Route immunotherapy adverse events with drug/source scope, immune-related caveat, severity review, and receipt.
- `cancersupport.targeted_therapy_drug_interaction_packet` (49/50): Prepare targeted-therapy drug-interaction packets with drug/source scope, interaction caveat, oncology/pharmacist review, and receipt.
- `cancersupport.hormone_therapy_adherence_packet` (48/50): Route hormone-therapy adherence with drug/source scope, side-effect caveat, authorized message, and receipt.
- `oncologydispensing.oral_oncology_dispense_packet` (49/50): Track oral-oncology dispensing with drug/source scope, education, REMS/Medication Guide boundary when relevant, and receipt.
- `oncologydispensing.cold_chain_oncology_drug_packet` (49/50): Check cold-chain oncology drugs with product/source scope, storage/expiry caveat, quarantine/restock owner, and receipt.
- `oncologyadverseevent.chemotherapy_adverse_event_packet` (50/50): Route chemotherapy adverse events with regimen/drug source scope, severity caveat, FDA reporting context, and oncology review receipt.
- `oncologyadverseevent.immunotherapy_immune_related_event_packet` (50/50): Route immune-related event packets with immunotherapy/source scope, organ-system caveat, urgent escalation, and receipt.
- `oncologybenefits.medicare_chemotherapy_coverage_packet` (49/50): Prepare Medicare chemotherapy coverage packets with regimen/site-of-care source scope, service caveat, financial consent, and receipt.
- `oncologyauth.chemotherapy_prior_authorization_packet` (50/50): Prepare chemotherapy prior-authorizations with regimen/drug source scope, clinical evidence, payer caveat, and receipt.
- `oncologyrecall.oncology_drug_device_recall_notice_packet` (50/50): Prepare oncology drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and review receipt.

## Highest-Fit Candidates

- `cancersupport.immunotherapy_adverse_event_packet` - Immunotherapy Adverse Event Packet
- `chemotherapypharmacy.chemo_premedication_packet` - Chemotherapy Premedication Packet
- `chemotherapypharmacy.chemo_regimen_verification_packet` - Chemotherapy Regimen Verification Packet
- `chemotherapypharmacy.hazardous_drug_handling_receipt_packet` - Hazardous Drug Handling Receipt Packet
- `chemotherapypharmacy.vesicant_extravasation_escalation_packet` - Vesicant Extravasation Escalation Packet
- `infusiononcology.infusion_order_intake_packet` - Oncology Infusion Order Intake Packet
- `infusiononcology.infusion_reaction_management_packet` - Infusion Reaction Management Packet
- `oncologyadverseevent.chemotherapy_adverse_event_packet` - Chemotherapy Adverse Event Packet
- `oncologyadverseevent.immunotherapy_immune_related_event_packet` - Immunotherapy Immune Related Event Packet
- `oncologyauth.chemotherapy_prior_authorization_packet` - Chemotherapy Prior Authorization Packet
- `oncologypharmacy.cancer_medication_history_packet` - Cancer Medication History Packet
- `oncologypharmacy.neutropenia_infection_risk_medication_packet` - Neutropenia Infection Risk Medication Packet

## Teleon Takeaways

- Oncology pharmacy workflows need regimen, medication, side-effect, lab,
  infection-risk, cytopenia, neuropathy, and oncology/pharmacist review
  receipts.
- Chemotherapy workflows need regimen, cycle, premedication, hazardous-drug,
  extravasation, port/catheter, infusion-reaction, and urgent escalation
  receipts.
- Cancer support workflows need immunotherapy, targeted therapy, hormone
  therapy, interaction, adherence, REMS/Medication Guide, cold-chain, and
  dispensing receipts.
- Oncology adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Oncology benefit and authorization workflows need payer/source, regimen,
  site-of-care, product, clinical evidence, financial-consent, and authorization
  receipts.

## Honest Gaps

- No package was installed and no NCI, CDC/NIOSH, FDA, DailyMed, RxNorm,
  MedlinePlus, CMS, Medicare, HealthCare.gov, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, oncology EHR, infusion center system,
  chemotherapy compounding system, specialty pharmacy system, payer portal,
  authorization platform, hazardous-drug inventory system, device inventory
  system, messaging platform, or production oncology/pharmacy system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any oncology pharmacy, chemotherapy,
  infusion, authorization, dispensing, adverse-event, messaging, recall, or
  production care integration is configured or healthy.
