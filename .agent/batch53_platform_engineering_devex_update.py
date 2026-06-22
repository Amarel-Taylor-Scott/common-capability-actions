#!/usr/bin/env python3
"""Append Batch 53 platform engineering, IDP, golden path, service catalog, scorecard, and DevEx actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:19:27Z"
BATCH = 53
SLICE = "platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows"
NEXT_SLICE = "AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows"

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
    ("cncf.platforms_whitepaper", "CNCF Platforms White Paper", "https://tag-app-delivery.cncf.io/whitepapers/platforms/", "CNCF TAG App Delivery", "Official CNCF platforms context for internal platforms, platform as a product, self-service, golden paths, documentation, onboarding, measurement, and platform capabilities."),
    ("cncf.platform_maturity", "CNCF Platform Engineering Maturity Model", "https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/", "CNCF TAG App Delivery", "Official CNCF maturity-model context for platform investment, adoption, interfaces, operations, measurement, and staged platform evolution."),
    ("backstage.software_catalog", "Backstage Software Catalog", "https://backstage.io/docs/features/software-catalog/", "Backstage", "Official Backstage context for software catalog entities, ownership metadata, component discovery, source-controlled catalog-info files, and integrated tooling."),
    ("backstage.catalog_descriptor", "Backstage Catalog Descriptor Format", "https://backstage.io/docs/features/software-catalog/descriptor-format/", "Backstage", "Official catalog descriptor context for entity envelopes, metadata, spec fields, Component/API/Resource/System/Domain kinds, relations, labels, annotations, and catalog-info.yaml."),
    ("backstage.catalog_annotations", "Backstage Well-known Annotations", "https://backstage.io/docs/features/software-catalog/well-known-annotations/", "Backstage", "Official Backstage annotation context for repository, techdocs, Kubernetes, CI/CD, pager, source-location, and metadata integration fields."),
    ("backstage.software_templates", "Backstage Software Templates", "https://backstage.io/docs/features/software-templates/", "Backstage", "Official scaffolder context for templates, skeletons, parameters, steps, built-in/custom actions, dry runs, tests, authorization, and component creation."),
    ("backstage.techdocs", "Backstage TechDocs", "https://backstage.io/docs/features/techdocs/", "Backstage", "Official TechDocs context for documentation generation, publishing, ownership, docs-as-code, catalog integration, and documentation rendering."),
    ("backstage.permissions", "Backstage Permission Framework", "https://backstage.io/docs/permissions/overview/", "Backstage", "Official permission-framework context for resource permissions, policies, conditional decisions, authorization, and plugin access control."),
    ("backstage.kubernetes", "Backstage Kubernetes Plugin", "https://backstage.io/docs/features/kubernetes/", "Backstage", "Official Kubernetes plugin context for service-owner visibility into deployments, pods, errors, cluster information, and developer-facing runtime health."),
    ("github.codeowners", "GitHub CODEOWNERS", "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners", "GitHub Docs", "Official CODEOWNERS context for file ownership, review requests, branch protection integration, and ownership metadata."),
    ("github.rulesets", "GitHub Rulesets", "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets", "GitHub Docs", "Official rulesets context for branch/tag rules, required status checks, pull requests, signatures, workflows, bypass actors, and enforcement status."),
    ("github.environments", "GitHub Deployment Environments", "https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment", "GitHub Docs", "Official deployment-environment context for environment protection rules, reviewers, wait timers, secrets, variables, branch policies, and deployment gates."),
    ("dora.fourkeys", "DORA Four Keys Project", "https://github.com/dora-team/fourkeys", "DORA / Google Cloud", "Official DORA Four Keys project context for deployment frequency, lead time for changes, change failure rate, time to restore, event ingestion, and software-delivery metrics."),
    ("devcontainers.spec", "Development Containers Specification", "https://containers.dev/implementors/spec/", "Development Containers", "Official devcontainer specification context for development environment metadata, images, features, lifecycle scripts, customizations, ports, and user configuration."),
    ("openapi.spec", "OpenAPI Specification", "https://spec.openapis.org/oas/latest.html", "OpenAPI Initiative", "Official OpenAPI context for HTTP API description, paths, operations, parameters, schemas, security, servers, tags, and contract-driven API documentation."),
    ("asyncapi.spec", "AsyncAPI Specification", "https://www.asyncapi.com/docs/reference/specification/latest", "AsyncAPI Initiative", "Official AsyncAPI context for event-driven API descriptions, channels, operations, messages, schemas, servers, bindings, and reusable components."),
    ("ossf.scorecard", "OpenSSF Scorecard", "https://github.com/ossf/scorecard", "OpenSSF", "Official Scorecard context for automated checks of open-source project security practices, branch protection, token permissions, dependency update tooling, signed releases, and security policy."),
    ("kubernetes.hpa", "Kubernetes Horizontal Pod Autoscaling", "https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/", "Kubernetes", "Official HPA context for metrics, desired replicas, min/max, scaling algorithms, target utilization, custom/external metrics, tolerance, and autoscaling behavior."),
    ("kubernetes.resources", "Kubernetes Resource Management", "https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/", "Kubernetes", "Official Kubernetes resource context for requests, limits, CPU, memory, ephemeral storage, resource accounting, and scheduling."),
    ("opentelemetry.docs", "OpenTelemetry Documentation", "https://opentelemetry.io/docs/", "OpenTelemetry", "Official OpenTelemetry context for traces, metrics, logs, instrumentation, context propagation, collectors, exporters, processors, resources, and observability pipelines."),
    ("openslo.spec", "OpenSLO Specification", "https://github.com/OpenSLO/OpenSLO", "OpenSLO", "Official OpenSLO context for service-level objectives, SLIs, data sources, objectives, alerting, budgeting methods, and YAML object model."),
    ("slsa.spec", "SLSA Specification", "https://slsa.dev/spec/v1.0/", "SLSA", "Official SLSA context for source, build, dependency, provenance, verification, and supply-chain integrity levels."),
    ("nist.ssdf", "NIST Secure Software Development Framework", "https://csrc.nist.gov/pubs/sp/800/218/final", "National Institute of Standards and Technology", "Official SSDF context for secure software development practices, protecting software, producing well-secured software, vulnerability response, and lifecycle controls."),
    ("nist.sp800_61r2", "NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide", "https://csrc.nist.gov/pubs/sp/800/61/r2/final", "National Institute of Standards and Technology", "Official incident-handling context for preparation, detection, analysis, containment, eradication, recovery, post-incident activity, and incident coordination."),
    ("opencost.docs", "OpenCost Documentation", "https://opencost.io/docs/", "OpenCost", "Official OpenCost context for Kubernetes cost monitoring, allocation, assets, network costs, cloud integrations, APIs, and cost visibility."),
    ("finops.framework", "FinOps Framework", "https://www.finops.org/framework/", "FinOps Foundation", "Official FinOps Framework context for inform, optimize, operate, allocation, forecasting, anomaly management, personas, maturity, and governance."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}

CATEGORY_NORMALIZATIONS = {
    "identity_access_governance": "security_compliance",
    "observability_eval_harness": "benchmark_eval_harness",
    "privacy_data_governance": "security_compliance",
}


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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_platform_engineering_devex_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_platform_capability_catalog_or_golden_path_change_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "platform_service_template_or_repo_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + platform_service_template_or_repo_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_platform_engineering_devex_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["create_or_publish_platform_capability_without_owner_review", "bypass_template_or_scorecard_gate", "claim_platform_success_without_usage_and_feedback_evidence"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "platform_service_template_or_repo_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenTemplatesHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "platform.platform_product_intake_packet", "name": "Platform Product Intake Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cncf.platforms_whitepaper", "cncf.platform_maturity"], "one": "Capture platform product intake with user persona, capability request, value stream, adoption hypothesis, support model, funding, roadmap, and success metric evidence.", "problem": "Agents need platform-product receipts before prioritizing or creating internal capabilities.", "receipts": ["request_ref", "persona_ref", "capability_ref", "success_metric_set", "decision"], "forbidden": ["create_platform_capability_without_user_or_value_evidence", "hide_support_or_funding_gap", "treat_top_down_mandate_as_adoption_proof"]},
    {"id": "platform.golden_path_template_catalog_packet", "name": "Golden Path Template Catalog Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cncf.platforms_whitepaper", "backstage.software_templates", "backstage.software_catalog"], "one": "Register golden path templates with scenario, owner, skeleton repo, required inputs, generated components, docs, security controls, observability, cost, and adoption evidence.", "problem": "Agents need template catalog receipts before recommending golden paths.", "receipts": ["template_ref", "scenario", "owner_ref", "generated_component_count", "decision"], "forbidden": ["publish_golden_path_without_owner_docs_and_controls", "hide_unsupported_runtime_or_cost_scope", "claim_golden_path_without_usage_evidence"]},
    {"id": "platform.golden_path_scaffolder_dryrun_gate", "name": "Golden Path Scaffolder Dry Run Gate", "cat": "benchmark_eval_harness", "score": 49, "sources": ["backstage.software_templates", "github.rulesets"], "one": "Gate scaffolder templates by dry-run output, parameters, steps, action IDs, generated files, catalog registration, repository rules, tests, and reviewer decision.", "problem": "Agents need dry-run receipts before allowing templates to create repositories or services.", "receipts": ["template_ref", "dry_run_ref", "generated_file_count", "test_status", "decision"], "forbidden": ["run_scaffolder_against_real_repo_without_dryrun", "use_unapproved_custom_action", "skip_generated_repo_rules"]},
    {"id": "platform.service_catalog_entity_quality_packet", "name": "Service Catalog Entity Quality Packet", "cat": "data_validation", "score": 49, "sources": ["backstage.catalog_descriptor", "backstage.catalog_annotations"], "one": "Validate catalog entities by apiVersion, kind, metadata, owner, system, lifecycle, type, links, annotations, relations, docs, alerts, runtime, and status fields.", "problem": "Agents need catalog-quality receipts before treating service metadata as operational truth.", "receipts": ["entity_ref", "kind", "owner_status", "annotation_count", "decision"], "forbidden": ["accept_catalog_entity_without_owner_or_lifecycle", "drop_relation_or_system_context", "treat_stale_descriptor_as_current"]},
    {"id": "platform.catalog_ownership_orphan_reconcile", "name": "Catalog Ownership Orphan Reconcile", "cat": "context_verification", "score": 49, "sources": ["backstage.software_catalog", "github.codeowners"], "one": "Reconcile service ownership across catalog owner, CODEOWNERS, repository admins, on-call/team metadata, system relations, and orphan or stale ownership state.", "problem": "Agents need ownership receipts before routing incidents, reviews, or capability requests.", "receipts": ["entity_ref", "catalog_owner", "codeowner_status", "orphan_status", "decision"], "forbidden": ["route_work_to_unverified_owner", "hide_orphan_service", "overwrite_owner_without_source_review"]},
    {"id": "platform.catalog_api_surface_packet", "name": "Catalog API Surface Packet", "cat": "api_connector", "score": 48, "sources": ["backstage.catalog_descriptor", "openapi.spec", "asyncapi.spec"], "one": "Map catalog API entities with OpenAPI/AsyncAPI definitions, owner, lifecycle, system, consumers, producer, docs, contract version, and breaking-change evidence.", "problem": "Agents need API-surface receipts before generating clients, docs, or integration plans.", "receipts": ["api_ref", "api_type", "contract_version", "consumer_count", "decision"], "forbidden": ["generate_integration_from_unowned_or_stale_api", "hide_breaking_change_status", "mix_event_and_http_contract_without_marker"], "secrets": False},
    {"id": "platform.techdocs_freshness_coverage_packet", "name": "TechDocs Freshness Coverage Packet", "cat": "document_decomposition", "score": 48, "sources": ["backstage.techdocs", "backstage.software_catalog"], "one": "Assess docs coverage and freshness by entity, owner, docs source, build status, last modified date, missing runbook/API/onboarding pages, and reviewer decision.", "problem": "Agents need docs receipts before claiming a golden path or service is self-serviceable.", "receipts": ["entity_ref", "docs_ref", "freshness_status", "missing_page_count", "decision"], "forbidden": ["claim_self_service_without_current_docs", "hide_failed_docs_build", "route_user_to_missing_or_stale_runbook"], "secrets": False},
    {"id": "platform.developer_portal_permission_policy_packet", "name": "Developer Portal Permission Policy Packet", "cat": "security_compliance", "score": 48, "sources": ["backstage.permissions", "backstage.software_templates"], "one": "Review portal permission policies by plugin, resource, action, condition, user/group identity, template/action authorization, audit event, and decision.", "problem": "Agents need portal authorization receipts before exposing catalog, template, or runtime actions.", "receipts": ["policy_ref", "resource_ref", "action_ref", "condition_count", "decision"], "forbidden": ["expose_portal_action_without_permission_policy", "allow_scaffolder_action_without_authorization", "hide_bypass_or_audit_gap"]},
    {"id": "platform.kubernetes_plugin_visibility_packet", "name": "Kubernetes Plugin Visibility Packet", "cat": "devops_sre", "score": 48, "sources": ["backstage.kubernetes", "kubernetes.resources", "kubernetes.hpa"], "one": "Prepare developer-facing Kubernetes visibility packets with entity mapping, cluster locator, workloads, pods, errors, HPA/resources, owner, environment, and access policy.", "problem": "Agents need service-owner runtime visibility receipts before recommending operational actions.", "receipts": ["entity_ref", "cluster_ref", "workload_count", "error_count", "decision"], "forbidden": ["expose_cluster_data_without_entity_and_access_policy", "hide_runtime_error_state", "recommend_k8s_action_without_owner_context"]},
    {"id": "platform.template_action_authorization_gate", "name": "Template Action Authorization Gate", "cat": "human_approval_review", "score": 49, "sources": ["backstage.software_templates", "backstage.permissions"], "one": "Gate scaffolder actions by action ID, parameters, target repo/org, secrets use, permissions, side effects, dry-run output, audit events, and approver.", "problem": "Agents need action-level approval receipts before templates create, publish, or mutate resources.", "receipts": ["template_ref", "action_id", "target_ref", "side_effect_scope", "decision"], "forbidden": ["run_mutating_template_action_without_authorization", "pass_secret_to_unreviewed_action", "hide_template_side_effect"]},
    {"id": "platform.platform_scorecard_rule_packet", "name": "Platform Scorecard Rule Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["ossf.scorecard", "backstage.catalog_descriptor", "nist.ssdf"], "one": "Define platform scorecard rules with target entity, rule source, evidence query, threshold, owner, exception workflow, remediation guidance, and review cadence.", "problem": "Agents need scorecard rule receipts before grading services or teams.", "receipts": ["rule_ref", "entity_scope", "threshold", "exception_status", "decision"], "forbidden": ["score_service_without_source_rule_and_evidence", "rank_teams_without_context_or_review", "hide_exception_or_remediation_path"], "secrets": False},
    {"id": "platform.developer_experience_survey_packet", "name": "Developer Experience Survey Packet", "cat": "human_approval_review", "score": 47, "sources": ["cncf.platforms_whitepaper", "cncf.platform_maturity"], "one": "Prepare DevEx feedback packets with survey/interview source, persona, friction category, cognitive load signal, capability request, sentiment, adoption blocker, and roadmap decision.", "problem": "Agents need qualitative user evidence before changing platform roadmap priorities.", "receipts": ["feedback_ref", "persona_ref", "friction_category", "request_count", "decision"], "forbidden": ["prioritize_platform_work_without_user_feedback", "publish_sensitive_survey_quotes_without_review", "treat_single_anecdote_as_population_signal"]},
    {"id": "platform.dora_metrics_team_packet", "name": "DORA Metrics Team Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["dora.fourkeys", "cncf.platform_maturity"], "one": "Prepare DORA metric packets with deployment frequency, lead time, change failure rate, restore time, data-source mapping, team/service scope, caveats, and anti-misuse notes.", "problem": "Agents need delivery-metric receipts before evaluating platform impact.", "receipts": ["team_or_service_ref", "metric_set", "time_window", "datasource_status", "decision"], "forbidden": ["use_dora_metrics_to_punish_individuals", "compare_teams_without_context", "hide_data_source_or_scope_limit"]},
    {"id": "platform.deployment_frequency_receipt", "name": "Deployment Frequency Receipt", "cat": "search_retrieval", "score": 47, "sources": ["dora.fourkeys", "github.environments"], "one": "Record deployment frequency by service, environment, deployment event, source commit, successful/failed status, window, data source, and release policy context.", "problem": "Agents need deployment-event receipts before reporting delivery velocity.", "receipts": ["service_ref", "environment", "deployment_count", "time_window", "decision"], "forbidden": ["count_nonproduction_or_failed_events_without_marker", "compare_services_without_environment_scope", "hide_manual_deployment_gap"], "secrets": False},
    {"id": "platform.change_failure_rate_packet", "name": "Change Failure Rate Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["dora.fourkeys", "nist.sp800_61r2", "github.environments"], "one": "Compute change failure rate with deployment events, incident/rollback/hotfix linkage, failure definition, service scope, time window, denominator, and caveats.", "problem": "Agents need failure-definition receipts before platform reliability comparisons.", "receipts": ["service_ref", "time_window", "deployment_count", "failure_count", "decision"], "forbidden": ["compute_change_failure_rate_without_failure_definition", "hide_incident_linkage_gap", "compare_services_with_different_denominators"], "secrets": False},
    {"id": "platform.lead_time_for_changes_packet", "name": "Lead Time For Changes Packet", "cat": "benchmark_eval_harness", "score": 47, "sources": ["dora.fourkeys", "github.rulesets"], "one": "Measure lead time for changes from commit/merge to deployment with repository, branch/ruleset, environment, deployment event, time window, and excluded cases.", "problem": "Agents need lead-time receipts before optimizing CI/CD or golden path throughput.", "receipts": ["repo_ref", "environment", "median_lead_time", "sample_count", "decision"], "forbidden": ["report_lead_time_without_commit_to_deploy_mapping", "hide_excluded_or_reverted_changes", "compare_without_ruleset_context"], "secrets": False},
    {"id": "platform.mttr_recovery_metric_packet", "name": "MTTR Recovery Metric Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["dora.fourkeys", "nist.sp800_61r2"], "one": "Prepare restore-time packets with incident start/end definition, detection time, recovery time, service scope, severity, rollback/hotfix event, and metric caveats.", "problem": "Agents need recovery-metric receipts before claiming platform resilience improvements.", "receipts": ["incident_ref", "service_ref", "recovery_time", "severity", "decision"], "forbidden": ["report_mttr_without_start_end_definition", "hide_detection_or_recovery_gap", "compare_incidents_without_severity_context"], "secrets": False},
    {"id": "platform.devcontainer_environment_packet", "name": "Devcontainer Environment Packet", "cat": "agent_sandbox_environment", "score": 48, "sources": ["devcontainers.spec", "backstage.software_templates"], "one": "Validate developer environment metadata with image, features, lifecycle scripts, customizations, forwarded ports, user, mounts, secrets boundary, and template binding.", "problem": "Agents need reproducible development-environment receipts before onboarding or code execution.", "receipts": ["repo_ref", "devcontainer_ref", "feature_count", "secrets_boundary_status", "decision"], "forbidden": ["run_unreviewed_devcontainer_with_secrets", "hide_lifecycle_script_side_effect", "claim_reproducible_env_without_spec"]},
    {"id": "platform.api_standards_openapi_lint_gate", "name": "API Standards OpenAPI Lint Gate", "cat": "data_validation", "score": 48, "sources": ["openapi.spec", "backstage.catalog_descriptor"], "one": "Gate HTTP API contracts by OpenAPI version, paths, operations, schemas, security, servers, tags, ownership, lifecycle, breaking change, and lint policy.", "problem": "Agents need API standard receipts before registering or publishing service APIs.", "receipts": ["api_ref", "openapi_version", "operation_count", "lint_status", "decision"], "forbidden": ["publish_api_without_owner_and_security_scheme_review", "ignore_breaking_change_or_lint_failure", "generate_client_from_invalid_contract"], "secrets": False},
    {"id": "platform.event_api_asyncapi_lint_gate", "name": "Event API AsyncAPI Lint Gate", "cat": "data_validation", "score": 48, "sources": ["asyncapi.spec", "backstage.catalog_descriptor"], "one": "Gate event API contracts by AsyncAPI version, channels, operations, messages, schemas, bindings, servers, ownership, lifecycle, and compatibility policy.", "problem": "Agents need event contract receipts before wiring producers and consumers.", "receipts": ["api_ref", "asyncapi_version", "channel_count", "message_count", "decision"], "forbidden": ["publish_event_api_without_channel_and_message_review", "hide_schema_compatibility_break", "wire_consumer_to_unowned_or_stale_contract"], "secrets": False},
    {"id": "platform.self_service_request_fulfillment_packet", "name": "Self Service Request Fulfillment Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cncf.platforms_whitepaper", "backstage.software_templates", "github.environments"], "one": "Track self-service requests from intake to fulfillment with requester, capability, template/action, approvals, generated resources, environment gates, SLA, and satisfaction signal.", "problem": "Agents need fulfillment receipts before claiming platform self-service success.", "receipts": ["request_ref", "capability_ref", "fulfillment_status", "sla_status", "decision"], "forbidden": ["claim_self_service_when_manual_hidden_work_remains", "provision_resource_without_approval_or_template_receipt", "hide_failed_or_abandoned_requests"]},
    {"id": "platform.platform_capability_adoption_packet", "name": "Platform Capability Adoption Packet", "cat": "search_retrieval", "score": 48, "sources": ["cncf.platform_maturity", "backstage.software_catalog", "opencost.docs"], "one": "Measure platform capability adoption by entity, team, template, runtime, docs, usage events, cost/allocation context, feedback, active users, and abandonment signals.", "problem": "Agents need adoption receipts before platform investment decisions.", "receipts": ["capability_ref", "entity_count", "active_team_count", "usage_window", "decision"], "forbidden": ["claim_adoption_from_creation_count_alone", "hide_abandoned_or_unused_capability", "ignore_cost_or_support_burden"]},
    {"id": "platform.service_maturity_scorecard_packet", "name": "Service Maturity Scorecard Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["backstage.catalog_descriptor", "openslo.spec", "opentelemetry.docs", "slsa.spec"], "one": "Score service maturity across ownership, docs, SLOs, observability, deployment safety, provenance, runtime health, cost visibility, and exception/remediation state.", "problem": "Agents need service maturity receipts before nudging owners or release gates.", "receipts": ["entity_ref", "score", "failed_rule_count", "exception_count", "decision"], "forbidden": ["score_service_without_source_evidence", "block_release_without_exception_process", "rank_teams_without_context_or_remediation"]},
    {"id": "platform.repository_ruleset_compliance_packet", "name": "Repository Ruleset Compliance Packet", "cat": "security_compliance", "score": 49, "sources": ["github.rulesets", "github.environments", "nist.ssdf"], "one": "Validate repository rulesets by branch/tag rule, required checks, pull request reviews, signed commits, workflows, bypass actors, enforcement status, and exception expiry.", "problem": "Agents need repository guardrail receipts before onboarding repos to golden paths.", "receipts": ["repo_ref", "ruleset_count", "required_check_count", "bypass_count", "decision"], "forbidden": ["onboard_repo_without_required_ruleset_review", "hide_bypass_actor_or_exception", "claim_protected_branch_without_enforcement_status"]},
    {"id": "platform.codeowners_ownership_review_packet", "name": "CODEOWNERS Ownership Review Packet", "cat": "context_verification", "score": 48, "sources": ["github.codeowners", "backstage.software_catalog"], "one": "Review CODEOWNERS coverage by path, team/user owner, branch protection linkage, stale owners, catalog owner mismatch, critical file coverage, and remediation decision.", "problem": "Agents need code ownership receipts before routing reviews and operational accountability.", "receipts": ["repo_ref", "covered_path_count", "stale_owner_count", "catalog_mismatch_count", "decision"], "forbidden": ["route_review_to_stale_or_unverified_owner", "leave_critical_paths_without_owner", "overwrite_codeowners_without_team_review"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "golden path, platform template, scaffolder action, or self-service workflow published without owner, documentation, dry-run output, permission policy, generated-resource review, rollback, and support model", "url": URLS["backstage.software_templates"], "reason": "Self-service platform automation can create repositories, credentials, infrastructure, and operational obligations.", "risk": "unsafe", "safe_alternative": "Use golden path catalog packets, scaffolder dry-run gates, template authorization gates, and fulfillment receipts."},
    {"item": "service catalog, ownership, API, runtime, or maturity score treated as source of truth without current catalog descriptor, owner/source reconciliation, docs, lifecycle, environment, and evidence links", "url": URLS["backstage.software_catalog"], "reason": "Catalog errors misroute incidents, reviews, cost, and operational accountability.", "risk": "unsafe", "safe_alternative": "Use catalog entity quality, ownership reconciliation, API surface, TechDocs freshness, and maturity scorecard packets."},
    {"item": "developer productivity, DORA, adoption, or DevEx metrics used to rank or punish individuals or teams without context, data-source receipts, caveats, and qualitative feedback", "url": URLS["dora.fourkeys"], "reason": "Developer metrics can create bad incentives when used as blunt performance tools.", "risk": "unsafe", "safe_alternative": "Use DORA metric packets with anti-misuse notes, DevEx survey packets, and adoption packets."},
    {"item": "developer portal permission, Kubernetes visibility, deployment environment, or repository ruleset changed without access policy, environment protection, owner review, audit trail, and exception expiry", "url": URLS["backstage.permissions"], "reason": "Developer portals concentrate operational access and can bypass controls if permission gates are weak.", "risk": "unsafe", "safe_alternative": "Use permission policy packets, Kubernetes visibility packets, repository ruleset compliance, and CODEOWNERS review."},
    {"item": "Devcontainer, API contract, event contract, or generated repository accepted as production-ready without security, compatibility, lifecycle, ownership, docs, and test receipts", "url": URLS["devcontainers.spec"], "reason": "Developer experience artifacts often become production paths and must carry governance evidence.", "risk": "unsafe", "safe_alternative": "Use devcontainer packets, OpenAPI/AsyncAPI lint gates, secure repository rules, and service maturity scorecards."},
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
    marker = "## Batch 53 - Platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for platform engineering, platform maturity, Backstage catalog/templates/TechDocs/permissions/Kubernetes plugins, GitHub ownership/rulesets/environments, DORA delivery metrics, devcontainers, OpenAPI/AsyncAPI contracts, OpenSSF Scorecard, Kubernetes runtime signals, OpenTelemetry/OpenSLO, SLSA/SSDF, OpenCost, and FinOps workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["golden path template workflow", "service catalog quality workflow", "platform scorecard workflow", "developer experience feedback workflow", "self-service fulfillment workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["catalog entity validation endpoint", "template dry-run receipt endpoint", "DORA metric receipt endpoint", "OpenAPI lint endpoint", "service maturity scorecard endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["Backstage catalog sync worker", "TechDocs freshness worker", "platform adoption metrics worker", "service maturity scorecard worker", "golden path validation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["platform intake summarizer", "golden path readiness reviewer", "service catalog gap explainer", "DevEx feedback clusterer", "DORA metric caveat writer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["service catalog receipt MCP tool", "golden path template MCP tool", "platform scorecard MCP tool", "DevEx feedback MCP tool", "DORA metric receipt MCP tool"])
    write_json(ROOT / "catalog" / "platform-engineering-devex-patterns.json", {"schema": "common-capability-actions.platform_engineering_devex_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "platform-engineering-devex-worker-actions.md").write_text(f"""# Platform Engineering, Internal Developer Platforms, Golden Paths, Service Catalogs, Scorecards, And Developer Experience Worker Actions

