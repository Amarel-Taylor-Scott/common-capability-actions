#!/usr/bin/env python3
"""Append Batch 102 pharmacy, medication access, prescriptions, prior authorization, and adherence actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 102
SLICE = "pharmacy, medication access, prescriptions, prior authorization, and adherence workflows"
NEXT_SLICE = "laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows"

SCORE_FIELDS = [
    "frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability",
    "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("fda.drugs", "FDA Drugs", "https://www.fda.gov/drugs", "FDA", "Official FDA context for human drugs, approvals, safety, shortages, and disposal resources."),
    ("fda.drugs_at_fda", "Drugs@FDA", "https://www.accessdata.fda.gov/scripts/cder/daf/", "FDA", "Official FDA-approved drug lookup database."),
    ("fda.ndc_directory", "FDA National Drug Code Directory", "https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm", "FDA", "Official FDA National Drug Code directory."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.disposal_unused_medicines", "FDA Disposal of Unused Medicines", "https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know", "FDA", "Official FDA context for safe medicine disposal."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.compounding", "FDA Human Drug Compounding", "https://www.fda.gov/drugs/human-drug-compounding", "FDA", "Official FDA context for human drug compounding."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("dea.take_back_day", "DEA Take Back Day", "https://www.dea.gov/takebackday", "Drug Enforcement Administration", "Official DEA context for prescription drug take-back locations and events."),
    ("dea.drug_scheduling", "DEA Drug Scheduling", "https://www.dea.gov/drug-information/drug-scheduling", "Drug Enforcement Administration", "Official DEA context for controlled-substance scheduling."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("cdc.overdose_prevention", "CDC Overdose Prevention", "https://www.cdc.gov/overdose-prevention/", "CDC", "Official CDC context for overdose prevention."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare context for Part D drug coverage."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare context for Extra Help and drug costs."),
    ("medicaid.prescription_drugs", "Medicaid Prescription Drugs", "https://www.medicaid.gov/medicaid/prescription-drugs", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid prescription drugs."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal an Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("hrsa.340b", "HRSA 340B Drug Pricing Program", "https://www.hrsa.gov/opa", "HRSA", "Official HRSA context for the 340B Drug Pricing Program."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_pharmacy_medication_access_prescription_priorauth_adherence_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_pharmacy_medication_access_prescription_priorauth_or_adherence_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_prescription_medication_coverage_priorauth_refill_or_adherence_scope_recorded",
            "authorization_privacy_clinical_pharmacist_coverage_shortage_or_safety_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_prescription_medication_coverage_priorauth_refill_or_adherence_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_pharmacy_medication_access_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_pharmacy_medication_access_prescription_priorauth_or_adherence_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_pharmacy_medication_access_prescription_priorauth_or_adherence_action_without_authorization_source_scope_and_reviewer_receipts",
                "expose_patient_prescription_medication_coverage_controlled_substance_or_adherence_data_without_authorized_recipient_review",
                "treat_unreviewed_medication_coverage_priorauth_or_safety_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_prescription_medication_coverage_priorauth_refill_or_adherence_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "pharmacy.prescription_intake_validation_packet", "name": "Pharmacy Prescription Intake Validation Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.drugs", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Validate prescription intake with patient, prescriber, drug label source, quantity/directions scope, privacy boundary, and receipt.", "problem": "Agents need prescription-source and privacy receipts before routing pharmacy intake tasks.", "receipts": ["patient_ref", "prescription_ref", "label_source", "validation_status", "decision"]},
    {"id": "pharmacy.e_prescription_patient_match_packet", "name": "E-Prescription Patient Match Packet", "cat": "data_validation", "score": 49, "sources": ["nlm.rxnorm", "hhs.hipaa_security_rule", "nist.privacy_framework"], "one": "Match e-prescriptions to patients with normalized medication, identity confidence, mismatch caveat, and security receipt.", "problem": "Agents need identity and terminology receipts before linking e-prescriptions to a patient profile.", "receipts": ["patient_ref", "prescription_ref", "match_confidence", "review_status", "decision"]},
    {"id": "pharmacy.ndc_label_lookup_packet", "name": "Pharmacy NDC Label Lookup Packet", "cat": "search_retrieval", "score": 49, "sources": ["fda.ndc_directory", "dailymed.labels", "nlm.rxnorm"], "one": "Resolve NDC and label data with product source, RxNorm normalization, label caveat, and lookup receipt.", "problem": "Agents need NDC, label, and terminology receipts before comparing drug products.", "receipts": ["ndc_ref", "label_ref", "rxnorm_status", "source_timestamp", "decision"]},
    {"id": "pharmacy.drug_utilization_review_handoff_packet", "name": "Pharmacy Drug Utilization Review Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "cdc.medication_safety", "hhs.hipaa_privacy_rule"], "one": "Prepare drug-utilization review handoffs with duplicate therapy, interaction/allergy flags, pharmacist owner, and receipt.", "problem": "Agents need pharmacist-reviewed safety receipts before acting on medication-risk signals.", "receipts": ["patient_ref", "medication_refs", "safety_flag_status", "pharmacist_owner", "decision"]},
    {"id": "pharmacy.allergy_contraindication_handoff_packet", "name": "Pharmacy Allergy Contraindication Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route allergy and contraindication concerns with label/source, patient history caveat, pharmacist review, and receipt.", "problem": "Agents need allergy and contraindication receipts before alerting patients or changing medication workflows.", "receipts": ["patient_ref", "medication_ref", "allergy_flag_status", "review_status", "decision"]},
    {"id": "pharmacy.compounding_boundary_packet", "name": "Pharmacy Compounding Boundary Packet", "cat": "legal_ops", "score": 49, "sources": ["fda.compounding", "fda.drugs", "hhs.hipaa_privacy_rule"], "one": "Review compounding requests with formulation scope, source caveat, patient-specific order, pharmacist review, and receipt.", "problem": "Agents need compounding-scope receipts before routing compounded medication requests.", "receipts": ["patient_ref", "compound_ref", "formulation_scope", "review_status", "decision"]},
    {"id": "pharmacy.drug_shortage_substitution_handoff_packet", "name": "Drug Shortage Substitution Handoff Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.drug_shortages", "dailymed.labels", "cdc.medication_safety"], "one": "Route shortage substitution questions with FDA shortage source, alternative caveat, prescriber/pharmacist owner, and receipt.", "problem": "Agents need shortage and clinical-review receipts before suggesting medication alternatives.", "receipts": ["medication_ref", "shortage_source", "alternative_caveat", "review_status", "decision"]},
    {"id": "pharmacy.delivery_temperature_chain_packet", "name": "Pharmacy Delivery Temperature Chain Packet", "cat": "security_compliance", "score": 48, "sources": ["dailymed.labels", "fda.drugs", "nist.privacy_framework"], "one": "Track medication delivery with storage caveat, temperature-sensitive flag, delivery handoff, privacy scope, and receipt.", "problem": "Agents need delivery and storage receipts before releasing temperature-sensitive medication shipments.", "receipts": ["patient_ref", "delivery_ref", "temperature_status", "handoff_status", "decision"]},
    {"id": "medication.medication_guide_counseling_packet", "name": "Medication Guide Counseling Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.medication_guides", "medlineplus.drug_information", "twilio.messaging_compliance"], "one": "Prepare medication-guide counseling with FDA guide source, patient questions, message consent, pharmacist review, and receipt.", "problem": "Agents need guide and counseling receipts before sending medication education follow-ups.", "receipts": ["patient_ref", "medication_ref", "guide_source", "message_status", "decision"]},
    {"id": "medication.reconciliation_source_packet", "name": "Medication Reconciliation Source Packet", "cat": "context_verification", "score": 50, "sources": ["cdc.medication_safety", "hhs.hipaa_privacy_rule", "dailymed.labels"], "one": "Reconcile medication lists with source handles, patient-reported caveat, label lookup, duplicate flags, and receipt.", "problem": "Agents need source-backed reconciliation receipts before summarizing active medications.", "receipts": ["patient_ref", "medication_list_ref", "source_status", "duplicate_flag_status", "decision"]},
    {"id": "medication.therapy_management_followup_packet", "name": "Medication Therapy Management Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.medication_safety", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Coordinate medication therapy management follow-ups with eligible-plan caveat, pharmacist owner, action items, and receipt.", "problem": "Agents need MTM and coverage receipts before assigning medication-management follow-up tasks.", "receipts": ["patient_ref", "plan_ref", "mtm_status", "pharmacist_owner", "decision"]},
    {"id": "medication.safe_disposal_takeback_packet", "name": "Medication Safe Disposal Take-Back Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.disposal_unused_medicines", "dea.take_back_day", "cdc.overdose_prevention"], "one": "Route unused-medication disposal with FDA instructions, take-back location/event source, controlled-risk caveat, and receipt.", "problem": "Agents need disposal and safety receipts before advising medication take-back or disposal steps.", "receipts": ["client_ref", "medication_ref", "takeback_source", "safety_caveat", "decision"]},
    {"id": "medication.adverse_event_medwatch_packet", "name": "Medication Adverse Event MedWatch Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "fda.drugs", "hhs.hipaa_privacy_rule"], "one": "Prepare adverse-event reporting packets with event facts, product source, patient privacy scope, reporter role, and receipt.", "problem": "Agents need adverse-event and reviewer receipts before routing MedWatch-related information.", "receipts": ["patient_ref", "event_ref", "product_source", "reporter_role", "decision"]},
    {"id": "prescription.refill_renewal_request_packet", "name": "Prescription Refill Renewal Request Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Route refill or renewal requests with medication, remaining supply, prescriber contact, message consent, and receipt.", "problem": "Agents need refill and communication receipts before contacting patients or prescribers.", "receipts": ["patient_ref", "prescription_ref", "days_supply_status", "message_status", "decision"]},
    {"id": "prescription.transfer_request_packet", "name": "Prescription Transfer Request Packet", "cat": "legal_ops", "score": 49, "sources": ["hhs.hipaa_privacy_rule", "fda.ndc_directory", "nlm.rxnorm"], "one": "Manage prescription transfers with receiving pharmacy, medication identity, consent, transfer boundary, and receipt.", "problem": "Agents need consent and medication-identity receipts before routing pharmacy transfer requests.", "receipts": ["patient_ref", "prescription_ref", "receiving_pharmacy_ref", "consent_status", "decision"]},
    {"id": "prescription.controlled_substance_safety_packet", "name": "Controlled Substance Prescription Safety Packet", "cat": "human_approval_review", "score": 50, "sources": ["dea.drug_scheduling", "cdc.overdose_prevention", "hhs.hipaa_privacy_rule"], "one": "Escalate controlled-substance prescription concerns with schedule source, overdose-risk caveat, pharmacist review, and receipt.", "problem": "Agents need controlled-substance safety receipts before messaging, routing, or summarizing sensitive prescriptions.", "receipts": ["patient_ref", "prescription_ref", "schedule_status", "review_status", "decision"]},
    {"id": "prescription.generic_substitution_review_packet", "name": "Generic Substitution Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.drugs_at_fda", "dailymed.labels", "medicaid.prescription_drugs"], "one": "Review generic substitution with FDA approval source, label comparison, payer/formulary caveat, and pharmacist receipt.", "problem": "Agents need substitution-source and pharmacist-review receipts before suggesting equivalent products.", "receipts": ["medication_ref", "generic_ref", "approval_source", "review_status", "decision"]},
    {"id": "priorauth.coverage_requirement_packet", "name": "Prior Authorization Coverage Requirement Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "medicaid.prescription_drugs"], "one": "Prepare prior-authorization requirement packets with payer, drug, coverage rule source, deadline, and receipt.", "problem": "Agents need payer and coverage receipts before telling patients or prescribers a PA is required.", "receipts": ["patient_ref", "payer_ref", "medication_ref", "requirement_source", "decision"]},
    {"id": "priorauth.documentation_submission_packet", "name": "Prior Authorization Documentation Submission Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule", "nist.privacy_framework"], "one": "Assemble prior-auth submissions with documentation checklist, consent, minimum-necessary scope, submission status, and receipt.", "problem": "Agents need documentation and privacy receipts before submitting or routing prior authorization material.", "receipts": ["patient_ref", "priorauth_ref", "document_scope", "submission_status", "decision"]},
    {"id": "priorauth.denial_appeal_packet", "name": "Prior Authorization Denial Appeal Packet", "cat": "legal_ops", "score": 49, "sources": ["healthcaregov.appeal_insurance_decision", "healthcaregov.prior_authorization", "hhs.hipaa_privacy_rule"], "one": "Prepare denial-appeal packets with denial reason, appeal deadline, supporting documents, privacy scope, and receipt.", "problem": "Agents need appeal and document-scope receipts before drafting or routing denial appeals.", "receipts": ["patient_ref", "denial_ref", "appeal_deadline", "document_status", "decision"]},
    {"id": "priorauth.step_therapy_exception_packet", "name": "Step Therapy Exception Packet", "cat": "human_approval_review", "score": 49, "sources": ["healthcaregov.prior_authorization", "dailymed.labels", "medicare.part_d"], "one": "Review step-therapy exception requests with prior therapies, medication source, coverage caveat, prescriber owner, and receipt.", "problem": "Agents need prescriber-reviewed exception receipts before routing step-therapy requests.", "receipts": ["patient_ref", "medication_ref", "prior_therapy_status", "prescriber_owner", "decision"]},
    {"id": "adherence.refill_reminder_packet", "name": "Medication Adherence Refill Reminder Packet", "cat": "notification_alerting", "score": 49, "sources": ["cdc.medication_safety", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Send refill reminders with medication class boundary, remaining supply, consent, no-sensitive-message rule, and receipt.", "problem": "Agents need adherence and messaging receipts before sending refill reminders.", "receipts": ["patient_ref", "medication_ref", "remaining_supply_status", "message_status", "decision"]},
    {"id": "adherence.missed_dose_followup_packet", "name": "Medication Adherence Missed Dose Follow-Up Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.drug_information", "cdc.medication_safety", "twilio.messaging_compliance"], "one": "Route missed-dose follow-ups with drug-information source, non-clinical caveat, pharmacist/prescriber escalation, and receipt.", "problem": "Agents need source and escalation receipts before responding to missed-dose questions.", "receipts": ["patient_ref", "medication_ref", "missed_dose_context", "escalation_status", "decision"]},
    {"id": "formulary.part_d_coverage_compare_packet", "name": "Part D Formulary Coverage Compare Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "medicare.extra_help_drug_costs", "fda.drugs_at_fda"], "one": "Compare Part D medication coverage with plan/source caveat, Extra Help context, drug identity, and receipt.", "problem": "Agents need plan and drug-source receipts before summarizing formulary or cost comparisons.", "receipts": ["patient_ref", "plan_ref", "drug_ref", "coverage_caveat", "decision"]},
    {"id": "drugaccess.extra_help_patient_assistance_packet", "name": "Drug Access Extra Help Patient Assistance Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.extra_help_drug_costs", "medicaid.prescription_drugs", "hrsa.340b"], "one": "Route medication-access assistance with Extra Help/Medicaid/340B source, income caveat, document scope, and receipt.", "problem": "Agents need assistance-program and document receipts before routing patients to medication cost support.", "receipts": ["patient_ref", "assistance_ref", "document_scope", "program_source", "decision"]},
]

QUARANTINE = [
    {"item": "Pharmacy prescription intake, patient matching, NDC/label lookup, DUR, allergy, contraindication, compounding, shortage substitution, or delivery action completed without prescription source, medication identity, pharmacist review, privacy scope, and receipt", "url": URLS["fda.drugs"], "reason": "Pharmacy operations combine clinical safety, identity, prescription, payer, and inventory data that cannot be treated as final without reviewer receipts.", "risk": "privacy", "safe_alternative": "Use prescription intake, e-prescription match, NDC lookup, DUR handoff, allergy handoff, compounding boundary, shortage substitution, and delivery packets."},
    {"item": "Medication guide, reconciliation, therapy management, safe disposal, or adverse-event report action completed without FDA/NLM/CDC source, patient authorization, pharmacist or clinician review, and safety receipt", "url": URLS["fda.medication_guides"], "reason": "Medication education and safety workflows can create harmful advice or expose adverse-event details without explicit source and review boundaries.", "risk": "unsafe", "safe_alternative": "Use medication guide, reconciliation, therapy management, safe disposal, and MedWatch packets."},
    {"item": "Prescription refill, renewal, transfer, controlled-substance, or generic substitution action completed without patient consent, prescriber/pharmacist owner, medication identity, controlled-substance caveat, and receipt", "url": URLS["dea.drug_scheduling"], "reason": "Prescription workflows are high-risk when they involve controlled substances, transfer authority, substitutions, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use refill renewal, transfer, controlled-substance safety, and generic substitution review packets."},
    {"item": "Prior authorization requirement, documentation, denial appeal, step therapy, formulary, or patient-assistance action completed without payer source, document scope, appeal deadline, privacy boundary, and reviewer receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Coverage workflows can misstate benefits or submit sensitive records without source-backed payer and privacy receipts.", "risk": "privacy", "safe_alternative": "Use prior authorization, appeal, step-therapy, formulary compare, and patient-assistance packets."},
    {"item": "Adherence reminder, missed-dose follow-up, refill reminder, or medication-access message sent as final clinical advice without authorized recipient, opt-out, source handle, pharmacist/prescriber escalation, and receipt", "url": URLS["cdc.medication_safety"], "reason": "Medication adherence messages can disclose sensitive information or imply clinical advice without review and messaging boundaries.", "risk": "privacy", "safe_alternative": "Use adherence refill reminder and missed-dose follow-up packets with source, opt-out, and escalation receipts."},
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


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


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
    marker = "## Batch 102 - Pharmacy, medication access, prescriptions, prior authorization, and adherence workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for FDA drugs, Drugs@FDA, NDC, Medication Guides, shortages, disposal, MedWatch, compounding, DailyMed labels, RxNorm, MedlinePlus drug information, DEA take-back and scheduling, CDC medication safety and overdose prevention, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HRSA 340B, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["pharmacy prescription intake validation and DUR workflow", "medication guide reconciliation and adverse-event workflow", "prescription refill transfer and controlled-substance safety workflow", "prior authorization documentation appeal and step-therapy workflow", "adherence reminder refill and missed-dose workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["prescription intake endpoint", "NDC label lookup endpoint", "prior authorization packet endpoint", "refill reminder endpoint", "drug shortage handoff endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["pharmacy DUR review worker", "prior-auth submission worker", "medication label reconciliation worker", "adherence reminder worker", "drug shortage source refresh worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["pharmacy label source reviewer", "prior authorization document-scope reviewer", "medication adherence message reviewer", "controlled-substance escalation reviewer", "drug shortage substitution caveat reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["pharmacy prescription intake MCP tool", "NDC label lookup MCP tool", "prior authorization MCP tool", "adherence reminder MCP tool", "medication access MCP tool"])
    write_json(ROOT / "catalog" / "pharmacy-medication-access-prescriptions-prior-authorization-adherence-patterns.json", {"schema": "common-capability-actions.pharmacy_medication_access_prescriptions_prior_authorization_adherence_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md").write_text(f"""# Pharmacy, Medication Access, Prescriptions, Prior Authorization, And Adherence Worker Actions

