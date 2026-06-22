# Long-Term Care Pharmacy, Skilled Nursing Medication Management, Transitions, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 147 completed: `2026-06-10T15:00:43Z`

This slice adds skilled nursing admission reconciliation, Part A consolidated
billing medication boundaries, SNF discharge medication handoff, MDS medication
assessment, PDPM/NTA medication evidence, resident medication profiles,
fall-risk review, renal-dose monitoring, consultant pharmacist monthly MRR,
irregularity recommendation follow-up, psychotropic gradual dose reduction,
anticoagulant monitoring, antibiotic stewardship, pain/opioid/bowel-regimen
review, crush/alternative formulation validation, emergency-box audits,
controlled-substance reconciliation, Part D transition fills, SNF discharge
coverage transition, noncovered drug prior authorization, suspected adverse
drug events, medication-error root-cause packets, family medication-change
notices, prescriber clarification requests, and unit-dose cart recall packets.

## Sources

- CMS Nursing Homes: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes
- Medicare Skilled Nursing Facility Care: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- CMS Skilled Nursing Facility PPS: https://www.cms.gov/medicare/payment/prospective-payment-systems/skilled-nursing-facility-snf
- CMS Minimum Data Set Technical Information: https://www.cms.gov/medicare/quality/nursing-home-improvement/minimum-data-set-technical-information
- Medicare Care Compare Nursing Home Resources: https://www.medicare.gov/care-compare/resources/nursing-home/overall-star-rating
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- FDA Drug Safety And Availability: https://www.fda.gov/drugs/drug-safety-and-availability
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `skillednursing.admission_medication_reconciliation_packet` (50/50): Prepare SNF admission medication reconciliation with hospital discharge list, resident active orders, allergy status, and pharmacist review receipt.
- `skillednursing.part_a_consolidated_billing_medication_packet` (49/50): Prepare SNF Part A medication billing packets with stay/source scope, drug responsibility caveat, payer status, and receipt.
- `skillednursing.discharge_medication_handoff_packet` (50/50): Prepare SNF discharge medication handoff with resident/source scope, current orders, discontinued medications, caregiver recipient, and receipt.
- `skillednursing.mds_medication_assessment_packet` (49/50): Prepare MDS medication assessment packets with resident/source scope, active medication categories, assessment reference date, and receipt.
- `skillednursing.pdpm_nta_medication_evidence_packet` (48/50): Prepare PDPM/NTA medication evidence packets with resident/source scope, diagnosis or treatment caveat, medication support, and receipt.
- `longtermcare.resident_medication_profile_packet` (50/50): Build resident medication profile packets with facility/source scope, active orders, indications, allergies, administration route, and receipt.
- `longtermcare.fall_risk_medication_review_packet` (49/50): Route fall-risk medication reviews with resident/source scope, high-risk medication caveat, fall event context, and pharmacist review receipt.
- `longtermcare.renal_dose_monitor_packet` (49/50): Validate renal-dose monitoring with resident/source scope, renal lab timing, medication dose caveat, and pharmacist review receipt.
- `consultantpharmacist.monthly_medication_regimen_review_packet` (50/50): Prepare consultant pharmacist monthly medication regimen review packets with resident/source scope, irregularities, recommendations, and receipt.
- `consultantpharmacist.irregularity_recommendation_followup_packet` (49/50): Track consultant pharmacist irregularity follow-up with recommendation/source scope, prescriber response, facility owner, and receipt.
- `consultantpharmacist.gdr_psychotropic_review_packet` (50/50): Route psychotropic gradual-dose-reduction reviews with resident/source scope, indication, contraindication caveat, behavior notes, and receipt.
- `ltcmedication.anticoagulant_monitoring_packet` (50/50): Route anticoagulant monitoring packets with resident/source scope, lab or bleeding symptom caveat, medication dose, and pharmacist review receipt.
- `ltcmedication.antibiotic_stewardship_review_packet` (49/50): Prepare antibiotic stewardship reviews with resident/source scope, indication, culture or duration caveat, stop/review date, and receipt.
- `ltcmedication.pain_opioid_bowel_regimen_packet` (49/50): Route opioid and bowel-regimen packets with pain/source scope, opioid dose, constipation prevention caveat, and pharmacist review receipt.
- `ltcmedication.crushing_alternative_formulation_packet` (49/50): Validate medication crushing or alternative formulation requests with product/source scope, administration route, do-not-crush caveat, and receipt.
- `ltcpharmacy.emergency_box_audit_packet` (49/50): Audit long-term-care emergency boxes with facility/source scope, medication list, expiration, access log, and pharmacist receipt.
- `ltcpharmacy.controlled_substance_reconciliation_packet` (50/50): Reconcile long-term-care controlled substances with resident/facility source scope, administration record, count discrepancy, escalation owner, and receipt.
- `ltcbenefits.part_d_transition_fill_packet` (49/50): Prepare LTC Part D transition fill packets with drug/source scope, resident plan status, transition supply caveat, and receipt.
- `ltcbenefits.snf_discharge_coverage_transition_packet` (49/50): Prepare SNF discharge medication coverage transitions with stay/source scope, discharge medication list, plan caveat, appeal boundary, and receipt.
- `ltcauth.noncovered_drug_prior_authorization_packet` (49/50): Prepare noncovered LTC drug prior authorization packets with drug/source scope, diagnosis/evidence, payer status, and receipt.
- `ltcadverseevent.suspected_adverse_drug_event_packet` (50/50): Route suspected LTC adverse drug events with resident/source scope, symptom severity, medication exposure, reporting context, and reviewer receipt.
- `ltcadverseevent.medication_error_root_cause_packet` (50/50): Route LTC medication-error root-cause packets with resident/source scope, error type, harm status, facility process caveat, and receipt.
- `ltcmessaging.family_medication_change_notice_packet` (48/50): Prepare family medication-change notices with resident/source scope, authorized representative, no-sensitive-content boundary, opt-out, and receipt.
- `ltcmessaging.facility_prescriber_clarification_request_packet` (49/50): Prepare facility-to-prescriber clarification requests with order/source scope, ambiguity caveat, authorized recipient, and receipt.
- `ltcrecall.unit_dose_cart_recall_packet` (50/50): Prepare unit-dose cart recall packets with FDA source scope, facility inventory match, resident exposure match, quarantine status, and receipt.

