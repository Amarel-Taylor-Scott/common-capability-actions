# Observability, SRE, Cost, Capacity, And Runtime Optimization Worker Actions

Batch completed: `2026-06-09T19:58:14Z`

This slice catalogs telemetry snapshots, SLO and error-budget gates, alert
dedupe/routing, incident evidence, runbook dry-runs, telemetry schema drift,
synthetic probes, dashboard manifests, log/trace sampling policies, Kubernetes
autoscaling and resource reviews, KEDA scaling snapshots, queue backlog scaling,
budget guardrails, Kubernetes cost allocation, unused-resource recommendation
reviews, CI runner budget checks, runtime route scorecards, and canary
promotion health gates.

## Sources

- Signals: https://opentelemetry.io/docs/concepts/signals/
- OpenTelemetry semantic conventions: https://opentelemetry.io/docs/specs/semconv/
- Alerting rules: https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/
- Alertmanager: https://prometheus.io/docs/alerting/latest/alertmanager/
- Grafana Alerting: https://grafana.com/docs/grafana/latest/alerting/
- Prometheus Alerting: Turn SLOs into Alerts: https://sre.google/workbook/alerting-on-slos/
- Incident Response: https://sre.google/workbook/incident-response/
- Horizontal Pod Autoscaling: https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
- Resource Management for Pods and Containers: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- Scaling Deployments, StatefulSets & Custom Resources: https://keda.sh/docs/2.20/concepts/scaling-deployments/
- What is Amazon CloudWatch?: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html
- What is AWS Compute Optimizer?: https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html
- Managing your costs with AWS Budgets: https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html
- Cloud Monitoring documentation: https://docs.cloud.google.com/monitoring/docs
- Create, edit, or delete budgets and budget alerts: https://docs.cloud.google.com/billing/docs/how-to/budgets
- Azure Monitor overview: https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview
- Create and manage budgets: https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- OpenCost overview: https://opencost.io/docs/
- Using workflow run logs: https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions

## New Actions

- `observability.metric_slo_snapshot` (50/50): Snapshot SLI, SLO, burn-rate windows, source queries, thresholds, owners, and freshness into a compact SRE receipt.
- `observability.error_budget_burn_alert` (50/50): Evaluate multi-window error-budget burn, severity, owner, route, silence status, and runbook pointer before alert delivery.
- `observability.alert_fingerprint_dedupe` (49/50): Normalize alerts into fingerprints with source, labels, severity, correlation keys, dedupe window, inhibition status, and receipt evidence.
- `observability.alert_route_silence_policy` (49/50): Check alert route, receiver, inhibition, silence, maintenance window, owner, and escalation policy before notifying or suppressing.
- `observability.incident_timeline_evidence_pack` (50/50): Assemble incident events, alerts, deploys, logs, traces, owner notes, workflow logs, and timestamps into a source-handled timeline.
- `observability.telemetry_schema_drift_check` (48/50): Compare emitted telemetry attributes, metric names, log fields, and trace spans against semantic conventions and service contracts.
- `observability.synthetic_probe_receipt` (48/50): Run or record uptime/synthetic probe results with target, region, status, latency, response hash, freshness, and escalation route.
- `observability.dashboard_panel_manifest_snapshot` (46/50): Snapshot dashboard panels, queries, variables, owners, data sources, thresholds, links, and screenshot or JSON hashes.
- `observability.log_sampling_policy_gate` (47/50): Evaluate log sampling, retention, redaction, severity, tenant, and incident-mode policy before increasing or suppressing log volume.
- `observability.trace_sampling_policy_receipt` (47/50): Record trace sampling rules, service scope, tail/head mode, incident override, cost budget, and policy decision receipts.
- `sre.runbook_execution_dry_run` (49/50): Parse a runbook into proposed commands, required approvals, expected observations, rollback steps, and execution receipts without mutating systems.
- `sre.incident_postmortem_evidence_pack` (49/50): Compile postmortem evidence with impact, timeline, alerts, changes, contributing factors, action items, owners, and citation handles.
- `sre.change_failure_rate_snapshot` (48/50): Correlate deploys, workflow runs, incidents, rollbacks, alerts, and SLO impact into a change-failure-rate receipt.
- `runtime.k8s_hpa_recommendation_pack` (50/50): Prepare HPA target, metric, min/max replica, utilization, SLO, cost, and rollback evidence before autoscaling changes.
- `runtime.k8s_resource_request_limit_review` (50/50): Review Kubernetes CPU/memory requests, limits, observed usage, throttling, OOM events, SLO impact, and cost allocation before changes.
- `runtime.keda_scaling_policy_snapshot` (48/50): Snapshot KEDA ScaledObject triggers, polling, cooldown, replica bounds, fallback, ownership, and queue metric evidence.
- `runtime.capacity_forecast_pack` (48/50): Forecast capacity from usage history, SLO targets, growth assumptions, queue depth, cost, and uncertainty into a reviewable packet.
- `runtime.queue_backlog_scaling_decision` (50/50): Evaluate queue depth, age, worker concurrency, error rate, cost, SLO, and KEDA/HPA policy before scaling workers.
- `cost.cloud_budget_guardrail_receipt` (50/50): Check budget amount, spend-to-date, forecast, threshold, owner, alert state, and requested action before allowing cost-increasing work.
- `cost.k8s_namespace_cost_allocation_snapshot` (49/50): Snapshot Kubernetes namespace/workload cost allocation, labels, owners, idle cost, shared cost, and source window into a receipt.
- `cost.unused_resource_recommendation_review` (49/50): Review unused, idle, oversized, or unattached resource recommendations with dependency, owner, SLO, backup, and rollback evidence.
- `cost.anomaly_alert_triage_route` (48/50): Route cost anomalies with provider, account, service, tag, owner, budget, forecast, severity, and remediation playbook evidence.
- `cost.ci_runner_usage_budget_check` (48/50): Check GitHub Actions minutes, runner class, artifact/cache storage, workflow logs, owner, and budget before expensive CI reruns or scale-ups.
- `runtime.runtime_class_route_scorecard` (50/50): Score local, cloud-function, queue-worker, K8s-job, KEDA, durable-workflow, browser, and human-review runtime classes from cost, SLO, permissions, and evidence.
- `runtime.canary_promotion_health_gate` (50/50): Gate canary promotion using SLO burn, error rate, latency, logs, traces, cost, rollback readiness, and telemetry freshness receipts.

