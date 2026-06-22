# Reliability, Rollback, Chaos, Backup, DR, And Release Governance Worker Actions

Batch completed: `2026-06-09T20:05:58Z`

This slice catalogs platform reliability harnesses, Kubernetes readiness and
disruption checks, multi-zone topology review, release approval gates,
progressive delivery plan review, GitOps sync ordering, Helm/Kubernetes
rollback planning, SLSA provenance release gates, database/config/feature
rollback review, chaos experiment safety, backup coverage, restore drills,
Kubernetes volume snapshots, Velero drills, RPO/RTO snapshots, etcd restore
drills, and cross-region failover dry-runs.

## Sources

- Deployments: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- Configure Liveness, Readiness and Startup Probes: https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- Specifying a Disruption Budget for your Application: https://kubernetes.io/docs/tasks/run-application/configure-pdb/
- Volume Snapshots: https://kubernetes.io/docs/concepts/storage/volume-snapshots/
- Safely Drain a Node: https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/
- Running in multiple zones: https://kubernetes.io/docs/setup/best-practices/multiple-zones/
- Argo Rollouts: https://argo-rollouts.readthedocs.io/en/stable/
- Flagger: https://docs.flagger.app/
- Sync Phases and Waves: https://argo-cd.readthedocs.io/en/stable/user-guide/sync-waves/
- Flux GitOps Toolkit: https://fluxcd.io/flux/concepts/
- helm rollback: https://helm.sh/docs/helm/helm_rollback/
- Managing environments for deployment: https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment
- SLSA Requirements: https://slsa.dev/spec/v1.0/requirements
- Chaos Mesh documentation: https://chaos-mesh.org/docs/
- Litmus documentation: https://docs.litmuschaos.io/
- Reliability Pillar: https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html
- What is AWS Backup?: https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html
- Disaster recovery planning guide: https://cloud.google.com/architecture/dr-scenarios-planning-guide
- Backup and DR Service overview: https://cloud.google.com/backup-disaster-recovery/docs/concepts/backup-dr
- Azure reliability documentation: https://learn.microsoft.com/en-us/azure/reliability/
- Azure Backup overview: https://learn.microsoft.com/en-us/azure/backup/backup-overview
- Velero documentation: https://velero.io/docs/
- Disaster recovery: https://etcd.io/docs/v3.5/op-guide/recovery/

## New Actions