Batch 102 completed: `{NOW}`

This slice adds prescription intake, e-prescription patient matching, NDC/label
lookup, drug-utilization review handoff, allergy/contraindication handoff,
compounding boundary review, shortage substitution handoff, delivery temperature
chain, medication-guide counseling, reconciliation, medication therapy
management, safe disposal/take-back, MedWatch adverse-event routing, refill and
renewal requests, transfer requests, controlled-substance safety, generic
substitution, prior authorization requirements, documentation submission, denial
appeals, step-therapy exceptions, adherence refill reminders, missed-dose
follow-up, Part D formulary comparison, and medication-access assistance.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Pharmacy workflows need prescription, patient identity, NDC, label, RxNorm,
  pharmacist-review, privacy, and safety receipts.
- Medication-access workflows need coverage, prior-auth, appeal, Part D,
  Medicaid, 340B, Extra Help, document-scope, and payer-source receipts.
- Prescription workflows need refill, renewal, transfer, controlled-substance,
  generic substitution, prescriber/pharmacist owner, and authorization receipts.
- Adherence workflows need opt-in messaging, no-sensitive-content boundaries,
  missed-dose caveats, escalation owner, and source-backed follow-up receipts.

## Honest Gaps

- No package was installed and no FDA, DailyMed, NLM, MedlinePlus, DEA, CDC,
  Medicare, Medicaid, HealthCare.gov, HRSA, HHS, NIST, Twilio, cloud resource,
  paid API, secret, browser, container, pharmacy management system,
  e-prescribing network, claims switch, payer portal, EHR, drug inventory
  system, messaging system, or production medication-access system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any pharmacy, prescription, prior-auth,
  payer, formulary, adherence, drug-label, shortage, inventory, messaging, or
  production medication-access integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "pharmacy-medication-access-prescriptions-prior-authorization-adherence.md"
    marker = "## Batch 102 Expansion"
    text = path.read_text() if path.exists() else "# Pharmacy / Medication Access / Prescriptions / Prior Authorization / Adherence Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Pharmacy operations: prescription intake, e-prescription matching, NDC/label
  lookup, DUR, allergy/contraindication handoff, compounding, shortages, and
  delivery temperature chain.
