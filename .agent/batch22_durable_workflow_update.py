#!/usr/bin/env python3
"""Append Batch 22 durable workflow, scheduler, saga, and long-running worker actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T21:32:18Z"
BATCH = 22
SLICE = "workflow engines, durable orchestration, sagas, human approvals, scheduled jobs, and long-running process worker actions"
NEXT_SLICE = "AI agent orchestration, tool-use routing, multi-agent handoffs, memory/state workers, eval loops, and agent runtime control-plane actions"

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
    ("temporal.workflows", "Temporal Workflow", "https://docs.temporal.io/workflows", "Temporal", "Official Temporal workflow documentation covering workflow definitions, executions, event history, replay, determinism, and activities."),
    ("temporal.schedules_python", "Schedules - Python SDK", "https://docs.temporal.io/develop/python/workflows/schedules", "Temporal", "Official Temporal Python SDK schedule documentation for create, backfill, describe, pause, trigger, and update operations."),
    ("temporal.error_handling_python", "Error handling - Python SDK", "https://docs.temporal.io/develop/python/best-practices/error-handling", "Temporal", "Official Temporal Python SDK error-handling documentation, including idempotent activities, retry policies, non-retryable errors, and saga rollback logic."),
    ("temporal.child_workflows", "Child Workflows", "https://docs.temporal.io/child-workflows", "Temporal", "Official Temporal child workflow documentation."),
    ("aws.stepfunctions_overview", "What is Step Functions?", "https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html", "AWS", "Official AWS Step Functions overview."),
    ("aws.stepfunctions_service_integrations", "Discover service integration patterns in Step Functions", "https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html", "AWS", "Official Step Functions service integration patterns including request-response, run-a-job, and callback task token patterns."),
    ("aws.stepfunctions_error_handling", "Handling errors in Step Functions workflows", "https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html", "AWS", "Official Step Functions retry, catch, timeout, heartbeat, and error handling documentation."),
    ("aws.eventbridge_scheduler", "What is Amazon EventBridge Scheduler?", "https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html", "AWS", "Official EventBridge Scheduler overview."),
    ("azure.durable_functions_overview", "Durable Functions overview", "https://learn.microsoft.com/en-us/azure/durable-task/durable-functions/durable-functions-overview", "Microsoft", "Official Durable Functions overview for stateful serverless workflows."),
    ("azure.durable_timers", "Durable timers", "https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-timers", "Microsoft", "Official Durable Functions timer documentation."),
    ("azure.functions_timer", "Timer trigger for Azure Functions", "https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-timer", "Microsoft", "Official Azure Functions timer trigger documentation."),
    ("azure.logic_apps_overview", "Overview - Azure Logic Apps", "https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-overview", "Microsoft", "Official Azure Logic Apps workflow overview."),
    ("google.workflows_overview", "Workflows overview", "https://docs.cloud.google.com/workflows/docs/overview", "Google Cloud", "Official Google Cloud Workflows overview."),
    ("google.cloud_scheduler_overview", "About Cloud Scheduler", "https://docs.cloud.google.com/scheduler/docs/overview", "Google Cloud", "Official Google Cloud Scheduler overview."),
    ("kubernetes.jobs", "Jobs", "https://kubernetes.io/docs/concepts/workloads/controllers/job/", "Kubernetes", "Official Kubernetes Job documentation."),
    ("kubernetes.cronjobs", "CronJob", "https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/", "Kubernetes", "Official Kubernetes CronJob documentation."),
    ("argo.workflow_concepts", "Core Concepts - Argo Workflows", "https://argo-workflows.readthedocs.io/en/latest/workflow-concepts/", "Argo", "Official Argo Workflows core concepts documentation."),
    ("argo.cron_workflows", "Cron Workflows - Argo Workflows", "https://argo-workflows.readthedocs.io/en/latest/cron-workflows/", "Argo", "Official Argo CronWorkflow documentation."),
    ("airflow.dags", "DAGs", "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html", "Apache Airflow", "Official Airflow DAG documentation."),
    ("airflow.deferrable_operators", "Deferrable Operators & Triggers", "https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html", "Apache Airflow", "Official Airflow deferrable operator and trigger documentation."),
    ("prefect.flows", "Flows", "https://docs.prefect.io/v3/concepts/flows", "Prefect", "Official Prefect flow documentation."),
    ("prefect.task_runners", "Task runners", "https://docs.prefect.io/v3/concepts/task-runners", "Prefect", "Official Prefect task runner documentation."),
    ("dagster.schedules", "Schedules", "https://docs.dagster.io/guides/automate/schedules", "Dagster", "Official Dagster schedule documentation."),
    ("dagster.sensors", "Sensors", "https://docs.dagster.io/guides/automate/sensors", "Dagster", "Official Dagster sensor documentation."),
    ("celery.tasks", "Tasks", "https://docs.celeryq.dev/en/stable/userguide/tasks.html", "Celery", "Official Celery task documentation for acknowledgements, retries, time limits, request metadata, and idempotency guidance."),
    ("celery.periodic_tasks", "Periodic Tasks", "https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html", "Celery", "Official Celery periodic task documentation."),
    ("inngest.functions", "Inngest Functions", "https://www.inngest.com/docs/learn/inngest-functions", "Inngest", "Official Inngest function documentation for durable functions, triggers, flow control, steps, background jobs, delayed functions, and cron functions."),
    ("dapr.workflow_overview", "Workflow overview", "https://docs.dapr.io/developing-applications/building-blocks/workflow/workflow-overview/", "Dapr", "Official Dapr workflow overview."),
    ("dapr.workflow_patterns", "Workflow patterns", "https://docs.dapr.io/developing-applications/building-blocks/workflow/workflow-patterns/", "Dapr", "Official Dapr workflow patterns documentation."),
    ("dapr.jobs_overview", "Jobs overview", "https://docs.dapr.io/developing-applications/building-blocks/jobs/jobs-overview/", "Dapr", "Official Dapr jobs overview."),
    ("dbos.workflow_tutorial", "Workflows", "https://docs.dbos.dev/python/tutorials/workflow-tutorial", "DBOS", "Official DBOS workflow tutorial."),
    ("trigger.introduction", "Welcome to the Trigger.dev docs", "https://trigger.dev/docs/introduction", "Trigger.dev", "Official Trigger.dev introduction for background jobs and long-running tasks."),
    ("camunda.user_tasks", "User tasks", "https://docs.camunda.io/docs/components/modeler/bpmn/user-tasks/", "Camunda", "Official Camunda user task documentation."),
    ("camunda.service_tasks", "Service tasks", "https://docs.camunda.io/docs/components/modeler/bpmn/service-tasks/", "Camunda", "Official Camunda service task documentation for job workers and retries."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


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
    retry: str = "retry_read_only_workflow_evidence_collection_with_same_request_id",
    dlq: str = "dead_letter_missing_workflow_owner_runtime_or_run_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["durable_workflow", "queue_worker", "cron_worker"],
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


TEMPORAL = [URLS["temporal.workflows"], URLS["temporal.error_handling_python"], URLS["temporal.schedules_python"]]
STEP_FUNCTIONS = [URLS["aws.stepfunctions_overview"], URLS["aws.stepfunctions_service_integrations"], URLS["aws.stepfunctions_error_handling"]]
AZURE_DURABLE = [URLS["azure.durable_functions_overview"], URLS["azure.durable_timers"], URLS["azure.functions_timer"]]
GOOGLE_WORKFLOWS = [URLS["google.workflows_overview"], URLS["google.cloud_scheduler_overview"]]
K8S_BATCH = [URLS["kubernetes.jobs"], URLS["kubernetes.cronjobs"]]
ARGO = [URLS["argo.workflow_concepts"], URLS["argo.cron_workflows"]]
AIRFLOW = [URLS["airflow.dags"], URLS["airflow.deferrable_operators"]]
PREFECT = [URLS["prefect.flows"], URLS["prefect.task_runners"]]
DAGSTER = [URLS["dagster.schedules"], URLS["dagster.sensors"]]
CELERY = [URLS["celery.tasks"], URLS["celery.periodic_tasks"]]
DAPR = [URLS["dapr.workflow_overview"], URLS["dapr.workflow_patterns"], URLS["dapr.jobs_overview"]]
CAMUNDA = [URLS["camunda.user_tasks"], URLS["camunda.service_tasks"]]


ACTIONS = [
    action("workflow.temporal_history_replay_determinism_check", "Temporal History Replay Determinism Check", "workflow_orchestration", "Check Temporal workflow event history, replay assumptions, nondeterministic operations, activity boundaries, signals, and versioning risk.", "Agents need replay receipts before changing long-running workflow code that rebuilds state from history.", ["durable_workflow", "local_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["workflow_type_recorded", "event_history_recorded", "activity_boundary_recorded", "nondeterminism_risk_recorded", "decision_recorded"], ["network_call_inside_workflow_replay", "use_unrecorded_randomness_or_wall_clock", "deploy_breaking_workflow_code_without_version_gate"], ["namespace", "workflow_type", "history_event_count", "determinism_risk", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 50, TEMPORAL + [URLS["temporal.child_workflows"]], "parse_workflow_history_activity_boundaries_and_replay_safe_operations", "route_nondeterministic_or_unversioned_change_to_workflow_review", "namespace + workflow_type + history_hash + code_version"),
    action("workflow.temporal_activity_retry_idempotency_review", "Temporal Activity Retry Idempotency Review", "workflow_orchestration", "Review Temporal activity retry policy, non-retryable errors, idempotency keys, saga compensation, timeout settings, and duplicate side-effect risk.", "Agents need activity retry and idempotency evidence before changing side-effecting workflow activities.", ["durable_workflow", "queue_worker", "local_function", "human_review"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["activity_recorded", "retry_policy_recorded", "idempotency_key_recorded", "compensation_recorded", "timeout_recorded"], ["retry_non_idempotent_activity_without_key", "remove_non_retryable_error_boundary", "ship_compensation_without_test"], ["namespace", "activity_type", "retry_policy_hash", "idempotency_key_scope", "compensation_status"], ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 50, TEMPORAL, "collect_activity_retry_timeout_idempotency_and_compensation_metadata", "route_duplicate_side_effect_or_missing_compensation_to_review", "namespace + activity_type + retry_policy_hash + code_version"),
    action("workflow.temporal_schedule_overlap_backfill_review", "Temporal Schedule Overlap Backfill Review", "workflow_orchestration", "Review Temporal schedule spec, overlap policy, pause state, backfill window, trigger history, schedule ID, and workflow action target.", "Agents need schedule overlap receipts before backfilling or manually triggering recurring workflows.", ["durable_workflow", "cron_worker", "local_function", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["schedule_id_recorded", "overlap_policy_recorded", "backfill_window_recorded", "pause_state_recorded", "target_workflow_recorded"], ["backfill_without_overlap_policy", "trigger_paused_schedule_without_owner", "delete_schedule_without_run_inventory"], ["schedule_id", "workflow_type", "overlap_policy", "backfill_window_hash", "decision"], ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 49, [URLS["temporal.schedules_python"], URLS["temporal.workflows"]], "describe_schedule_history_overlap_policy_pause_state_and_backfill_window", "route_backfill_trigger_delete_or_overlap_change_to_review", "namespace + schedule_id + backfill_window_hash"),
    action("workflow.stepfunctions_callback_token_timeout_review", "Step Functions Callback Token Timeout Review", "workflow_orchestration", "Review Step Functions callback task token use, heartbeat, timeout, external approval path, token custody, and completion evidence.", "Agents need task-token receipts before wiring human approvals or external workers into Step Functions.", ["durable_workflow", "cloud_function", "human_review", "queue_worker"], ["HTTP API", "MCP tool", "dashboard action", "event trigger"], ["state_machine_recorded", "task_token_path_recorded", "heartbeat_recorded", "timeout_recorded", "approval_path_recorded"], ["log_or_email_task_token_plaintext", "complete_callback_without_identity_receipt", "omit_timeout_for_external_wait"], ["state_machine_hash", "task_state", "heartbeat_seconds", "timeout_seconds", "approval_decision"], ["OpenReviewHub", "OpenReceiptHub", "OpenEndpointHub", "OpenVerificationHub"], 50, STEP_FUNCTIONS, "inspect_service_integration_pattern_heartbeat_timeout_and_callback_identity", "route_external_wait_or_token_custody_gap_to_human_review", "state_machine_hash + task_state + integration_pattern"),
    action("workflow.stepfunctions_retry_catch_compensation_review", "Step Functions Retry Catch Compensation Review", "workflow_orchestration", "Review Step Functions retry/catch clauses, timeout handling, redrive behavior, fallback states, error names, compensation targets, and billing risk.", "Agents need error-path receipts before adding retries or compensating actions to serverless workflows.", ["durable_workflow", "cloud_function", "local_function", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["retry_recorded", "catch_recorded", "timeout_recorded", "fallback_recorded", "compensation_recorded"], ["retry_terminal_error_as_states_all", "compensate_without_original_side_effect_receipt", "ignore_retry_transition_cost"], ["state_machine_hash", "state_name", "retry_hash", "catch_hash", "compensation_status"], ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 50, STEP_FUNCTIONS, "parse_retry_catch_timeout_fallback_and_compensation_edges", "route_retry_explosion_or_uncovered_error_to_review", "state_machine_hash + state_name + retry_catch_hash"),
    action("workflow.azure_durable_orchestrator_replay_determinism_check", "Azure Durable Orchestrator Replay Determinism Check", "workflow_orchestration", "Check Durable Functions orchestrator replay safety, durable state, activity boundaries, instance IDs, history growth, timers, and external event use.", "Agents need replay receipts before changing Azure orchestrator code or instance behavior.", ["durable_workflow", "cloud_function", "local_function", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["instance_id_recorded", "orchestrator_recorded", "activity_boundary_recorded", "timer_recorded", "external_event_recorded"], ["call_external_io_inside_orchestrator", "use_unrecorded_randomness_or_wall_clock", "change_orchestrator_without_replay_review"], ["task_hub_hash", "orchestrator_name", "instance_id_hash", "history_size", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 50, AZURE_DURABLE, "inspect_orchestrator_history_activity_boundaries_timers_and_external_events", "route_replay_safety_or_history_growth_risk_to_review", "task_hub_hash + orchestrator_name + code_version"),
    action("workflow.azure_durable_external_event_timer_review", "Azure Durable External Event Timer Review", "human_approval_review", "Review Durable Functions external event waits, durable timers, timeout branches, escalation path, event name, correlation key, and cancellation behavior.", "Agents need wait/timeout evidence before building approval or callback waits in Durable Functions.", ["durable_workflow", "cloud_function", "human_review", "queue_worker"], ["HTTP API", "MCP tool", "dashboard action", "event trigger"], ["external_event_recorded", "timer_recorded", "timeout_branch_recorded", "correlation_key_recorded", "escalation_recorded"], ["wait_forever_without_timer", "accept_external_event_without_correlation", "cancel_instance_without_owner"], ["task_hub_hash", "instance_id_hash", "event_name", "timeout_at", "decision"], ["OpenReviewHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"], 49, AZURE_DURABLE, "collect_external_event_timer_correlation_timeout_and_escalation_paths", "route_uncorrelated_event_or_missing_timeout_to_review", "task_hub_hash + instance_id_hash + event_name + timeout_window"),
    action("workflow.google_workflows_callback_execution_receipt", "Google Workflows Callback Execution Receipt", "workflow_orchestration", "Review Google Workflows execution, callback endpoint wait, connector calls, step retries, timeout, and execution result receipts.", "Agents need workflow execution evidence before waiting on callbacks or mutating connector-heavy workflows.", ["durable_workflow", "cloud_function", "local_function", "human_review"], ["HTTP API", "MCP tool", "CLI", "dashboard action"], ["workflow_recorded", "execution_recorded", "callback_recorded", "retry_recorded", "result_recorded"], ["wait_for_callback_without_timeout", "log_callback_token", "call_connector_without_error_branch"], ["project", "workflow_name", "execution_id_hash", "callback_status", "decision"], ["OpenEndpointHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 49, GOOGLE_WORKFLOWS, "collect_execution_steps_connector_calls_callback_waits_timeouts_and_results", "route_callback_or_connector_error_gap_to_workflow_review", "project + workflow_name + execution_id_hash"),
    action("schedule.cloud_scheduler_target_retry_auth_review", "Cloud Scheduler Target Retry Auth Review", "notification_alerting", "Review Cloud Scheduler job target, schedule, timezone, retry config, HTTP/OIDC auth, Pub/Sub target, and missed-run evidence.", "Agents need scheduled target receipts before creating recurring cloud jobs.", ["cron_worker", "cloud_function", "local_function", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["job_recorded", "schedule_recorded", "target_recorded", "auth_recorded", "retry_config_recorded"], ["schedule_without_auth_for_private_target", "change_timezone_without_owner", "raise_retry_without_idempotency"], ["project", "job_hash", "schedule", "target_hash", "auth_mode", "decision"], ["OpenEndpointHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 49, [URLS["google.cloud_scheduler_overview"], URLS["google.workflows_overview"]], "inspect_scheduler_job_schedule_target_auth_retry_and_timezone", "route_auth_retry_or_timezone_change_to_review", "project + job_hash + schedule_version"),
    action("schedule.eventbridge_scheduler_flexible_window_deadletter_review", "EventBridge Scheduler Flexible Window DLQ Review", "notification_alerting", "Review EventBridge Scheduler schedule expression, flexible time window, target role, retry policy, dead-letter queue, and payload template.", "Agents need EventBridge Scheduler receipts before recurring invocations or time-window changes.", ["cron_worker", "cloud_function", "local_function", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["schedule_recorded", "target_recorded", "role_recorded", "flexible_window_recorded", "dlq_recorded"], ["invoke_target_without_role_review", "omit_dlq_for_critical_schedule", "change_flexible_window_without_sla_review"], ["account", "schedule_hash", "target_hash", "flexible_window", "dlq_status", "decision"], ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 49, [URLS["aws.eventbridge_scheduler"], URLS["aws.stepfunctions_service_integrations"]], "collect_schedule_expression_target_role_retry_dlq_and_flexible_window", "route_sla_or_role_gap_to_schedule_review", "account + schedule_hash + target_hash"),
    action("schedule.kubernetes_cronjob_concurrency_deadline_review", "Kubernetes CronJob Concurrency Deadline Review", "devops_sre", "Review Kubernetes CronJob schedule, concurrency policy, starting deadline, suspend state, job history limits, timezone, and missed-run behavior.", "Agents need CronJob receipts before changing scheduled Kubernetes workers.", ["k8s_job", "cron_worker", "local_function", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["cronjob_recorded", "schedule_recorded", "concurrency_policy_recorded", "deadline_recorded", "history_limits_recorded"], ["allow_overlap_without_idempotency", "remove_deadline_without_owner", "change_timezone_without_missed_run_review"], ["cluster", "namespace", "cronjob", "schedule", "concurrency_policy", "decision"], ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 50, K8S_BATCH, "parse_cronjob_schedule_concurrency_deadline_suspend_history_and_timezone", "route_overlap_deadline_or_suspend_change_to_k8s_review", "cluster + namespace + cronjob + spec_hash"),
    action("runtime.kubernetes_job_backoff_ttl_completion_review", "Kubernetes Job Backoff TTL Completion Review", "devops_sre", "Review Kubernetes Job completions, parallelism, backoffLimit, activeDeadlineSeconds, pod failure policy, TTL, and cleanup behavior.", "Agents need Job lifecycle receipts before creating, retrying, or cleaning batch workers.", ["k8s_job", "local_function", "cron_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["job_recorded", "completion_recorded", "backoff_recorded", "deadline_recorded", "ttl_recorded"], ["delete_job_without_log_receipt", "raise_parallelism_without_capacity_check", "retry_non_idempotent_job_without_key"], ["cluster", "namespace", "job", "completion_status", "backoff_limit", "ttl_seconds"], ["OpenStateHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 50, [URLS["kubernetes.jobs"]], "collect_job_completion_parallelism_backoff_deadline_ttl_and_pod_failure_policy", "route_retry_cleanup_or_parallelism_change_to_job_review", "cluster + namespace + job + spec_hash"),
    action("workflow.argo_workflow_dag_retry_artifact_review", "Argo Workflow DAG Retry Artifact Review", "workflow_orchestration", "Review Argo Workflow DAG/steps, template references, retry strategy, artifacts, parameters, exit handlers, and node status.", "Agents need workflow DAG receipts before changing Kubernetes-native workflow templates.", ["k8s_job", "durable_workflow", "local_function", "human_review"], ["MCP tool", "CLI", "dashboard action", "schedule"], ["workflow_template_recorded", "dag_recorded", "retry_strategy_recorded", "artifact_recorded", "exit_handler_recorded"], ["remove_exit_handler_without_review", "mutate_artifact_path_without_retention_check", "raise_parallelism_without_quota"], ["cluster", "namespace", "workflow_hash", "template_hash", "retry_hash", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 49, ARGO, "parse_workflow_dag_templates_retries_artifacts_parameters_and_node_status", "route_artifact_retry_or_exit_handler_change_to_workflow_review", "cluster + namespace + workflow_template_hash"),
    action("schedule.argo_cronworkflow_missed_concurrency_review", "Argo CronWorkflow Missed Concurrency Review", "workflow_orchestration", "Review Argo CronWorkflow schedules, timezone, concurrency policy, starting deadline, missed runs, suspend state, and workflow spec target.", "Agents need CronWorkflow evidence before schedule backfills or concurrency changes.", ["k8s_job", "cron_worker", "durable_workflow", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["cronworkflow_recorded", "schedule_recorded", "timezone_recorded", "concurrency_policy_recorded", "missed_run_recorded"], ["backfill_without_overlap_review", "allow_overlap_without_idempotency", "change_schedule_without_workflow_spec_receipt"], ["cluster", "namespace", "cronworkflow", "schedule", "concurrency_policy", "decision"], ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 48, [URLS["argo.cron_workflows"], URLS["argo.workflow_concepts"]], "collect_cronworkflow_schedule_timezone_concurrency_deadline_and_workflow_spec", "route_missed_run_or_overlap_change_to_review", "cluster + namespace + cronworkflow + spec_hash"),
    action("workflow.airflow_dag_catchup_backfill_dependency_review", "Airflow DAG Catchup Backfill Dependency Review", "data_engineering", "Review Airflow DAG schedule, catchup, backfill window, task dependencies, retries, pools, SLAs, and dataset dependencies.", "Agents need DAG run evidence before triggering backfills or changing dependency graphs.", ["durable_workflow", "cron_worker", "k8s_job", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["dag_recorded", "schedule_recorded", "catchup_recorded", "backfill_window_recorded", "dependency_graph_recorded"], ["backfill_without_downstream_capacity", "change_dependency_without_owner", "clear_task_instances_without_receipt"], ["dag_id", "run_window_hash", "catchup", "dependency_hash", "decision"], ["OpenContextHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 49, AIRFLOW, "parse_dag_schedule_catchup_dependencies_retries_pools_and_backfill_window", "route_backfill_dependency_or_clear_change_to_review", "dag_id + run_window_hash + dag_version"),
    action("workflow.airflow_deferrable_operator_trigger_review", "Airflow Deferrable Operator Trigger Review", "workflow_orchestration", "Review Airflow deferrable operator use, triggerer capacity, deferred state, wake-up event, timeout, and fallback behavior.", "Agents need triggerer receipts before moving blocking sensors or operators to deferrable mode.", ["durable_workflow", "k8s_job", "local_function", "human_review"], ["MCP tool", "CLI", "dashboard action", "schedule"], ["operator_recorded", "trigger_recorded", "deferred_state_recorded", "timeout_recorded", "triggerer_capacity_recorded"], ["defer_without_timeout", "overload_triggerer_without_capacity_review", "lose_event_payload_on_wakeup"], ["dag_id", "task_id", "trigger_class", "timeout", "decision"], ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 48, [URLS["airflow.deferrable_operators"], URLS["airflow.dags"]], "collect_deferrable_operator_trigger_timeout_event_and_triggerer_capacity", "route_triggerer_capacity_or_missing_timeout_to_review", "dag_id + task_id + trigger_hash"),
    action("workflow.prefect_flow_state_retry_cache_review", "Prefect Flow State Retry Cache Review", "workflow_orchestration", "Review Prefect flow parameters, task runner, state transitions, retries, caching, deployment schedule, and failure hooks.", "Agents need flow-state receipts before changing retry or task runner behavior.", ["durable_workflow", "cron_worker", "k8s_job", "local_function"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["flow_recorded", "task_runner_recorded", "state_recorded", "retry_recorded", "schedule_recorded"], ["change_task_runner_without_capacity_review", "cache_side_effecting_task_without_key", "retry_non_idempotent_task_without_receipt"], ["flow_name", "deployment_hash", "state", "retry_hash", "task_runner"], ["OpenStateHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"], 47, PREFECT, "collect_flow_state_task_runner_retry_cache_schedule_and_failure_hook_receipts", "route_task_runner_retry_or_cache_change_to_review", "flow_name + deployment_hash + flow_version"),
    action("schedule.dagster_schedule_sensor_asset_partition_review", "Dagster Schedule Sensor Asset Partition Review", "data_engineering", "Review Dagster schedules, sensors, asset selections, partition keys, run requests, cursor state, and missed materializations.", "Agents need asset/sensor receipts before triggering data jobs or changing partition schedules.", ["durable_workflow", "cron_worker", "k8s_job", "local_function"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["schedule_recorded", "sensor_recorded", "asset_selection_recorded", "partition_recorded", "cursor_recorded"], ["reset_sensor_cursor_without_receipt", "materialize_all_partitions_without_scope", "change_schedule_without_asset_owner"], ["repository", "schedule_or_sensor", "asset_selection_hash", "partition_key_hash", "decision"], ["OpenContextHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 47, DAGSTER, "collect_schedule_sensor_asset_partition_cursor_and_run_request_metadata", "route_cursor_reset_or_broad_partition_run_to_review", "repository + schedule_sensor_name + cursor_hash"),
    action("worker.celery_task_ack_timeout_retry_review", "Celery Task Ack Timeout Retry Review", "workflow_orchestration", "Review Celery task name, acks_late, reject-on-worker-lost, time limits, retry policy, routing key, queue, and sensitive argument representation.", "Agents need task execution receipts before changing Celery retry or acknowledgement behavior.", ["queue_worker", "cron_worker", "k8s_job", "local_function"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["task_recorded", "ack_mode_recorded", "retry_policy_recorded", "time_limit_recorded", "routing_recorded"], ["acks_late_without_idempotency", "set_hard_time_limit_without_cleanup", "log_sensitive_task_args"], ["task_name", "queue", "ack_mode", "retry_policy_hash", "time_limit"], ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"], 50, [URLS["celery.tasks"]], "collect_task_request_ack_retry_timeout_routing_and_argument_redaction_settings", "route_ack_retry_or_timeout_change_to_worker_review", "task_name + queue + policy_hash"),
    action("schedule.celery_beat_periodic_task_overlap_review", "Celery Beat Periodic Task Overlap Review", "workflow_orchestration", "Review Celery beat schedule entries, timezone, persistent scheduler state, singleton/lock policy, overlap risk, and task routing.", "Agents need periodic task receipts before changing scheduled queue workers.", ["cron_worker", "queue_worker", "local_function", "human_review"], ["schedule", "MCP tool", "CLI", "dashboard action"], ["schedule_entry_recorded", "timezone_recorded", "scheduler_state_recorded", "overlap_policy_recorded", "route_recorded"], ["schedule_overlap_without_lock", "change_timezone_without_due_run_review", "delete_periodic_entry_without_owner"], ["schedule_name", "task_name", "crontab_or_interval", "timezone", "decision"], ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 48, CELERY, "collect_periodic_task_schedule_timezone_scheduler_state_lock_policy_and_routing", "route_overlap_timezone_or_delete_change_to_review", "schedule_name + task_name + schedule_hash"),
    action("workflow.inngest_step_checkpoint_flow_control_review", "Inngest Step Checkpoint Flow Control Review", "workflow_orchestration", "Review Inngest function triggers, step checkpoints, retries, concurrency, throttling, delays, cron triggers, and event idempotency.", "Agents need durable-step receipts before coordinating background jobs through Inngest.", ["durable_workflow", "cloud_function", "queue_worker", "local_function"], ["event trigger", "HTTP API", "MCP tool", "dashboard action"], ["function_recorded", "trigger_recorded", "step_recorded", "flow_control_recorded", "idempotency_recorded"], ["increase_concurrency_without_downstream_capacity", "skip_step_checkpoint_for_side_effect", "omit_event_idempotency_key"], ["function_id", "trigger_hash", "step_hash", "flow_control_hash", "decision"], ["OpenOptimizationHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"], 49, [URLS["inngest.functions"]], "collect_function_triggers_steps_retries_flow_control_delays_and_idempotency", "route_concurrency_or_checkpoint_gap_to_review", "function_id + trigger_hash + version"),
    action("workflow.dapr_workflow_compensation_timer_review", "Dapr Workflow Compensation Timer Review", "workflow_orchestration", "Review Dapr workflow pattern, durable timers, external events, activity calls, compensation branch, actor/job interaction, and history retention.", "Agents need Dapr workflow receipts before building saga-style application workflows.", ["durable_workflow", "k8s_job", "cloud_function", "local_function"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["workflow_recorded", "timer_recorded", "external_event_recorded", "activity_recorded", "compensation_recorded"], ["compensate_without_original_receipt", "wait_without_timer", "mix_job_and_workflow_state_without_correlation"], ["app_id", "workflow_name", "instance_id_hash", "pattern", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 49, DAPR, "collect_workflow_pattern_timers_events_activities_compensation_and_job_correlation", "route_missing_compensation_or_timer_to_workflow_review", "app_id + workflow_name + instance_id_hash"),
    action("workflow.dbos_transactional_step_recovery_review", "DBOS Transactional Step Recovery Review", "workflow_orchestration", "Review DBOS workflow steps, transactional state, recovery guarantee, idempotency key, queue usage, and durable result retrieval.", "Agents need transaction/checkpoint receipts before moving database-backed workflows between runtimes.", ["durable_workflow", "local_function", "queue_worker", "cloud_function"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["workflow_recorded", "step_recorded", "transaction_recorded", "recovery_recorded", "idempotency_recorded"], ["run_side_effect_without_transaction_or_key", "drop_workflow_result_without_receipt", "retry_non_idempotent_step_without_guard"], ["workflow_name", "step_hash", "transaction_id_hash", "recovery_status", "decision"], ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub"], 47, [URLS["dbos.workflow_tutorial"]], "collect_workflow_step_transaction_recovery_result_and_idempotency_metadata", "route_transaction_gap_or_result_loss_to_review", "workflow_name + step_hash + transaction_scope"),
    action("workflow.triggerdev_long_running_task_queue_review", "Trigger.dev Long-Running Task Queue Review", "workflow_orchestration", "Review Trigger.dev task, run attempts, retries, queue/concurrency settings, wait/delay use, logs, and idempotency.", "Agents need long-running task receipts before offloading work to background queues.", ["durable_workflow", "queue_worker", "cloud_function", "local_function"], ["MCP tool", "HTTP API", "dashboard action", "event trigger"], ["task_recorded", "run_recorded", "retry_recorded", "queue_recorded", "log_recorded"], ["increase_queue_concurrency_without_capacity", "omit_idempotency_for_external_side_effect", "delete_failed_run_without_log_receipt"], ["task_id", "run_id_hash", "attempt", "queue", "decision"], ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 47, [URLS["trigger.introduction"]], "collect_task_run_attempt_retry_queue_delay_log_and_idempotency_receipts", "route_queue_concurrency_or_retry_gap_to_review", "task_id + run_id_hash + version"),
    action("workflow.camunda_user_service_task_assignment_retry_review", "Camunda User And Service Task Assignment Retry Review", "human_approval_review", "Review Camunda user task assignments, candidate groups, due dates, form keys, service task job types, retries, headers, and variable mappings.", "Agents need BPMN task receipts before assigning approvals or changing job-worker task definitions.", ["durable_workflow", "human_review", "queue_worker", "k8s_job"], ["MCP tool", "HTTP API", "dashboard action", "SDK"], ["user_task_recorded", "assignment_recorded", "due_date_recorded", "service_task_recorded", "retry_recorded"], ["auto_complete_user_task_without_actor", "change_job_type_without_worker_review", "write_variables_without_mapping_review"], ["process_id", "task_id", "assignee_hash", "job_type", "decision"], ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"], 49, CAMUNDA, "collect_user_task_assignment_due_date_form_and_service_task_job_retry_metadata", "route_assignment_retry_or_variable_mapping_change_to_review", "process_id + task_id + definition_version"),
]


QUARANTINE = [
    {
        "item": "workflow code change that can replay old executions differently without event-history, determinism, versioning, and activity-boundary review",
        "url": "https://docs.temporal.io/workflows",
        "reason": "Durable workflow engines rebuild state from history, so nondeterministic changes can strand or corrupt long-running executions.",
        "risk": "unsafe",
        "safe_alternative": "Use Temporal and Durable Functions replay determinism checks before promotion.",
    },
    {
        "item": "human approval or external callback workflow that waits without timeout, correlation key, identity receipt, escalation path, and token-custody policy",
        "url": "https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html",
        "reason": "Unbounded waits and leaked callback tokens can block workflows, allow unauthorized completion, or lose approval evidence.",
        "risk": "privacy",
        "safe_alternative": "Use callback token timeout reviews, Durable external-event timer reviews, and Camunda user task assignment reviews.",
    },
    {
        "item": "scheduled job or cron workflow change that allows overlapping runs, missed-run backfill, timezone mutation, or concurrency increase without idempotency and capacity evidence",
        "url": "https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/",
        "reason": "Recurring jobs can duplicate side effects, overload downstream systems, or silently skip work when schedule semantics are unclear.",
        "risk": "unsafe",
        "safe_alternative": "Use CronJob, CronWorkflow, Cloud Scheduler, EventBridge Scheduler, Celery beat, and Temporal schedule reviews.",
    },
    {
        "item": "workflow retry/catch or saga compensation change that retries non-idempotent side effects, swallows terminal errors, or runs compensation without the original action receipt",
        "url": "https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html",
        "reason": "Blind retry and compensation can duplicate payments, resource changes, emails, or customer-impacting actions.",
        "risk": "destructive",
        "safe_alternative": "Use retry/catch compensation reviews and activity idempotency reviews.",
    },
    {
        "item": "long-running background task or worker queue configuration change that raises concurrency, disables timeouts, deletes failed-run logs, or changes ack behavior without run receipts",
        "url": "https://docs.celeryq.dev/en/stable/userguide/tasks.html",
        "reason": "Long-running workers can hang, redeliver, duplicate side effects, exhaust worker pools, or hide failures without bounded receipts.",
        "risk": "unsafe",
        "safe_alternative": "Use Celery task ack reviews, Trigger.dev run reviews, Inngest flow-control reviews, and Kubernetes Job lifecycle reviews.",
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
    marker = "## Batch 22 - Durable workflows, schedules, sagas, approvals, and long-running workers"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for durable workflow engines, scheduler systems, Kubernetes batch runtimes, data orchestrators, background workers, callback waits, saga compensation, human approval tasks, and long-running process workers.\n\n"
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
        "Temporal history replay determinism check",
        "Temporal activity retry idempotency review",
        "Temporal schedule overlap backfill review",
        "Step Functions callback token timeout review",
        "Step Functions retry catch compensation review",
        "Azure Durable orchestrator replay determinism check",
        "Azure Durable external event timer review",
        "Google Workflows callback execution receipt",
        "Cloud Scheduler target retry auth review",
        "EventBridge Scheduler flexible window DLQ review",
        "Kubernetes CronJob concurrency deadline review",
        "Kubernetes Job backoff TTL completion review",
        "Argo Workflow DAG retry artifact review",
        "Argo CronWorkflow missed concurrency review",
        "Airflow DAG catchup backfill dependency review",
        "Airflow deferrable operator trigger review",
        "Prefect flow state retry cache review",
        "Dagster schedule sensor asset partition review",
        "Celery task ack timeout retry review",
        "Celery beat periodic task overlap review",
        "Inngest step checkpoint flow control review",
        "Dapr workflow compensation timer review",
        "DBOS transactional step recovery review",
        "Trigger.dev long-running task queue review",
        "Camunda user and service task assignment retry review",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "durable workflow replay determinism gate",
            "activity idempotency and saga compensation workflow",
            "callback token human approval workflow",
            "schedule backfill overlap approval workflow",
            "Kubernetes batch lifecycle receipt workflow",
            "DAG backfill and dependency review workflow",
            "long-running task queue flow-control workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "workflow callback completion endpoint",
            "scheduled job target receipt endpoint",
            "durable external event correlation endpoint",
            "long-running task run status endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "Kubernetes Job backoff TTL review job",
            "Kubernetes CronJob overlap guard job",
            "Argo Workflow DAG receipt job",
            "Airflow DAG backfill review job",
            "Celery long-running worker timeout review job",
        ],
    )
    write_json(
        ROOT / "catalog" / "durable-workflow-patterns.json",
        {"schema": "common-capability-actions.durable_workflow_patterns.v1", "patterns": patterns, "updated_at": NOW},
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
    (ROOT / "reports" / "durable-workflow-worker-actions.md").write_text(
        f"""# Durable Workflows, Schedules, Sagas, Approvals, And Long-Running Worker Actions