- `reliability.service_readiness_probe_manifest` (50/50): Snapshot readiness, liveness, startup, dependency, and synthetic probe configuration with owner and freshness receipts.
- `reliability.pdb_disruption_coverage_check` (49/50): Check PodDisruptionBudget coverage, replica counts, disruption allowances, owners, topology, and maintenance safety before voluntary disruption.
- `reliability.multi_zone_topology_review` (48/50): Review workloads, storage, replicas, node pools, zones, spread constraints, and dependency placement for failure-domain risk.
- `reliability.graceful_degradation_game_day_plan` (47/50): Prepare a game-day plan for dependency failure, degraded mode, user impact, success checks, rollback, owners, and safety stops.
- `reliability.error_budget_release_hold_gate` (50/50): Gate releases using current SLO burn, incident status, rollback readiness, change risk, owner approval, and release-window policy.
- `release.deployment_environment_approval_gate` (50/50): Validate environment protection rules, reviewers, branch policies, secrets boundary, deployment target, and approval receipt.
- `release.progressive_delivery_plan_review` (50/50): Review canary/blue-green steps, metric analysis, traffic weights, abort conditions, rollback plan, and owner approvals.
- `release.gitops_sync_wave_manifest` (48/50): Snapshot GitOps application order, sync waves, hooks, dependencies, health checks, sources, and reconciliation status.
- `release.helm_rollback_plan_receipt` (49/50): Prepare Helm rollback target revision, values diff, hooks, impacted resources, tests, dry-run status, and approval evidence.
- `release.slsa_provenance_release_gate` (49/50): Check build provenance, source, builder identity, dependencies, artifact digest, policy level, and deployment approval before release.
- `rollback.deployment_revision_rollback_plan` (50/50): Prepare Kubernetes Deployment rollback evidence with revision history, rollout status, spec diff, probes, PDBs, and post-rollback checks.
- `rollback.database_migration_rollback_review` (48/50): Review database migration rollback with forward/backward compatibility, backup point, data-loss risk, locks, owners, and test evidence.
- `rollback.feature_flag_kill_switch_receipt` (49/50): Prepare feature kill-switch action with flag owner, blast radius, target segments, current value, rollback value, and approval evidence.
- `rollback.config_change_revert_plan` (48/50): Prepare config revert evidence with prior value, new value, affected services, secret boundaries, validation checks, and rollback owner.
- `chaos.chaos_experiment_plan_review` (50/50): Review chaos experiment hypothesis, blast radius, steady state, fault type, duration, abort conditions, and approvals before execution.
- `chaos.network_fault_experiment_receipt` (47/50): Record approved network latency, packet loss, DNS, partition, or egress fault experiment with steady-state and recovery evidence.
- `chaos.pod_kill_resilience_receipt` (48/50): Record approved pod-kill experiment with target selector, replica/PDB context, probe behavior, SLO impact, and recovery evidence.
- `chaos.steady_state_hypothesis_check` (49/50): Evaluate steady-state metrics, probes, SLOs, synthetic checks, and user-impact assumptions before, during, and after resilience tests.
- `backup.backup_policy_coverage_snapshot` (50/50): Snapshot backup policy coverage, protected resources, schedule, retention, vault/region, owner, and unprotected asset gaps.
- `backup.restore_test_evidence_pack` (50/50): Compile restore test evidence with backup point, target environment, checksums, validation queries, RTO/RPO results, and owner signoff.
- `backup.k8s_volume_snapshot_manifest` (48/50): Snapshot Kubernetes VolumeSnapshot classes, PVCs, storage classes, owners, schedules, and restore-test links into a manifest.
- `backup.velero_backup_restore_drill` (49/50): Prepare or record Velero backup/restore drill evidence with namespaces, resources, hooks, snapshots, excluded items, and validation checks.
- `dr.rpo_rto_objective_snapshot` (50/50): Snapshot recovery point and recovery time objectives, owner, tier, dependency map, backup policy, restore-test status, and gaps.
- `dr.etcd_snapshot_restore_drill` (49/50): Prepare or record etcd snapshot restore drill evidence with snapshot revision, integrity, cluster identity, target, validation, and owner signoff.
- `dr.cross_region_failover_runbook_dry_run` (50/50): Dry-run cross-region failover with dependencies, DNS, data replication, traffic shift, secrets/config, validation, rollback, RTO/RPO, and approvers.

## Highest-Fit Candidates

- `backup.backup_policy_coverage_snapshot` - Backup Policy Coverage Snapshot
- `backup.restore_test_evidence_pack` - Restore Test Evidence Pack
- `chaos.chaos_experiment_plan_review` - Chaos Experiment Plan Review
- `dr.cross_region_failover_runbook_dry_run` - Cross-Region Failover Runbook Dry Run
- `dr.rpo_rto_objective_snapshot` - RPO RTO Objective Snapshot
- `release.deployment_environment_approval_gate` - Deployment Environment Approval Gate
- `release.progressive_delivery_plan_review` - Progressive Delivery Plan Review
- `reliability.error_budget_release_hold_gate` - Error Budget Release Hold Gate
- `reliability.service_readiness_probe_manifest` - Service Readiness Probe Manifest
- `rollback.deployment_revision_rollback_plan` - Deployment Revision Rollback Plan
- `backup.velero_backup_restore_drill` - Velero Backup Restore Drill
- `chaos.steady_state_hypothesis_check` - Steady State Hypothesis Check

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
