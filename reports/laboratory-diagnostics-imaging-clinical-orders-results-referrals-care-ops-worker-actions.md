# Laboratory Diagnostics, Imaging, Clinical Orders, Results, Referrals, And Care Operations Worker Actions

Batch 103 completed: `2026-06-10T09:03:03Z`

This slice adds laboratory order medical necessity, specimen collection/labeling,
accession and chain-of-custody, CLIA QC exceptions, reference range caveats,
critical value escalation, external reference-lab sendouts, patient lab-result
release, imaging appropriateness, imaging prior-auth scheduling, contrast
allergy/kidney screening, radiation safety consent, MRI implant safety,
incidental finding follow-up, image record release, clinical order validation,
standing-order protocols, order change/cancellation, patient prep instructions,
abnormal result follow-up, correction/addendum, FHIR result exchange, specialist
referral intake, closed-loop referral status, and diagnostic care-gap recall.

## Sources

- CMS Clinical Laboratory Improvement Amendments: https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments
- Medicare Clinical Laboratory Tests: https://www.medicare.gov/coverage/clinical-laboratory-tests
- MedlinePlus Medical Tests: https://medlineplus.gov/lab-tests/
- CDC Laboratory Quality: https://www.cdc.gov/lab-quality/
- LOINC: https://loinc.org/
- HL7 FHIR: https://hl7.org/fhir/
- ONC Information Blocking: https://healthit.gov/information-blocking/
- ONC USCDI: https://healthit.gov/test-method/united-states-core-data-for-interoperability-uscdi/
- Medicare Diagnostic Non-Laboratory Tests: https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests
- FDA Medical Imaging: https://www.fda.gov/radiation-emitting-products/medical-imaging
- FDA MRI Safety: https://www.fda.gov/radiation-emitting-products/mri-magnetic-resonance-imaging/mri-safety
- ACR Appropriateness Criteria: https://www.acr.org/Clinical-Resources/ACR-Appropriateness-Criteria
- RadiologyInfo Contrast Materials: https://www.radiologyinfo.org/en/info/safety-contrast
- RadiologyInfo Radiation Dose: https://www.radiologyinfo.org/en/info/safety-xray
- HealthCare.gov Referral: https://www.healthcare.gov/glossary/referral/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Right of Access: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `laboratory.order_medical_necessity_packet` (50/50): Validate lab orders with ordering clinician, medical-necessity caveat, test source, privacy scope, and receipt.
- `laboratory.specimen_collection_label_packet` (50/50): Prepare specimen collection with patient identity, label checks, collection instructions, exposure caveat, and receipt.
- `laboratory.accession_chain_of_custody_packet` (49/50): Track lab accession and chain-of-custody with specimen handoffs, timestamps, identifiers, privacy scope, and receipt.
- `laboratory.clia_quality_control_exception_packet` (50/50): Escalate lab QC exceptions with assay/test code, control failure, rerun/hold caveat, supervisor owner, and receipt.
- `laboratory.reference_range_interpretation_packet` (49/50): Attach reference ranges and interpretation caveats with LOINC/test source, patient context boundary, and receipt.
- `laboratory.critical_value_escalation_packet` (50/50): Escalate critical lab values with result scope, authorized recipient, call/readback status, timing, and receipt.
- `laboratory.external_reference_lab_sendout_packet` (49/50): Route sendout tests with reference lab, specimen requirements, transport handoff, security scope, and receipt.
- `laboratory.patient_lab_result_release_packet` (50/50): Release lab results with patient-access rule context, result scope, hold/review caveat, and receipt.
- `imaging.order_appropriateness_packet` (50/50): Review imaging orders with indication, modality, appropriateness source, medical-necessity caveat, and receipt.
- `imaging.priorauth_scheduling_packet` (49/50): Coordinate imaging scheduling with payer prior-auth status, modality, facility, timing, and receipt.
- `imaging.contrast_allergy_kidney_screen_packet` (50/50): Screen contrast use with allergy/kidney-risk caveat, medication/history scope, radiology review, and receipt.
- `imaging.radiation_safety_consent_packet` (49/50): Prepare radiation-safety consent with modality, dose caveat, pregnancy/status boundary, alternatives note, and receipt.
- `imaging.mri_implant_safety_packet` (50/50): Screen MRI safety with implant/device status, contrast caveat, radiology review owner, and receipt.
- `imaging.incidental_finding_followup_packet` (50/50): Route incidental finding follow-ups with result scope, clinician owner, patient notification boundary, timing, and receipt.
- `imaging.image_record_release_packet` (49/50): Release imaging records with requester identity, data class, image/report scope, exchange method, and receipt.
- `clinicalorder.provider_order_validation_packet` (50/50): Validate clinical orders with ordering provider, patient identity, order type, authorization boundary, and receipt.
- `clinicalorder.standing_order_protocol_packet` (49/50): Review standing orders with protocol source, eligible population, expiration, supervising clinician, and receipt.
- `clinicalorder.order_change_cancellation_packet` (49/50): Process order changes or cancellations with order version, requester, impacted appointments/specimens, notice, and receipt.
- `clinicalorder.patient_preparation_instruction_packet` (48/50): Send test/imaging prep instructions with source, appointment, fasting/medication caveat, message consent, and receipt.
- `results.abnormal_result_followup_packet` (50/50): Route abnormal-result follow-ups with clinician owner, result scope, patient-notification boundary, timing, and receipt.
- `results.correction_addendum_packet` (49/50): Track result corrections and addenda with original result, correction reason, notification list, release status, and receipt.
- `results.fhir_exchange_packet` (49/50): Exchange diagnostic results with FHIR resource scope, USCDI data class, recipient, security boundary, and receipt.
- `referral.specialist_referral_intake_packet` (49/50): Prepare specialist referrals with reason, supporting records, patient consent, scheduling status, and receipt.
- `referral.closed_loop_status_packet` (50/50): Track referral status with receiving provider, appointment/result return, closed-loop state, exchange method, and receipt.
- `careops.care_gap_diagnostic_recall_packet` (49/50): Send diagnostic care-gap recalls with due-test source, eligibility caveat, message consent, and receipt.

