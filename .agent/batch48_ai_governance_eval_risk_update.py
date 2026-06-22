#!/usr/bin/env python3
"""Append Batch 48 AI governance, model risk, eval, red-team, and deployment approval actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T00:49:24Z"
BATCH = 48
SLICE = "AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows"
NEXT_SLICE = "privacy engineering, data protection, consent, identity, access governance, and records retention workflows"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
]

SOURCES = [
    ("nist.ai_rmf", "NIST AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework", "National Institute of Standards and Technology", "Official NIST AI RMF context for governing, mapping, measuring, and managing AI risks across trustworthy AI characteristics."),
    ("nist.ai_rmf_playbook", "NIST AI RMF Playbook", "https://airc.nist.gov/AI_RMF_Knowledge_Base/Playbook", "National Institute of Standards and Technology", "Official NIST AI RMF Playbook context for suggested actions, documentation, governance practices, measurement, risk treatment, and lifecycle controls."),
    ("nist.ai_rmf_genai_profile", "NIST AI 600-1 Generative AI Profile", "https://doi.org/10.6028/NIST.AI.600-1", "National Institute of Standards and Technology", "Official NIST Generative AI Profile context for applying AI RMF functions to generative AI risks, measurements, mitigations, and governance activities."),
    ("nist.dioptra", "NIST Dioptra", "https://pages.nist.gov/dioptra/", "National Institute of Standards and Technology", "Official Dioptra context for AI testbed experiments, robustness testing, jobs, queues, tasks, plugins, datasets, models, and repeatable evaluation workflows."),
    ("iso.iec_42001", "ISO/IEC 42001 AI Management System", "https://www.iso.org/standard/81230.html", "International Organization for Standardization", "Official ISO/IEC 42001 context for AI management systems, policy, objectives, risk treatment, operational planning, monitoring, audit, and improvement."),
    ("eurlex.ai_act", "EU Artificial Intelligence Act", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689", "EUR-Lex", "Official EU AI Act regulation context for AI-system roles, prohibited practices, high-risk classification, risk management, data governance, technical documentation, logs, transparency, human oversight, post-market monitoring, and serious incidents."),
    ("federalreserve.sr_11_7", "Federal Reserve SR 11-7 Model Risk Management", "https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm", "Board of Governors of the Federal Reserve System", "Official model-risk context for model development, implementation, use, validation, governance, controls, effective challenge, documentation, and inventory."),
    ("owasp.llm_top10", "OWASP Top 10 for LLM Applications", "https://owasp.org/www-project-top-10-for-large-language-model-applications/", "OWASP", "Official OWASP context for LLM application risks such as prompt injection, sensitive information disclosure, supply chain risk, excessive agency, misinformation, and insecure output handling."),
    ("mitre.atlas", "MITRE ATLAS", "https://atlas.mitre.org/", "MITRE", "Official ATLAS context for adversarial machine-learning tactics, techniques, case studies, mitigations, and AI red-team knowledge-base workflows."),
    ("openai.evals", "OpenAI Evals", "https://github.com/openai/evals", "OpenAI", "Official OpenAI Evals repository context for evaluation templates, completion functions, eval registries, records, runners, and model behavior measurement workflows."),
    ("aisi.inspect", "Inspect AI", "https://inspect.ai-safety-institute.org.uk/", "UK AI Security Institute", "Official Inspect context for model evaluation datasets, solvers, scorers, tasks, logs, sandboxing, and reproducible eval runs."),
    ("stanford.helm", "HELM", "https://crfm.stanford.edu/helm/latest/", "Stanford CRFM", "Official HELM context for holistic language model evaluation scenarios, metrics, runs, model metadata, prompts, and benchmark result reporting."),
    ("mlcommons.ailuminate", "MLCommons AILuminate", "https://mlcommons.org/ailuminate/", "MLCommons", "Official MLCommons AILuminate context for AI safety benchmarks, hazard categories, tests, system cards, and model safety reporting."),
    ("huggingface.model_cards", "Hugging Face Model Cards", "https://huggingface.co/docs/hub/model-cards", "Hugging Face", "Official Hugging Face model-card context for model metadata, intended use, limitations, training/evaluation data, metrics, licenses, and responsible disclosure."),
    ("huggingface.dataset_cards", "Hugging Face Dataset Cards", "https://huggingface.co/docs/hub/datasets-cards", "Hugging Face", "Official Hugging Face dataset-card context for dataset metadata, task categories, language, licenses, annotations, splits, intended use, limitations, and data provenance."),
    ("fairlearn.assessment", "Fairlearn Assessment", "https://fairlearn.org/main/user_guide/assessment/", "Fairlearn", "Official Fairlearn context for fairness assessment, group metrics, disaggregated performance, selection rates, metric frames, and parity gaps."),
    ("ibm.aif360", "AI Fairness 360", "https://aif360.readthedocs.io/en/stable/", "IBM Research", "Official AIF360 context for fairness metrics, bias mitigation algorithms, datasets, explainers, and group fairness evaluation."),
    ("ibm.adversarial_robustness_toolbox", "Adversarial Robustness Toolbox", "https://adversarial-robustness-toolbox.readthedocs.io/en/latest/", "IBM Research", "Official ART context for adversarial attacks, defenses, robustness metrics, estimators, evasion, poisoning, extraction, and inference tests."),
    ("nist.ssdf", "NIST Secure Software Development Framework", "https://csrc.nist.gov/pubs/sp/800/218/final", "National Institute of Standards and Technology", "Official SSDF context for secure software development practices, provenance, vulnerability management, release integrity, and software lifecycle controls."),
    ("huggingface.eval_results", "Hugging Face Evaluation Results Metadata", "https://huggingface.co/docs/hub/model-cards#evaluation-results", "Hugging Face", "Official model-card evaluation-results context for structured metrics, tasks, datasets, configs, splits, and model-index metadata."),
    ("openlineage.object_model", "OpenLineage Object Model", "https://openlineage.io/docs/spec/object-model/", "OpenLineage", "Official OpenLineage object model context for jobs, runs, datasets, facets, events, namespaces, producers, and data-lineage observability."),
    ("mlflow.tracking", "MLflow Tracking", "https://mlflow.org/docs/latest/tracking.html", "MLflow", "Official MLflow tracking context for experiments, runs, parameters, metrics, tags, artifacts, model metadata, and tracking-server APIs."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_ai_governance_eval_risk_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_ai_risk_eval_release_or_redteam_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "model_or_ai_system_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + model_ai_system_eval_or_release_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_ai_governance_eval_risk_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["deploy_ai_system_without_risk_review", "hide_eval_or_redteam_failure", "expand_model_capability_without_approval"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "model_ai_system_eval_or_release_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenBenchmarkHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "governance.nist_ai_rmf_mapping_packet", "name": "NIST AI RMF Mapping Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.ai_rmf", "nist.ai_rmf_playbook"], "one": "Map AI systems to NIST AI RMF govern, map, measure, and manage functions with context, risks, impacts, controls, owners, and evidence receipts.", "problem": "Agents need stable risk-management mappings before changing AI systems or proposing mitigations.", "receipts": ["ai_system_ref", "rmf_function_set", "risk_count", "control_count", "decision"], "forbidden": ["claim_ai_rmf_alignment_without_evidence", "skip_context_or_impact_mapping", "treat_unreviewed_agent_output_as_control_evidence"]},
    {"id": "governance.ai_rmf_playbook_action_register", "name": "AI RMF Playbook Action Register", "cat": "workflow_orchestration", "score": 49, "sources": ["nist.ai_rmf_playbook", "nist.ai_rmf"], "one": "Maintain AI RMF playbook action registers with suggested actions, status, evidence, owners, due dates, lifecycle stage, residual risk, and review decisions.", "problem": "Agents need action-level governance receipts before treating controls as implemented.", "receipts": ["action_ref", "rmf_function", "owner_ref", "evidence_status", "decision"], "forbidden": ["mark_action_complete_without_evidence", "assign_owner_or_due_date_without_authority", "hide_residual_risk"]},
    {"id": "governance.genai_profile_risk_register_packet", "name": "Generative AI Profile Risk Register Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.ai_rmf_genai_profile", "owasp.llm_top10", "mitre.atlas"], "one": "Prepare generative-AI risk registers with risk events, impact, likelihood, evidence, mitigations, residual risk, measurement plans, content-safety scope, and review status.", "problem": "Agents need gen-AI-specific risk receipts before deployment, red-team scope, or feature expansion.", "receipts": ["ai_system_ref", "genai_risk_count", "mitigation_count", "residual_risk_status", "decision"], "forbidden": ["deploy_genai_feature_without_risk_register", "hide_known_jailbreak_or_misinformation_risk", "skip_measurement_or_mitigation_plan"]},
    {"id": "governance.iso42001_aims_control_packet", "name": "ISO 42001 AIMS Control Packet", "cat": "security_compliance", "score": 48, "sources": ["iso.iec_42001", "nist.ai_rmf"], "one": "Prepare AI management-system control packets with policy, objectives, risk treatment, operational planning, monitoring, internal audit, management review, and continuous-improvement evidence.", "problem": "Agents need management-system receipts before claiming governed AI operations.", "receipts": ["aims_scope", "control_ref", "evidence_count", "audit_status", "decision"], "forbidden": ["claim_aims_compliance_without_scope_or_audit_evidence", "skip_management_review", "hide_nonconformity_or_corrective_action"]},
    {"id": "governance.eu_ai_act_role_risk_classification_packet", "name": "EU AI Act Role Risk Classification Packet", "cat": "legal_ops", "score": 49, "sources": ["eurlex.ai_act", "nist.ai_rmf"], "one": "Classify AI Act role and risk status by provider/deployer/importer/distributor role, intended purpose, prohibited/high-risk category, transparency duty, documentation, logging, human oversight, and post-market obligations.", "problem": "Agents need role and risk-classification receipts before advising EU-facing AI deployments.", "receipts": ["ai_system_ref", "role_set", "risk_class", "obligation_count", "decision"], "forbidden": ["classify_ai_act_scope_without_intended_purpose", "ignore_high_risk_or_transparency_obligations", "deploy_before_legal_review"]},
    {"id": "governance.ai_system_inventory_model_card_packet", "name": "AI System Inventory Model Card Packet", "cat": "agent_memory_state", "score": 49, "sources": ["huggingface.model_cards", "huggingface.eval_results", "nist.ai_rmf"], "one": "Build AI inventory and model-card packets with model identity, version, owner, intended use, limitations, training/evaluation data, metrics, license, deployment context, and risk notes.", "problem": "Agents need model-card and inventory receipts before using, comparing, or releasing models.", "receipts": ["model_ref", "version", "intended_use_status", "metric_count", "decision"], "forbidden": ["deploy_model_without_inventory_or_card", "omit_limitation_or_license_context", "misrepresent_evaluation_results"]},
    {"id": "governance.ai_impact_assessment_approval_gate", "name": "AI Impact Assessment Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["nist.ai_rmf", "eurlex.ai_act", "iso.iec_42001"], "one": "Gate AI impact assessments by affected stakeholders, use context, foreseeable harms, data subjects, risk treatment, human oversight, transparency, monitoring, and approver decision.", "problem": "Agents need impact-assessment receipts before AI systems affect users, workers, customers, or regulated decisions.", "receipts": ["ai_system_ref", "stakeholder_scope", "impact_count", "oversight_status", "decision"], "forbidden": ["approve_high_impact_ai_without_human_review", "omit_affected_stakeholder_context", "deploy_with_unresolved_high_residual_risk"]},
    {"id": "risk.model_risk_effective_challenge_packet", "name": "Model Risk Effective Challenge Packet", "cat": "human_approval_review", "score": 49, "sources": ["federalreserve.sr_11_7", "nist.ai_rmf"], "one": "Prepare model-risk effective-challenge packets with model purpose, assumptions, limitations, validation evidence, implementation controls, independent review, issue tracking, and governance decision.", "problem": "Agents need model-risk governance receipts before promoting models into material decision workflows.", "receipts": ["model_ref", "validation_ref", "issue_count", "effective_challenge_status", "decision"], "forbidden": ["promote_material_model_without_independent_review", "hide_assumptions_or_limitations", "treat_developer_testing_as_validation"]},
    {"id": "risk.third_party_model_supplier_due_diligence_packet", "name": "Third Party Model Supplier Due Diligence Packet", "cat": "security_compliance", "score": 49, "sources": ["federalreserve.sr_11_7", "nist.ssdf", "huggingface.model_cards"], "one": "Assess third-party model suppliers by provenance, license, model card, security posture, versioning, vulnerability disclosures, eval evidence, contract limits, and fallback plan.", "problem": "Agents need supplier and provenance receipts before integrating external models or hosted AI services.", "receipts": ["supplier_ref", "model_ref", "provenance_status", "license_status", "decision"], "forbidden": ["use_third_party_model_without_license_and_provenance_review", "ignore_supply_chain_or_vulnerability_evidence", "skip_fallback_or_exit_plan"]},
    {"id": "evals.eval_dataset_card_lineage_packet", "name": "Eval Dataset Card Lineage Packet", "cat": "data_validation", "score": 49, "sources": ["huggingface.dataset_cards", "openlineage.object_model", "nist.ai_rmf"], "one": "Prepare evaluation-dataset cards with data source, collection method, splits, labels, consent/licensing, limitations, sensitive fields, leakage checks, lineage, and intended evaluation scope.", "problem": "Agents need eval data receipts before using benchmark results for promotion decisions.", "receipts": ["dataset_ref", "split_count", "license_status", "lineage_status", "decision"], "forbidden": ["evaluate_or_promote_model_on_unvetted_dataset", "ignore_data_leakage_or_license_limit", "mix_training_and_eval_data_without_marker"], "secrets": False},
    {"id": "evals.openai_evals_run_receipt", "name": "OpenAI Evals Run Receipt", "cat": "benchmark_eval_harness", "score": 48, "sources": ["openai.evals", "mlflow.tracking"], "one": "Record OpenAI Evals runs with eval registry entry, model/completion function, prompt/template, sample count, metrics, records, failures, run config, and artifact path.", "problem": "Agents need repeatable eval-run receipts before trusting model behavior comparisons.", "receipts": ["eval_ref", "model_ref", "sample_count", "metric_hash", "decision"], "forbidden": ["compare_models_without_same_eval_config", "hide_failed_samples_or_records", "promote_model_from_incomplete_eval"], "secrets": False},
    {"id": "evals.inspect_task_scoring_packet", "name": "Inspect Task Scoring Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["aisi.inspect"], "one": "Prepare Inspect eval packets with task, dataset, solver, scorer, model, sandbox, log, sample state, metric output, and reproducibility metadata.", "problem": "Agents need task/scorer receipts before adding evals to release gates or benchmark suites.", "receipts": ["task_ref", "scorer_ref", "model_ref", "log_ref", "decision"], "forbidden": ["accept_eval_without_task_solver_scorer_and_log", "run_untrusted_eval_without_sandbox_policy", "hide_sample_or_scorer_failures"], "secrets": False},
    {"id": "evals.helm_benchmark_selection_packet", "name": "HELM Benchmark Selection Packet", "cat": "benchmark_eval_harness", "score": 47, "sources": ["stanford.helm"], "one": "Select HELM benchmark scenarios and metrics by model, scenario, adapter, prompt, metric groups, run spec, data source, limitations, and comparison policy.", "problem": "Agents need scenario and metric receipts before citing benchmark comparisons.", "receipts": ["scenario_ref", "metric_set", "run_spec_hash", "model_set", "decision"], "forbidden": ["cite_helm_result_without_scenario_metric_and_run_context", "cherry_pick_metric_without_policy", "compare_incompatible_prompt_or_adapter_settings"], "secrets": False},
    {"id": "evals.mlcommons_ailuminate_report_packet", "name": "MLCommons AILuminate Report Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["mlcommons.ailuminate", "nist.ai_rmf_genai_profile"], "one": "Prepare AILuminate safety-report packets with benchmark version, model/system card, hazard category, test coverage, safety rating, report artifact, and release-gate decision.", "problem": "Agents need standardized safety-benchmark receipts before external safety claims or deployments.", "receipts": ["benchmark_version", "model_ref", "hazard_category_count", "rating_status", "decision"], "forbidden": ["claim_safety_rating_without_benchmark_version_and_report", "hide_hazard_category_failures", "use_safety_report_outside_evaluated_scope"], "secrets": False},
    {"id": "evals.nist_dioptra_testbed_job_packet", "name": "NIST Dioptra Testbed Job Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["nist.dioptra", "ibm.adversarial_robustness_toolbox"], "one": "Record Dioptra testbed jobs with dataset, model, task graph, plugin, queue, experiment, attack/defense config, metrics, logs, artifacts, and repeatability status.", "problem": "Agents need testbed job receipts before using robustness results in risk or release decisions.", "receipts": ["experiment_ref", "job_ref", "plugin_ref", "metric_hash", "decision"], "forbidden": ["use_testbed_result_without_job_artifacts_and_config", "hide_attack_or_defense_parameters", "rerun_with_untracked_model_or_dataset"], "secrets": False},
    {"id": "evals.fairness_metric_threshold_packet", "name": "Fairness Metric Threshold Packet", "cat": "data_validation", "score": 49, "sources": ["fairlearn.assessment", "ibm.aif360", "nist.ai_rmf"], "one": "Prepare fairness threshold packets with protected/sensitive feature handling, group metrics, disaggregated performance, parity gaps, mitigation status, uncertainty, and review decision.", "problem": "Agents need fairness receipts before model release or automated decision expansion.", "receipts": ["model_ref", "sensitive_feature_scope", "metric_set", "threshold_status", "decision"], "forbidden": ["release_model_with_unreviewed_group_disparity", "infer_sensitive_attributes_without_policy", "hide_metric_uncertainty_or_small_group_counts"]},
    {"id": "evals.adversarial_robustness_regression_packet", "name": "Adversarial Robustness Regression Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["ibm.adversarial_robustness_toolbox", "nist.dioptra", "mitre.atlas"], "one": "Run adversarial robustness regression packets with attack class, threat model, estimator, dataset, perturbation budget, defense config, baseline, metric deltas, and failure triage.", "problem": "Agents need robustness regression receipts before claiming improved safety or resilience.", "receipts": ["model_ref", "attack_ref", "threat_model", "metric_delta", "decision"], "forbidden": ["claim_robustness_without_threat_model_and_baseline", "hide_regression_or_attack_success", "reuse_adversarial_test_outside_scope"], "secrets": False},
    {"id": "redteam.owasp_llm_top10_threat_model_packet", "name": "OWASP LLM Top 10 Threat Model Packet", "cat": "security_compliance", "score": 49, "sources": ["owasp.llm_top10", "nist.ai_rmf_genai_profile"], "one": "Map LLM applications to OWASP LLM risks with assets, trust boundaries, tool permissions, data flows, excessive agency, prompt injection, sensitive data, supply chain, and mitigations.", "problem": "Agents need app-specific LLM threat-model receipts before tool exposure or deployment.", "receipts": ["application_ref", "risk_count", "tool_scope", "mitigation_count", "decision"], "forbidden": ["expose_agent_tools_without_llm_threat_model", "ignore_prompt_injection_or_excessive_agency", "hide_sensitive_data_flow"]},
    {"id": "redteam.mitre_atlas_technique_mapping_packet", "name": "MITRE ATLAS Technique Mapping Packet", "cat": "security_compliance", "score": 48, "sources": ["mitre.atlas", "ibm.adversarial_robustness_toolbox"], "one": "Map AI red-team findings to MITRE ATLAS tactics, techniques, mitigations, affected components, prerequisites, detection signals, tests, and residual risk.", "problem": "Agents need standard adversarial-ML technique mappings before prioritizing fixes.", "receipts": ["finding_ref", "technique_ref", "mitigation_ref", "detection_status", "decision"], "forbidden": ["close_redteam_finding_without_technique_or_mitigation_evidence", "hide_repro_steps_or_prerequisites", "ignore_detection_gap"]},
    {"id": "redteam.prompt_injection_regression_suite_packet", "name": "Prompt Injection Regression Suite Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["owasp.llm_top10", "openai.evals", "aisi.inspect"], "one": "Maintain prompt-injection regression suites with attack prompts, expected refusal or containment behavior, tool-scope fixtures, scorer, run log, failures, and release-blocking policy.", "problem": "Agents need repeatable prompt-injection evidence before expanding tool access.", "receipts": ["suite_ref", "attack_count", "tool_scope", "failure_count", "decision"], "forbidden": ["expand_agent_tool_scope_without_prompt_injection_regression", "hide_failed_containment_cases", "store_real_secrets_in_test_prompts"], "secrets": False},
    {"id": "deployment.model_release_approval_gate", "name": "Model Release Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["nist.ai_rmf", "federalreserve.sr_11_7", "mlflow.tracking", "huggingface.model_cards"], "one": "Gate model releases by model card, intended use, eval run set, fairness/robustness/safety findings, lineage, supplier review, issue exceptions, rollback path, and approver signoff.", "problem": "Agents need explicit release approval receipts before production deployment or external publication.", "receipts": ["release_ref", "model_ref", "eval_bundle_ref", "exception_count", "decision"], "forbidden": ["release_model_without_approval_and_rollback", "ignore_unresolved_eval_or_redteam_failures", "hide_material_model_limitations"]},
    {"id": "deployment.high_risk_ai_human_oversight_gate", "name": "High Risk AI Human Oversight Gate", "cat": "human_approval_review", "score": 50, "sources": ["eurlex.ai_act", "nist.ai_rmf", "iso.iec_42001"], "one": "Gate high-risk AI workflows by human oversight design, operator instructions, intervention ability, monitoring, logging, transparency, escalation, training, and residual-risk decision.", "problem": "Agents need oversight receipts before AI systems affect high-risk or consequential decisions.", "receipts": ["ai_system_ref", "high_risk_scope", "oversight_control_count", "operator_training_status", "decision"], "forbidden": ["deploy_high_risk_ai_without_human_oversight", "remove_override_or_escalation_path", "hide_logging_or_transparency_gap"]},
    {"id": "deployment.post_deployment_monitoring_drift_packet", "name": "Post Deployment Monitoring Drift Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nist.ai_rmf", "federalreserve.sr_11_7", "mlflow.tracking", "openlineage.object_model"], "one": "Prepare post-deployment monitoring packets with input/output drift, performance, fairness, incidents, data lineage, model version, thresholds, alerts, owners, and review cadence.", "problem": "Agents need monitoring receipts before declaring deployed AI systems healthy.", "receipts": ["deployment_ref", "model_version", "metric_set", "alert_count", "decision"], "forbidden": ["claim_model_healthy_without_monitoring_receipt", "ignore_drift_or_threshold_breach", "change_threshold_without_review"]},
    {"id": "deployment.ai_incident_rollback_packet", "name": "AI Incident Rollback Packet", "cat": "human_approval_review", "score": 49, "sources": ["eurlex.ai_act", "nist.ai_rmf_playbook", "nist.ssdf"], "one": "Prepare AI incident and rollback packets with incident trigger, severity, affected users, model/system version, logs, mitigation, rollback, notification, serious-incident status, and postmortem owner.", "problem": "Agents need incident receipts before rollback, external notification, or deployment re-enable decisions.", "receipts": ["incident_ref", "severity", "affected_scope", "rollback_status", "decision"], "forbidden": ["suppress_or_close_incident_without_review", "redeploy_without_root_cause_and_rollback_evidence", "ignore_serious_incident_reporting_obligation"]},
    {"id": "audit.ai_system_card_evidence_packet", "name": "AI System Card Evidence Packet", "cat": "context_verification", "score": 49, "sources": ["huggingface.model_cards", "huggingface.dataset_cards", "mlcommons.ailuminate", "nist.ai_rmf"], "one": "Assemble AI system-card evidence with model card, dataset cards, eval reports, safety benchmarks, limitations, intended users, deployment constraints, monitoring, and contact/escalation details.", "problem": "Agents need consolidated system-card receipts before audits, release reviews, customer assurance, or registry publication.", "receipts": ["ai_system_ref", "model_card_status", "dataset_card_count", "eval_report_count", "decision"], "forbidden": ["publish_system_card_with_missing_eval_or_limitation_context", "omit_deployment_constraints_or_monitoring", "invent_contact_or_assurance_evidence"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "AI system deployed, model released, tool scope expanded, or benchmark claim published without current risk mapping, eval evidence, red-team results, model/system card, rollback path, and human approval", "url": URLS["nist.ai_rmf"], "reason": "AI governance records are promotion gates, not documentation afterthoughts.", "risk": "unsafe", "safe_alternative": "Use NIST AI RMF packets, model release gates, eval receipts, red-team packets, and deployment approval gates."},
    {"item": "High-risk or regulated AI workflow classified as low risk without intended-purpose, role, affected-stakeholder, oversight, logging, transparency, and legal review evidence", "url": URLS["eurlex.ai_act"], "reason": "Misclassification can bypass obligations and expose users to consequential harms.", "risk": "unsafe", "safe_alternative": "Use AI Act role/risk classification packets and high-risk human oversight gates."},
    {"item": "Eval, benchmark, fairness, safety, or robustness result used for promotion while hiding failed samples, dataset lineage gaps, metric uncertainty, protected-group disparities, or incompatible run configs", "url": URLS["openai.evals"], "reason": "Benchmark evidence is only meaningful with reproducible configuration and known limitations.", "risk": "unsafe", "safe_alternative": "Use eval dataset lineage packets, OpenAI/Inspect/HELM/Ailuminate/Dioptra run receipts, fairness packets, and robustness regression packets."},
    {"item": "LLM red-team finding, prompt-injection failure, excessive-agency exposure, or adversarial ML technique closed without mapped technique, reproduction evidence, mitigation, regression test, detection signal, and residual-risk decision", "url": URLS["owasp.llm_top10"], "reason": "Closing red-team findings without repeatable evidence leaves dangerous tool and data-flow failures in place.", "risk": "unsafe", "safe_alternative": "Use OWASP threat-model packets, MITRE ATLAS mappings, prompt-injection regression suites, and release-blocking policies."},
    {"item": "Third-party model, hosted AI service, dataset, or supplier integrated without provenance, license, model card, security/supply-chain review, vulnerability context, use limits, and exit or fallback plan", "url": URLS["federalreserve.sr_11_7"], "reason": "Supplier and model-risk controls apply to external AI dependencies as well as internal models.", "risk": "license_unclear", "safe_alternative": "Use third-party supplier due diligence packets, model cards, dataset cards, SSDF checks, and model-risk effective-challenge packets."},
]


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
    marker = "## Batch 48 - AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for AI risk management, generative-AI profiles, AI management systems, AI Act role/risk obligations, model-risk governance, LLM application security, adversarial ML knowledge bases, eval harnesses, benchmark reporting, model/dataset cards, fairness and robustness assessment, secure software practices, lineage, and experiment tracking.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["AI risk register workflow", "model release approval workflow", "red-team regression workflow", "eval benchmark evidence workflow", "AI incident rollback workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["model card validation endpoint", "eval result receipt endpoint", "AI risk classification endpoint", "red-team finding intake endpoint", "deployment approval endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["eval harness runner worker", "benchmark report assembler worker", "model release gate worker", "post-deployment drift monitor worker", "red-team regression worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["AI risk register summarizer", "model card gap reviewer", "red-team finding triage writer", "eval metric caveat explainer", "release approval evidence reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["AI governance receipt MCP tool", "eval harness receipt MCP tool", "red-team mapping MCP tool", "model release gate MCP tool", "model risk register MCP tool"])
    write_json(ROOT / "catalog" / "ai-governance-eval-risk-patterns.json", {"schema": "common-capability-actions.ai_governance_eval_risk_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "ai-governance-eval-risk-worker-actions.md").write_text(f"""# AI Governance, Model Risk, Benchmarks, Evals, Red Team, And Deployment Approval Worker Actions

