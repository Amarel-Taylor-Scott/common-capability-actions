# Durable Workflows, Schedules, Sagas, Approvals, And Long-Running Worker Actions

Batch completed: `2026-06-09T21:32:18Z`

This slice catalogs durable workflow replay checks, activity idempotency and
saga compensation reviews, callback token and human approval waits, scheduled
job and backfill guards, Kubernetes Job/CronJob lifecycle receipts, Argo and
Airflow DAG reviews, Prefect and Dagster data orchestration checks, Celery
worker acknowledgement and periodic task reviews, Inngest/Dapr/DBOS/Trigger.dev
long-running workflow controls, and Camunda user/service task receipts.

## Sources

- Temporal Workflow: https://docs.temporal.io/workflows
- Schedules - Python SDK: https://docs.temporal.io/develop/python/workflows/schedules
- Error handling - Python SDK: https://docs.temporal.io/develop/python/best-practices/error-handling
- Child Workflows: https://docs.temporal.io/child-workflows
- What is Step Functions?: https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html
- Discover service integration patterns in Step Functions: https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html
- Handling errors in Step Functions workflows: https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html
- What is Amazon EventBridge Scheduler?: https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html
- Durable Functions overview: https://learn.microsoft.com/en-us/azure/durable-task/durable-functions/durable-functions-overview
- Durable timers: https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-timers
- Timer trigger for Azure Functions: https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-timer
- Overview - Azure Logic Apps: https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-overview
- Workflows overview: https://docs.cloud.google.com/workflows/docs/overview
- About Cloud Scheduler: https://docs.cloud.google.com/scheduler/docs/overview
- Jobs: https://kubernetes.io/docs/concepts/workloads/controllers/job/
- CronJob: https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/
- Core Concepts - Argo Workflows: https://argo-workflows.readthedocs.io/en/latest/workflow-concepts/
- Cron Workflows - Argo Workflows: https://argo-workflows.readthedocs.io/en/latest/cron-workflows/
- DAGs: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
- Deferrable Operators & Triggers: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html
- Flows: https://docs.prefect.io/v3/concepts/flows
- Task runners: https://docs.prefect.io/v3/concepts/task-runners
- Schedules: https://docs.dagster.io/guides/automate/schedules
- Sensors: https://docs.dagster.io/guides/automate/sensors
- Tasks: https://docs.celeryq.dev/en/stable/userguide/tasks.html
- Periodic Tasks: https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html
- Inngest Functions: https://www.inngest.com/docs/learn/inngest-functions
- Workflow overview: https://docs.dapr.io/developing-applications/building-blocks/workflow/workflow-overview/
- Workflow patterns: https://docs.dapr.io/developing-applications/building-blocks/workflow/workflow-patterns/
- Jobs overview: https://docs.dapr.io/developing-applications/building-blocks/jobs/jobs-overview/
- Workflows: https://docs.dbos.dev/python/tutorials/workflow-tutorial
- Welcome to the Trigger.dev docs: https://trigger.dev/docs/introduction
- User tasks: https://docs.camunda.io/docs/components/modeler/bpmn/user-tasks/
- Service tasks: https://docs.camunda.io/docs/components/modeler/bpmn/service-tasks/

## New Actions