- Medication safety: Medication Guides, reconciliation, medication therapy
  management, disposal/take-back, adverse events, and controlled substances.
- Coverage and access: Part D, Medicaid, 340B, Extra Help, prior authorization,
  documentation, denial appeals, and step-therapy exceptions.
- Adherence: refill reminders, missed-dose follow-up, opt-in messaging, and
  escalation to pharmacist or prescriber review.

Representative Batch 102 action IDs:

{action_ids}

Primary Batch 102 report:

```text
/home/username/code_projects/common-capability-actions/reports/pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 102 added pharmacy, medication access, prescriptions, prior authorization,
and adherence workflow actions. High-fit additions include prescription intake,
e-prescription matching, NDC/label lookup, drug-utilization review, allergy and
contraindication handoff, compounding, shortage substitution, delivery
temperature chain, Medication Guide counseling, reconciliation, therapy
management, safe disposal, MedWatch routing, refill/renewal, transfer,
controlled-substance safety, generic substitution, prior-auth requirements,
prior-auth documentation, denial appeals, step-therapy exceptions, adherence
reminders, missed-dose follow-up, formulary comparison, and patient assistance.

Strategic finding:

Teleon should treat pharmacy and medication access automation as source-backed
identity, medication label, pharmacist-review, payer-source, coverage,
prior-auth, controlled-substance, adherence-message, and privacy boundary work.
Agents need patient, prescriber, pharmacy, medication, label, NDC, RxNorm,
coverage, payer, prior-auth, appeal, refill, reminder, shortage, adverse-event,
and source receipts before messaging, routing, submitting, comparing, or
summarizing medication workflows.

No packages were installed. No FDA, DailyMed, NLM, MedlinePlus, DEA, CDC,
Medicare, Medicaid, HealthCare.gov, HRSA, HHS, NIST, Twilio, cloud, paid API,
secret, browser, container, pharmacy management system, e-prescribing network,
claims switch, payer portal, EHR, drug inventory system, messaging system, or
production medication-access system was used by this batch.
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
        "FDA drugs, Drugs@FDA, NDC, Medication Guides, shortages, disposal, MedWatch, compounding, DailyMed labels, RxNorm, MedlinePlus drug information, DEA take-back and scheduling, CDC medication safety and overdose prevention, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HRSA 340B, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging sources",
        "Pharmacy and prescription workflows covering prescription intake, e-prescription matching, NDC lookup, DUR, allergy/contraindication review, compounding, shortage substitution, delivery chain, refill, transfer, controlled-substance, and generic substitution",
        "Medication access, prior authorization, and adherence workflows covering medication guides, reconciliation, therapy management, safe disposal, MedWatch, Part D, Medicaid, 340B, Extra Help, prior-auth requirements, submission, appeals, step therapy, refill reminders, and missed-dose follow-up",
    ]
    state["batch_102"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_102"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 102 - Pharmacy, medication access, prescriptions, prior authorization, and adherence workflows"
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
- Added `catalog/pharmacy-medication-access-prescriptions-prior-authorization-adherence-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md`.
- Added `use-cases/pharmacy-medication-access-prescriptions-prior-authorization-adherence.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Pharmacy workflows need prescription, patient identity, NDC, label, RxNorm,
  pharmacist-review, privacy, and safety receipts.