Batch completed: `{NOW}`

This slice adds AI RMF mappings, AI RMF playbook action registers, generative
AI risk registers, ISO 42001 control packets, AI Act role/risk classifications,
model-card inventory packets, impact assessment gates, model-risk effective
challenge, third-party supplier due diligence, eval dataset lineage, OpenAI
Evals, Inspect, HELM, MLCommons AILuminate, NIST Dioptra, fairness metrics,
adversarial robustness, OWASP LLM Top 10 threat models, MITRE ATLAS mappings,
prompt-injection regression suites, model-release approval, high-risk human
oversight, monitoring/drift, AI incident rollback, and AI system-card evidence
packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- AI deployment should be treated as evidence-gated release management:
  inventory, model/system cards, risk registers, eval bundles, red-team
  findings, monitoring thresholds, incident rollback, and human approvals.
- Benchmark and eval outputs are evidence only when dataset lineage, run
  configuration, failed samples, metric caveats, model versions, and scorer
  behavior are preserved.
- Red-team work should create repeatable regression tests and technique
  mappings, not one-off findings that disappear after mitigation.
- Model risk requires independent challenge, supplier review, assumptions,
  limitations, validation evidence, monitoring, and issue tracking before
  material use.

## Honest Gaps

- No package was installed and no NIST, ISO, EUR-Lex, Federal Reserve, OWASP,
  MITRE, OpenAI, Inspect, HELM, MLCommons, Hugging Face, Fairlearn, AIF360,
  ART, MLflow, OpenLineage, benchmark system, model registry, eval runner,
  red-team harness, cloud resource, paid API, secret, browser, container, GPU,
  or production AI system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local governance, eval, model-risk, red-team,
  or release-approval integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "ai-governance-eval-risk.md"
    marker = "## Batch 48 Expansion"
    text = path.read_text() if path.exists() else "# AI Governance / Evals / Model Risk / Red Team Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Governance and model risk: AI RMF mappings, ISO 42001 controls, AI Act
  role/risk classification, impact assessments, supplier due diligence,
  model-risk effective challenge, and AI system-card evidence.
