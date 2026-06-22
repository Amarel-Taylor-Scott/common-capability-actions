#!/usr/bin/env python3
"""Append Batch 150 remote patient monitoring medication, connected device, benefit, authorization, adverse-event, messaging, and recall actions."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from batch112_pharmacy_clinical_services_update import (
    ALLOWED_CATEGORIES,
    ROOT,
    WORKSPACE,
    append_patterns,
    contract,
    load_actions,
    read_json,
    score,
    top_actions,
    write_actions,
    write_json,
    write_quarantine_report,
    write_top_reports,
)

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 150
SLICE = "remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows"
REPORT = "remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("medicare.telehealth", "Medicare Telehealth", "https://www.medicare.gov/coverage/telehealth", "Medicare.gov", "Official Medicare telehealth coverage context."),
    ("medicare.chronic_care_management", "Medicare Chronic Care Management Services", "https://www.medicare.gov/coverage/chronic-care-management-services", "Medicare.gov", "Official Medicare chronic care management services coverage context."),
    ("medicare.durable_medical_equipment", "Medicare Durable Medical Equipment Coverage", "https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage", "Medicare.gov", "Official Medicare durable medical equipment coverage context."),
    ("cms.medicare_coverage_database", "CMS Medicare Coverage Database", "https://www.cms.gov/medicare-coverage-database/", "Centers for Medicare & Medicaid Services", "Official CMS Medicare coverage database entry point."),
    ("fda.digital_health_center", "FDA Digital Health Center Of Excellence", "https://www.fda.gov/medical-devices/digital-health-center-excellence", "FDA", "Official FDA digital health context."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.maude", "FDA MAUDE Adverse Event Report Database", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm", "FDA", "Official FDA MAUDE medical device adverse event report database context."),
    ("fda.cdrh_device_advice", "FDA Device Advice", "https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance", "FDA", "Official FDA CDRH device advice context."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("hhs.health_it_privacy_security", "HealthIT.gov Privacy, Security, And HIPAA", "https://www.healthit.gov/topic/privacy-security-and-hipaa", "Office of the National Coordinator for Health IT", "Official HealthIT.gov privacy, security, and HIPAA context for health information technology."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
]

URLS = {source_id: url for source_id, _, url, _, _ in SOURCES}


def src(*source_ids: str) -> list[str]:
    return [URLS[source_id] for source_id in source_ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": source_id, "title": title, "url": url, "publisher": publisher, "source_type": "official_or_primary_docs", "notes": notes}
        for source_id, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"],
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"],
        "agent_interfaces": ["HTTP API", "MCP tool", "webhook", "dashboard action"],
        "deterministic_first_path": "collect_remote_patient_monitoring_medication_connected_device_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_remote_patient_monitoring_medication_connected_device_benefit_authorization_adverse_event_message_or_recall_decision_to_clinician_pharmacist_device_team_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_device_observation_medication_benefit_authorization_adverse_event_message_or_recall_scope_recorded",
            "clinical_privacy_financial_device_safety_medication_error_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_device_observation_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_remote_patient_monitoring_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_remote_patient_monitoring_medication_connected_device_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_remote_patient_monitoring_medication_connected_device_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_device_observation_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_remote_patient_monitoring_medication_connected_device_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_device_observation_medication_benefit_authorization_message_recall_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"],
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "rpm.patient_device_onboarding_consent_packet", "name": "RPM Patient Device Onboarding Consent Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.telehealth", "hhs.health_it_privacy_security", "hhs.hipaa_privacy_rule"], "one": "Prepare RPM patient-device onboarding packets with device/source scope, patient consent, data-sharing boundary, and review receipt.", "problem": "Agents need patient, device, consent, privacy, and reviewer receipts before enabling remote monitoring workflows.", "receipts": ["patient_ref", "device_ref", "consent_status", "data_sharing_scope", "review_status", "decision"]},
    {"id": "rpm.connected_device_identity_match_packet", "name": "Connected Device Identity Match Packet", "cat": "data_validation", "score": 50, "sources": ["fda.medical_devices", "hhs.hipaa_security_rule", "nist.privacy_framework"], "one": "Validate connected-device identity with patient/source scope, device serial or identifier, enrollment match, and receipt.", "problem": "Agents need patient/device matching receipts before trusting remote observations or routing interventions.", "receipts": ["patient_ref", "device_ref", "device_identifier_scope", "enrollment_match_status", "review_status", "decision"]},
    {"id": "rpm.device_data_quality_gap_packet", "name": "RPM Device Data Quality Gap Packet", "cat": "data_validation", "score": 49, "sources": ["fda.digital_health_center", "fda.medical_devices", "hhs.health_it_privacy_security"], "one": "Detect RPM device data-quality gaps with observation/source scope, missing-data window, patient-contact boundary, and receipt.", "problem": "Agents need data-quality, missing-window, device, and contact-boundary receipts before escalating RPM nontransmission.", "receipts": ["patient_ref", "device_ref", "observation_scope", "missing_data_window", "contact_boundary", "decision"]},
    {"id": "rpm.threshold_protocol_configuration_packet", "name": "RPM Threshold Protocol Configuration Packet", "cat": "human_approval_review", "score": 50, "sources": ["medicare.chronic_care_management", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare RPM threshold protocol packets with condition/source scope, medication context, alert thresholds, reviewer approval, and receipt.", "problem": "Agents need condition, medication, threshold, and reviewer receipts before using RPM alerts for medication escalation.", "receipts": ["patient_ref", "condition_ref", "medication_scope", "threshold_scope", "review_status", "decision"]},
    {"id": "rpm.medication_parameter_escalation_packet", "name": "RPM Medication Parameter Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_reactions", "fda.medwatch"], "one": "Route RPM medication-parameter escalations with observation/source scope, medication exposure, severity, and clinician/pharmacist receipt.", "problem": "Agents need observation, medication, severity, and reviewer receipts before routing RPM medication interventions.", "receipts": ["patient_ref", "observation_ref", "medication_exposure_scope", "severity_scope", "review_status", "decision"]},
    {"id": "connecteddevice.blood_pressure_cuff_medication_packet", "name": "Connected Blood Pressure Cuff Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medical_devices", "dailymed.labels", "medlineplus.drug_information"], "one": "Route connected blood-pressure cuff packets with reading/source scope, antihypertensive context, repeat-measure caveat, and receipt.", "problem": "Agents need reading, device, medication, repeat-measure, and reviewer receipts before routing blood-pressure medication concerns.", "receipts": ["patient_ref", "device_ref", "reading_scope", "medication_scope", "repeat_measure_status", "decision"]},
    {"id": "connecteddevice.weight_scale_diuretic_packet", "name": "Connected Weight Scale Diuretic Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medical_devices", "dailymed.labels", "medicare.chronic_care_management"], "one": "Route connected weight-scale packets with weight-trend/source scope, diuretic context, symptom caveat, and review receipt.", "problem": "Agents need weight trend, medication, symptom, and reviewer receipts before routing diuretic-related RPM actions.", "receipts": ["patient_ref", "device_ref", "weight_trend_scope", "diuretic_scope", "symptom_scope", "review_status", "decision"]},
    {"id": "connecteddevice.pulse_ox_respiratory_medication_packet", "name": "Connected Pulse Ox Respiratory Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.medical_devices", "dailymed.labels", "medlineplus.drug_reactions"], "one": "Route connected pulse-ox packets with oxygen-saturation/source scope, respiratory medication context, symptom caveat, and receipt.", "problem": "Agents need device, saturation, medication, symptom, and reviewer receipts before routing respiratory medication concerns.", "receipts": ["patient_ref", "device_ref", "saturation_scope", "respiratory_medication_scope", "symptom_scope", "decision"]},
    {"id": "connecteddevice.glucose_meter_insulin_packet", "name": "Connected Glucose Meter Insulin Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medical_devices", "dailymed.labels", "fda.medwatch"], "one": "Route connected glucose meter packets with glucose trend/source scope, insulin context, hypoglycemia boundary, and receipt.", "problem": "Agents need glucose, insulin, hypoglycemia, and reviewer receipts before routing RPM diabetes medication follow-up.", "receipts": ["patient_ref", "device_ref", "glucose_trend_scope", "insulin_scope", "hypoglycemia_boundary", "review_status", "decision"]},
    {"id": "connecteddevice.wearable_arrhythmia_medication_packet", "name": "Connected Wearable Arrhythmia Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.digital_health_center", "fda.medical_devices", "dailymed.labels"], "one": "Route wearable arrhythmia medication packets with signal/source scope, medication context, artifact caveat, and clinician review receipt.", "problem": "Agents need wearable signal, medication, artifact, and clinician receipts before routing arrhythmia-related medication concerns.", "receipts": ["patient_ref", "device_ref", "signal_scope", "medication_scope", "artifact_caveat_status", "review_status", "decision"]},
    {"id": "digitalhealth.device_observation_mapping_packet", "name": "Digital Health Observation Mapping Packet", "cat": "data_validation", "score": 49, "sources": ["fda.digital_health_center", "hhs.health_it_privacy_security", "nlm.rxnorm"], "one": "Map digital-health observations with device/source scope, clinical observation type, medication vocabulary link, and receipt.", "problem": "Agents need typed observation and medication-vocabulary receipts before summarizing RPM medication context.", "receipts": ["patient_ref", "device_ref", "observation_type_scope", "medication_vocabulary_scope", "mapping_status", "decision"]},
    {"id": "digitalhealth.software_update_validation_packet", "name": "Digital Health Software Update Validation Packet", "cat": "security_compliance", "score": 48, "sources": ["fda.digital_health_center", "fda.medical_devices", "hhs.hipaa_security_rule"], "one": "Validate digital-health software updates with device/app source scope, version, change caveat, data-continuity status, and receipt.", "problem": "Agents need version, device/app, continuity, and security receipts before trusting post-update RPM data.", "receipts": ["device_ref", "software_ref", "version_scope", "change_scope", "data_continuity_status", "decision"]},
    {"id": "rpmbenefits.remote_monitoring_coverage_packet", "name": "Remote Monitoring Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.telehealth", "cms.medicare_coverage_database", "healthcaregov.prior_authorization"], "one": "Prepare remote monitoring coverage packets with service/source scope, device or data requirements, payer caveat, and receipt.", "problem": "Agents need service, device, data, payer, and evidence receipts before routing RPM coverage work.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "device_data_scope", "payer_status", "decision"]},
    {"id": "rpmbenefits.chronic_care_linkage_packet", "name": "RPM Chronic Care Linkage Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.chronic_care_management", "medicare.telehealth", "hhs.hipaa_privacy_rule"], "one": "Prepare RPM chronic-care linkage packets with condition/source scope, care-plan status, patient consent, and receipt.", "problem": "Agents need condition, care-plan, consent, and service-boundary receipts before routing chronic-care-linked RPM tasks.", "receipts": ["patient_ref", "condition_ref", "care_plan_status", "consent_status", "service_boundary_scope", "decision"]},
    {"id": "rpmauth.connected_device_prior_authorization_packet", "name": "Connected Device Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.durable_medical_equipment", "fda.medical_devices"], "one": "Prepare connected-device prior authorization packets with device/source scope, medical necessity evidence, supplier status, and payer receipt.", "problem": "Agents need device, evidence, supplier, and payer receipts before routing connected-device authorizations.", "receipts": ["patient_ref", "authorization_ref", "device_scope", "medical_necessity_scope", "supplier_status", "decision"]},
    {"id": "rpmauth.telehealth_rpm_service_authorization_packet", "name": "Telehealth RPM Service Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.telehealth", "healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule"], "one": "Prepare telehealth/RPM service authorization packets with service/source scope, clinical evidence, patient consent, payer status, and receipt.", "problem": "Agents need service, evidence, consent, and payer receipts before routing RPM service authorization.", "receipts": ["patient_ref", "authorization_ref", "service_scope", "evidence_status", "consent_status", "payer_scope", "decision"]},
    {"id": "rpmadverseevent.device_reading_safety_event_packet", "name": "RPM Device Reading Safety Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.maude", "fda.medwatch", "fda.medical_devices"], "one": "Route RPM device-reading safety events with device/source scope, reading anomaly, patient harm caveat, and reviewer receipt.", "problem": "Agents need device, reading anomaly, harm, and reviewer receipts before routing possible RPM device safety events.", "receipts": ["patient_ref", "device_ref", "reading_anomaly_scope", "harm_status", "reporting_context", "review_status", "decision"]},
    {"id": "rpmadverseevent.medication_adjustment_event_packet", "name": "RPM Medication Adjustment Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "medlineplus.drug_reactions"], "one": "Route medication adjustment events from RPM readings with medication/source scope, observation trigger, symptom severity, and receipt.", "problem": "Agents need medication, observation, symptom, severity, and reviewer receipts before routing RPM-driven medication adjustment follow-up.", "receipts": ["patient_ref", "medication_ref", "observation_trigger_scope", "symptom_scope", "severity_scope", "review_status", "decision"]},
    {"id": "rpmadverseevent.device_cybersecurity_safety_packet", "name": "RPM Device Cybersecurity Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["hhs.health_it_privacy_security", "hhs.hipaa_security_rule", "fda.digital_health_center"], "one": "Route RPM device cybersecurity safety packets with device/app source scope, access anomaly, data-integrity caveat, and receipt.", "problem": "Agents need device, access, data-integrity, and security receipts before trusting or acting on suspect RPM data.", "receipts": ["device_ref", "software_ref", "access_anomaly_scope", "data_integrity_scope", "review_status", "decision"]},
    {"id": "rpmmessaging.abnormal_reading_patient_message_packet", "name": "Abnormal RPM Reading Patient Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medicare.telehealth"], "one": "Prepare abnormal-reading patient messages with observation/source scope, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need observation, recipient, privacy, and opt-out receipts before sending RPM alert messages.", "receipts": ["patient_ref", "observation_ref", "authorized_recipient", "message_status", "opt_out_status", "decision"]},
    {"id": "rpmmessaging.device_setup_reminder_packet", "name": "RPM Device Setup Reminder Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "fda.medical_devices"], "one": "Prepare RPM device setup reminders with device/source scope, authorized recipient, setup boundary, opt-out, and receipt.", "problem": "Agents need device, recipient, privacy, and opt-out receipts before sending device setup reminders.", "receipts": ["patient_ref", "device_ref", "authorized_recipient", "setup_scope", "message_status", "opt_out_status", "decision"]},
    {"id": "rpmmessaging.medication_adherence_prompt_packet", "name": "RPM Medication Adherence Prompt Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "cdc.medication_safety"], "one": "Prepare RPM medication-adherence prompts with medication/source scope, adherence signal, authorized recipient, opt-out, and receipt.", "problem": "Agents need medication, adherence, recipient, privacy, and opt-out receipts before sending RPM medication prompts.", "receipts": ["patient_ref", "medication_ref", "adherence_signal_scope", "authorized_recipient", "message_status", "opt_out_status", "decision"]},
    {"id": "rpmrecall.connected_device_recall_notice_packet", "name": "Connected Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts", "fda.medical_devices"], "one": "Prepare connected-device recall notices with FDA source scope, device match, patient exposure match, authorized recipient, and receipt.", "problem": "Agents need recall, device, exposure, recipient, and reviewer receipts before notifying RPM patients about device recalls.", "receipts": ["patient_ref", "device_ref", "recall_scope", "device_match_status", "exposure_match_status", "message_status", "decision"]},
    {"id": "rpmrecall.sensor_app_safety_alert_packet", "name": "Sensor App Safety Alert Packet", "cat": "notification_alerting", "score": 49, "sources": ["fda.digital_health_center", "fda.recalls_market_withdrawals_safety_alerts", "hhs.health_it_privacy_security"], "one": "Prepare sensor/app safety alerts with device/app source scope, affected version, data-integrity caveat, authorized recipient, and receipt.", "problem": "Agents need app, version, data-integrity, recipient, and reviewer receipts before sending digital-health safety alerts.", "receipts": ["patient_ref", "software_ref", "affected_version_scope", "data_integrity_scope", "message_status", "decision"]},
    {"id": "digitalhealth.data_privacy_access_review_packet", "name": "Digital Health Data Privacy Access Review Packet", "cat": "security_compliance", "score": 50, "sources": ["hhs.health_it_privacy_security", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Review digital-health data access with patient/source scope, app/device integration, recipient role, minimum-necessary caveat, and receipt.", "problem": "Agents need data-access, recipient-role, integration, and privacy receipts before exposing RPM medication or device data.", "receipts": ["patient_ref", "integration_ref", "recipient_role_scope", "minimum_necessary_scope", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "RPM onboarding, device identity, data-quality, threshold protocol, or medication parameter escalation completed without patient/device/source/consent/reviewer receipt", "url": URLS["medicare.telehealth"], "reason": "RPM workflows require patient identity, device identity, consent, data-sharing, threshold, observation, medication, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use patient device onboarding, connected-device identity match, data-quality gap, threshold protocol, and medication parameter escalation packets."},
    {"item": "Connected blood-pressure, weight, pulse-ox, glucose, wearable, or observation mapping workflow completed without device/source/reading/medication/artifact/reviewer receipt", "url": URLS["fda.medical_devices"], "reason": "Connected-device medication workflows need device, reading, medication, artifact, repeat-measure, and clinician/pharmacist review receipts.", "risk": "unsafe", "safe_alternative": "Use connected-device blood pressure, weight-scale, pulse-ox, glucose, wearable, and observation-mapping packets."},
    {"item": "RPM benefit, chronic-care linkage, connected-device authorization, or telehealth/RPM service authorization completed without service/device/source/evidence/consent/payer receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "RPM benefit and authorization workflows can create financial or access risk without service, device, evidence, consent, payer, and care-plan boundaries.", "risk": "financial", "safe_alternative": "Use RPM coverage, chronic-care linkage, connected-device prior authorization, and telehealth RPM service authorization packets."},
    {"item": "RPM device reading safety event, medication adjustment event, cybersecurity safety event, or software update validation completed without source/device/version/data-integrity/severity/reviewer receipt", "url": URLS["fda.maude"], "reason": "RPM safety and data-integrity workflows need FDA/device source, version, observation, symptom, harm, cybersecurity, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use device reading safety event, medication adjustment event, cybersecurity safety, and software update validation packets."},
    {"item": "RPM abnormal-reading message, setup reminder, adherence prompt, device recall, app safety alert, or data privacy review completed without authorized-recipient/opt-out/FDA/source/access/reviewer receipt", "url": URLS["fda.medical_device_recalls"], "reason": "RPM messaging, recall, and privacy workflows require recipient, opt-out, FDA source, device/app matching, data access, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use abnormal-reading message, setup reminder, adherence prompt, connected-device recall, sensor/app safety alert, and data privacy access review packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")
    missing_sources = sorted({source for spec in SPECS for source in spec["sources"] if source not in URLS})
    if missing_sources:
        raise SystemExit(f"missing source definitions: {missing_sources}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 150 - Remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for Medicare telehealth, chronic care management and DME; CMS Medicare Coverage Database; FDA digital health, medical devices, MAUDE, device advice, device recalls, MedWatch, medication errors, drug recalls and safety alerts; HealthIT.gov privacy/security/HIPAA; HHS HIPAA; NIST Privacy Framework; DailyMed; RxNorm; MedlinePlus; CDC medication safety; HealthCare.gov prior authorization; and Twilio messaging contexts.\n\n{rows}\n")
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", [
        "RPM patient device onboarding identity data quality and threshold workflow",
        "connected device blood pressure weight pulse ox glucose wearable and medication workflow",
        "RPM benefit chronic-care connected-device and service authorization workflow",
        "RPM device reading medication adjustment cybersecurity and software update workflow",
        "RPM patient messaging device recall app safety alert and data privacy workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "RPM device onboarding endpoint",
        "RPM observation threshold endpoint",
        "connected-device medication escalation endpoint",
        "RPM authorization endpoint",
        "RPM device recall endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "RPM observation data-quality worker",
        "connected-device medication escalation worker",
        "RPM device authorization worker",
        "RPM adverse-event data-integrity worker",
        "RPM recall and patient-message worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "RPM observation medication reviewer",
        "connected-device identity reviewer",
        "RPM coverage authorization reviewer",
        "RPM device safety event reviewer",
        "RPM privacy access reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "remote patient monitoring MCP tool",
        "connected medical device MCP tool",
        "RPM authorization MCP tool",
        "RPM adverse-event MCP tool",
        "RPM recall MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.remote_patient_monitoring_medication_management_connected_devices_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Remote Patient Monitoring Medication Management, Connected Devices, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 150 completed: `{NOW}`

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

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 150 Expansion"
    text = path.read_text() if path.exists() else "# Remote Patient Monitoring / Connected Device / Medication / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 150 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 150 added remote patient monitoring medication management, connected
device, benefit, authorization, adverse-event, patient messaging, and recall
workflow actions. High-fit additions include RPM onboarding, device identity,
data-quality gaps, threshold protocols, medication-parameter escalation,
connected blood-pressure, weight-scale, pulse-ox, glucose, wearable arrhythmia,
observation mapping, software-update validation, RPM coverage, chronic-care
linkage, connected-device authorization, telehealth/RPM authorization, device
reading safety events, medication adjustment events, cybersecurity safety,
abnormal-reading messages, setup reminders, adherence prompts, device recalls,
sensor/app safety alerts, and data privacy access review.

Strategic finding:

Teleon should treat RPM and connected-device medication management as patient,
device, observation, consent, data quality, threshold, medication exposure,
clinical review, device safety, cybersecurity, payer, authorization,
authorized-recipient, opt-out, recall, and privacy receipt work. Agents need
these receipts before summarizing, messaging, escalating, authorizing, trusting,
or acting on remote monitoring data.

No packages were installed. No Medicare, CMS, FDA, HealthIT.gov, HHS, NIST,
DailyMed, RxNorm, MedlinePlus, CDC, HealthCare.gov, Twilio, cloud, paid API,
secret, browser, container, RPM platform, connected device, mobile app, EHR,
payer portal, authorization platform, messaging platform, or production care
system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "Medicare telehealth, chronic care management and DME; CMS Medicare Coverage Database; FDA digital health, devices, MAUDE, device advice, recalls, MedWatch, medication errors and safety alerts; HealthIT.gov privacy/security/HIPAA; HHS HIPAA; NIST Privacy Framework; DailyMed; RxNorm; MedlinePlus; CDC medication safety; HealthCare.gov prior authorization; and Twilio messaging sources",
        "RPM setup and data integrity covering onboarding, device identity, data-quality gaps, threshold protocols, observation mapping, software updates and privacy access review",
        "Connected-device medication, benefit, authorization, adverse-event, messaging and recall workflows covering blood pressure, weight, pulse ox, glucose, wearables, coverage, chronic-care linkage, device safety, cybersecurity, messages and recalls",
    ]
    state["batch_150"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_150"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 150 - Remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/{PATTERNS}`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/{REPORT}`.
- Added `use-cases/{USE_CASE}`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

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

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Medicare, CMS, FDA, HealthIT.gov, HHS, NIST, DailyMed, RxNorm,
  MedlinePlus, CDC, HealthCare.gov, Twilio, cloud resource, paid API, secret,
  browser, container, RPM platform, connected device, mobile app, EHR, payer
  portal, authorization platform, messaging platform, or production care system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 150" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 150

Completed remote patient monitoring medication management, connected devices,
benefits, authorization, adverse-event, patient messaging, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit RPM medication, connected-device, benefit, authorization,
adverse-event, messaging, and recall candidates:

- `rpm.patient_device_onboarding_consent_packet`
- `rpm.connected_device_identity_match_packet`
- `rpm.threshold_protocol_configuration_packet`
- `rpm.medication_parameter_escalation_packet`
- `connecteddevice.glucose_meter_insulin_packet`
- `digitalhealth.software_update_validation_packet`
- `rpmbenefits.remote_monitoring_coverage_packet`
- `rpmauth.connected_device_prior_authorization_packet`
- `rpmadverseevent.device_reading_safety_event_packet`
- `rpmrecall.connected_device_recall_notice_packet`
- `digitalhealth.data_privacy_access_review_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def preflight() -> None:
    actions = load_actions()
    existing_ids = {action["action_id"] for action in actions}
    proposed_ids = [action["action_id"] for action in ACTIONS]
    duplicate_proposed = sorted({aid for aid in proposed_ids if proposed_ids.count(aid) > 1})
    collisions = sorted([aid for aid in proposed_ids if aid in existing_ids])
    source_data = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    existing_sources = {source["source_id"] for source in source_data["sources"]}
    proposed_sources = [source["source_id"] for source in source_entries()]
    duplicate_sources = sorted({sid for sid in proposed_sources if proposed_sources.count(sid) > 1})
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    print(json.dumps({
        "batch": BATCH,
        "proposed_action_count": len(ACTIONS),
        "duplicate_proposed_actions": duplicate_proposed,
        "action_collisions": collisions,
        "proposed_source_count": len(proposed_sources),
        "duplicate_proposed_sources": duplicate_sources,
        "existing_source_ids_reused": len([sid for sid in proposed_sources if sid in existing_sources]),
        "net_new_sources": len([sid for sid in proposed_sources if sid not in existing_sources]),
        "proposed_quarantine_count": len(QUARANTINE),
        "invalid_categories": invalid,
    }, indent=2))
    if duplicate_proposed or collisions or duplicate_sources or invalid:
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    if args.preflight:
        preflight()
        return

    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "slice": SLICE,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "added_sources": added_sources,
        "added_quarantine": added_quarantine,
        "total_actions": len(actions),
        "total_sources": source_count,
        "total_quarantine": quarantine_count,
    }, indent=2))


if __name__ == "__main__":
    main()