- Medication-access workflows need coverage, prior-auth, appeal, Part D,
  Medicaid, 340B, Extra Help, document-scope, and payer-source receipts.
- Prescription workflows need refill, renewal, transfer, controlled-substance,
  generic substitution, prescriber/pharmacist owner, and authorization receipts.
- Adherence workflows need opt-in messaging, no-sensitive-content boundaries,
  missed-dose caveats, escalation owner, and source-backed follow-up receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FDA, DailyMed, NLM, MedlinePlus, DEA, CDC, Medicare, Medicaid,
  HealthCare.gov, HRSA, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, pharmacy management system, e-prescribing network, claims
  switch, payer portal, EHR, drug inventory system, messaging system, or
  production medication-access system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 102" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 102

Completed pharmacy, medication access, prescriptions, prior authorization, and
adherence workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md
```

New high-fit pharmacy, medication-access, prescription, prior-auth, and
adherence candidates:

- `pharmacy.prescription_intake_validation_packet`
- `pharmacy.drug_utilization_review_handoff_packet`
- `pharmacy.drug_shortage_substitution_handoff_packet`
- `medication.medication_guide_counseling_packet`
- `medication.reconciliation_source_packet`
- `medication.adverse_event_medwatch_packet`
- `prescription.controlled_substance_safety_packet`
- `priorauth.coverage_requirement_packet`
- `priorauth.documentation_submission_packet`
- `priorauth.denial_appeal_packet`
- `adherence.refill_reminder_packet`
- `drugaccess.extra_help_patient_assistance_packet`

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
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
