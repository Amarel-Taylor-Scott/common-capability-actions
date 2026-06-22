#!/usr/bin/env python3
"""Append Batch 134 transplant pharmacy, immunosuppressant, specialty benefit, authorization, dispensing, adverse-event, infection-risk, and recall actions."""

from __future__ import annotations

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
BATCH = 134
SLICE = "transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows"
NEXT_SLICE = "rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows"
REPORT = "transplant-pharmacy-immunosuppressants-specialty-benefits-authorization-dispensing-adverse-event-infection-risk-recall-worker-actions.md"
PATTERNS = "transplant-pharmacy-immunosuppressants-specialty-benefits-authorization-dispensing-adverse-event-infection-risk-recall-patterns.json"
USE_CASE = "transplant-pharmacy-immunosuppressants-specialty-benefits-authorization-dispensing-adverse-event-infection-risk-recall.md"

SOURCES = [
    ("niddk.kidney_transplant", "NIDDK Kidney Transplant", "https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant", "NIDDK", "Official NIDDK kidney transplant context."),
    ("medicare.kidney_transplants", "Medicare Kidney Transplants", "https://www.medicare.gov/coverage/kidney-transplants", "Medicare.gov", "Official Medicare kidney transplant coverage context."),
    ("organdonor.transplant_process", "OrganDonor.gov Transplant Process", "https://www.organdonor.gov/learn/process/transplant-process", "HRSA", "Official HRSA/OrganDonor.gov transplant process context."),
    ("hrsa.optn", "OPTN", "https://optn.transplant.hrsa.gov/", "HRSA", "Official OPTN transplant network context."),
    ("medlineplus.kidney_transplant", "MedlinePlus Kidney Transplant", "https://medlineplus.gov/kidneytransplantation.html", "National Library of Medicine", "Official MedlinePlus kidney transplant context."),
    ("medlineplus.tacrolimus", "MedlinePlus Tacrolimus", "https://medlineplus.gov/druginfo/meds/a601117.html", "National Library of Medicine", "Official MedlinePlus tacrolimus drug information."),
    ("medlineplus.cyclosporine", "MedlinePlus Cyclosporine", "https://medlineplus.gov/druginfo/meds/a601207.html", "National Library of Medicine", "Official MedlinePlus cyclosporine drug information."),
    ("medlineplus.mycophenolate", "MedlinePlus Mycophenolate", "https://medlineplus.gov/druginfo/meds/a601081.html", "National Library of Medicine", "Official MedlinePlus mycophenolate drug information."),
    ("medlineplus.sirolimus", "MedlinePlus Sirolimus", "https://medlineplus.gov/druginfo/meds/a602026.html", "National Library of Medicine", "Official MedlinePlus sirolimus drug information."),
    ("medlineplus.everolimus", "MedlinePlus Everolimus", "https://medlineplus.gov/druginfo/meds/a609032.html", "National Library of Medicine", "Official MedlinePlus everolimus drug information."),
    ("medlineplus.prednisone", "MedlinePlus Prednisone", "https://medlineplus.gov/druginfo/meds/a601102.html", "National Library of Medicine", "Official MedlinePlus prednisone drug information."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_devices", "FDA Medical Devices", "https://www.fda.gov/medical-devices", "FDA", "Official FDA context for medical devices."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("cms.ehb", "CMS Essential Health Benefits", "https://www.cms.gov/marketplace/resources/data/essential-health-benefits", "Centers for Medicare & Medicaid Services", "Official CMS essential-health-benefits data context."),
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
        "deterministic_first_path": "collect_transplant_pharmacy_immunosuppressant_benefit_authorization_dispensing_adverse_event_infection_or_recall_evidence_and_emit_receipt",
        "fallback_path": "route_transplant_pharmacy_immunosuppressant_benefit_authorization_dispensing_adverse_event_infection_or_recall_decision_to_pharmacist_transplant_team_or_human_review",
        "success_criteria": [
            "source_handles_recorded",
            "patient_transplant_medication_benefit_authorization_adverse_event_infection_or_recall_scope_recorded",
            "clinical_privacy_financial_product_infection_or_message_boundary_recorded",
            "review_status_recorded",
        ],
        "idempotency_strategy": "tenant + patient_transplant_medication_benefit_authorization_infection_recall_ref + source_hash + policy_version",
        "retry_strategy": "retry_read_only_transplant_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version",
        "dlq_strategy": "dead_letter_transplant_pharmacy_immunosuppressant_benefit_authorization_dispensing_adverse_event_infection_or_recall_action_after_retry_budget",
        "security_policy": {
            "secrets_required": True,
            "forbidden": [
                "complete_transplant_pharmacy_immunosuppressant_benefit_authorization_dispensing_adverse_event_infection_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_transplant_medication_benefit_infection_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_transplant_immunosuppressant_benefit_authorization_dispensing_adverse_event_infection_or_recall_output_as_final",
            ],
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_transplant_medication_benefit_authorization_infection_recall_ref",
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
    {"id": "transplantpharmacy.immunosuppressant_medication_history_packet", "name": "Immunosuppressant Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["niddk.kidney_transplant", "medlineplus.tacrolimus", "hhs.hipaa_privacy_rule"], "one": "Prepare transplant immunosuppressant histories with organ/source scope, regimen caveat, transplant-team review, and receipt.", "problem": "Agents need transplant, organ, regimen, and reviewer receipts before routing anti-rejection medication support.", "receipts": ["patient_ref", "transplant_ref", "medication_scope", "review_status", "decision"]},
    {"id": "transplantpharmacy.transplant_team_medication_handoff_packet", "name": "Transplant Team Medication Handoff Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["organdonor.transplant_process", "hrsa.optn", "hhs.hipaa_privacy_rule"], "one": "Prepare transplant medication handoffs with transplant/source scope, organ and center caveat, authorized recipient, and receipt.", "problem": "Agents need center, organ, and recipient receipts before moving transplant medication context.", "receipts": ["patient_ref", "transplant_center_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "tacrolimus.trough_level_followup_packet", "name": "Tacrolimus Trough Level Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.tacrolimus", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route tacrolimus trough follow-up with medication/source scope, lab timing caveat, transplant-team review, and receipt.", "problem": "Agents need lab timing and reviewer receipts before routing tacrolimus level follow-up.", "receipts": ["patient_ref", "tacrolimus_ref", "trough_scope", "review_status", "decision"]},
    {"id": "tacrolimus.formulation_switch_guardrail_packet", "name": "Tacrolimus Formulation Switch Guardrail Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.tacrolimus", "dailymed.labels", "fda.medwatch"], "one": "Guard tacrolimus formulation switches with product/source scope, substitution caveat, prescriber review, and receipt.", "problem": "Agents need product and substitution receipts before changing or approving tacrolimus formulation tasks.", "receipts": ["patient_ref", "tacrolimus_product_ref", "switch_scope", "review_status", "decision"]},
    {"id": "tacrolimus.grapefruit_interaction_review_packet", "name": "Tacrolimus Grapefruit Interaction Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.tacrolimus", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route tacrolimus interaction counseling with drug/source scope, grapefruit caveat, authorized message, and receipt.", "problem": "Agents need interaction and message receipts before transplant medication counseling outreach.", "receipts": ["patient_ref", "tacrolimus_ref", "interaction_scope", "message_status", "decision"]},
    {"id": "tacrolimus.nephrotoxicity_monitoring_packet", "name": "Tacrolimus Nephrotoxicity Monitoring Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.tacrolimus", "niddk.kidney_transplant", "fda.medwatch"], "one": "Review tacrolimus kidney-toxicity monitoring with drug/source scope, renal-lab caveat, clinician review, and receipt.", "problem": "Agents need renal-lab, drug, and reviewer receipts before routing tacrolimus safety concerns.", "receipts": ["patient_ref", "tacrolimus_ref", "renal_monitoring_scope", "review_status", "decision"]},
    {"id": "cyclosporine.formulation_switch_guardrail_packet", "name": "Cyclosporine Formulation Switch Guardrail Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.cyclosporine", "dailymed.labels", "fda.medwatch"], "one": "Guard cyclosporine formulation switches with product/source scope, substitution caveat, prescriber review, and receipt.", "problem": "Agents need product and substitution receipts before routing cyclosporine formulation changes.", "receipts": ["patient_ref", "cyclosporine_product_ref", "switch_scope", "review_status", "decision"]},
    {"id": "cyclosporine.blood_pressure_kidney_monitoring_packet", "name": "Cyclosporine Blood Pressure Kidney Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.cyclosporine", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review cyclosporine blood-pressure and kidney-monitoring packets with drug/source scope, clinician review, and receipt.", "problem": "Agents need monitoring and reviewer receipts before routing cyclosporine safety tasks.", "receipts": ["patient_ref", "cyclosporine_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "mycophenolate.pregnancy_risk_counseling_packet", "name": "Mycophenolate Pregnancy Risk Counseling Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.mycophenolate", "fda.medication_guides", "hhs.hipaa_privacy_rule"], "one": "Route mycophenolate pregnancy-risk counseling with drug/source scope, reproductive-risk caveat, reviewer, and receipt.", "problem": "Agents need reproductive-risk and reviewer receipts before routing mycophenolate counseling.", "receipts": ["patient_ref", "mycophenolate_ref", "pregnancy_risk_scope", "review_status", "decision"]},
    {"id": "mycophenolate.cbc_infection_monitoring_packet", "name": "Mycophenolate CBC Infection Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.mycophenolate", "dailymed.labels", "fda.medwatch"], "one": "Review mycophenolate CBC and infection-monitoring packets with drug/source scope, lab caveat, and receipt.", "problem": "Agents need lab and infection-risk receipts before routing mycophenolate safety follow-up.", "receipts": ["patient_ref", "mycophenolate_ref", "lab_infection_scope", "review_status", "decision"]},
    {"id": "sirolimus.wound_healing_lipid_monitoring_packet", "name": "Sirolimus Wound Healing Lipid Monitoring Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.sirolimus", "dailymed.labels", "fda.medwatch"], "one": "Review sirolimus wound-healing and lipid-monitoring packets with drug/source scope, clinician review, and receipt.", "problem": "Agents need wound, lipid, and reviewer receipts before routing sirolimus follow-up.", "receipts": ["patient_ref", "sirolimus_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "everolimus.immunosuppressant_monitoring_packet", "name": "Everolimus Immunosuppressant Monitoring Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.everolimus", "dailymed.labels", "fda.medwatch"], "one": "Review everolimus monitoring packets with drug/source scope, infection and lab caveat, clinician review, and receipt.", "problem": "Agents need drug, lab, and reviewer receipts before routing everolimus transplant follow-up.", "receipts": ["patient_ref", "everolimus_ref", "monitoring_scope", "review_status", "decision"]},
    {"id": "immunosuppression.infection_symptom_escalation_packet", "name": "Immunosuppression Infection Symptom Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.tacrolimus", "medlineplus.mycophenolate", "twilio.messaging_compliance"], "one": "Escalate infection symptoms for transplant patients with symptom/source scope, urgent boundary, transplant-team recipient, and receipt.", "problem": "Agents need symptom, immunosuppression, urgency, and recipient receipts before routing infection concerns.", "receipts": ["patient_ref", "infection_symptom_ref", "symptom_scope", "escalation_status", "decision"]},
    {"id": "immunosuppression.live_vaccine_review_packet", "name": "Immunosuppression Live Vaccine Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.tacrolimus", "medlineplus.cyclosporine", "medlineplus.mycophenolate"], "one": "Review live-vaccine questions with immunosuppressant/source scope, transplant-team caveat, pharmacist review, and receipt.", "problem": "Agents need immunosuppression and reviewer receipts before routing vaccine questions.", "receipts": ["patient_ref", "vaccine_question_ref", "immunosuppression_scope", "review_status", "decision"]},
    {"id": "immunosuppression.skin_cancer_sun_safety_packet", "name": "Immunosuppression Skin Cancer Sun Safety Packet", "cat": "human_approval_review", "score": 48, "sources": ["medlineplus.tacrolimus", "medlineplus.cyclosporine", "hhs.hipaa_privacy_rule"], "one": "Route skin-cancer and sun-safety counseling with immunosuppressant/source scope, education boundary, and receipt.", "problem": "Agents need medication and education receipts before transplant safety outreach.", "receipts": ["patient_ref", "sun_safety_ref", "education_scope", "review_status", "decision"]},
    {"id": "transplantdispensing.immunosuppressant_refill_continuity_packet", "name": "Immunosuppressant Refill Continuity Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["medicare.kidney_transplants", "medlineplus.tacrolimus", "hhs.hipaa_privacy_rule"], "one": "Coordinate immunosuppressant refill continuity with transplant/source scope, missed-dose caveat, pharmacy owner, and receipt.", "problem": "Agents need refill, transplant, and owner receipts before routing anti-rejection continuity work.", "receipts": ["patient_ref", "refill_ref", "continuity_scope", "owner_status", "decision"]},
    {"id": "transplantdispensing.specialty_delivery_coordination_packet", "name": "Transplant Specialty Delivery Coordination Packet", "cat": "notification_alerting", "score": 49, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medlineplus.drug_information"], "one": "Coordinate transplant specialty delivery with medication/source scope, authorized recipient, no-sensitive-content message, and receipt.", "problem": "Agents need delivery and recipient receipts before contacting transplant patients about medication shipments.", "receipts": ["patient_ref", "delivery_ref", "authorized_recipient", "message_status", "decision"]},
    {"id": "transplantdispensing.medication_therapy_education_packet", "name": "Transplant Medication Therapy Education Packet", "cat": "healthcare_admin", "score": 49, "sources": ["medlineplus.tacrolimus", "medlineplus.mycophenolate", "fda.medication_guides"], "one": "Track transplant medication education with regimen/source scope, warning education, pharmacist review, and receipt.", "problem": "Agents need product and education receipts before closing transplant dispensing tasks.", "receipts": ["patient_ref", "education_ref", "regimen_scope", "education_status", "decision"]},
    {"id": "transplantbenefits.immunosuppressive_drug_coverage_packet", "name": "Immunosuppressive Drug Coverage Packet", "cat": "finance_accounting", "score": 50, "sources": ["medicare.kidney_transplants", "cms.ehb", "healthcaregov.prior_authorization"], "one": "Prepare immunosuppressive drug coverage packets with transplant/source scope, payer caveat, coverage status, and receipt.", "problem": "Agents need transplant, payer, and drug receipts before explaining anti-rejection coverage.", "receipts": ["patient_ref", "benefit_ref", "immunosuppressive_drug_scope", "coverage_status", "decision"]},
    {"id": "transplantbenefits.kidney_transplant_service_benefit_packet", "name": "Kidney Transplant Service Benefit Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.kidney_transplants", "niddk.kidney_transplant", "cms.ehb"], "one": "Prepare kidney-transplant service benefit packets with transplant/source scope, service caveat, payer status, and receipt.", "problem": "Agents need service and payer receipts before routing transplant benefit tasks.", "receipts": ["patient_ref", "benefit_ref", "kidney_transplant_scope", "coverage_status", "decision"]},
    {"id": "transplantauth.tacrolimus_prior_authorization_packet", "name": "Tacrolimus Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medlineplus.tacrolimus", "dailymed.labels"], "one": "Prepare tacrolimus authorizations with transplant/source scope, formulation and prior therapy evidence, payer caveat, and receipt.", "problem": "Agents need product, formulation, evidence, and payer receipts before routing tacrolimus authorizations.", "receipts": ["patient_ref", "authorization_ref", "tacrolimus_scope", "evidence_status", "decision"]},
    {"id": "transplantauth.mycophenolate_prior_authorization_packet", "name": "Mycophenolate Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medlineplus.mycophenolate", "dailymed.labels"], "one": "Prepare mycophenolate authorizations with transplant/source scope, pregnancy-risk evidence caveat, payer status, and receipt.", "problem": "Agents need drug, safety, evidence, and payer receipts before routing mycophenolate authorizations.", "receipts": ["patient_ref", "authorization_ref", "mycophenolate_scope", "evidence_status", "decision"]},
    {"id": "transplantadverseevent.immunosuppressant_adverse_event_packet", "name": "Immunosuppressant Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "medlineplus.tacrolimus", "medlineplus.mycophenolate"], "one": "Route immunosuppressant adverse events with product/source scope, severity caveat, FDA context, and receipt.", "problem": "Agents need product, symptom, severity, and reviewer receipts before routing transplant medication safety-event follow-up.", "receipts": ["patient_ref", "product_ref", "event_scope", "review_status", "decision"]},
    {"id": "transplantinfection.opportunistic_infection_handoff_packet", "name": "Opportunistic Infection Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.mycophenolate", "medlineplus.sirolimus", "organdonor.transplant_process"], "one": "Prepare opportunistic-infection handoffs with immunosuppressant/source scope, symptom severity, transplant-team recipient, and receipt.", "problem": "Agents need infection, immunosuppression, severity, and recipient receipts before routing transplant infection handoffs.", "receipts": ["patient_ref", "opportunistic_infection_ref", "handoff_scope", "handoff_status", "decision"]},
    {"id": "transplantrecall.immunosuppressant_drug_device_recall_notice_packet", "name": "Immunosuppressant Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.recalls_market_withdrawals_safety_alerts"], "one": "Prepare immunosuppressant drug/device recall notices with product/device source scope, affected patient match, authorized message, opt-out, and receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending transplant recall notices.", "receipts": ["patient_ref", "product_device_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Transplant immunosuppressant history, transplant-team handoff, tacrolimus trough follow-up, formulation switch, interaction review, nephrotoxicity monitoring, cyclosporine monitoring, mycophenolate risk counseling, sirolimus or everolimus monitoring completed without patient/source/organ/regimen/lab/reviewer receipt", "url": URLS["medlineplus.tacrolimus"], "reason": "Transplant medication workflows can affect rejection prevention, organ function, infection risk, therapeutic monitoring, substitution safety, and urgent care coordination.", "risk": "unsafe", "safe_alternative": "Use immunosuppressant history, transplant-team handoff, tacrolimus trough/switch/interaction/nephrotoxicity, cyclosporine, mycophenolate, sirolimus, and everolimus review packets."},
    {"item": "Infection symptom, live-vaccine, sun-safety, opportunistic infection, or transplant medication education workflow completed without immunosuppressant/source/symptom/urgency/education/transplant-team receipt", "url": URLS["medlineplus.mycophenolate"], "reason": "Immunosuppressed transplant patients need explicit infection, vaccine, education, and escalation boundaries before routine outreach or triage.", "risk": "unsafe", "safe_alternative": "Use infection escalation, live-vaccine review, sun-safety, medication education, and opportunistic infection handoff packets."},
    {"item": "Immunosuppressant refill continuity, specialty delivery, coverage, service benefit, or prior authorization workflow completed without transplant/source/payer/product/formulation/financial consent/owner receipt", "url": URLS["medicare.kidney_transplants"], "reason": "Transplant medication interruption and coverage failures can create clinical and financial risk when payer, product, and owner scopes are unclear.", "risk": "financial", "safe_alternative": "Use refill continuity, specialty delivery, drug coverage, transplant service benefit, and authorization packets."},
    {"item": "Immunosuppressant adverse-event, shortage, recall, product switch, or device notice completed without FDA/source/product/device/severity/affected-patient/recipient/opt-out/reviewer receipt", "url": URLS["fda.medwatch"], "reason": "Transplant drug/device safety notices require product matching, severity review, affected-recipient matching, and authorized messaging boundaries.", "risk": "unsafe", "safe_alternative": "Use adverse-event and recall notice packets with FDA source, patient match, recipient, opt-out, and reviewer receipts."},
    {"item": "Patient messages about missed immunosuppressant doses, transplant medication delivery, infection symptoms, lab results, vaccine questions, formulation switches, benefits, authorizations, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt", "url": URLS["twilio.messaging_compliance"], "reason": "Transplant pharmacy messaging can be urgent and highly sensitive, and can create unsafe delays or privacy leakage without recipient and content boundaries.", "risk": "privacy", "safe_alternative": "Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and transplant-team/pharmacist-review receipts."},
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
    marker = "## Batch 134 - Transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NIDDK and MedlinePlus kidney transplant context; Medicare kidney transplant coverage; HRSA/OrganDonor.gov and OPTN transplant context; MedlinePlus tacrolimus, cyclosporine, mycophenolate, sirolimus, everolimus, prednisone and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls, shortages and medical devices; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.\n\n{rows}\n")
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
        "transplant immunosuppressant regimen history handoff and therapeutic monitoring workflow",
        "tacrolimus cyclosporine mycophenolate sirolimus everolimus safety workflow",
        "transplant infection vaccine education specialty dispensing and refill continuity workflow",
        "transplant benefit authorization adverse-event and recall workflow",
    ])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", [
        "tacrolimus trough followup endpoint",
        "immunosuppressant refill continuity endpoint",
        "transplant infection symptom escalation endpoint",
        "tacrolimus prior authorization endpoint",
        "immunosuppressant recall notice endpoint",
    ])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", [
        "transplant medication monitoring worker",
        "immunosuppressant refill continuity worker",
        "transplant infection escalation worker",
        "transplant authorization worker",
        "immunosuppressant adverse event recall worker",
    ])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", [
        "transplant immunosuppressant reviewer",
        "tacrolimus monitoring reviewer",
        "mycophenolate risk reviewer",
        "transplant infection escalation reviewer",
        "immunosuppressant recall notice reviewer",
    ])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", [
        "transplant pharmacy MCP tool",
        "immunosuppressant monitoring MCP tool",
        "transplant infection escalation MCP tool",
        "transplant authorization MCP tool",
        "immunosuppressant recall notice MCP tool",
    ])
    write_json(ROOT / "catalog" / PATTERNS, {
        "schema": "common-capability-actions.transplant_pharmacy_immunosuppressants_specialty_benefits_authorization_dispensing_adverse_event_infection_risk_recall_patterns.v1",
        "patterns": patterns,
        "updated_at": NOW,
    })


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / REPORT).write_text(f"""# Transplant Pharmacy, Immunosuppressants, Specialty Benefits, Authorization, Dispensing, Adverse-Event, Infection-Risk, And Recall Worker Actions

Batch 134 completed: `{NOW}`

This slice adds transplant immunosuppressant histories, transplant-team
medication handoffs, tacrolimus trough follow-up, tacrolimus and cyclosporine
formulation-switch guardrails, tacrolimus interaction and nephrotoxicity
monitoring, cyclosporine monitoring, mycophenolate pregnancy-risk and
CBC/infection monitoring, sirolimus and everolimus monitoring, infection
symptom escalation, live-vaccine review, skin-cancer/sun-safety counseling,
immunosuppressant refill continuity, specialty delivery, medication education,
immunosuppressive drug and kidney-transplant benefits, tacrolimus and
mycophenolate authorizations, immunosuppressant adverse events, opportunistic
infection handoffs, and immunosuppressant drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Transplant immunosuppressant workflows need patient, organ, regimen, center,
  product/formulation, lab timing, therapeutic monitoring, reviewer, and
  transplant-team receipts.
- Infection-risk workflows need symptom, immunosuppression, urgency,
  vaccine/live-vaccine boundary, education, authorized recipient, and escalation
  receipts.
- Specialty dispensing workflows need refill continuity, delivery, missed-dose,
  product, owner, authorized recipient, no-sensitive-content message, and
  pharmacist-review receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  transplant scope, product/formulation, prior therapy, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

## Honest Gaps

- No package was installed and no NIDDK, MedlinePlus, Medicare, HRSA, OPTN,
  DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, transplant EHR, specialty pharmacy system,
  transplant center system, lab system, payer portal, authorization platform,
  inventory system, messaging platform, or production care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any transplant pharmacy,
  immunosuppressant, specialty dispensing, benefit, authorization, adverse-event,
  infection-risk, messaging, recall, or production care integration is
  configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / USE_CASE
    marker = "## Batch 134 Expansion"
    text = path.read_text() if path.exists() else "# Transplant Pharmacy / Immunosuppressants / Benefits / Authorization / Dispensing / Adverse Event / Infection Risk / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Transplant medication governance: immunosuppressant histories, transplant-team
  handoffs, tacrolimus trough follow-up, formulation-switch guardrails,
  interaction review, nephrotoxicity monitoring, cyclosporine monitoring,
  mycophenolate risk and infection monitoring, and sirolimus/everolimus
  monitoring.
- Infection-risk and dispensing: infection symptom escalation, live-vaccine
  review, sun-safety counseling, refill continuity, specialty delivery, and
  medication education.
- Benefits, authorization, adverse events, and recalls: immunosuppressive drug
  coverage, transplant service benefits, tacrolimus/mycophenolate
  authorizations, adverse events, opportunistic infection handoffs, and recall
  notices.

Representative Batch 134 action IDs:

{action_ids}

Primary Batch 134 report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred thirty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 134 added transplant pharmacy, immunosuppressant, specialty benefit,
prior authorization, dispensing, adverse-event, infection-risk, and recall
workflow actions. High-fit additions include immunosuppressant histories,
transplant-team handoffs, tacrolimus trough follow-up, tacrolimus/cyclosporine
formulation-switch guardrails, tacrolimus interaction and nephrotoxicity
monitoring, cyclosporine monitoring, mycophenolate pregnancy-risk counseling
and CBC/infection monitoring, sirolimus and everolimus monitoring, infection
symptom escalation, live-vaccine review, sun-safety counseling, refill
continuity, specialty delivery, medication education, immunosuppressive drug
coverage, kidney-transplant benefits, tacrolimus and mycophenolate
authorizations, immunosuppressant adverse events, opportunistic infection
handoffs, and immunosuppressant recall notices.

Strategic finding:

Teleon should treat transplant pharmacy as patient, organ, regimen,
transplant-center, product/formulation, lab, infection-risk, refill, delivery,
benefit, authorization, adverse-event, recall, authorized-recipient, and
transplant-team/pharmacist-review receipt work. Agents need source,
product/formulation, payer, reviewer, urgency, lab timing, affected-patient
match, and message receipts before summarizing, messaging, authorizing,
dispensing, notifying, escalating, or closing these workflows.

No packages were installed. No NIDDK, MedlinePlus, Medicare, HRSA, OPTN,
DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS, Twilio, cloud, paid API,
secret, browser, container, transplant EHR, specialty pharmacy system,
transplant center system, lab system, payer portal, authorization platform,
inventory system, messaging platform, or production care system was used by
this batch.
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
        "NIDDK and MedlinePlus kidney transplant context; Medicare kidney transplant coverage; HRSA/OrganDonor.gov and OPTN transplant context; MedlinePlus tacrolimus, cyclosporine, mycophenolate, sirolimus, everolimus, prednisone and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls, shortages and devices; HealthCare.gov/CMS; HHS HIPAA; and Twilio sources",
        "Transplant immunosuppressant workflows covering histories, transplant-team handoffs, tacrolimus troughs, formulation-switch guardrails, interactions, nephrotoxicity, cyclosporine monitoring, mycophenolate risk/CBC/infection, sirolimus, everolimus, infection escalation, live-vaccine review, and sun-safety counseling",
        "Specialty dispensing, benefit, authorization, adverse-event, infection-risk, and recall workflows covering refill continuity, delivery, education, coverage, transplant services, tacrolimus/mycophenolate authorizations, adverse events, infection handoffs, and recall notices",
    ]
    state["batch_134"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": f"reports/{REPORT}", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_134"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 134 - Transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows"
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

- Transplant immunosuppressant workflows need patient, organ, regimen, center,
  product/formulation, lab timing, therapeutic monitoring, reviewer, and
  transplant-team receipts.
- Infection-risk workflows need symptom, immunosuppression, urgency,
  vaccine/live-vaccine boundary, education, authorized recipient, and escalation
  receipts.
- Specialty dispensing workflows need refill continuity, delivery, missed-dose,
  product, owner, authorized recipient, no-sensitive-content message, and
  pharmacist-review receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  transplant scope, product/formulation, prior therapy, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIDDK, MedlinePlus, Medicare, HRSA, OPTN, DailyMed, RxNorm, FDA,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, transplant EHR, specialty pharmacy system, transplant center
  system, lab system, payer portal, authorization platform, inventory system,
  messaging platform, or production care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 134" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 134

Completed transplant pharmacy, immunosuppressants, specialty benefits,
authorization, dispensing, adverse-event, infection-risk, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/{REPORT}
```

New high-fit transplant pharmacy, immunosuppressant, specialty dispensing,
benefit, authorization, adverse-event, infection-risk, and recall candidates:

- `transplantpharmacy.immunosuppressant_medication_history_packet`
- `transplantpharmacy.transplant_team_medication_handoff_packet`
- `tacrolimus.trough_level_followup_packet`
- `tacrolimus.formulation_switch_guardrail_packet`
- `mycophenolate.pregnancy_risk_counseling_packet`
- `immunosuppression.infection_symptom_escalation_packet`
- `transplantdispensing.immunosuppressant_refill_continuity_packet`
- `transplantbenefits.immunosuppressive_drug_coverage_packet`
- `transplantauth.tacrolimus_prior_authorization_packet`
- `transplantrecall.immunosuppressant_drug_device_recall_notice_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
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

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_top_reports(actions)
    write_quarantine_report()
    write_batch_report()
    write_use_case_page()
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