## Highest-Fit Candidates

- `cost.cloud_budget_guardrail_receipt` - Cloud Budget Guardrail Receipt
- `observability.error_budget_burn_alert` - Error Budget Burn Alert
- `observability.incident_timeline_evidence_pack` - Incident Timeline Evidence Pack
- `observability.metric_slo_snapshot` - Metric SLO Snapshot
- `runtime.canary_promotion_health_gate` - Canary Promotion Health Gate
- `runtime.k8s_hpa_recommendation_pack` - K8s HPA Recommendation Pack
- `runtime.k8s_resource_request_limit_review` - K8s Resource Request Limit Review
- `runtime.queue_backlog_scaling_decision` - Queue Backlog Scaling Decision
- `runtime.runtime_class_route_scorecard` - Runtime Class Route Scorecard
- `cost.k8s_namespace_cost_allocation_snapshot` - K8s Namespace Cost Allocation Snapshot
- `cost.unused_resource_recommendation_review` - Unused Resource Recommendation Review
- `observability.alert_fingerprint_dedupe` - Alert Fingerprint Dedupe

## Teleon Takeaways

- Observability turns runtime choice from agent opinion into receipt-backed
  decisions using SLO, metric, log, trace, alert, cost, and incident evidence.
- Kubernetes, KEDA, queue-worker, cloud-function, and durable-workflow runtime
  changes should be proposal-first when they affect spend, scale, permissions,
  or service health.
- Alerting and incident workflows need dedupe, silence, owner, runbook,
  source-handle, and timeline evidence before paging, suppressing, or
  summarizing.
- Cost controls are not separate from runtime routing: budget, forecast,
  allocation, CI usage, and unused-resource evidence should gate expensive
  work.
- Canary and implementation promotion should be blocked by stale telemetry,
  SLO burn, rollback gaps, cost regressions, or permission expansion.

## Honest Gaps

- No cloud provider, observability backend, alerting system, billing account,
  Kubernetes cluster, queue, CI runner, dashboard, incident system, paid API,
  browser, container, or runtime was called.
- No alert was paged or suppressed, no budget was modified, no K8s resource was
  scaled, no workload was deployed, no logs/traces/metrics were changed, and no
  production system was touched.
- Public official docs were used as source context for candidate capability
  design, not as proof that any specific account or system is healthy,
  compliant, or optimized.