Batch completed: `{NOW}`

This slice adds platform-product intake, golden-path template cataloging,
scaffolder dry-run gates, service catalog quality, ownership reconciliation,
API surface mapping, TechDocs freshness, portal permission policies,
Kubernetes visibility packets, template action authorization, scorecard rules,
DevEx feedback, DORA metrics, delivery metric receipts, devcontainer metadata,
OpenAPI/AsyncAPI lint gates, self-service fulfillment, adoption tracking,
service maturity scorecards, repository ruleset compliance, and CODEOWNERS
review actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Platform engineering should be modeled as platform-product governance:
  intake, roadmaps, adoption, feedback, support, and user-value receipts.
- Golden paths are safe only when templates, permissions, dry-runs, generated
  resources, docs, ownership, controls, and runtime/cost evidence are recorded.
- Service catalogs become operational truth only when ownership, lifecycle,
  APIs, docs, runtime, SLOs, provenance, and cost metadata stay current.
- Developer metrics need caveats, source receipts, qualitative feedback, and
  anti-misuse boundaries before they influence platform priorities.

## Honest Gaps

- No package was installed and no Backstage, GitHub, DORA/Four Keys,
  devcontainer runtime, OpenAPI/AsyncAPI validator, Kubernetes, OpenTelemetry,
  OpenSLO, SLSA, NIST, OpenCost, FinOps, portal, repository, CI/CD system,
  cluster, cloud resource, paid API, secret, browser, container, or production
  platform system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local platform-engineering, service-catalog,
  golden-path, DevEx, or scorecard integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "platform-engineering-devex.md"
    marker = "## Batch 53 Expansion"
    text = path.read_text() if path.exists() else "# Platform Engineering / IDP / Golden Paths / DevEx Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Internal developer platforms: platform product intake, maturity mapping,
  self-service fulfillment, capability adoption, support model, and roadmap
  evidence.