## Highest-Fit Candidates

- `clinicalorder.provider_order_validation_packet` - Clinical Order Provider Validation Packet
- `imaging.contrast_allergy_kidney_screen_packet` - Imaging Contrast Allergy Kidney Screen Packet
- `imaging.incidental_finding_followup_packet` - Imaging Incidental Finding Follow-Up Packet
- `imaging.mri_implant_safety_packet` - MRI Implant Safety Packet
- `imaging.order_appropriateness_packet` - Imaging Order Appropriateness Packet
- `laboratory.clia_quality_control_exception_packet` - Laboratory CLIA Quality Control Exception Packet
- `laboratory.critical_value_escalation_packet` - Laboratory Critical Value Escalation Packet
- `laboratory.order_medical_necessity_packet` - Laboratory Order Medical Necessity Packet
- `laboratory.patient_lab_result_release_packet` - Patient Laboratory Result Release Packet
- `laboratory.specimen_collection_label_packet` - Laboratory Specimen Collection Label Packet
- `referral.closed_loop_status_packet` - Closed-Loop Referral Status Packet
- `results.abnormal_result_followup_packet` - Abnormal Result Follow-Up Packet

## Teleon Takeaways

- Laboratory workflows need order, specimen, accession, CLIA/QC, critical-value,
  reference-range, sendout, patient-access, and privacy receipts.
- Imaging workflows need appropriateness, prior authorization, safety screens,
  contrast/radiation/MRI caveats, incidental finding, and image-release receipts.
- Clinical order workflows need ordering-provider identity, protocol/version,
  downstream impact, patient instruction, security, and notice receipts.
- Results and referral workflows need abnormal-result follow-up, correction,
  FHIR exchange, record scope, specialist handoff, closed-loop status, care-gap,
  and patient communication receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, MedlinePlus, CDC, LOINC, HL7,
  ONC, FDA, ACR, RadiologyInfo, HealthCare.gov, HHS, OSHA, NIST, Twilio, cloud
  resource, paid API, secret, browser, container, LIMS, LIS, RIS, PACS, EHR,
  imaging scheduler, lab instrument, payer portal, referral network, messaging
  system, or production care-operations system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any laboratory, imaging, order, result,
  referral, interoperability, scheduling, payer, messaging, or production care
  operations integration is configured or healthy.
