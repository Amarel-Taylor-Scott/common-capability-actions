# Observability, Evals, Benchmark, Incident, Telemetry, And Runtime-Health Worker Actions

Batch completed: `2026-06-10T00:43:18Z`

This slice adds telemetry pipeline integrity, scrape/export health, trace/log
correlation, Kubernetes runtime-health, performance benchmark, GenAI eval,
incident communication, and readiness-gate actions.

## Sources

- OpenTelemetry Collector: https://opentelemetry.io/docs/collector/
- OpenTelemetry Collector Configuration: https://opentelemetry.io/docs/collector/configuration/
- OpenTelemetry Protocol Specification: https://opentelemetry.io/docs/specs/otlp/
- OpenTelemetry Semantic Conventions: https://opentelemetry.io/docs/specs/semconv/
- OpenTelemetry Signals: https://opentelemetry.io/docs/concepts/signals/
- Prometheus Configuration: https://prometheus.io/docs/prometheus/latest/configuration/configuration/
- Prometheus Recording Rules: https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/
- Prometheus Querying Basics: https://prometheus.io/docs/prometheus/latest/querying/basics/
- OpenMetrics Specification: https://github.com/prometheus/OpenMetrics/blob/main/specification/OpenMetrics.md
- Grafana Loki Documentation: https://grafana.com/docs/loki/latest/
- Grafana Tempo Documentation: https://grafana.com/docs/tempo/latest/
- Jaeger Documentation: https://www.jaegertracing.io/docs/latest/
- Grafana k6 Documentation: https://grafana.com/docs/k6/latest/
- Locust Documentation: https://docs.locust.io/en/stable/
- Kubernetes Liveness, Readiness, and Startup Probes: https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- Kubernetes Event API: https://kubernetes.io/docs/reference/kubernetes-api/cluster-resources/event-v1/
- LangSmith Evaluation Concepts: https://docs.langchain.com/langsmith/evaluation-concepts
- LangSmith Evaluation: https://docs.langchain.com/langsmith/evaluation
- MLflow LLM and Agent Evaluation: https://mlflow.org/docs/latest/genai/eval-monitor/
- Ragas Documentation: https://docs.ragas.io/en/stable/
- DeepEval Documentation: https://deepeval.com/
- Arize Phoenix Documentation: https://arize.com/docs/phoenix
- Promptfoo Intro: https://www.promptfoo.dev/docs/intro/
- Promptfoo Red Teaming: https://www.promptfoo.dev/docs/red-team/
- PagerDuty Incidents: https://support.pagerduty.com/main/docs/incidents
- PagerDuty Escalation Policy Basics: https://support.pagerduty.com/main/docs/escalation-policies
- Statuspage Getting Started: https://support.atlassian.com/statuspage/docs/get-started-with-statuspage/
- Using workflow run logs: https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs

## New Actions