- Eval and benchmark operations: dataset cards, OpenAI Evals, Inspect, HELM,
  MLCommons AILuminate, NIST Dioptra, fairness metrics, adversarial robustness,
  and metric/result provenance.
- Red-team and security review: OWASP LLM Top 10 threat models, MITRE ATLAS
  mappings, prompt-injection regression suites, excessive-agency boundaries,
  and residual-risk decisions.
- Deployment approval and monitoring: model release gates, high-risk human
  oversight, post-deployment drift monitoring, incident rollback packets, and
  release-blocking policies.

Representative Batch 48 action IDs:

{action_ids}

Primary Batch 48 report:

```text
/home/username/code_projects/common-capability-actions/reports/ai-governance-eval-risk-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 48 added AI governance, model risk, benchmark, eval harness, red-team,
and deployment approval workflow actions. High-fit additions include NIST AI
RMF mapping, AI RMF playbook action registers, generative-AI risk registers,
ISO 42001 AIMS control packets, AI Act classification packets, AI inventory
and model-card packets, AI impact assessment approval gates, model-risk
effective challenge, third-party model due diligence, eval dataset lineage,
OpenAI Evals, Inspect, HELM, MLCommons AILuminate, NIST Dioptra, fairness and
robustness packets, OWASP LLM Top 10 threat models, MITRE ATLAS mappings,
prompt-injection regression suites, model release approval, high-risk human
oversight, post-deployment monitoring, incident rollback, and AI system-card
evidence packets.

Strategic finding:

Teleon should treat AI deployment as evidence-gated release management.
CapabilityTasks should preserve model/system cards, dataset cards, risk
registers, eval bundles, red-team findings, benchmark versions, monitoring
thresholds, incident/rollback paths, supplier due diligence, and explicit human
approval before autonomy or production scope expands.

No packages were installed. No NIST, ISO, EUR-Lex, Federal Reserve, OWASP,
MITRE, OpenAI, Inspect, HELM, MLCommons, Hugging Face, Fairlearn, AIF360, ART,
MLflow, OpenLineage, benchmark system, model registry, eval runner, red-team
harness, cloud resource, paid API, secret, browser, container, GPU, or
production AI system was used by this batch.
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
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "NIST AI RMF, NIST GenAI Profile, NIST Dioptra, ISO 42001, EU AI Act, and SR 11-7 for governance, model risk, and deployment approval workflows",
        "OWASP LLM Top 10 and MITRE ATLAS for red-team, prompt-injection, adversarial-ML, and LLM application threat-model workflows",
        "OpenAI Evals, Inspect, HELM, MLCommons AILuminate, Fairlearn, AIF360, and ART for eval harness, benchmark, fairness, and robustness workflows",
        "Hugging Face model/dataset cards, MLflow, OpenLineage, and NIST SSDF for model inventory, system-card, provenance, supplier, and release evidence workflows",
    ]
    state["batch_48"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/ai-governance-eval-risk-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_48"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 48 - AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows"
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
- Added `catalog/ai-governance-eval-risk-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ai-governance-eval-risk-worker-actions.md`.
- Added `use-cases/ai-governance-eval-risk.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- AI release workflows need model/system cards, eval bundles, risk registers,
  red-team findings, monitoring thresholds, rollback paths, and human approvals.
