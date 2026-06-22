# Radiology And Interventional Imaging Pharmacy, Contrast Medications, Sedation Handoffs, Device Supplies, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 143 completed: `2026-06-10T14:26:26Z`

This slice adds radiology contrast allergy histories, renal-function contrast
screens, metformin hold/resume workflows, iodinated contrast dose checks,
gadolinium risk reviews, premedication protocol packets, acute and delayed
contrast reaction workflows, MRI implant/device safety screens, gadolinium
patient instructions, CT contrast substitutions, interventional radiology
sedation and anticoagulant handoffs, post-procedure pain/nausea follow-up,
sedation reversal readiness, power-injector supply checks, catheter/wire lot
traceability, radiopharmaceutical identity, nuclear-medicine extravasation,
imaging contrast coverage, advanced imaging prior authorization, contrast/device
adverse events, post-contrast instruction messages, and contrast/device/supply
recall notices.

## Sources

- ACR Manual On Contrast Media: https://www.acr.org/Clinical-Resources/Contrast-Manual
- RadiologyInfo Contrast Materials: https://www.radiologyinfo.org/en/info/safety-contrast
- RadiologyInfo Radiation Dose: https://www.radiologyinfo.org/en/info/safety-xray
- FDA Medical Imaging: https://www.fda.gov/radiation-emitting-products/medical-imaging
- FDA MRI Safety: https://www.fda.gov/radiation-emitting-products/mri-magnetic-resonance-imaging/mri-safety
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- Medicare Diagnostic Non-Laboratory Tests: https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests
- Medicare Clinical Laboratory Tests: https://www.medicare.gov/coverage/clinical-laboratory-tests
- Medicare Outpatient Hospital Services: https://www.medicare.gov/coverage/outpatient-hospital-services
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- MedlinePlus Kidney Failure: https://medlineplus.gov/kidneyfailure.html
- NIDDK Kidney Failure: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- MedlinePlus Anesthesia: https://medlineplus.gov/anesthesia.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `radiologypharmacy.contrast_allergy_history_packet` (50/50): Prepare contrast allergy histories with reaction/source scope, prior exposure caveat, radiology review, and receipt.
- `radiologypharmacy.renal_function_contrast_screen_packet` (50/50): Screen renal function for contrast with exam/source scope, lab timing caveat, kidney-risk boundary, clinician review, and receipt.
- `radiologypharmacy.metformin_contrast_hold_resume_packet` (49/50): Coordinate metformin hold/resume after contrast with medication/source scope, renal caveat, follow-up lab owner, and receipt.
- `contrastmedication.iodinated_contrast_dose_packet` (50/50): Validate iodinated contrast dose packets with product/source scope, route, weight or protocol caveat, and pharmacist/radiologist review receipt.
- `contrastmedication.gadolinium_contrast_risk_packet` (50/50): Review gadolinium contrast risk with exam/source scope, renal and MRI safety caveats, product class, and receipt.
- `contrastmedication.premedication_protocol_packet` (49/50): Prepare contrast premedication protocol packets with reaction/source scope, medication timing, urgency caveat, and reviewer receipt.
- `contrastreaction.acute_reaction_response_packet` (50/50): Route acute contrast-reaction response packets with reaction/source scope, severity, medication response, escalation owner, and receipt.
- `contrastreaction.delayed_reaction_followup_packet` (48/50): Prepare delayed contrast-reaction follow-up messages with symptom/source scope, return-precaution caveat, authorized recipient, opt-out, and receipt.
- `mri.implant_device_safety_screen_packet` (50/50): Validate MRI implant/device safety screens with device/source scope, MR condition caveat, patient attestation, technologist/radiologist review, and receipt.
- `mri.gadolinium_patient_instruction_packet` (48/50): Prepare gadolinium patient instructions with exam/source scope, renal-risk caveat, authorized recipient, opt-out, and receipt.
- `ct.low_osmolality_contrast_substitution_packet` (49/50): Route CT contrast substitution packets with product/source scope, indication, supply or risk caveat, and radiologist/pharmacist review receipt.
- `ct.oral_contrast_prep_instruction_packet` (48/50): Prepare oral contrast prep instructions with exam/source scope, timing and contraindication caveats, authorized recipient, opt-out, and receipt.
- `interventionalradiology.sedation_medication_handoff_packet` (50/50): Prepare interventional-radiology sedation handoffs with medication/source scope, airway and monitoring caveats, receiving-team owner, and receipt.
- `interventionalradiology.anticoagulant_hold_resume_packet` (50/50): Route IR anticoagulant hold/resume packets with procedure/source scope, bleed/thrombosis caveat, timing, prescriber review, and receipt.
- `interventionalradiology.postprocedure_pain_nausea_packet` (48/50): Coordinate IR post-procedure pain/nausea medication follow-up with symptom/source scope, return precautions, message owner, and receipt.
- `radiologysedation.reversal_agent_readiness_packet` (49/50): Validate radiology sedation reversal-agent readiness with medication/source scope, availability, expiration, location, and receipt.
- `imagingdevice.power_injector_supply_packet` (49/50): Validate power-injector supplies with device/source scope, tubing/syringe lot, expiration, recall caveat, and receipt.
- `imagingdevice.catheter_wire_lot_traceability_packet` (49/50): Track interventional imaging catheter/wire lots with device/source scope, case exposure, recall caveat, and receipt.
- `nuclearmedicine.radiopharmaceutical_identity_packet` (49/50): Validate radiopharmaceutical identity with product/source scope, patient/exam match, dose-time caveat, and receipt.
- `nuclearmedicine.extravasation_event_packet` (49/50): Route nuclear-medicine extravasation events with product/source scope, dose and site caveats, severity review, and receipt.
- `radiologybenefits.imaging_contrast_coverage_packet` (48/50): Prepare imaging contrast coverage packets with exam/source scope, site-of-service and payer caveats, contrast drug status, and receipt.
- `radiologyauth.advanced_imaging_prior_auth_packet` (48/50): Prepare advanced imaging prior-authorization packets with exam/source scope, contrast and clinical evidence, payer caveat, and receipt.
- `radiologyadverseevent.contrast_device_event_packet` (50/50): Route contrast/device adverse-event packets with product or device source scope, severity, exam context, FDA context, and review receipt.
- `radiologymessaging.post_contrast_instruction_packet` (48/50): Prepare post-contrast instruction messages with exam/source scope, hydration or reaction caveat, authorized recipient, opt-out, and receipt.
- `radiologyrecall.contrast_device_supply_recall_notice_packet` (50/50): Prepare radiology contrast/device/supply recall notices with product or device source scope, exam exposure match, authorized message, opt-out, and receipt.

