# AI Governance, Model Risk, Benchmarks, Evals, Red Team, And Deployment Approval Worker Actions

Batch completed: `2026-06-10T00:49:24Z`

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

- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI RMF Playbook: https://airc.nist.gov/AI_RMF_Knowledge_Base/Playbook
- NIST AI 600-1 Generative AI Profile: https://doi.org/10.6028/NIST.AI.600-1
- NIST Dioptra: https://pages.nist.gov/dioptra/
- ISO/IEC 42001 AI Management System: https://www.iso.org/standard/81230.html
- EU Artificial Intelligence Act: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- Federal Reserve SR 11-7 Model Risk Management: https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm
- OWASP Top 10 for LLM Applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- MITRE ATLAS: https://atlas.mitre.org/
- OpenAI Evals: https://github.com/openai/evals
- Inspect AI: https://inspect.ai-safety-institute.org.uk/
- HELM: https://crfm.stanford.edu/helm/latest/
- MLCommons AILuminate: https://mlcommons.org/ailuminate/
- Hugging Face Model Cards: https://huggingface.co/docs/hub/model-cards
- Hugging Face Dataset Cards: https://huggingface.co/docs/hub/datasets-cards
- Fairlearn Assessment: https://fairlearn.org/main/user_guide/assessment/
- AI Fairness 360: https://aif360.readthedocs.io/en/stable/
- Adversarial Robustness Toolbox: https://adversarial-robustness-toolbox.readthedocs.io/en/latest/
- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- Hugging Face Evaluation Results Metadata: https://huggingface.co/docs/hub/model-cards#evaluation-results
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- MLflow Tracking: https://mlflow.org/docs/latest/tracking.html

## New Actions