- Golden paths and developer portal governance: Backstage templates, catalog
  entities, permissions, TechDocs, Kubernetes visibility, scaffold dry-runs,
  and template action authorization.
- Scorecards and service maturity: ownership, docs, SLOs, observability,
  repository rules, provenance, runtime health, cost, and exceptions.
- Developer experience and delivery metrics: DORA/Four Keys receipts, DevEx
  feedback, lead time, deployment frequency, change failure rate, MTTR, and
  anti-misuse caveats.

Representative Batch 53 action IDs:

{action_ids}

Primary Batch 53 report:

```text
/home/username/code_projects/common-capability-actions/reports/platform-engineering-devex-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 53 added platform engineering, internal developer platform, golden path,
service catalog, scorecard, and developer experience workflow actions. High-fit
additions include platform product intake, golden path template catalogs,
scaffolder dry-run gates, catalog entity quality, ownership reconciliation,
API surface mapping, TechDocs freshness, portal permission policies, Kubernetes
visibility packets, template authorization gates, platform scorecards, DevEx
survey packets, DORA/Four Keys metric packets, devcontainer packets, OpenAPI
and AsyncAPI lint gates, self-service fulfillment, adoption tracking, service
maturity scorecards, repository ruleset compliance, and CODEOWNERS review.

Strategic finding:

Teleon should treat platform engineering as governed productized capability
delivery. CapabilityTasks should preserve user-request evidence, ownership,
catalog metadata, template dry-runs, permission policies, docs freshness,
runtime visibility, delivery metrics, adoption, cost, and anti-misuse caveats
before agents create or recommend golden paths.

No packages were installed. No Backstage, GitHub, DORA/Four Keys,
devcontainer runtime, OpenAPI/AsyncAPI validator, Kubernetes, OpenTelemetry,
OpenSLO, SLSA, NIST, OpenCost, FinOps, portal, repository, CI/CD system,
cluster, cloud resource, paid API, secret, browser, container, or production
platform system was used by this batch.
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
        "CNCF platform whitepaper and maturity model for platform product, maturity, adoption, self-service, and measurement workflows",
        "Backstage catalog, descriptor format, annotations, templates, TechDocs, permissions, and Kubernetes plugin for IDP, service catalog, template, docs, and runtime visibility workflows",
        "GitHub CODEOWNERS, rulesets, environments, DORA Four Keys, devcontainers, OpenAPI, AsyncAPI, and OpenSSF Scorecard for ownership, guardrails, delivery metrics, developer environments, and API contract workflows",
        "Kubernetes, OpenTelemetry, OpenSLO, SLSA, NIST SSDF, OpenCost, and FinOps for runtime health, SLOs, provenance, secure SDLC, cost, and platform scorecard workflows",
    ]
    state["batch_53"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/platform-engineering-devex-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_53"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 53 - Platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows"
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
- Added `catalog/platform-engineering-devex-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/platform-engineering-devex-worker-actions.md`.
- Added `use-cases/platform-engineering-devex.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Golden paths need owner, template, dry-run, docs, security, runtime, cost,
  and adoption receipts.
