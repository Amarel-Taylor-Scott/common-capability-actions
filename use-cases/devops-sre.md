# DevOps / SRE Use Cases

- `function.metrics_alert_handler`: normalize alerts, dedupe incidents, and
  route evidence.
- `function.health_check_status_poll`: scheduled health and status receipts.
- `k8s.log_processor_worker`: bounded log evidence packs.
- `k8s.worker_status_poll`: worker fleet state summaries.

High-value Teleon angle: convert noisy operational signals into stable,
receipt-backed CapabilityTasks with human approval before remediation.
