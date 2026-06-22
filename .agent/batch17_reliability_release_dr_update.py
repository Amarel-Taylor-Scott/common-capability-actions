#!/usr/bin/env python3
"""Append Batch 17 reliability, rollback, chaos, DR, backup, and release actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T20:05:58Z"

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


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


SOURCES = [
    ("kubernetes.deployments", "Deployments", "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/", "Kubernetes", "Official Kubernetes Deployment documentation covering rollout status, revision history, pause/resume, and rollback workflows."),
    ("kubernetes.probes", "Configure Liveness, Readiness and Startup Probes", "https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/", "Kubernetes", "Official Kubernetes probe documentation for readiness, liveness, startup, HTTP, TCP, gRPC, and command probes."),
    ("kubernetes.pdb", "Specifying a Disruption Budget for your Application", "https://kubernetes.io/docs/tasks/run-application/configure-pdb/", "Kubernetes", "Official Kubernetes PodDisruptionBudget documentation for voluntary disruption availability limits."),
    ("kubernetes.volume_snapshots", "Volume Snapshots", "https://kubernetes.io/docs/concepts/storage/volume-snapshots/", "Kubernetes", "Official Kubernetes VolumeSnapshot documentation for snapshotting persistent volumes."),
    ("kubernetes.node_drain", "Safely Drain a Node", "https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/", "Kubernetes", "Official Kubernetes node-drain documentation for safe eviction and maintenance flows."),
    ("kubernetes.multi_zone", "Running in multiple zones", "https://kubernetes.io/docs/setup/best-practices/multiple-zones/", "Kubernetes", "Official Kubernetes multi-zone best-practice documentation for workload availability across failure domains."),
    ("argo_rollouts.docs", "Argo Rollouts", "https://argo-rollouts.readthedocs.io/en/stable/", "Argo Project", "Official Argo Rollouts documentation for progressive delivery, canary, blue-green, analysis, and rollback behavior."),
    ("flagger.docs", "Flagger", "https://docs.flagger.app/", "Flagger", "Official Flagger documentation for progressive delivery, metric checks, webhooks, and automated rollback."),
    ("argocd.sync_waves", "Sync Phases and Waves", "https://argo-cd.readthedocs.io/en/stable/user-guide/sync-waves/", "Argo CD", "Official Argo CD sync phases and waves documentation for ordered GitOps rollouts."),
    ("flux.gitops_toolkit", "Flux GitOps Toolkit", "https://fluxcd.io/flux/concepts/", "Flux", "Official Flux concepts documentation for GitOps reconciliation, sources, Kustomizations, Helm releases, and automation."),
    ("helm.rollback", "helm rollback", "https://helm.sh/docs/helm/helm_rollback/", "Helm", "Official Helm rollback command documentation for reverting releases to previous revisions."),
    ("github.environments", "Managing environments for deployment", "https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment", "GitHub", "Official GitHub Actions environments documentation for deployment protection rules, reviewers, secrets, and branches."),
    ("slsa.requirements", "SLSA Requirements", "https://slsa.dev/spec/v1.0/requirements", "SLSA", "Official SLSA requirements for provenance, build levels, source, dependencies, and supply-chain hardening."),
    ("chaos_mesh.docs", "Chaos Mesh documentation", "https://chaos-mesh.org/docs/", "Chaos Mesh", "Official Chaos Mesh documentation for chaos experiments across Kubernetes and infrastructure faults."),
    ("litmus.docs", "Litmus documentation", "https://docs.litmuschaos.io/", "LitmusChaos", "Official LitmusChaos documentation for chaos engineering workflows and experiment execution."),
    ("aws.reliability_pillar", "Reliability Pillar", "https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html", "AWS", "Official AWS Well-Architected Reliability Pillar documentation for workload reliability, recovery, and change management."),
    ("aws.backup", "What is AWS Backup?", "https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html", "AWS", "Official AWS Backup documentation for centralized backup, restore, lifecycle, and cross-account/cross-region backup management."),
    ("google.dr_planning", "Disaster recovery planning guide", "https://cloud.google.com/architecture/dr-scenarios-planning-guide", "Google Cloud", "Official Google Cloud architecture guidance for disaster recovery scenarios, RTO, RPO, and failover planning."),
    ("google.backup_dr", "Backup and DR Service overview", "https://cloud.google.com/backup-disaster-recovery/docs/concepts/backup-dr", "Google Cloud", "Official Google Cloud Backup and DR Service overview for backup and recovery concepts."),
    ("azure.reliability", "Azure reliability documentation", "https://learn.microsoft.com/en-us/azure/reliability/", "Microsoft", "Official Azure reliability documentation for resilient workloads and availability-zone patterns."),
    ("azure.backup", "Azure Backup overview", "https://learn.microsoft.com/en-us/azure/backup/backup-overview", "Microsoft", "Official Azure Backup overview for backup, restore, vaults, and workload protection."),
    ("velero.docs", "Velero documentation", "https://velero.io/docs/", "Velero", "Official Velero documentation for Kubernetes backup, restore, migration, and disaster recovery."),
    ("etcd.recovery", "Disaster recovery", "https://etcd.io/docs/v3.5/op-guide/recovery/", "etcd", "Official etcd disaster-recovery documentation for snapshot restore and cluster recovery."),
]


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


URLS = {sid: url for sid, _, url, _, _ in SOURCES}
K8S = [URLS["kubernetes.deployments"], URLS["kubernetes.probes"], URLS["kubernetes.pdb"], URLS["kubernetes.multi_zone"]]
ROLLBACK = [URLS["kubernetes.deployments"], URLS["helm.rollback"], URLS["argo_rollouts.docs"], URLS["flagger.docs"]]
RELEASE = [URLS["github.environments"], URLS["argocd.sync_waves"], URLS["flux.gitops_toolkit"], URLS["slsa.requirements"]]
CHAOS = [URLS["chaos_mesh.docs"], URLS["litmus.docs"], URLS["aws.reliability_pillar"]]
BACKUP = [URLS["aws.backup"], URLS["google.backup_dr"], URLS["azure.backup"], URLS["velero.docs"], URLS["kubernetes.volume_snapshots"]]
DR = [URLS["google.dr_planning"], URLS["aws.reliability_pillar"], URLS["azure.reliability"], URLS["etcd.recovery"]]


def contract(action_id: str, suffix: str) -> str:
    words = re.split(r"[._-]+", action_id)
    return "".join(word.capitalize() for word in words) + suffix + ".v1"


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    runtime_classes: list[str],
    interfaces: list[str],
    success: list[str],
    forbidden: list[str],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    deterministic: str,
    fallback: str,
    idempotency: str,
    retry: str = "retry_read_only_evidence_collection_with_same_request_id",
    dlq: str = "dead_letter_missing_source_owner_policy_or_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["cloud_function", "queue_worker", "k8s_job"],
        "agent_problem_it_solves": problem,
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipt_fields,
        "openhubs": openhubs,
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


ACTIONS = [
    action(
        "reliability.service_readiness_probe_manifest",
        "Service Readiness Probe Manifest",
        "devops_sre",
        "Snapshot readiness, liveness, startup, dependency, and synthetic probe configuration with owner and freshness receipts.",
        "Agents need probe truth before deciding that a service is safe to route, scale, promote, or restart.",
        ["cron_worker", "k8s_job", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["service_recorded", "probe_types_recorded", "dependency_health_recorded", "freshness_recorded", "manifest_hash_present"],
        ["invent_probe_success", "ignore_readiness_failures", "change_probe_without_review"],
        ["service", "probe_manifest_hash", "readiness_status", "liveness_status", "startup_status", "dependency_count", "freshness"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenStateHub", "OpenHardeningHub"],
        50,
        [URLS["kubernetes.probes"], URLS["google.dr_planning"], URLS["aws.reliability_pillar"]],
        "collect_probe_configuration_and_health_handles_then_hash_manifest",
        "route_missing_or_failing_probe_manifest_to_reliability_review",
        "cluster + namespace + service + probe_profile + snapshot_window",
    ),
    action(
        "reliability.pdb_disruption_coverage_check",
        "PDB Disruption Coverage Check",
        "devops_sre",
        "Check PodDisruptionBudget coverage, replica counts, disruption allowances, owners, topology, and maintenance safety before voluntary disruption.",
        "Agents need disruption safety receipts before draining nodes, restarting workloads, or triggering maintenance.",
        ["k8s_job", "local_function", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["workload_recorded", "pdb_recorded", "replica_count_recorded", "allowed_disruptions_recorded", "owner_recorded"],
        ["drain_without_pdb_check", "evict_below_availability_floor", "ignore_unowned_workloads"],
        ["cluster", "namespace", "workload", "pdb_name", "allowed_disruptions", "replica_count", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"],
        49,
        [URLS["kubernetes.pdb"], URLS["kubernetes.node_drain"], URLS["kubernetes.multi_zone"]],
        "join_pdb_replica_topology_and_maintenance_context",
        "deny_or_review_when_pdb_missing_or_disruptions_not_allowed",
        "cluster + namespace + workload + maintenance_window + pdb_policy_version",
    ),
    action(
        "reliability.multi_zone_topology_review",
        "Multi-Zone Topology Review",
        "devops_sre",
        "Review workloads, storage, replicas, node pools, zones, spread constraints, and dependency placement for failure-domain risk.",
        "Agents need topology evidence before claiming a service can survive zone or node failures.",
        ["k8s_job", "cron_worker", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["zone_count_recorded", "replica_distribution_recorded", "storage_zone_recorded", "dependency_topology_recorded", "risk_recorded"],
        ["claim_multi_zone_without_evidence", "ignore_single_zone_storage", "ignore_dependency_single_points"],
        ["service", "zone_count", "replica_distribution_hash", "storage_zone_status", "dependency_risk_count", "review_required"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenReviewHub"],
        48,
        [URLS["kubernetes.multi_zone"], URLS["aws.reliability_pillar"], URLS["azure.reliability"]],
        "collect_topology_and_dependency_placement_then_score_failure_domain_risk",
        "route_single_zone_or_unbalanced_critical_services_to_review",
        "service + topology_scope + snapshot_window",
    ),
    action(
        "reliability.graceful_degradation_game_day_plan",
        "Graceful Degradation Game Day Plan",
        "benchmark_eval_harness",
        "Prepare a game-day plan for dependency failure, degraded mode, user impact, success checks, rollback, owners, and safety stops.",
        "Agents need bounded resilience exercises instead of improvised production fault tests.",
        ["durable_workflow", "local_job", "human_review", "queue_worker"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        ["dependency_recorded", "steady_state_recorded", "success_checks_recorded", "stop_conditions_recorded", "owner_approval_recorded"],
        ["run_game_day_without_owner", "omit_stop_conditions", "test_unapproved_production_targets"],
        ["service", "dependency", "steady_state_hash", "success_check_count", "stop_condition_count", "approval_status"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        47,
        [URLS["aws.reliability_pillar"], URLS["google.dr_planning"], URLS["chaos_mesh.docs"]],
        "compile_game_day_scope_hypothesis_checks_and_safety_stop_manifest",
        "hold_execution_until_owner_approval_and_stop_conditions_exist",
        "service + dependency + exercise_date + plan_hash",
    ),
    action(
        "reliability.error_budget_release_hold_gate",
        "Error Budget Release Hold Gate",
        "human_approval_review",
        "Gate releases using current SLO burn, incident status, rollback readiness, change risk, owner approval, and release-window policy.",
        "Agents need reliability gates before deploying changes during unstable service periods.",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["service_recorded", "slo_status_checked", "incident_status_checked", "rollback_ready", "decision_recorded"],
        ["release_during_burn_without_approval", "ignore_active_incident", "skip_rollback_check"],
        ["service", "release_id", "slo_status", "incident_status", "rollback_status", "decision", "approver_hash"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        [URLS["aws.reliability_pillar"], URLS["github.environments"], URLS["argo_rollouts.docs"]],
        "join_slo_incident_release_and_rollback_evidence_against_release_policy",
        "deny_or_hold_release_when_slo_budget_or_incident_policy_blocks",
        "service + release_id + release_policy_version + evidence_window",
    ),
    action(
        "release.deployment_environment_approval_gate",
        "Deployment Environment Approval Gate",
        "human_approval_review",
        "Validate environment protection rules, reviewers, branch policies, secrets boundary, deployment target, and approval receipt.",
        "Agents need deployment-environment approval evidence before promoting code or workflows.",
        ["cloud_function", "durable_workflow", "queue_worker", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["environment_recorded", "reviewers_recorded", "branch_policy_checked", "secret_scope_checked", "approval_status_recorded"],
        ["deploy_without_environment_approval", "bypass_branch_policy", "expose_environment_secrets"],
        ["repo", "environment", "deployment_id", "reviewer_count", "branch_policy_status", "approval_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        RELEASE,
        "evaluate_environment_rules_reviewers_branch_policy_and_secret_scope",
        "block_deployment_when_approval_or_branch_policy_is_missing",
        "repo + environment + deployment_id + policy_version",
    ),
    action(
        "release.progressive_delivery_plan_review",
        "Progressive Delivery Plan Review",
        "workflow_orchestration",
        "Review canary/blue-green steps, metric analysis, traffic weights, abort conditions, rollback plan, and owner approvals.",
        "Agents need progressive delivery plans with stop conditions before shifting production traffic.",
        ["durable_workflow", "k8s_job", "cloud_function", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "CLI"],
        ["strategy_recorded", "metric_checks_recorded", "traffic_steps_recorded", "abort_conditions_recorded", "rollback_plan_present"],
        ["shift_traffic_without_analysis", "omit_abort_conditions", "ignore_metric_failure"],
        ["service", "release_id", "strategy", "traffic_step_count", "analysis_count", "abort_condition_count", "decision"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenReceiptHub", "OpenOptimizationHub"],
        50,
        [URLS["argo_rollouts.docs"], URLS["flagger.docs"], URLS["github.environments"]],
        "validate_progressive_delivery_manifest_metrics_abort_and_rollback_policy",
        "hold_progression_when_metric_or_approval_gate_is_missing",
        "service + release_id + delivery_plan_hash",
    ),
    action(
        "release.gitops_sync_wave_manifest",
        "GitOps Sync Wave Manifest",
        "workflow_orchestration",
        "Snapshot GitOps application order, sync waves, hooks, dependencies, health checks, sources, and reconciliation status.",
        "Agents need ordered release manifests before changing GitOps-controlled systems.",
        ["k8s_job", "cron_worker", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["source_revision_recorded", "sync_waves_recorded", "hook_count_recorded", "dependency_order_recorded", "manifest_hash_present"],
        ["apply_gitops_changes_out_of_order", "ignore_failed_hook", "mutate_live_state_outside_gitops"],
        ["app", "source_revision", "sync_wave_count", "hook_count", "dependency_hash", "health_status", "manifest_hash"],
        ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["argocd.sync_waves"], URLS["flux.gitops_toolkit"], URLS["kubernetes.deployments"]],
        "read_gitops_sources_hooks_waves_and_health_then_hash_manifest",
        "route_missing_dependency_or_unhealthy_app_to_release_review",
        "app + source_revision + sync_policy_version",
    ),
    action(
        "release.helm_rollback_plan_receipt",
        "Helm Rollback Plan Receipt",
        "workflow_orchestration",
        "Prepare Helm rollback target revision, values diff, hooks, impacted resources, tests, dry-run status, and approval evidence.",
        "Agents need rollback plans before reverting Helm releases that may trigger hooks or state changes.",
        ["local_job", "k8s_job", "queue_worker", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        ["release_recorded", "target_revision_recorded", "values_diff_hash_present", "hook_status_recorded", "approval_status_recorded"],
        ["rollback_wrong_revision", "run_hooks_without_review", "ignore_values_diff"],
        ["release", "namespace", "current_revision", "target_revision", "values_diff_hash", "hook_count", "decision"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        49,
        [URLS["helm.rollback"], URLS["kubernetes.deployments"]],
        "compare_current_and_target_helm_revisions_and_generate_dry_run_plan",
        "route_stateful_or_hooked_rollback_to_human_review",
        "cluster + namespace + release + target_revision",
    ),
    action(
        "release.slsa_provenance_release_gate",
        "SLSA Provenance Release Gate",
        "security_compliance",
        "Check build provenance, source, builder identity, dependencies, artifact digest, policy level, and deployment approval before release.",
        "Agents need supply-chain evidence before deploying or publishing generated artifacts.",
        ["cloud_function", "local_function", "queue_worker", "durable_workflow"],
        ["MCP tool", "HTTP API", "CLI", "event trigger"],
        ["artifact_digest_present", "provenance_present", "builder_identity_recorded", "source_revision_recorded", "policy_decision_recorded"],
        ["release_artifact_without_provenance", "ignore_builder_identity", "accept_mismatched_digest"],
        ["artifact_digest", "source_revision", "builder_id", "provenance_hash", "slsa_level", "decision", "policy_version"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        49,
        [URLS["slsa.requirements"], URLS["github.environments"], URLS["flux.gitops_toolkit"]],
        "validate_artifact_provenance_digest_source_and_builder_against_policy",
        "deny_or_review_when_provenance_or_digest_mismatch_exists",
        "artifact_digest + source_revision + release_policy_version",
    ),
    action(
        "rollback.deployment_revision_rollback_plan",
        "Deployment Revision Rollback Plan",
        "devops_sre",
        "Prepare Kubernetes Deployment rollback evidence with revision history, rollout status, spec diff, probes, PDBs, and post-rollback checks.",
        "Agents need rollback packets before changing live Deployment revisions.",
        ["k8s_job", "local_function", "queue_worker", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        ["deployment_recorded", "revision_history_recorded", "spec_diff_hash_present", "rollout_status_recorded", "post_check_plan_present"],
        ["rollback_without_revision_history", "ignore_failed_rollout", "skip_post_rollback_checks"],
        ["cluster", "namespace", "deployment", "current_revision", "target_revision", "spec_diff_hash", "decision"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        50,
        ROLLBACK + [URLS["kubernetes.probes"], URLS["kubernetes.pdb"]],
        "collect_revision_history_rollout_status_probe_and_pdb_context",
        "hold_rollback_when_target_revision_or_post_checks_are_missing",
        "cluster + namespace + deployment + target_revision",
    ),
    action(
        "rollback.database_migration_rollback_review",
        "Database Migration Rollback Review",
        "human_approval_review",
        "Review database migration rollback with forward/backward compatibility, backup point, data-loss risk, locks, owners, and test evidence.",
        "Agents need explicit review before reversing schema or data migrations.",
        ["durable_workflow", "local_job", "human_review", "queue_worker"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        ["migration_recorded", "compatibility_checked", "backup_point_recorded", "data_loss_risk_recorded", "approval_status_recorded"],
        ["rollback_destructive_migration_without_backup", "ignore_app_compatibility", "drop_data_without_approval"],
        ["database_hash", "migration_id", "backup_point", "compatibility_status", "data_loss_risk", "test_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        BACKUP + DR,
        "join_migration_manifest_backup_point_compatibility_and_test_evidence",
        "route_destructive_or_unrehearsed_migration_rollback_to_review",
        "database_hash + migration_id + rollback_plan_hash",
    ),
    action(
        "rollback.feature_flag_kill_switch_receipt",
        "Feature Flag Kill Switch Receipt",
        "workflow_orchestration",
        "Prepare feature kill-switch action with flag owner, blast radius, target segments, current value, rollback value, and approval evidence.",
        "Agents need controlled feature-disable receipts before changing production behavior.",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["flag_recorded", "current_value_recorded", "target_value_recorded", "blast_radius_recorded", "owner_approval_recorded"],
        ["disable_feature_without_owner", "target_wrong_segment", "ignore_recovery_path"],
        ["flag_key", "environment", "current_value_hash", "target_value_hash", "blast_radius", "approval_status", "decision"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        49,
        RELEASE + [URLS["aws.reliability_pillar"]],
        "validate_flag_owner_target_segments_and_rollback_value",
        "hold_flag_change_when_owner_or_blast_radius_is_unknown",
        "flag_key + environment + target_value_hash + policy_version",
    ),
    action(
        "rollback.config_change_revert_plan",
        "Config Change Revert Plan",
        "devops_sre",
        "Prepare config revert evidence with prior value, new value, affected services, secret boundaries, validation checks, and rollback owner.",
        "Agents need config rollback plans before reverting settings that can break services or expose secrets.",
        ["queue_worker", "local_function", "cloud_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["config_key_recorded", "prior_value_hash_present", "affected_services_recorded", "validation_checks_recorded", "owner_recorded"],
        ["log_secret_values", "revert_without_dependency_check", "overwrite_unowned_config"],
        ["config_key_hash", "environment", "prior_value_hash", "new_value_hash", "affected_service_count", "validation_count", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["flux.gitops_toolkit"], URLS["argocd.sync_waves"], URLS["github.environments"]],
        "compare_config_versions_dependency_map_and_validation_checks",
        "route_secret_or_cross_service_config_reverts_to_review",
        "environment + config_key_hash + target_version + policy_version",
    ),
    action(
        "chaos.chaos_experiment_plan_review",
        "Chaos Experiment Plan Review",
        "benchmark_eval_harness",
        "Review chaos experiment hypothesis, blast radius, steady state, fault type, duration, abort conditions, and approvals before execution.",
        "Agents should plan chaos experiments as controlled harnesses, not ad hoc production fault injection.",
        ["durable_workflow", "human_review", "local_job", "k8s_job"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        ["hypothesis_recorded", "steady_state_recorded", "blast_radius_recorded", "abort_conditions_recorded", "approval_status_recorded"],
        ["inject_fault_without_approval", "omit_steady_state", "test_beyond_blast_radius"],
        ["experiment_id", "target", "fault_type", "blast_radius", "duration", "abort_condition_count", "decision"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub"],
        50,
        CHAOS + [URLS["aws.reliability_pillar"]],
        "compile_experiment_hypothesis_fault_scope_and_safety_manifest",
        "hold_execution_until_blast_radius_abort_and_owner_approval_exist",
        "experiment_id + target_hash + experiment_plan_hash",
    ),
    action(
        "chaos.network_fault_experiment_receipt",
        "Network Fault Experiment Receipt",
        "benchmark_eval_harness",
        "Record approved network latency, packet loss, DNS, partition, or egress fault experiment with steady-state and recovery evidence.",
        "Agents need receipts for network resilience tests before interpreting service behavior.",
        ["k8s_job", "durable_workflow", "human_review", "queue_worker"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        ["fault_type_recorded", "target_recorded", "duration_recorded", "steady_state_checked", "recovery_status_recorded"],
        ["target_unapproved_networks", "omit_recovery_check", "extend_fault_without_stop_condition"],
        ["experiment_id", "fault_type", "target_hash", "duration", "steady_state_status", "recovery_status", "receipt_id"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        47,
        [URLS["chaos_mesh.docs"], URLS["litmus.docs"], URLS["google.dr_planning"]],
        "execute_or_record_approved_network_fault_and_recovery_checks",
        "abort_when_steady_state_fails_or_stop_condition_triggers",
        "experiment_id + fault_type + target_hash + window",
    ),
    action(
        "chaos.pod_kill_resilience_receipt",
        "Pod Kill Resilience Receipt",
        "benchmark_eval_harness",
        "Record approved pod-kill experiment with target selector, replica/PDB context, probe behavior, SLO impact, and recovery evidence.",
        "Agents need pod-level resilience evidence before recommending restart or disruption policies.",
        ["k8s_job", "durable_workflow", "human_review", "local_job"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        ["target_selector_recorded", "pdb_checked", "replica_context_recorded", "probe_status_recorded", "recovery_status_recorded"],
        ["kill_pods_without_pdb_check", "target_stateful_workload_without_review", "ignore_recovery_failure"],
        ["experiment_id", "namespace", "selector_hash", "replica_count", "pdb_status", "recovery_time", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["chaos_mesh.docs"], URLS["litmus.docs"], URLS["kubernetes.pdb"], URLS["kubernetes.probes"]],
        "record_approved_pod_fault_with_pdb_probe_and_recovery_context",
        "abort_or_review_when_pdb_or_recovery_checks_fail",
        "cluster + namespace + selector_hash + experiment_id",
    ),
    action(
        "chaos.steady_state_hypothesis_check",
        "Steady State Hypothesis Check",
        "benchmark_eval_harness",
        "Evaluate steady-state metrics, probes, SLOs, synthetic checks, and user-impact assumptions before, during, and after resilience tests.",
        "Agents need a formal steady-state check to decide whether resilience evidence is valid.",
        ["local_function", "k8s_job", "cloud_function", "queue_worker"],
        ["MCP tool", "HTTP API", "CLI", "event trigger"],
        ["hypothesis_recorded", "metric_checks_recorded", "probe_checks_recorded", "pre_status_recorded", "post_status_recorded"],
        ["claim_success_without_steady_state", "ignore_user_impact", "reuse_stale_metrics"],
        ["experiment_id", "hypothesis_hash", "pre_status", "during_status", "post_status", "metric_count", "decision"],
        ["OpenHarnessHub", "OpenVerificationHub", "OpenReceiptHub", "OpenBenchmarkHub"],
        49,
        CHAOS + [URLS["kubernetes.probes"]],
        "evaluate_steady_state_checks_against_current_probe_and_metric_sources",
        "hold_experiment_when_steady_state_sources_are_stale_or_missing",
        "experiment_id + hypothesis_hash + metric_window",
    ),
    action(
        "backup.backup_policy_coverage_snapshot",
        "Backup Policy Coverage Snapshot",
        "context_freshness",
        "Snapshot backup policy coverage, protected resources, schedule, retention, vault/region, owner, and unprotected asset gaps.",
        "Agents need backup coverage evidence before changing data, deleting resources, or claiming recoverability.",
        ["cron_worker", "k8s_job", "cloud_function", "local_job"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["asset_count_recorded", "policy_count_recorded", "unprotected_gap_count_recorded", "retention_recorded", "manifest_hash_present"],
        ["claim_backup_coverage_without_manifest", "ignore_unprotected_critical_assets", "shorten_retention_without_review"],
        ["scope", "asset_count", "protected_count", "gap_count", "retention_summary_hash", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        50,
        BACKUP,
        "collect_backup_policies_assets_retention_vaults_and_owner_mappings",
        "route_unprotected_or_unowned_critical_assets_to_backup_review",
        "tenant + backup_scope + snapshot_window",
    ),
    action(
        "backup.restore_test_evidence_pack",
        "Restore Test Evidence Pack",
        "benchmark_eval_harness",
        "Compile restore test evidence with backup point, target environment, checksums, validation queries, RTO/RPO results, and owner signoff.",
        "Agents need restore proof, not just backup-exists metadata.",
        ["k8s_job", "durable_workflow", "human_review", "local_job"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        ["backup_point_recorded", "restore_target_recorded", "validation_checks_recorded", "rto_rpo_recorded", "signoff_status_recorded"],
        ["restore_into_production_without_approval", "skip_validation_queries", "claim_success_without_rto_rpo"],
        ["backup_id", "restore_target", "validation_hash", "rto_actual", "rpo_actual", "signoff_status", "receipt_id"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        BACKUP + DR,
        "assemble_restore_drill_sources_validation_checks_and_objective_results",
        "route_failed_or_unvalidated_restore_to_backup_review",
        "backup_id + restore_target_hash + drill_window",
    ),
    action(
        "backup.k8s_volume_snapshot_manifest",
        "K8s Volume Snapshot Manifest",
        "context_freshness",
        "Snapshot Kubernetes VolumeSnapshot classes, PVCs, storage classes, owners, schedules, and restore-test links into a manifest.",
        "Agents need persistent-volume snapshot evidence before workload migration, rollback, or DR planning.",
        ["k8s_job", "cron_worker", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["pvc_recorded", "snapshot_class_recorded", "schedule_recorded", "owner_recorded", "restore_test_link_recorded"],
        ["snapshot_unowned_pvc", "claim_restore_ready_without_test", "ignore_storage_class_constraints"],
        ["cluster", "namespace", "pvc", "snapshot_class", "snapshot_count", "restore_test_status", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        48,
        [URLS["kubernetes.volume_snapshots"], URLS["velero.docs"]],
        "collect_pvc_snapshot_class_schedule_and_restore_test_metadata",
        "route_missing_restore_test_or_owner_to_backup_review",
        "cluster + namespace + pvc + snapshot_window",
    ),
    action(
        "backup.velero_backup_restore_drill",
        "Velero Backup Restore Drill",
        "benchmark_eval_harness",
        "Prepare or record Velero backup/restore drill evidence with namespaces, resources, hooks, snapshots, excluded items, and validation checks.",
        "Agents need Kubernetes backup restore drills before trusting namespace or cluster recovery plans.",
        ["k8s_job", "durable_workflow", "local_job", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        ["namespace_scope_recorded", "resource_scope_recorded", "snapshot_status_recorded", "excluded_items_recorded", "validation_status_recorded"],
        ["restore_over_existing_namespace_without_review", "ignore_excluded_resources", "skip_post_restore_validation"],
        ["backup_name", "restore_name", "namespace_count", "resource_count", "excluded_count", "validation_status", "receipt_id"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["velero.docs"], URLS["kubernetes.volume_snapshots"], URLS["etcd.recovery"]],
        "collect_velero_backup_restore_scope_snapshot_and_validation_evidence",
        "route_restore_to_review_when_scope_or_validation_is_unsafe",
        "cluster + backup_name + restore_target_hash",
    ),
    action(
        "dr.rpo_rto_objective_snapshot",
        "RPO RTO Objective Snapshot",
        "context_freshness",
        "Snapshot recovery point and recovery time objectives, owner, tier, dependency map, backup policy, restore-test status, and gaps.",
        "Agents need DR objectives before judging backup, failover, or release risk.",
        ["cron_worker", "local_function", "cloud_function", "k8s_job"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["service_recorded", "rpo_recorded", "rto_recorded", "dependency_map_recorded", "restore_test_status_recorded"],
        ["invent_rto_rpo", "ignore_dependency_objectives", "claim_dr_ready_without_restore_test"],
        ["service", "tier", "rpo", "rto", "dependency_count", "restore_test_status", "gap_count"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        DR + BACKUP,
        "join_service_tier_objectives_dependency_backup_and_restore_test_state",
        "route_missing_objectives_or_failed_restore_tests_to_dr_review",
        "service + dr_policy_version + snapshot_window",
    ),
    action(
        "dr.etcd_snapshot_restore_drill",
        "etcd Snapshot Restore Drill",
        "benchmark_eval_harness",
        "Prepare or record etcd snapshot restore drill evidence with snapshot revision, integrity, cluster identity, target, validation, and owner signoff.",
        "Agents need explicit etcd recovery evidence before claiming Kubernetes control-plane recoverability.",
        ["local_job", "k8s_job", "durable_workflow", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        ["snapshot_revision_recorded", "integrity_checked", "cluster_identity_recorded", "restore_target_recorded", "validation_status_recorded"],
        ["restore_wrong_cluster_identity", "skip_integrity_check", "test_on_production_control_plane_without_approval"],
        ["cluster", "snapshot_revision", "snapshot_hash", "restore_target", "validation_status", "signoff_status", "receipt_id"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        49,
        [URLS["etcd.recovery"], URLS["kubernetes.deployments"]],
        "compile_etcd_snapshot_integrity_restore_target_and_validation_evidence",
        "route_any_live_control_plane_restore_to_human_review",
        "cluster + snapshot_revision + restore_target_hash",
    ),
    action(
        "dr.cross_region_failover_runbook_dry_run",
        "Cross-Region Failover Runbook Dry Run",
        "workflow_orchestration",
        "Dry-run cross-region failover with dependencies, DNS, data replication, traffic shift, secrets/config, validation, rollback, RTO/RPO, and approvers.",
        "Agents need a failover rehearsal packet before touching regional traffic or disaster-recovery state.",
        ["durable_workflow", "human_review", "local_job", "queue_worker"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        ["primary_region_recorded", "secondary_region_recorded", "dependency_map_recorded", "replication_status_recorded", "rollback_plan_present"],
        ["shift_traffic_without_approval", "ignore_replication_lag", "omit_dns_or_secret_dependencies"],
        ["service", "primary_region", "secondary_region", "replication_status", "rpo_actual", "rto_estimate", "decision"],
        ["OpenReviewHub", "OpenHarnessHub", "OpenReceiptHub", "OpenHardeningHub"],
        50,
        DR + [URLS["aws.reliability_pillar"], URLS["azure.reliability"]],
        "parse_failover_runbook_and_join_dependency_replication_dns_and_rollback_evidence",
        "hold_failover_when_replication_or_approval_evidence_is_missing",
        "service + primary_region + secondary_region + runbook_hash",
    ),
]


QUARANTINE = [
    {
        "item": "rollback automation that changes live deployments, Helm releases, database schema, feature flags, or config without target revision, validation, owner, and rollback evidence",
        "url": "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/",
        "reason": "Rollback can worsen outages or corrupt state if the target revision, hooks, data compatibility, and post-checks are not verified.",
        "risk": "destructive",
        "safe_alternative": "Use deployment, Helm, database, feature-flag, and config rollback plan receipts with review gates.",
    },
    {
        "item": "chaos or resilience tests that inject production faults without blast-radius, steady-state, abort-condition, and approval receipts",
        "url": "https://chaos-mesh.org/docs/",
        "reason": "Fault injection without scoped hypotheses and stop conditions can create avoidable outages.",
        "risk": "unsafe",
        "safe_alternative": "Use chaos experiment plan review, steady-state checks, and bounded experiment receipts before execution.",
    },
    {
        "item": "backup or disaster-recovery claims based only on policy existence without restore tests, RTO/RPO measurements, dependency maps, and validation evidence",
        "url": "https://velero.io/docs/",
        "reason": "A backup that has not been restored and validated is weak evidence for recovery readiness.",
        "risk": "unsafe",
        "safe_alternative": "Use backup coverage snapshots, restore test evidence packs, Velero drills, etcd restore drills, and RPO/RTO snapshots.",
    },
    {
        "item": "cross-region failover automation that shifts traffic without replication, DNS, secrets/config, dependency, rollback, and approver checks",
        "url": "https://cloud.google.com/architecture/dr-scenarios-planning-guide",
        "reason": "Failover changes can split-brain systems, lose data, or strand users if dependencies and replication are not verified.",
        "risk": "destructive",
        "safe_alternative": "Use cross-region failover runbook dry-runs with RTO/RPO, replication, DNS, secrets/config, and rollback receipts.",
    },
    {
        "item": "release promotion that bypasses deployment environment protection, SLO release holds, progressive delivery analysis, or provenance gates",
        "url": "https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment",
        "reason": "Production release governance needs environment approval, reliability status, progressive-delivery checks, and artifact provenance.",
        "risk": "unsafe",
        "safe_alternative": "Use environment approval gates, error-budget release hold gates, progressive-delivery reviews, and SLSA provenance release gates.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text(
        "\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n"
    )
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"],
        )
        writer.writeheader()
        for a in actions:
            writer.writerow(
                {
                    "action_id": a["action_id"],
                    "display_name": a["display_name"],
                    "category": a["category"],
                    "teleon_fit_score": a["teleon_fit_score"],
                    "primary_runtime": (a.get("runtime_classes") or [""])[0],
                    "source_count": len(a.get("source_urls") or []),
                }
            )


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for src in source_entries():
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 17 - Reliability, rollback, chaos, DR, backup, and release-governance sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official and primary sources used for platform reliability harnesses, Kubernetes rollout/rollback safety, progressive delivery, GitOps release governance, chaos/resilience checks, disaster recovery, backup validation, and restore drills.\n\n"
            + rows
            + "\n"
        )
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
    patterns = [
        "service readiness probe manifest",
        "PDB disruption coverage check",
        "multi-zone topology review",
        "graceful degradation game-day plan",
        "error budget release hold gate",
        "deployment environment approval gate",
        "progressive delivery plan review",
        "GitOps sync wave manifest",
        "Helm rollback plan receipt",
        "SLSA provenance release gate",
        "deployment revision rollback plan",
        "database migration rollback review",
        "feature flag kill switch receipt",
        "config change revert plan",
        "chaos experiment plan review",
        "network fault experiment receipt",
        "pod kill resilience receipt",
        "steady state hypothesis check",
        "backup policy coverage snapshot",
        "restore test evidence pack",
        "K8s volume snapshot manifest",
        "Velero backup restore drill",
        "RPO RTO objective snapshot",
        "etcd snapshot restore drill",
        "cross-region failover runbook dry run",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "rollback plan review workflow",
            "progressive delivery approval workflow",
            "chaos experiment approval workflow",
            "backup restore drill workflow",
            "cross-region failover dry-run workflow",
            "release provenance gate workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "deployment environment approval endpoint",
            "error budget release hold endpoint",
            "release provenance gate endpoint",
            "backup coverage snapshot endpoint",
            "config revert policy endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "deployment rollback plan job",
            "PDB disruption coverage job",
            "K8s volume snapshot manifest job",
            "Velero restore drill job",
            "pod kill resilience harness job",
        ],
    )
    write_json(
        ROOT / "catalog" / "reliability-release-dr-patterns.json",
        {
            "schema": "common-capability-actions.reliability_release_dr_patterns.v1",
            "patterns": patterns,
            "updated_at": NOW,
        },
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)"
            for i, a in enumerate(top_actions(actions, 50), 1)
        )
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['one_liner']}"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)
        )
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)
        )
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "reliability-release-dr-worker-actions.md").write_text(
        f"""# Reliability, Rollback, Chaos, Backup, DR, And Release Governance Worker Actions