- Service catalogs need fresh ownership, lifecycle, API, docs, runtime, and
  scorecard evidence before they are treated as operational truth.
- Developer productivity metrics need source receipts, scope, caveats, and
  anti-misuse boundaries.
- Platform engineering should be measured as productized capability delivery,
  not generic tool sprawl.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Backstage, GitHub, DORA/Four Keys, devcontainer runtime, OpenAPI/AsyncAPI
  validator, Kubernetes, OpenTelemetry, OpenSLO, SLSA, NIST, OpenCost, FinOps,
  portal, repository, CI/CD system, cluster, cloud resource, paid API, secret,
  browser, container, or production platform system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 53" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 53

Completed platform engineering, internal developer platforms, golden paths,
service catalogs, scorecards, and developer experience workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/platform-engineering-devex-worker-actions.md
```

New high-fit platform engineering candidates:

- `platform.platform_product_intake_packet`
- `platform.golden_path_template_catalog_packet`
- `platform.golden_path_scaffolder_dryrun_gate`
- `platform.service_catalog_entity_quality_packet`
- `platform.catalog_ownership_orphan_reconcile`
- `platform.techdocs_freshness_coverage_packet`
- `platform.platform_scorecard_rule_packet`
- `platform.dora_metrics_team_packet`
- `platform.service_maturity_scorecard_packet`
- `platform.repository_ruleset_compliance_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    normalized_categories = 0
    for action in actions:
        category = action.get("category")
        normalized = CATEGORY_NORMALIZATIONS.get(category)
        if normalized is not None:
            action["category"] = normalized
            normalized_categories += 1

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
        "normalized_categories": normalized_categories,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
