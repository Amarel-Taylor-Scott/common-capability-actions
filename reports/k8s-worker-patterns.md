# Kubernetes Worker Patterns

Common Kubernetes worker action shapes from the first slice:

- bounded batch Job
- CronJob freshness check
- KEDA ScaledJob queue worker
- browser render worker
- log processor worker
- ETL transform job
- retry and DLQ worker
- human approval router
- GPU embedding worker
- worker status poll

Primary sources:

- Kubernetes Job docs
- Kubernetes CronJob docs
- KEDA ScaledJob docs
- Cloud Run Jobs docs
- Knative Functions docs
- Dapr Workflow docs