Batch completed: `{NOW}`

This slice catalogs platform reliability harnesses, Kubernetes readiness and
disruption checks, multi-zone topology review, release approval gates,
progressive delivery plan review, GitOps sync ordering, Helm/Kubernetes
rollback planning, SLSA provenance release gates, database/config/feature
rollback review, chaos experiment safety, backup coverage, restore drills,
Kubernetes volume snapshots, Velero drills, RPO/RTO snapshots, etcd restore
drills, and cross-region failover dry-runs.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Reliability tasks are strongest when they are evidence packets before action:
  probe state, PDB coverage, rollout history, backup coverage, restore tests,
  RPO/RTO objectives, and failover readiness.
- Rollback and release actions should be proposal-first when they can mutate
  live traffic, data, Helm releases, database schemas, feature flags, or GitOps
  state.
- Chaos and game-day exercises should be bounded harnesses with steady-state
  hypotheses, blast radius, stop conditions, and owner approvals.
- Backup and DR claims need restore-test receipts, not only backup policy
  existence.
- Release governance should combine environment approvals, progressive
  delivery, reliability holds, provenance, and rollback readiness.

## Honest Gaps

- No cloud provider, backup system, GitHub environment, GitOps controller,
  Kubernetes cluster, chaos engine, database, Helm release, feature flag, DNS
  provider, region failover, container, paid API, browser, or runtime was
  called.