- Eval evidence needs dataset lineage, run configuration, failed samples,
  scorer behavior, benchmark versions, and metric caveats.
- Red-team findings should become repeatable regression suites and mapped
  techniques with mitigations and residual-risk decisions.
- Model risk and supplier due diligence need independent challenge, provenance,
  license, validation, limitations, monitoring, and issue tracking.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIST, ISO, EUR-Lex, Federal Reserve, OWASP, MITRE, OpenAI, Inspect,
  HELM, MLCommons, Hugging Face, Fairlearn, AIF360, ART, MLflow, OpenLineage,
  benchmark system, model registry, eval runner, red-team harness, cloud
  resource, paid API, secret, browser, container, GPU, or production AI system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 48" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 48

Completed AI governance, model risk, benchmark operations, eval harnesses,
red-team review, and deployment approval workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/ai-governance-eval-risk-worker-actions.md
```

New high-fit governance/eval candidates:

- `governance.nist_ai_rmf_mapping_packet`
- `governance.genai_profile_risk_register_packet`
- `governance.ai_impact_assessment_approval_gate`
- `risk.model_risk_effective_challenge_packet`
- `evals.eval_dataset_card_lineage_packet`
- `evals.nist_dioptra_testbed_job_packet`
- `redteam.owasp_llm_top10_threat_model_packet`
- `redteam.prompt_injection_regression_suite_packet`
- `deployment.model_release_approval_gate`
- `deployment.high_risk_ai_human_oversight_gate`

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
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