- `observability.otel_collector_pipeline_config_receipt` (50/50): Validate Collector receivers, processors, exporters, connectors, extensions, service pipelines, and telemetry levels with config hash receipts.
- `observability.otlp_exporter_delivery_health_receipt` (49/50): Record OTLP exporter endpoint, protocol, compression, retry, queue, dropped-item count, status codes, and delivery health.
- `observability.otlp_protocol_compatibility_check` (48/50): Check OTLP signal, transport, endpoint path, compression, content type, temporality, and version compatibility between producers and collectors.
- `observability.prometheus_scrape_target_health_snapshot` (50/50): Snapshot scrape configs, targets, intervals, timeouts, sample limits, up status, scrape duration, and failure logs.
- `observability.prometheus_recording_rule_lag_check` (49/50): Check recording rule files, group intervals, query offsets, last evaluation, output series freshness, and lag against dependent dashboards or alerts.
- `observability.openmetrics_exposition_contract_check` (48/50): Validate metrics exposition names, labels, HELP/TYPE metadata, units, exemplars, histograms, and cardinality limits.
- `observability.loki_log_label_cardinality_review` (48/50): Review Loki label set, stream cardinality, tenant, retention, query scope, redaction markers, and high-cardinality risks.
- `observability.tempo_traceql_critical_path_pack` (50/50): Build a TraceQL-backed critical path packet with trace ID, span tree, slow spans, errors, service graph links, and metric correlation.
- `observability.jaeger_service_dependency_trace_pack` (48/50): Collect Jaeger-style service, operation, trace, span, dependency, duration, tag, and error evidence for incident triage.
- `observability.trace_metric_exemplar_correlation_pack` (49/50): Correlate metrics, exemplars, trace IDs, span IDs, labels, timestamps, and source dashboards into a bounded evidence packet.
- `runtime.k8s_probe_failure_evidence_pack` (50/50): Collect liveness, readiness, startup probe config, failure events, restart counts, container status, and service-impact evidence.
- `runtime.k8s_event_warning_timeline_pack` (49/50): Assemble Kubernetes warning events with involved object, reason, action, reporting controller, timestamps, count, and linked workload state.
- `benchmark.k6_load_scenario_receipt` (50/50): Record k6 scenario, thresholds, VUs, stages, checks, metrics, tags, output summary, and pass/fail decision.
- `benchmark.locust_swarm_result_receipt` (48/50): Record Locust user classes, spawn rate, run time, host, failures, percentile latencies, throughput, and environment receipts.
- `benchmark.performance_baseline_regression_gate` (50/50): Compare candidate performance to baseline for latency, throughput, errors, saturation, resource use, confidence, and promotion decision.
- `eval.langsmith_online_eval_rule_receipt` (49/50): Record online eval sampling rule, dataset or trace filter, evaluator, feedback key, threshold, privacy policy, and routing decision.
- `eval.mlflow_genai_metric_monitor_receipt` (48/50): Snapshot GenAI eval metrics, traces, inputs, outputs, scorers, prompts, model versions, datasets, and monitoring decision.
- `eval.phoenix_trace_eval_dataset_promotion` (48/50): Promote traced examples into eval datasets with spans, inputs, outputs, labels, metadata, prompt version, and review decision.
- `eval.ragas_metric_drift_review` (48/50): Review RAG metric drift for faithfulness, answer correctness, context precision/recall, dataset mix, evaluator config, and failure clusters.
- `eval.deepeval_test_suite_receipt` (47/50): Record LLM test suite cases, metrics, thresholds, model/prompt target, run config, failures, and regression decision.
- `eval.promptfoo_matrix_redteam_receipt` (49/50): Record prompt/model/provider matrix, assertions, red-team plugins, risk categories, pass/fail counts, and residual-risk decision.
- `incident.escalation_policy_coverage_check` (49/50): Check service owner, escalation policy, on-call layer, schedule gaps, notification rules, override state, and fallback route before paging.
- `incident.statuspage_update_review_packet` (48/50): Prepare status page component, incident state, customer impact, timestamp, message draft, approval, and publication receipt.
- `incident.github_workflow_log_failure_pack` (48/50): Collect workflow run, job, step, annotation, log excerpt, artifact/cache status, runner, duration, and failure evidence.
- `runtime.healthcheck_dependency_readiness_gate` (50/50): Gate runtime readiness using dependency checks, probe state, SLO status, recent incidents, telemetry freshness, and rollback route.

## Highest-Fit Candidates

- `benchmark.k6_load_scenario_receipt` - k6 Load Scenario Receipt
- `benchmark.performance_baseline_regression_gate` - Performance Baseline Regression Gate
- `observability.otel_collector_pipeline_config_receipt` - OTel Collector Pipeline Config Receipt
- `observability.prometheus_scrape_target_health_snapshot` - Prometheus Scrape Target Health Snapshot
- `observability.tempo_traceql_critical_path_pack` - Tempo TraceQL Critical Path Pack
- `runtime.healthcheck_dependency_readiness_gate` - Healthcheck Dependency Readiness Gate
- `runtime.k8s_probe_failure_evidence_pack` - K8s Probe Failure Evidence Pack
- `eval.langsmith_online_eval_rule_receipt` - LangSmith Online Eval Rule Receipt
- `eval.promptfoo_matrix_redteam_receipt` - Promptfoo Matrix Redteam Receipt
- `incident.escalation_policy_coverage_check` - Escalation Policy Coverage Check
- `observability.otlp_exporter_delivery_health_receipt` - OTLP Exporter Delivery Health Receipt
- `observability.prometheus_recording_rule_lag_check` - Prometheus Recording Rule Lag Check

## Teleon Takeaways

- Observability is only useful as promotion evidence when the telemetry
  pipeline itself has receipts for Collector config, OTLP delivery, scrape
  health, recording-rule freshness, and exposition contracts.
- Runtime-health evidence should combine Kubernetes probes/events, SLO status,
  dependency readiness, recent incidents, telemetry freshness, and rollback
  routes before deploy, scale, or runtime-switch decisions.
- Performance and GenAI eval results need baseline/candidate hashes,
  environment, dataset, grader, threshold, failure examples, and review
  decisions before they can gate promotion.
- Incident paging and public status updates need owner, escalation coverage,
  impact, approval, and publication receipts.

## Honest Gaps

- No package was installed and no observability backend, Kubernetes cluster,
  benchmark tool, eval system, incident system, status page, CI runner, cloud
  resource, paid API, secret, browser, container, or production system was
  executed or called.
- Public official docs and READMEs were used as source context for candidate
  capability design, not as proof that any local telemetry, eval, incident, or
  runtime-health system is installed or healthy.
