# Remote Patient Monitoring Medication Management, Connected Devices, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 150 completed: `2026-06-10T15:22:13Z`

This slice adds RPM patient/device onboarding, connected-device identity
matching, device data-quality gaps, threshold protocols, medication-parameter
escalations, connected blood-pressure cuff, weight-scale, pulse-ox, glucose
meter, wearable arrhythmia, observation mapping, software-update validation,
coverage, chronic-care linkage, connected-device prior authorization,
telehealth/RPM service authorization, device-reading safety events, medication
adjustment events, device cybersecurity safety, abnormal-reading messages,
device setup reminders, medication-adherence prompts, connected-device recalls,
sensor/app safety alerts, and digital-health data privacy access review.

## Sources

- Medicare Telehealth: https://www.medicare.gov/coverage/telehealth
- Medicare Chronic Care Management Services: https://www.medicare.gov/coverage/chronic-care-management-services
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- CMS Medicare Coverage Database: https://www.cms.gov/medicare-coverage-database/
- FDA Digital Health Center Of Excellence: https://www.fda.gov/medical-devices/digital-health-center-excellence
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA MAUDE Adverse Event Report Database: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm
- FDA Device Advice: https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- HealthIT.gov Privacy, Security, And HIPAA: https://www.healthit.gov/topic/privacy-security-and-hipaa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `rpm.patient_device_onboarding_consent_packet` (50/50): Prepare RPM patient-device onboarding packets with device/source scope, patient consent, data-sharing boundary, and review receipt.
- `rpm.connected_device_identity_match_packet` (50/50): Validate connected-device identity with patient/source scope, device serial or identifier, enrollment match, and receipt.
- `rpm.device_data_quality_gap_packet` (49/50): Detect RPM device data-quality gaps with observation/source scope, missing-data window, patient-contact boundary, and receipt.
- `rpm.threshold_protocol_configuration_packet` (50/50): Prepare RPM threshold protocol packets with condition/source scope, medication context, alert thresholds, reviewer approval, and receipt.
- `rpm.medication_parameter_escalation_packet` (50/50): Route RPM medication-parameter escalations with observation/source scope, medication exposure, severity, and clinician/pharmacist receipt.
- `connecteddevice.blood_pressure_cuff_medication_packet` (49/50): Route connected blood-pressure cuff packets with reading/source scope, antihypertensive context, repeat-measure caveat, and receipt.
- `connecteddevice.weight_scale_diuretic_packet` (49/50): Route connected weight-scale packets with weight-trend/source scope, diuretic context, symptom caveat, and review receipt.
- `connecteddevice.pulse_ox_respiratory_medication_packet` (49/50): Route connected pulse-ox packets with oxygen-saturation/source scope, respiratory medication context, symptom caveat, and receipt.
- `connecteddevice.glucose_meter_insulin_packet` (50/50): Route connected glucose meter packets with glucose trend/source scope, insulin context, hypoglycemia boundary, and receipt.
- `connecteddevice.wearable_arrhythmia_medication_packet` (49/50): Route wearable arrhythmia medication packets with signal/source scope, medication context, artifact caveat, and clinician review receipt.
- `digitalhealth.device_observation_mapping_packet` (49/50): Map digital-health observations with device/source scope, clinical observation type, medication vocabulary link, and receipt.
- `digitalhealth.software_update_validation_packet` (48/50): Validate digital-health software updates with device/app source scope, version, change caveat, data-continuity status, and receipt.
- `rpmbenefits.remote_monitoring_coverage_packet` (49/50): Prepare remote monitoring coverage packets with service/source scope, device or data requirements, payer caveat, and receipt.
- `rpmbenefits.chronic_care_linkage_packet` (48/50): Prepare RPM chronic-care linkage packets with condition/source scope, care-plan status, patient consent, and receipt.
- `rpmauth.connected_device_prior_authorization_packet` (49/50): Prepare connected-device prior authorization packets with device/source scope, medical necessity evidence, supplier status, and payer receipt.
- `rpmauth.telehealth_rpm_service_authorization_packet` (49/50): Prepare telehealth/RPM service authorization packets with service/source scope, clinical evidence, patient consent, payer status, and receipt.
- `rpmadverseevent.device_reading_safety_event_packet` (50/50): Route RPM device-reading safety events with device/source scope, reading anomaly, patient harm caveat, and reviewer receipt.
- `rpmadverseevent.medication_adjustment_event_packet` (50/50): Route medication adjustment events from RPM readings with medication/source scope, observation trigger, symptom severity, and receipt.
- `rpmadverseevent.device_cybersecurity_safety_packet` (49/50): Route RPM device cybersecurity safety packets with device/app source scope, access anomaly, data-integrity caveat, and receipt.
- `rpmmessaging.abnormal_reading_patient_message_packet` (48/50): Prepare abnormal-reading patient messages with observation/source scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `rpmmessaging.device_setup_reminder_packet` (48/50): Prepare RPM device setup reminders with device/source scope, authorized recipient, setup boundary, opt-out, and receipt.
- `rpmmessaging.medication_adherence_prompt_packet` (48/50): Prepare RPM medication-adherence prompts with medication/source scope, adherence signal, authorized recipient, opt-out, and receipt.
- `rpmrecall.connected_device_recall_notice_packet` (50/50): Prepare connected-device recall notices with FDA source scope, device match, patient exposure match, authorized recipient, and receipt.
- `rpmrecall.sensor_app_safety_alert_packet` (49/50): Prepare sensor/app safety alerts with device/app source scope, affected version, data-integrity caveat, authorized recipient, and receipt.
- `digitalhealth.data_privacy_access_review_packet` (50/50): Review digital-health data access with patient/source scope, app/device integration, recipient role, minimum-necessary caveat, and receipt.

