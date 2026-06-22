#!/usr/bin/env python3
"""Append Batch 153 occupational health clinic, workplace injury, testing, benefits, authorization, adverse-event, messaging, and recall actions."""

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
BATCH = 153
SLICE = "occupational health clinic medication management, workplace injury, testing, benefits, authorization, adverse-event, patient messaging, and recall workflows"
NEXT_SLICE = "school health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, family messaging, and recall workflows"
REPORT = "occupational-health-clinic-workplace-injury-testing-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md"
PATTERNS = "occupational-health-clinic-workplace-injury-testing-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json"
USE_CASE = "occupational-health-clinic-workplace-injury-testing-benefits-authorization-adverse-event-patient-messaging-recall.md"

SOURCES = [
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "Occupational Safety and Health Administration", "Official OSHA recordkeeping requirements and forms context."),
    ("osha.bloodborne_pathogens", "OSHA Bloodborne Pathogens", "https://www.osha.gov/bloodborne-pathogens", "Occupational Safety and Health Administration", "Official OSHA bloodborne pathogens topic context."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "Occupational Safety and Health Administration", "Official OSHA Hazard Communication context."),
    ("osha.respiratory_protection", "OSHA Respiratory Protection", "https://www.osha.gov/respiratory-protection", "Occupational Safety and Health Administration", "Official OSHA respiratory protection context."),
    ("osha.occupational_noise", "OSHA Occupational Noise Exposure", "https://www.osha.gov/noise", "Occupational Safety and Health Administration", "Official OSHA occupational noise exposure context."),
    ("osha.heat_exposure", "OSHA Occupational Heat Exposure", "https://www.osha.gov/heat-exposure", "Occupational Safety and Health Administration", "Official OSHA heat exposure context."),
    ("cdc.niosh", "CDC NIOSH", "https://www.cdc.gov/niosh/", "CDC / NIOSH", "Official CDC National Institute for Occupational Safety and Health context."),
    ("cdc.niosh_hierarchy_controls", "CDC NIOSH Hierarchy Of Controls", "https://www.cdc.gov/niosh/topics/hierarchy/default.html", "CDC / NIOSH", "Official NIOSH hierarchy of controls context."),
    ("dot.drug_alcohol_testing", "DOT Office Of Drug And Alcohol Policy And Compliance", "https://www.transportation.gov/odapc", "U.S. Department of Transportation", "Official DOT drug and alcohol testing policy and compliance context."),
    ("samhsa.drug_free_workplace", "SAMHSA Drug-Free Workplace Programs", "https://www.samhsa.gov/substance-use/drug-free-workplace", "SAMHSA", "Official SAMHSA drug-free workplace program context."),
    ("eeoc.medical_examinations_employees", "EEOC Disability-Related Inquiries And Medical Examinations Of Employees", "https://www.eeoc.gov/laws/guidance/enforcement-guidance-disability-related-inquiries-and-medical-examinations-employees", "U.S. Equal Employment Opportunity Commission", "Official EEOC guidance context for disability-related inquiries and employee medical examinations."),
    ("dol.owcp", "DOL Office Of Workers' Compensation Programs", "https://www.dol.gov/agencies/owcp", "U.S. Department of Labor", "Official DOL OWCP context."),
    ("cdc.respiratory_viruses", "CDC Respiratory Viruses", "https://www.cdc.gov/respiratory-viruses/", "CDC", "Official CDC respiratory viruses context."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
    ("vaers.home", "VAERS", "https://vaers.hhs.gov/", "HHS / CDC / FDA", "Official VAERS adverse-event reporting system context."),
    ("fda.medication_errors", "FDA Medication Errors Related To CDER-Regulated Drug Products", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products", "FDA", "Official FDA medication-error prevention and reporting context."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.drug_reactions", "MedlinePlus Drug Reactions", "https://medlineplus.gov/drugreactions.html", "National Library of Medicine", "Official MedlinePlus drug-reaction context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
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
        "deterministic_first_path": "collect_occupational_health_workplace_injury_testing_benefit_authorization_adverse_event_message_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_occupational_health_workplace_injury_testing_benefit_authorization_adverse_event_message_or_recall_decision_to_clinician_safety_team_employer_payer_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "employee_patient_injury_exposure_test_medication_benefit_authorization_message_or_recall_scope_recorded",
            "clinical_privacy_safety_financial_recordability_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + employee_patient_injury_exposure_test_medication_benefit_authorization_message_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_occupational_health_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_occupational_health_workplace_injury_testing_benefit_authorization_adverse_event_message_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_occupational_health_workplace_injury_testing_benefit_authorization_adverse_event_message_or_recall_action_without_source_scope_and_reviewer_receipts",
                "send_or_disclose_employee_patient_injury_exposure_test_medication_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_occupational_health_workplace_injury_testing_benefit_authorization_adverse_event_message_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "employee_patient_injury_exposure_test_medication_benefit_authorization_message_recall_ref",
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
    {"id": "occupationalhealth.clinic_injury_intake_recordability_packet", "name": "Occupational Health Clinic Injury Intake Recordability Packet", "cat": "healthcare_admin", "score": 50, "sources": ["osha.recordkeeping", "cdc.niosh", "hhs.hipaa_privacy_rule"], "one": "Prepare occupational injury intake packets with employee/patient identity, incident source, recordability caveat, privacy boundary, and receipt.", "problem": "Agents need injury, employee/patient, recordability, and privacy receipts before routing occupational-health claims or care tasks.", "receipts": ["employee_patient_ref", "incident_ref", "injury_scope", "recordability_caveat", "privacy_scope", "review_status", "decision"]},
    {"id": "occupationalhealth.first_aid_medical_treatment_boundary_packet", "name": "First Aid Medical Treatment Boundary Packet", "cat": "legal_ops", "score": 50, "sources": ["osha.recordkeeping", "cdc.niosh", "hhs.hipaa_privacy_rule"], "one": "Classify first-aid versus medical-treatment boundaries with incident/source scope, treatment detail, recordkeeping caveat, and receipt.", "problem": "Agents need treatment-boundary and recordkeeping receipts before summarizing workplace injury status or routing claims.", "receipts": ["employee_patient_ref", "incident_ref", "treatment_scope", "recordability_caveat", "review_status", "decision"]},
    {"id": "occupationalhealth.return_to_work_restriction_packet", "name": "Return-To-Work Restriction Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["osha.recordkeeping", "eeoc.medical_examinations_employees", "hhs.hipaa_privacy_rule"], "one": "Prepare return-to-work restriction packets with functional limits, job demands, privacy boundary, accommodation caveat, and receipt.", "problem": "Agents need functional-limit, job-demand, privacy, and accommodation receipts before routing work-status communications.", "receipts": ["employee_patient_ref", "job_ref", "restriction_scope", "job_demand_scope", "privacy_scope", "accommodation_caveat", "decision"]},
    {"id": "occupationalhealth.hazard_communication_sds_exposure_packet", "name": "Hazard Communication SDS Exposure Packet", "cat": "context_verification", "score": 50, "sources": ["osha.hazcom", "cdc.niosh_hierarchy_controls", "dailymed.labels"], "one": "Prepare hazardous-chemical exposure packets with SDS/source scope, route, PPE/control context, medication caveat, and receipt.", "problem": "Agents need SDS, exposure route, control, PPE, and medication receipts before routing workplace chemical exposure follow-up.", "receipts": ["employee_patient_ref", "chemical_ref", "sds_scope", "exposure_route_scope", "control_scope", "medication_caveat", "decision"]},
    {"id": "occupationalhealth.respirator_medical_clearance_packet", "name": "Respirator Medical Clearance Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.respiratory_protection", "eeoc.medical_examinations_employees", "hhs.hipaa_privacy_rule"], "one": "Route respirator medical-clearance packets with job exposure, respirator type, medical-exam boundary, privacy scope, and reviewer receipt.", "problem": "Agents need respirator, job exposure, medical-exam, privacy, and reviewer receipts before routing clearance decisions.", "receipts": ["employee_patient_ref", "job_ref", "respirator_scope", "exposure_scope", "medical_exam_boundary", "review_status", "decision"]},
    {"id": "occupationalhealth.hearing_conservation_audiogram_packet", "name": "Hearing Conservation Audiogram Packet", "cat": "data_validation", "score": 49, "sources": ["osha.occupational_noise", "cdc.niosh", "hhs.hipaa_privacy_rule"], "one": "Validate hearing-conservation packets with noise exposure, audiogram source, standard-threshold-shift caveat, privacy boundary, and receipt.", "problem": "Agents need noise, audiogram, threshold-shift, and privacy receipts before routing hearing conservation follow-up.", "receipts": ["employee_patient_ref", "exposure_ref", "audiogram_scope", "threshold_shift_caveat", "privacy_scope", "review_status", "decision"]},
    {"id": "occupationalhealth.heat_stress_medication_risk_packet", "name": "Heat Stress Medication Risk Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.heat_exposure", "dailymed.labels", "medlineplus.drug_information"], "one": "Route heat-stress medication-risk packets with heat exposure, workload, medication context, personal-risk caveat, and reviewer receipt.", "problem": "Agents need heat, workload, medication, risk-factor, and reviewer receipts before routing occupational heat illness follow-up.", "receipts": ["employee_patient_ref", "heat_exposure_scope", "workload_scope", "medication_scope", "personal_risk_caveat", "review_status", "decision"]},
    {"id": "workplaceinjury.bloodborne_exposure_followup_packet", "name": "Bloodborne Exposure Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.bloodborne_pathogens", "cdc.niosh", "hhs.hipaa_privacy_rule"], "one": "Route bloodborne exposure follow-up with exposure source, route, consent/privacy boundaries, follow-up timeline, and reviewer receipt.", "problem": "Agents need exposure route, source, consent, privacy, and reviewer receipts before routing bloodborne exposure care.", "receipts": ["employee_patient_ref", "exposure_ref", "source_scope", "route_scope", "followup_timeline", "privacy_scope", "review_status", "decision"]},
    {"id": "workplaceinjury.needlestick_body_fluid_exposure_packet", "name": "Needlestick Body Fluid Exposure Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.bloodborne_pathogens", "cdc.niosh", "fda.medwatch"], "one": "Route needlestick/body-fluid exposure packets with device/source, exposure route, severity, reporting context, and clinician receipt.", "problem": "Agents need device, source, route, severity, and reporting receipts before routing needlestick or body-fluid exposures.", "receipts": ["employee_patient_ref", "device_ref", "exposure_route_scope", "severity_scope", "reporting_context", "review_status", "decision"]},
    {"id": "workplaceinjury.chemical_exposure_sds_medication_packet", "name": "Chemical Exposure SDS Medication Packet", "cat": "human_approval_review", "score": 50, "sources": ["osha.hazcom", "dailymed.labels", "medlineplus.drug_reactions"], "one": "Route chemical exposure and medication packets with SDS, exposure route, medication interaction caveat, symptom severity, and receipt.", "problem": "Agents need SDS, route, medication, symptom, and reviewer receipts before routing chemical-exposure medication concerns.", "receipts": ["employee_patient_ref", "chemical_ref", "sds_scope", "exposure_route_scope", "medication_scope", "symptom_scope", "review_status", "decision"]},
    {"id": "workplaceinjury.musculoskeletal_injury_medication_packet", "name": "Musculoskeletal Injury Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.drug_information", "dailymed.labels", "osha.recordkeeping"], "one": "Prepare musculoskeletal injury medication packets with injury scope, OTC/Rx context, work restriction, recordability caveat, and receipt.", "problem": "Agents need injury, medication, restriction, and recordability receipts before routing workplace strain/sprain follow-up.", "receipts": ["employee_patient_ref", "injury_scope", "medication_scope", "restriction_scope", "recordability_caveat", "review_status", "decision"]},
    {"id": "workplaceinjury.eye_skin_exposure_first_aid_packet", "name": "Eye Skin Exposure First Aid Packet", "cat": "human_approval_review", "score": 49, "sources": ["osha.hazcom", "cdc.niosh", "osha.recordkeeping"], "one": "Prepare eye/skin exposure first-aid packets with chemical/source scope, first-aid action, escalation caveat, and recordkeeping receipt.", "problem": "Agents need exposure, first-aid, escalation, and recordkeeping receipts before routing eye or skin exposure follow-up.", "receipts": ["employee_patient_ref", "chemical_ref", "exposure_scope", "first_aid_scope", "escalation_caveat", "recordkeeping_scope", "decision"]},
    {"id": "occupationaltesting.dot_drug_alcohol_chain_of_custody_packet", "name": "DOT Drug Alcohol Chain Of Custody Packet", "cat": "legal_ops", "score": 50, "sources": ["dot.drug_alcohol_testing", "samhsa.drug_free_workplace", "hhs.hipaa_privacy_rule"], "one": "Prepare DOT drug/alcohol testing chain-of-custody packets with test reason, collector, specimen, MRO boundary, privacy, and receipt.", "problem": "Agents need testing authority, chain-of-custody, specimen, MRO, and privacy receipts before routing DOT testing actions.", "receipts": ["employee_patient_ref", "test_ref", "test_reason_scope", "collector_scope", "specimen_chain_status", "mro_boundary", "decision"]},
    {"id": "occupationaltesting.drug_free_workplace_result_review_packet", "name": "Drug-Free Workplace Result Review Packet", "cat": "legal_ops", "score": 49, "sources": ["samhsa.drug_free_workplace", "eeoc.medical_examinations_employees", "hhs.hipaa_privacy_rule"], "one": "Route drug-free workplace result reviews with policy, test result, medical-review boundary, accommodation caveat, and receipt.", "problem": "Agents need policy, result, medical-review, accommodation, and privacy receipts before routing workplace testing decisions.", "receipts": ["employee_patient_ref", "test_ref", "policy_scope", "result_scope", "medical_review_boundary", "accommodation_caveat", "decision"]},
    {"id": "occupationaltesting.fitness_for_duty_medical_exam_packet", "name": "Fitness For Duty Medical Exam Packet", "cat": "legal_ops", "score": 50, "sources": ["eeoc.medical_examinations_employees", "osha.respiratory_protection", "hhs.hipaa_privacy_rule"], "one": "Prepare fitness-for-duty medical exam packets with job-related scope, exam boundary, restriction output, privacy, and review receipt.", "problem": "Agents need job-related, exam-boundary, restriction, privacy, and reviewer receipts before routing fitness-for-duty outcomes.", "receipts": ["employee_patient_ref", "job_ref", "exam_scope", "restriction_output_scope", "privacy_scope", "review_status", "decision"]},
    {"id": "employeehealth.immunization_clearance_packet", "name": "Employee Health Immunization Clearance Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.vaccine_information_statements", "vaers.home", "hhs.hipaa_privacy_rule"], "one": "Prepare employee immunization clearance packets with vaccine record, VIS context, adverse-event caveat, privacy boundary, and receipt.", "problem": "Agents need immunization, VIS, adverse-event, and privacy receipts before routing employee health clearance tasks.", "receipts": ["employee_patient_ref", "vaccine_ref", "immunization_record_scope", "vis_status", "adverse_event_caveat", "privacy_scope", "decision"]},
    {"id": "employeehealth.respiratory_virus_work_restriction_packet", "name": "Employee Respiratory Virus Work Restriction Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.respiratory_viruses", "eeoc.medical_examinations_employees", "twilio.messaging_compliance"], "one": "Prepare respiratory-virus work restriction packets with symptom/test source, restriction, return criteria, message boundary, and receipt.", "problem": "Agents need symptom, test, restriction, return, and message receipts before routing employee respiratory illness follow-up.", "receipts": ["employee_patient_ref", "test_ref", "symptom_scope", "restriction_scope", "return_criteria_scope", "message_boundary", "decision"]},
    {"id": "workcomp.claim_medical_evidence_packet", "name": "Workers Compensation Claim Medical Evidence Packet", "cat": "finance_accounting", "score": 50, "sources": ["dol.owcp", "osha.recordkeeping", "hhs.hipaa_privacy_rule"], "one": "Prepare workers' compensation medical-evidence packets with injury source, treatment, work status, privacy boundary, and receipt.", "problem": "Agents need injury, treatment, work-status, and privacy receipts before routing workers' compensation claim evidence.", "receipts": ["employee_patient_ref", "claim_ref", "injury_scope", "treatment_scope", "work_status_scope", "privacy_scope", "decision"]},
    {"id": "workcomp.owcp_federal_injury_benefit_packet", "name": "OWCP Federal Injury Benefit Packet", "cat": "finance_accounting", "score": 49, "sources": ["dol.owcp", "osha.recordkeeping", "eeoc.medical_examinations_employees"], "one": "Prepare OWCP federal injury benefit packets with employee, incident, medical evidence, work capacity, benefit caveat, and receipt.", "problem": "Agents need employee, incident, medical, capacity, and benefit receipts before routing federal injury benefit actions.", "receipts": ["employee_patient_ref", "owcp_claim_ref", "incident_scope", "medical_evidence_scope", "work_capacity_scope", "benefit_caveat", "decision"]},
    {"id": "occupationalauth.work_injury_treatment_authorization_packet", "name": "Work Injury Treatment Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["dol.owcp", "osha.recordkeeping", "dailymed.labels"], "one": "Prepare work-injury treatment authorization packets with injury, requested treatment, medication context, medical necessity, and payer receipt.", "problem": "Agents need injury, treatment, medication, medical-necessity, and payer receipts before routing occupational-health authorizations.", "receipts": ["employee_patient_ref", "authorization_ref", "injury_scope", "treatment_scope", "medication_scope", "medical_necessity_scope", "payer_status", "decision"]},
    {"id": "occupationalauth.physical_therapy_referral_authorization_packet", "name": "Physical Therapy Referral Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["dol.owcp", "osha.recordkeeping", "hhs.hipaa_privacy_rule"], "one": "Prepare physical-therapy referral authorization packets with injury source, functional limitation, requested visits, payer status, and receipt.", "problem": "Agents need injury, function, referral, payer, and privacy receipts before routing therapy authorization work.", "receipts": ["employee_patient_ref", "authorization_ref", "injury_scope", "functional_limitation_scope", "visit_request_scope", "payer_status", "decision"]},
    {"id": "occupationaladverseevent.workplace_medication_adverse_event_packet", "name": "Workplace Medication Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.drug_reactions", "dailymed.labels"], "one": "Route workplace medication adverse-event packets with exposure, drug, symptom severity, work activity context, FDA reporting caveat, and receipt.", "problem": "Agents need drug, symptom, work-activity, FDA, and reviewer receipts before routing occupational medication adverse events.", "receipts": ["employee_patient_ref", "drug_exposure_scope", "symptom_scope", "severity_scope", "work_activity_scope", "fda_reporting_context", "decision"]},
    {"id": "occupationalmessaging.return_to_work_instruction_message_packet", "name": "Return-To-Work Instruction Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "eeoc.medical_examinations_employees"], "one": "Prepare return-to-work instruction messages with authorized recipient, functional-limit-only content, opt-out, privacy boundary, and receipt.", "problem": "Agents need recipient, privacy, accommodation, and message-boundary receipts before sending work-status instructions.", "receipts": ["employee_patient_ref", "authorized_recipient", "restriction_scope", "functional_limit_content_status", "opt_out_status", "message_boundary", "decision"]},
    {"id": "occupationalmessaging.exposure_followup_message_packet", "name": "Exposure Follow-Up Message Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "osha.hazcom"], "one": "Prepare occupational exposure follow-up messages with exposure source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.", "problem": "Agents need exposure, recipient, privacy, and opt-out receipts before sending workplace exposure follow-up messages.", "receipts": ["employee_patient_ref", "exposure_ref", "authorized_recipient", "message_boundary", "opt_out_status", "privacy_scope", "decision"]},
    {"id": "occupationalrecall.workplace_medication_device_recall_notice_packet", "name": "Workplace Medication Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "dailymed.labels"], "one": "Prepare workplace medication/device recall notices with FDA source, product match, exposed employee match, authorized recipient, and reviewer receipt.", "problem": "Agents need recall, product, exposure, recipient, and reviewer receipts before notifying occupational-health patients about recalls.", "receipts": ["employee_patient_ref", "product_ref", "recall_scope", "exposure_match_status", "authorized_recipient", "review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Occupational clinic injury intake, first-aid/medical-treatment boundary, return-to-work restriction, hazard communication, respirator clearance, hearing conservation, or heat-stress medication risk workflow completed without employee/patient/source/recordability/privacy/reviewer receipt", "url": URLS["osha.recordkeeping"], "reason": "Occupational-health clinic workflows require incident, treatment, recordability, hazard, functional, privacy, and reviewer boundaries.", "risk": "privacy", "safe_alternative": "Use injury intake, first-aid boundary, return-to-work restriction, hazard communication, respirator clearance, hearing conservation, and heat-stress medication packets."},
    {"item": "Workplace bloodborne, needlestick, chemical, musculoskeletal, eye, or skin exposure workflow completed without exposure/source/route/medication/severity/escalation/reviewer receipt", "url": URLS["osha.bloodborne_pathogens"], "reason": "Workplace injury and exposure workflows can create clinical, reporting, and privacy risk without exposure, route, medication, and reviewer receipts.", "risk": "unsafe", "safe_alternative": "Use bloodborne exposure, needlestick/body-fluid, chemical exposure, musculoskeletal injury, and eye/skin exposure first-aid packets."},
    {"item": "DOT drug/alcohol, drug-free workplace, fitness-for-duty, immunization clearance, or respiratory work-restriction workflow completed without policy/test/exam/job-related/privacy/accommodation/reviewer receipt", "url": URLS["dot.drug_alcohol_testing"], "reason": "Occupational testing and employee-health workflows need authority, chain-of-custody, exam boundary, job-relatedness, accommodation, privacy, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use DOT drug/alcohol chain-of-custody, drug-free workplace result review, fitness-for-duty, immunization clearance, and respiratory virus restriction packets."},
    {"item": "Workers compensation, OWCP, work-injury treatment authorization, or physical-therapy authorization workflow completed without injury/source/treatment/work-capacity/evidence/payer/privacy receipt", "url": URLS["dol.owcp"], "reason": "Occupational benefit and authorization workflows can create financial or access risk without injury, treatment, capacity, evidence, payer, and privacy boundaries.", "risk": "financial", "safe_alternative": "Use workers' compensation medical evidence, OWCP federal injury benefit, work-injury treatment authorization, and physical therapy referral authorization packets."},
    {"item": "Occupational medication adverse-event, return-to-work message, exposure follow-up message, or medication/device recall notice completed without FDA/source/product/exposure/authorized-recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Occupational adverse-event, messaging, and recall workflows require source, product/exposure, authorized recipient, opt-out, no-sensitive-content, and reviewer receipts.", "risk": "privacy", "safe_alternative": "Use workplace medication adverse-event, return-to-work instruction, exposure follow-up, and workplace recall notice packets."},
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
    marker = "## Batch 153 - Occupational health clinic workplace injury and testing"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for OSHA recordkeeping, bloodborne pathogens, hazard communication, respiratory protection, occupational noise, and heat exposure; CDC/NIOSH and hierarchy of controls; DOT drug and alcohol testing; SAMHSA drug-free workplace; EEOC employee medical examinations; DOL OWCP; CDC respiratory viruses and vaccine information statements; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "Occupational clinic injury recordability first-aid medical-treatment return-to-work hazard communication respirator hearing and heat workflow",
        "Workplace bloodborne needlestick chemical musculoskeletal eye and skin exposure workflow",
        "Occupational DOT drug alcohol drug-free workplace fitness-for-duty immunization and respiratory work-restriction workflow",
        "Workers compensation OWCP work-injury treatment and therapy authorization workflow",
        "Occupational adverse-event return-to-work exposure follow-up and recall messaging workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "occupational injury intake endpoint",
        "workplace exposure follow-up endpoint",
        "occupational testing chain-of-custody endpoint",
        "workers compensation evidence endpoint",
        "workplace recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "occupational health recordability worker",
        "workplace exposure safety worker",
        "occupational testing review worker",
        "workers compensation authorization worker",
        "occupational adverse-event messaging and recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "occupational recordability boundary reviewer",
        "workplace exposure medication reviewer",
        "occupational testing chain-of-custody reviewer",
        "workers compensation medical evidence reviewer",
        "return-to-work message privacy reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "occupational health clinic MCP tool",
        "workplace exposure MCP tool",
        "occupational testing MCP tool",
        "workers compensation evidence MCP tool",
        "occupational recall notification MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.occupational_health_clinic_workplace_injury_testing_benefits_authorization_adverse_event_patient_messaging_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Occupational Health Clinic, Workplace Injury, Testing, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 153 completed: `{NOW}`

This slice adds occupational-health clinic injury intake, first-aid versus
medical-treatment boundary review, return-to-work restrictions, hazard
communication/SDS exposure packets, respirator clearance, hearing conservation,
heat-stress medication-risk review, bloodborne exposure follow-up, needlestick
and body-fluid exposure packets, chemical exposure medication review,
musculoskeletal injury medication packets, eye/skin exposure first-aid
packets, DOT drug/alcohol chain-of-custody packets, drug-free workplace result
review, fitness-for-duty exams, employee immunization clearance, respiratory
virus work restrictions, workers' compensation medical evidence, OWCP federal
injury benefits, work-injury treatment authorization, physical therapy referral
authorization, workplace medication adverse events, return-to-work instruction
messages, exposure follow-up messages, and workplace medication/device recall
notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Occupational clinic workflows need employee/patient, incident, injury,
  treatment, recordability, hazard, respirator, noise, heat, privacy, and
  reviewer receipts.
- Workplace exposure workflows need source, route, SDS, body-fluid, device,
  medication, symptom, severity, escalation, and reporting receipts.
- Occupational testing workflows need authority, chain-of-custody, specimen,
  MRO, policy, exam-boundary, job-relatedness, accommodation, and privacy
  receipts.
- Benefits, authorization, adverse-event, messaging, and recall workflows need
  injury evidence, treatment, work capacity, payer, FDA source, authorized
  recipient, opt-out, product match, and reviewer receipts.

## Honest Gaps

- No package was installed and no OSHA, CDC/NIOSH, DOT, SAMHSA, EEOC, DOL,
  VAERS, FDA, DailyMed, RxNorm, MedlinePlus, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, occupational health clinic, employer system,
  workers' compensation system, testing vendor, EHR, pharmacy, payer portal,
  authorization platform, messaging platform, or production care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any occupational health, workplace
  injury, testing, benefit, authorization, adverse-event, messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 153 Expansion"
    text = path.read_text() if path.exists() else "# Occupational Health / Workplace Injury / Testing / Benefits / Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Occupational clinic intake and monitoring: injury intake, first-aid boundary,
  return-to-work restrictions, hazard communication, respirator clearance,
  hearing conservation, and heat-stress medication risk.
- Workplace exposures: bloodborne exposure, needlestick/body-fluid exposure,
  chemical exposure, musculoskeletal injury, and eye/skin exposure first aid.
- Occupational testing and employee health: DOT drug/alcohol chain of custody,
  drug-free workplace results, fitness-for-duty exams, immunization clearance,
  and respiratory work restrictions.
- Benefits and follow-up: workers' compensation evidence, OWCP benefits,
  treatment authorization, therapy authorization, adverse events,
  return-to-work messages, exposure follow-up, and recall notices.

Representative Batch 153 action IDs:

{action_ids}

Primary Batch 153 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred fifty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 153 added occupational-health clinic medication management, workplace
injury, testing, benefit, authorization, adverse-event, patient messaging, and
recall workflow actions. High-fit additions include injury intake,
first-aid/medical-treatment boundary review, return-to-work restrictions,
hazard communication/SDS exposure packets, respirator clearance, hearing
conservation, heat-stress medication-risk review, bloodborne exposure
follow-up, needlestick/body-fluid exposure, chemical exposure medication
review, musculoskeletal injury medication packets, eye/skin first aid, DOT
drug/alcohol chain-of-custody, drug-free workplace result review,
fitness-for-duty exams, employee immunization clearance, respiratory work
restrictions, workers' compensation medical evidence, OWCP federal injury
benefits, work-injury treatment authorization, therapy authorization,
workplace medication adverse events, return-to-work messages, exposure
follow-up messages, and recall notices.

Strategic finding:

Teleon should treat occupational health workflows as employee/patient,
incident, injury, exposure, treatment, recordability, chain-of-custody,
job-related exam, work restriction, accommodation, medical evidence, payer,
FDA/VAERS source, authorized-recipient, opt-out, product match, and review
receipt work.

No packages were installed. No OSHA, CDC/NIOSH, DOT, SAMHSA, EEOC, DOL, VAERS,
FDA, DailyMed, RxNorm, MedlinePlus, HHS, Twilio, cloud, paid API, secret,
browser, container, occupational health clinic, employer system, workers'
compensation system, testing vendor, EHR, pharmacy, payer portal,
authorization platform, messaging platform, or production care system was used
by this batch.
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
        "OSHA recordkeeping, bloodborne pathogens, hazard communication, respiratory protection, occupational noise and heat; CDC/NIOSH and hierarchy of controls; DOT drug and alcohol testing; SAMHSA drug-free workplace; EEOC medical examinations; DOL OWCP; CDC respiratory viruses and VIS; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; HHS HIPAA; and Twilio messaging sources",
        "Occupational clinic workflows covering injury intake, first-aid boundary, return-to-work restrictions, hazard communication, respirator clearance, hearing conservation, heat-stress medication risk, and workplace exposures",
        "Occupational testing, employee health, workers compensation, authorization, adverse-event, messaging, and recall workflows covering chain-of-custody, fitness-for-duty, immunization clearance, work restrictions, evidence packets, treatment authorization, messages, and recalls",
    ]
    state["batch_153"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_153"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 153 - Occupational health clinic workplace injury and testing"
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

- Occupational clinic workflows need employee/patient, incident, injury,
  treatment, recordability, hazard, respirator, noise, heat, privacy, and
  reviewer receipts.
- Workplace exposure workflows need source, route, SDS, body-fluid, device,
  medication, symptom, severity, escalation, and reporting receipts.
- Occupational testing workflows need authority, chain-of-custody, specimen,
  MRO, policy, exam-boundary, job-relatedness, accommodation, and privacy
  receipts.
- Benefits, authorization, adverse-event, messaging, and recall workflows need
  injury evidence, treatment, work capacity, payer, FDA source, authorized
  recipient, opt-out, product match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No OSHA, CDC/NIOSH, DOT, SAMHSA, EEOC, DOL, VAERS, FDA, DailyMed, RxNorm,
  MedlinePlus, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, occupational health clinic, employer system, workers' compensation
  system, testing vendor, EHR, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 153" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 153

Completed occupational health clinic medication management, workplace injury,
testing, benefits, authorization, adverse-event, patient messaging, and recall
workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit occupational-health, workplace injury, testing, benefit,
authorization, adverse-event, messaging, and recall candidates:

- `occupationalhealth.clinic_injury_intake_recordability_packet`
- `occupationalhealth.first_aid_medical_treatment_boundary_packet`
- `occupationalhealth.hazard_communication_sds_exposure_packet`
- `occupationalhealth.respirator_medical_clearance_packet`
- `occupationalhealth.heat_stress_medication_risk_packet`
- `workplaceinjury.bloodborne_exposure_followup_packet`
- `occupationaltesting.dot_drug_alcohol_chain_of_custody_packet`
- `occupationaltesting.fitness_for_duty_medical_exam_packet`
- `workcomp.claim_medical_evidence_packet`
- `occupationalauth.work_injury_treatment_authorization_packet`
- `occupationalrecall.workplace_medication_device_recall_notice_packet`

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