Batch completed: `{NOW}`

This slice catalogs durable workflow replay checks, activity idempotency and
saga compensation reviews, callback token and human approval waits, scheduled
job and backfill guards, Kubernetes Job/CronJob lifecycle receipts, Argo and
Airflow DAG reviews, Prefect and Dagster data orchestration checks, Celery
worker acknowledgement and periodic task reviews, Inngest/Dapr/DBOS/Trigger.dev
long-running workflow controls, and Camunda user/service task receipts.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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

Current status: twenty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 22 added durable workflow, scheduler, saga, human approval, scheduled
job, Kubernetes batch, DAG orchestration, and long-running worker actions. The
highest-fit additions include Temporal replay determinism checks, activity
idempotency reviews, Step Functions callback token timeout reviews, Kubernetes
CronJob/Job lifecycle reviews, Celery ack/timeout/retry reviews, and Azure
Durable orchestrator replay checks.

Strategic finding:

Teleon should standardize workflow engines as runtime adapters beneath stable
CapabilityTasks. The recurring capability is not "run Temporal" or "run
Airflow"; it is the governed ability to execute long-running work with
history, replay, schedule, approval, retry, timeout, compensation, checkpoint,
and receipt semantics.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, workflow engines, schedulers, Kubernetes clusters, queues,
workers, callbacks, task tokens, or untrusted code were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = SLICE
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = BATCH
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = NEXT_SLICE
    state["batch_22"] = {
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/durable-workflow-worker-actions.md",
        "source_focus": [
            "Temporal, Step Functions, Azure Durable Functions, Google Workflows, EventBridge Scheduler, Cloud Scheduler, and Azure Logic Apps",
            "Kubernetes Jobs/CronJobs, Argo Workflows/CronWorkflows, Airflow, Prefect, and Dagster",
            "Celery, Inngest, Dapr Workflow/Jobs, DBOS, Trigger.dev, and Camunda user/service tasks",
        ],
    }
    state["last_batch"] = {
        "batch": BATCH,
        "completed_at": NOW,
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_22"]["primary_report"],
        "source_focus": state["batch_22"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 22 - Durable workflows, schedules, sagas, approvals, and long-running workers"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/durable-workflow-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/durable-workflow-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Durable workflow replay and history semantics are the main safety boundary
  for long-running agent work.
- Human approval and callback waits need timeout, identity, correlation,
  escalation, and token-custody receipts.
- Scheduled jobs and backfills need overlap, missed-run, timezone, lock,
  idempotency, and downstream-capacity evidence.
- Long-running workers need bounded ack, retry, timeout, flow control,
  checkpoint, queue, and failure-log semantics.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No cloud provider, scheduler, workflow engine, Kubernetes cluster, queue,
  worker, browser, container, paid API, secret, or runtime was called.

Next research slice: {NEXT_SLICE}.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 22" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 22

Completed durable workflow, scheduler, saga, human approval, scheduled job, and
long-running process worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/durable-workflow-worker-actions.md
```

New high-fit durable workflow candidates:

- `workflow.temporal_history_replay_determinism_check`
- `workflow.temporal_activity_retry_idempotency_review`
- `workflow.stepfunctions_callback_token_timeout_review`
- `workflow.stepfunctions_retry_catch_compensation_review`
- `workflow.azure_durable_orchestrator_replay_determinism_check`
- `schedule.kubernetes_cronjob_concurrency_deadline_review`
- `runtime.kubernetes_job_backoff_ttl_completion_review`
- `worker.celery_task_ack_timeout_retry_review`
- `workflow.inngest_step_checkpoint_flow_control_review`
- `workflow.camunda_user_service_task_assignment_retry_review`

Next recommended slice:

```text
{NEXT_SLICE}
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
                "batch": BATCH,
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