- `governance.nist_ai_rmf_mapping_packet` (50/50): Map AI systems to NIST AI RMF govern, map, measure, and manage functions with context, risks, impacts, controls, owners, and evidence receipts.
- `governance.ai_rmf_playbook_action_register` (49/50): Maintain AI RMF playbook action registers with suggested actions, status, evidence, owners, due dates, lifecycle stage, residual risk, and review decisions.
- `governance.genai_profile_risk_register_packet` (50/50): Prepare generative-AI risk registers with risk events, impact, likelihood, evidence, mitigations, residual risk, measurement plans, content-safety scope, and review status.
- `governance.iso42001_aims_control_packet` (48/50): Prepare AI management-system control packets with policy, objectives, risk treatment, operational planning, monitoring, internal audit, management review, and continuous-improvement evidence.
- `governance.eu_ai_act_role_risk_classification_packet` (49/50): Classify AI Act role and risk status by provider/deployer/importer/distributor role, intended purpose, prohibited/high-risk category, transparency duty, documentation, logging, human oversight, and post-market obligations.
- `governance.ai_system_inventory_model_card_packet` (49/50): Build AI inventory and model-card packets with model identity, version, owner, intended use, limitations, training/evaluation data, metrics, license, deployment context, and risk notes.
- `governance.ai_impact_assessment_approval_gate` (50/50): Gate AI impact assessments by affected stakeholders, use context, foreseeable harms, data subjects, risk treatment, human oversight, transparency, monitoring, and approver decision.
- `risk.model_risk_effective_challenge_packet` (49/50): Prepare model-risk effective-challenge packets with model purpose, assumptions, limitations, validation evidence, implementation controls, independent review, issue tracking, and governance decision.
- `risk.third_party_model_supplier_due_diligence_packet` (49/50): Assess third-party model suppliers by provenance, license, model card, security posture, versioning, vulnerability disclosures, eval evidence, contract limits, and fallback plan.
- `evals.eval_dataset_card_lineage_packet` (49/50): Prepare evaluation-dataset cards with data source, collection method, splits, labels, consent/licensing, limitations, sensitive fields, leakage checks, lineage, and intended evaluation scope.
- `evals.openai_evals_run_receipt` (48/50): Record OpenAI Evals runs with eval registry entry, model/completion function, prompt/template, sample count, metrics, records, failures, run config, and artifact path.
- `evals.inspect_task_scoring_packet` (48/50): Prepare Inspect eval packets with task, dataset, solver, scorer, model, sandbox, log, sample state, metric output, and reproducibility metadata.
- `evals.helm_benchmark_selection_packet` (47/50): Select HELM benchmark scenarios and metrics by model, scenario, adapter, prompt, metric groups, run spec, data source, limitations, and comparison policy.
- `evals.mlcommons_ailuminate_report_packet` (48/50): Prepare AILuminate safety-report packets with benchmark version, model/system card, hazard category, test coverage, safety rating, report artifact, and release-gate decision.
- `evals.nist_dioptra_testbed_job_packet` (48/50): Record Dioptra testbed jobs with dataset, model, task graph, plugin, queue, experiment, attack/defense config, metrics, logs, artifacts, and repeatability status.
- `evals.fairness_metric_threshold_packet` (49/50): Prepare fairness threshold packets with protected/sensitive feature handling, group metrics, disaggregated performance, parity gaps, mitigation status, uncertainty, and review decision.
- `evals.adversarial_robustness_regression_packet` (48/50): Run adversarial robustness regression packets with attack class, threat model, estimator, dataset, perturbation budget, defense config, baseline, metric deltas, and failure triage.
- `redteam.owasp_llm_top10_threat_model_packet` (49/50): Map LLM applications to OWASP LLM risks with assets, trust boundaries, tool permissions, data flows, excessive agency, prompt injection, sensitive data, supply chain, and mitigations.
- `redteam.mitre_atlas_technique_mapping_packet` (48/50): Map AI red-team findings to MITRE ATLAS tactics, techniques, mitigations, affected components, prerequisites, detection signals, tests, and residual risk.
- `redteam.prompt_injection_regression_suite_packet` (49/50): Maintain prompt-injection regression suites with attack prompts, expected refusal or containment behavior, tool-scope fixtures, scorer, run log, failures, and release-blocking policy.
- `deployment.model_release_approval_gate` (50/50): Gate model releases by model card, intended use, eval run set, fairness/robustness/safety findings, lineage, supplier review, issue exceptions, rollback path, and approver signoff.
- `deployment.high_risk_ai_human_oversight_gate` (50/50): Gate high-risk AI workflows by human oversight design, operator instructions, intervention ability, monitoring, logging, transparency, escalation, training, and residual-risk decision.
- `deployment.post_deployment_monitoring_drift_packet` (49/50): Prepare post-deployment monitoring packets with input/output drift, performance, fairness, incidents, data lineage, model version, thresholds, alerts, owners, and review cadence.
- `deployment.ai_incident_rollback_packet` (49/50): Prepare AI incident and rollback packets with incident trigger, severity, affected users, model/system version, logs, mitigation, rollback, notification, serious-incident status, and postmortem owner.
- `audit.ai_system_card_evidence_packet` (49/50): Assemble AI system-card evidence with model card, dataset cards, eval reports, safety benchmarks, limitations, intended users, deployment constraints, monitoring, and contact/escalation details.

## Highest-Fit Candidates

- `deployment.high_risk_ai_human_oversight_gate` - High Risk AI Human Oversight Gate
- `deployment.model_release_approval_gate` - Model Release Approval Gate
- `governance.ai_impact_assessment_approval_gate` - AI Impact Assessment Approval Gate
- `governance.genai_profile_risk_register_packet` - Generative AI Profile Risk Register Packet
- `governance.nist_ai_rmf_mapping_packet` - NIST AI RMF Mapping Packet
- `audit.ai_system_card_evidence_packet` - AI System Card Evidence Packet
- `deployment.ai_incident_rollback_packet` - AI Incident Rollback Packet
- `deployment.post_deployment_monitoring_drift_packet` - Post Deployment Monitoring Drift Packet
- `evals.eval_dataset_card_lineage_packet` - Eval Dataset Card Lineage Packet
- `evals.fairness_metric_threshold_packet` - Fairness Metric Threshold Packet
- `governance.ai_rmf_playbook_action_register` - AI RMF Playbook Action Register
- `governance.ai_system_inventory_model_card_packet` - AI System Inventory Model Card Packet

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