- `workflow.temporal_history_replay_determinism_check` (50/50): Check Temporal workflow event history, replay assumptions, nondeterministic operations, activity boundaries, signals, and versioning risk.
- `workflow.temporal_activity_retry_idempotency_review` (50/50): Review Temporal activity retry policy, non-retryable errors, idempotency keys, saga compensation, timeout settings, and duplicate side-effect risk.
- `workflow.temporal_schedule_overlap_backfill_review` (49/50): Review Temporal schedule spec, overlap policy, pause state, backfill window, trigger history, schedule ID, and workflow action target.
- `workflow.stepfunctions_callback_token_timeout_review` (50/50): Review Step Functions callback task token use, heartbeat, timeout, external approval path, token custody, and completion evidence.
- `workflow.stepfunctions_retry_catch_compensation_review` (50/50): Review Step Functions retry/catch clauses, timeout handling, redrive behavior, fallback states, error names, compensation targets, and billing risk.
- `workflow.azure_durable_orchestrator_replay_determinism_check` (50/50): Check Durable Functions orchestrator replay safety, durable state, activity boundaries, instance IDs, history growth, timers, and external event use.
- `workflow.azure_durable_external_event_timer_review` (49/50): Review Durable Functions external event waits, durable timers, timeout branches, escalation path, event name, correlation key, and cancellation behavior.
- `workflow.google_workflows_callback_execution_receipt` (49/50): Review Google Workflows execution, callback endpoint wait, connector calls, step retries, timeout, and execution result receipts.
- `schedule.cloud_scheduler_target_retry_auth_review` (49/50): Review Cloud Scheduler job target, schedule, timezone, retry config, HTTP/OIDC auth, Pub/Sub target, and missed-run evidence.
- `schedule.eventbridge_scheduler_flexible_window_deadletter_review` (49/50): Review EventBridge Scheduler schedule expression, flexible time window, target role, retry policy, dead-letter queue, and payload template.
- `schedule.kubernetes_cronjob_concurrency_deadline_review` (50/50): Review Kubernetes CronJob schedule, concurrency policy, starting deadline, suspend state, job history limits, timezone, and missed-run behavior.
- `runtime.kubernetes_job_backoff_ttl_completion_review` (50/50): Review Kubernetes Job completions, parallelism, backoffLimit, activeDeadlineSeconds, pod failure policy, TTL, and cleanup behavior.
- `workflow.argo_workflow_dag_retry_artifact_review` (49/50): Review Argo Workflow DAG/steps, template references, retry strategy, artifacts, parameters, exit handlers, and node status.
- `schedule.argo_cronworkflow_missed_concurrency_review` (48/50): Review Argo CronWorkflow schedules, timezone, concurrency policy, starting deadline, missed runs, suspend state, and workflow spec target.
- `workflow.airflow_dag_catchup_backfill_dependency_review` (49/50): Review Airflow DAG schedule, catchup, backfill window, task dependencies, retries, pools, SLAs, and dataset dependencies.
- `workflow.airflow_deferrable_operator_trigger_review` (48/50): Review Airflow deferrable operator use, triggerer capacity, deferred state, wake-up event, timeout, and fallback behavior.
- `workflow.prefect_flow_state_retry_cache_review` (47/50): Review Prefect flow parameters, task runner, state transitions, retries, caching, deployment schedule, and failure hooks.
- `schedule.dagster_schedule_sensor_asset_partition_review` (47/50): Review Dagster schedules, sensors, asset selections, partition keys, run requests, cursor state, and missed materializations.
- `worker.celery_task_ack_timeout_retry_review` (50/50): Review Celery task name, acks_late, reject-on-worker-lost, time limits, retry policy, routing key, queue, and sensitive argument representation.
- `schedule.celery_beat_periodic_task_overlap_review` (48/50): Review Celery beat schedule entries, timezone, persistent scheduler state, singleton/lock policy, overlap risk, and task routing.
- `workflow.inngest_step_checkpoint_flow_control_review` (49/50): Review Inngest function triggers, step checkpoints, retries, concurrency, throttling, delays, cron triggers, and event idempotency.
- `workflow.dapr_workflow_compensation_timer_review` (49/50): Review Dapr workflow pattern, durable timers, external events, activity calls, compensation branch, actor/job interaction, and history retention.
- `workflow.dbos_transactional_step_recovery_review` (47/50): Review DBOS workflow steps, transactional state, recovery guarantee, idempotency key, queue usage, and durable result retrieval.
- `workflow.triggerdev_long_running_task_queue_review` (47/50): Review Trigger.dev task, run attempts, retries, queue/concurrency settings, wait/delay use, logs, and idempotency.
- `workflow.camunda_user_service_task_assignment_retry_review` (49/50): Review Camunda user task assignments, candidate groups, due dates, form keys, service task job types, retries, headers, and variable mappings.

## Highest-Fit Candidates

- `runtime.kubernetes_job_backoff_ttl_completion_review` - Kubernetes Job Backoff TTL Completion Review
- `schedule.kubernetes_cronjob_concurrency_deadline_review` - Kubernetes CronJob Concurrency Deadline Review
- `worker.celery_task_ack_timeout_retry_review` - Celery Task Ack Timeout Retry Review
- `workflow.azure_durable_orchestrator_replay_determinism_check` - Azure Durable Orchestrator Replay Determinism Check
- `workflow.stepfunctions_callback_token_timeout_review` - Step Functions Callback Token Timeout Review
- `workflow.stepfunctions_retry_catch_compensation_review` - Step Functions Retry Catch Compensation Review
- `workflow.temporal_activity_retry_idempotency_review` - Temporal Activity Retry Idempotency Review
- `workflow.temporal_history_replay_determinism_check` - Temporal History Replay Determinism Check
- `schedule.cloud_scheduler_target_retry_auth_review` - Cloud Scheduler Target Retry Auth Review
- `schedule.eventbridge_scheduler_flexible_window_deadletter_review` - EventBridge Scheduler Flexible Window DLQ Review
- `workflow.airflow_dag_catchup_backfill_dependency_review` - Airflow DAG Catchup Backfill Dependency Review
- `workflow.argo_workflow_dag_retry_artifact_review` - Argo Workflow DAG Retry Artifact Review

## Teleon Takeaways

- Durable workflow changes need replay, history, versioning, timer, signal,
  callback, and activity-boundary receipts before agents can mutate workflow
  code or runtime bindings.
- Human approval and external callback tasks need timeout, identity,
  correlation, token custody, escalation, and completion receipts.
- Scheduled jobs and backfills need overlap, missed-run, timezone, retry,
  DLQ, lock, idempotency, and downstream-capacity evidence.
- Long-running workers need bounded acknowledgement, retry, timeout, queue,
  concurrency, checkpoint, and failure-log semantics.
- Teleon should model workflow engines as runtime adapters underneath stable
  CapabilityTasks, not as the source of task truth.

## Honest Gaps

- No cloud provider, scheduler, workflow engine, Kubernetes cluster, queue,
  worker, browser, container, paid API, secret, or production endpoint was
  called.
- No workflow, schedule, DAG, CronJob, Job, timer, callback, task token,
  approval, queue, worker, run, or process instance was created, changed,
  triggered, replayed, retried, backfilled, completed, or deleted.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific workflow system is configured
  correctly or processing work safely.
