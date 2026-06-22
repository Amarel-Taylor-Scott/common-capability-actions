# Observability / SLO / Cost / Runtime Optimization Use Cases

## Batch 52 Expansion

High-fit CapabilityAction families:

- Observability and telemetry: OpenTelemetry coverage, OTLP collector routing,
  semantic conventions, W3C trace context, log/trace correlation, OpenMetrics,
  Prometheus rules, Loki logs, Pyroscope profiles, and CloudEvents delivery.
- SLO and incident analytics: OpenSLO object validation, SLI query receipts,
  error-budget burn, alert fatigue, post-incident metric learning, and runbook
  gates.
- Cost governance: OpenCost allocation, FinOps/FOCUS mapping, anomaly
  management, unit economics, shared/idle cost treatment, and owner routing.
- Runtime optimization: Kubernetes requests/limits, HPA, VPA, KEDA, resource
  quotas, saturation/headroom, rollout/rollback, and SLO/budget tradeoffs.

Representative Batch 52 action IDs:

- `observability.otel_instrumentation_coverage_packet`
- `observability.otlp_collector_pipeline_receipt`
- `observability.semantic_convention_attribute_gate`
- `observability.trace_context_propagation_packet`
- `observability.log_trace_correlation_packet`
- `observability.openmetrics_scrape_contract_packet`
- `observability.prometheus_recording_rule_review_packet`
- `observability.prometheus_alert_rule_runbook_gate`
- `slo.openslo_object_validation_packet`
- `slo.error_budget_burn_rate_packet`
- `slo.sli_datasource_query_receipt`
- `incident.alert_fatigue_dedup_suppression_packet`
- `incident.postincident_metric_learning_packet`
- `telemetry.cloudevents_delivery_telemetry_packet`
- `cost.opencost_allocation_reconciliation_packet`
- `cost.finops_scope_allocation_packet`
- `cost.finops_anomaly_management_packet`
- `cost.unit_economics_kpi_packet`
- `runtime.kubernetes_request_limit_rightsize_packet`
- `runtime.hpa_metric_scaling_policy_packet`
- `runtime.vpa_recommendation_review_packet`
- `runtime.keda_event_scaling_packet`
- `runtime.resource_quota_capacity_packet`
- `runtime.continuous_profiling_hotspot_packet`
- `runtime.saturation_headroom_optimization_packet`

Primary Batch 52 report:

```text
/home/username/code_projects/common-capability-actions/reports/observability-cost-runtime-worker-actions.md
```