## Highest-Fit Candidates

- `contrastmedication.gadolinium_contrast_risk_packet` - Gadolinium Contrast Risk Packet
- `contrastmedication.iodinated_contrast_dose_packet` - Iodinated Contrast Dose Packet
- `contrastreaction.acute_reaction_response_packet` - Acute Contrast Reaction Response Packet
- `interventionalradiology.anticoagulant_hold_resume_packet` - IR Anticoagulant Hold Resume Packet
- `interventionalradiology.sedation_medication_handoff_packet` - IR Sedation Medication Handoff Packet
- `mri.implant_device_safety_screen_packet` - MRI Implant Device Safety Screen Packet
- `radiologyadverseevent.contrast_device_event_packet` - Contrast Device Event Packet
- `radiologypharmacy.contrast_allergy_history_packet` - Contrast Allergy History Packet
- `radiologypharmacy.renal_function_contrast_screen_packet` - Renal Function Contrast Screen Packet
- `radiologyrecall.contrast_device_supply_recall_notice_packet` - Contrast Device Supply Recall Notice Packet
- `contrastmedication.premedication_protocol_packet` - Contrast Premedication Protocol Packet
- `ct.low_osmolality_contrast_substitution_packet` - Low-Osmolality Contrast Substitution Packet

## Teleon Takeaways

- Radiology contrast workflows need contrast product, reaction history,
  renal/lab, metformin, dose/protocol, route, premedication, and radiologist or
  pharmacist review receipts.
- MRI and interventional imaging workflows need implant/device, MR condition,
  sedation, airway/monitoring, anticoagulant, catheter/wire, and receiving-team
  receipts.
- Nuclear medicine and imaging device workflows need radiopharmaceutical,
  dose-time, power injector, lot, expiration, extravasation, device, and
  case/exam exposure receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  exam, contrast, payer, clinical evidence, FDA source, severity, exposure
  match, authorized-recipient, opt-out, and review receipts.

## Honest Gaps

- No package was installed and no ACR, RadiologyInfo, FDA, Medicare,
  HealthCare.gov, NIDDK, MedlinePlus, DailyMed, RxNorm, HHS, Twilio, cloud
  resource, paid API, secret, browser, container, radiology information system,
  PACS, contrast injector, MRI screening system, nuclear medicine system,
  device inventory, payer portal, authorization platform, messaging platform,
  or production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any radiology pharmacy, contrast
  medication, sedation handoff, device supply, benefit, authorization,
  adverse-event, patient messaging, recall, or production care integration is
  configured or healthy.