- No deployment, rollback, restore, failover, snapshot, chaos experiment,
  release, config change, feature flag change, node drain, or traffic shift was
  executed.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific system is reliable or recoverable.
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend(
            [
                f"## {item['item']}",
                "",
                f"- URL: {item.get('url', '')}",
                f"- Risk: {item.get('risk', '')}",
                f"- Reason: {item.get('reason', '')}",
                f"- Safe alternative: {item.get('safe_alternative', '')}",
                "",
            ]
        )
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: seventeen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 17 added reliability, rollback, chaos/resilience, backup validation,
disaster recovery, and release-governance actions. The highest-fit additions
include deployment environment approval gates, progressive delivery plan
reviews, deployment revision rollback plans, chaos experiment plan reviews,
backup policy coverage snapshots, restore test evidence packs, RPO/RTO
objective snapshots, cross-region failover dry-runs, service readiness probe
manifests, and error-budget release hold gates.

Strategic finding:

Teleon should treat reliability, rollback, release, chaos, backup, and DR as
evidence-first CapabilityTasks. Agents should prepare receipts, dry-runs,
manifests, and approval packets before mutating live deployments, traffic,
database state, feature flags, configuration, backups, or disaster-recovery
systems.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, GitHub environments, GitOps controllers, Kubernetes
clusters, databases, backup systems, chaos engines, traffic routers, DNS
providers, or untrusted code were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "platform reliability harnesses, rollback automation, chaos/resilience checks, disaster recovery, backup validation, and release governance worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 17
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "data protection, secrets rotation, certificate lifecycle, key management, policy enforcement, and security operations worker actions"
    state["batch_17"] = {
        "slice": "platform reliability harnesses, rollback automation, chaos/resilience checks, disaster recovery, backup validation, and release governance worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/reliability-release-dr-worker-actions.md",
        "source_focus": [
            "Kubernetes deployments, probes, PodDisruptionBudgets, volume snapshots, node drains, and multi-zone best practices",
            "Argo Rollouts, Flagger, Argo CD sync waves, Flux GitOps, Helm rollback, GitHub environments, and SLSA requirements",
            "Chaos Mesh, LitmusChaos, AWS Reliability Pillar, Google DR planning, Azure reliability, AWS Backup, Google Backup and DR, Azure Backup, Velero, and etcd recovery",
        ],
    }
    state["last_batch"] = {
        "batch": 17,
        "completed_at": NOW,
        "slice": state["batch_17"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_17"]["primary_report"],
        "source_focus": state["batch_17"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 17 - Reliability, rollback, chaos, backup, DR, and release governance worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: platform reliability harnesses, rollback automation,
chaos/resilience checks, disaster recovery, backup validation, and release
governance worker actions.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/reliability-release-dr-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/reliability-release-dr-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Release and rollback actions should be proposal-first when they can affect
  live traffic, data, configs, feature flags, or GitOps state.
- Reliability assertions need current probe, PDB, topology, backup, restore,
  RPO/RTO, and failover evidence.
- Chaos experiments need blast radius, steady-state hypotheses, stop
  conditions, and owner approval.
- Backup readiness requires restore-test evidence, not policy existence alone.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No cloud provider, backup system, GitHub environment, GitOps controller,
  Kubernetes cluster, chaos engine, database, Helm release, feature flag, DNS
  provider, region failover, container, paid API, browser, or runtime was
  called.

Next research slice: data protection, secrets rotation, certificate lifecycle,
key management, policy enforcement, and security operations worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 17" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 17

Completed platform reliability harnesses, rollback automation,
chaos/resilience checks, disaster recovery, backup validation, and release
governance worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/reliability-release-dr-worker-actions.md
```

New high-fit reliability/release/DR candidates:

- `release.deployment_environment_approval_gate`
- `release.progressive_delivery_plan_review`
- `rollback.deployment_revision_rollback_plan`
- `chaos.chaos_experiment_plan_review`
- `backup.backup_policy_coverage_snapshot`
- `backup.restore_test_evidence_pack`
- `dr.rpo_rto_objective_snapshot`
- `dr.cross_region_failover_runbook_dry_run`
- `reliability.service_readiness_probe_manifest`
- `reliability.error_budget_release_hold_gate`

Next recommended slice:

```text
data protection, secrets rotation, certificate lifecycle, key management,
policy enforcement, and security operations worker actions
```
"""
        )


def main() -> None:
    actions = load_actions()
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(
        json.dumps(
            {
                "batch": 17,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
