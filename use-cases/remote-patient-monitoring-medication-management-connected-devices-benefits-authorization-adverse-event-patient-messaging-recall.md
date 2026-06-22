# Remote Patient Monitoring / Connected Device / Medication / Benefits / Safety Use Cases

## Batch 150 Expansion

High-fit CapabilityAction families:

- RPM setup and data integrity: patient/device onboarding, identity matching,
  data-quality gaps, threshold protocols, observation mapping, software updates,
  and privacy access review.
- Connected-device medication management: blood pressure, weight, pulse ox,
  glucose, wearable arrhythmia, medication-parameter escalations, and
  medication-adjustment events.
- Benefits and authorization: RPM coverage, chronic-care linkage,
  connected-device prior authorization, and telehealth/RPM service
  authorization.
- Messaging and safety: abnormal-reading messages, device setup reminders,
  medication-adherence prompts, cybersecurity safety, device-reading events,
  connected-device recalls, and sensor/app safety alerts.

Representative Batch 150 action IDs:

- `rpm.patient_device_onboarding_consent_packet`
- `rpm.connected_device_identity_match_packet`
- `rpm.device_data_quality_gap_packet`
- `rpm.threshold_protocol_configuration_packet`
- `rpm.medication_parameter_escalation_packet`
- `connecteddevice.blood_pressure_cuff_medication_packet`
- `connecteddevice.weight_scale_diuretic_packet`
- `connecteddevice.pulse_ox_respiratory_medication_packet`
- `connecteddevice.glucose_meter_insulin_packet`
- `connecteddevice.wearable_arrhythmia_medication_packet`
- `digitalhealth.device_observation_mapping_packet`
- `digitalhealth.software_update_validation_packet`
- `rpmbenefits.remote_monitoring_coverage_packet`
- `rpmbenefits.chronic_care_linkage_packet`
- `rpmauth.connected_device_prior_authorization_packet`
- `rpmauth.telehealth_rpm_service_authorization_packet`
- `rpmadverseevent.device_reading_safety_event_packet`
- `rpmadverseevent.medication_adjustment_event_packet`
- `rpmadverseevent.device_cybersecurity_safety_packet`
- `rpmmessaging.abnormal_reading_patient_message_packet`
- `rpmmessaging.device_setup_reminder_packet`
- `rpmmessaging.medication_adherence_prompt_packet`
- `rpmrecall.connected_device_recall_notice_packet`
- `rpmrecall.sensor_app_safety_alert_packet`
- `digitalhealth.data_privacy_access_review_packet`

Primary Batch 150 report:

```text
/home/username/code_projects/common-capability-actions/reports/remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md
```