## Highest-Fit Candidates

- `connecteddevice.glucose_meter_insulin_packet` - Connected Glucose Meter Insulin Packet
- `digitalhealth.data_privacy_access_review_packet` - Digital Health Data Privacy Access Review Packet
- `rpm.connected_device_identity_match_packet` - Connected Device Identity Match Packet
- `rpm.medication_parameter_escalation_packet` - RPM Medication Parameter Escalation Packet
- `rpm.patient_device_onboarding_consent_packet` - RPM Patient Device Onboarding Consent Packet
- `rpm.threshold_protocol_configuration_packet` - RPM Threshold Protocol Configuration Packet
- `rpmadverseevent.device_reading_safety_event_packet` - RPM Device Reading Safety Event Packet
- `rpmadverseevent.medication_adjustment_event_packet` - RPM Medication Adjustment Event Packet
- `rpmrecall.connected_device_recall_notice_packet` - Connected Device Recall Notice Packet
- `connecteddevice.blood_pressure_cuff_medication_packet` - Connected Blood Pressure Cuff Medication Packet
- `connecteddevice.pulse_ox_respiratory_medication_packet` - Connected Pulse Ox Respiratory Medication Packet
- `connecteddevice.wearable_arrhythmia_medication_packet` - Connected Wearable Arrhythmia Medication Packet

## Teleon Takeaways

- RPM onboarding and data workflows need patient, device, consent,
  data-sharing, device identity, data-quality, threshold, observation, and
  reviewer receipts.
- Connected-device medication workflows need reading, trend, medication,
  repeat-measure, artifact, symptom, severity, and clinician/pharmacist review
  receipts.
- Benefit and authorization workflows need service, device, chronic-care,
  evidence, consent, medical necessity, supplier, payer, and care-plan
  receipts.
- Adverse-event, cybersecurity, messaging, recall, and privacy workflows need
  FDA source, device/app version, observation, harm, data-integrity,
  authorized-recipient, opt-out, and reviewer receipts.

## Honest Gaps

- No package was installed and no Medicare, CMS, FDA, HealthIT.gov, HHS, NIST,
  DailyMed, RxNorm, MedlinePlus, CDC, HealthCare.gov, Twilio, cloud resource,
  paid API, secret, browser, container, RPM platform, connected device, mobile
  app, EHR, payer portal, authorization platform, messaging platform, or
  production care system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any RPM medication, connected-device,
  benefit, authorization, adverse-event, messaging, recall, or production care
  integration is configured or healthy.