## Highest-Fit Candidates

- `consultantpharmacist.gdr_psychotropic_review_packet` - Gradual Dose Reduction Psychotropic Review Packet
- `consultantpharmacist.monthly_medication_regimen_review_packet` - Consultant Pharmacist Monthly MRR Packet
- `longtermcare.resident_medication_profile_packet` - Resident Medication Profile Packet
- `ltcadverseevent.medication_error_root_cause_packet` - LTC Medication Error Root-Cause Packet
- `ltcadverseevent.suspected_adverse_drug_event_packet` - LTC Suspected Adverse Drug Event Packet
- `ltcmedication.anticoagulant_monitoring_packet` - LTC Anticoagulant Monitoring Packet
- `ltcpharmacy.controlled_substance_reconciliation_packet` - LTC Controlled Substance Reconciliation Packet
- `ltcrecall.unit_dose_cart_recall_packet` - LTC Unit-Dose Cart Recall Packet
- `skillednursing.admission_medication_reconciliation_packet` - SNF Admission Medication Reconciliation Packet
- `skillednursing.discharge_medication_handoff_packet` - SNF Discharge Medication Handoff Packet
- `consultantpharmacist.irregularity_recommendation_followup_packet` - Consultant Pharmacist Irregularity Follow-Up Packet
- `longtermcare.fall_risk_medication_review_packet` - Fall-Risk Medication Review Packet

## Teleon Takeaways

- SNF workflows need resident, stay, admission, discharge, MDS, PDPM,
  medication, payer, and pharmacist/nurse review receipts.
- Consultant pharmacist workflows need regimen, irregularity, recommendation,
  psychotropic, GDR, indication, contraindication, behavior-note, and
  prescriber response receipts.
- LTC medication operations need product label, route, lab, indication,
  anticoagulant, antibiotic, opioid, bowel-regimen, emergency-box, controlled
  substance, count, and pharmacist review receipts.
- Benefit, authorization, messaging, adverse-event, medication-error, and
  recall workflows need payer, evidence, appeal boundary, medication exposure,
  resident exposure, authorized representative, opt-out, FDA source, and review
  receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, FDA, AHRQ, CDC, DailyMed,
  RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, long-term care pharmacy system, EHR, eMAR,
  facility quality system, payer portal, authorization platform, messaging
  platform, or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any long-term care pharmacy, skilled
  nursing medication management, transition, benefit, authorization,
  adverse-event, messaging, recall, or production care integration is
  configured or healthy.
