#!/usr/bin/env python3
"""Append Batch 21 queue, stream, event bus, CDC, webhook, and event worker actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T20:58:44Z"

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
    ("aws.sqs_overview", "What is Amazon Simple Queue Service?", "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html", "AWS", "Official SQS overview for durable queues, message lifecycle, retention, delivery semantics, and FIFO/standard queue concepts."),
    ("aws.sqs_dead_letter_queues", "Using dead-letter queues in Amazon SQS", "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html", "AWS", "Official SQS DLQ and redrive policy documentation."),
    ("aws.sqs_visibility_timeout", "Amazon SQS visibility timeout", "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html", "AWS", "Official SQS visibility timeout, in-flight message, retry, and failure handling documentation."),
    ("google.pubsub_overview", "What is Pub/Sub?", "https://docs.cloud.google.com/pubsub/docs/overview", "Google Cloud", "Official Pub/Sub overview for asynchronous messaging, event buses, workers, and data integration."),
    ("google.pubsub_subscription_properties", "Subscription properties", "https://docs.cloud.google.com/pubsub/docs/subscription-properties", "Google Cloud", "Official Pub/Sub subscription property documentation."),
    ("google.pubsub_ordering", "Order messages", "https://docs.cloud.google.com/pubsub/docs/ordering", "Google Cloud", "Official Pub/Sub ordering key documentation."),
    ("google.pubsub_dead_letter_topics", "Dead-letter topics", "https://docs.cloud.google.com/pubsub/docs/dead-letter-topics", "Google Cloud", "Official Pub/Sub dead-letter topic documentation."),
    ("aws.eventbridge_overview", "What Is Amazon EventBridge?", "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html", "AWS", "Official EventBridge overview for event buses, pipes, schedules, routing, filtering, transformation, and delivery."),
    ("aws.eventbridge_rules", "Rules in Amazon EventBridge", "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html", "AWS", "Official EventBridge rule documentation."),
    ("aws.eventbridge_patterns", "Creating Amazon EventBridge event patterns", "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html", "AWS", "Official EventBridge event pattern documentation, including infinite loop risk notes."),
    ("aws.kinesis_overview", "What is Amazon Kinesis Data Streams?", "https://docs.aws.amazon.com/streams/latest/dev/introduction.html", "AWS", "Official Kinesis Data Streams overview for records, streams, applications, parallel consumers, and durable streaming."),
    ("aws.sns_overview", "What is Amazon SNS?", "https://docs.aws.amazon.com/sns/latest/dg/welcome.html", "AWS", "Official SNS overview for pub/sub topics, fanout, SQS/Lambda/HTTP endpoints, and application messaging."),
    ("aws.sns_delivery_retries", "Amazon SNS message delivery retries", "https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html", "AWS", "Official SNS delivery retry, backoff, throttling, content type, and DLQ documentation."),
    ("aws.lambda_event_source_mapping", "How Lambda processes records from stream and queue-based event sources", "https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html", "AWS", "Official Lambda event source mapping documentation for queue/stream polling, batching, scaling, and idempotency warning."),
    ("azure.service_bus_overview", "What is Azure Service Bus?", "https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-messaging-overview", "Microsoft", "Official Azure Service Bus overview for queues, topics, sessions, duplicate detection, transactions, and brokered messaging."),
    ("azure.service_bus_dlq", "Overview of Service Bus dead-letter queues", "https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues", "Microsoft", "Official Azure Service Bus dead-letter queue documentation."),
    ("azure.event_grid_overview", "Introduction to Azure Event Grid", "https://learn.microsoft.com/en-us/azure/event-grid/overview", "Microsoft", "Official Azure Event Grid overview for event routing, subscriptions, handlers, and filtering."),
    ("azure.event_hubs_overview", "What is Azure Event Hubs", "https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about", "Microsoft", "Official Azure Event Hubs overview for real-time data streaming, partitions, and event ingestion."),
    ("cloudevents.overview", "CloudEvents", "https://cloudevents.io/", "CNCF", "Official CloudEvents project site for common event data description."),
    ("cloudevents.spec", "CloudEvents Specification", "https://github.com/cloudevents/spec", "CNCF", "Official CloudEvents specification repository."),
    ("rabbitmq.queues", "Queues", "https://www.rabbitmq.com/docs/queues", "RabbitMQ", "Official RabbitMQ queue documentation."),
    ("rabbitmq.dead_letter_exchanges", "Dead Letter Exchanges", "https://www.rabbitmq.com/docs/dlx", "RabbitMQ", "Official RabbitMQ dead-letter exchange documentation."),
    ("nats.jetstream", "JetStream", "https://docs.nats.io/nats-concepts/jetstream", "NATS", "Official NATS JetStream documentation for persistence, replay, retention, replication, and acknowledgments."),
    ("nats.jetstream_consumers", "Consumers", "https://docs.nats.io/nats-concepts/jetstream/consumers", "NATS", "Official NATS JetStream consumer documentation."),
    ("redis.streams", "Redis Streams", "https://redis.io/docs/latest/develop/data-types/streams/", "Redis", "Official Redis Streams data type documentation."),
    ("redis.xreadgroup", "XREADGROUP", "https://redis.io/docs/latest/commands/xreadgroup/", "Redis", "Official Redis consumer group read command documentation."),
    ("debezium.documentation", "Debezium Documentation", "https://debezium.io/documentation/reference/stable/index.html", "Debezium", "Official Debezium documentation overview for CDC services and change event streams."),
    ("debezium.postgresql", "Debezium connector for PostgreSQL", "https://debezium.io/documentation/reference/stable/connectors/postgresql.html", "Debezium", "Official Debezium PostgreSQL connector documentation for snapshots, LSN offsets, replication slots, and streaming changes."),
    ("debezium.outbox_router", "Outbox Event Router", "https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html", "Debezium", "Official Debezium outbox event router documentation."),
    ("github.webhook_validation", "Validating webhook deliveries", "https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries", "GitHub", "Official GitHub webhook HMAC validation documentation."),
    ("github.webhook_handling", "Handling webhook deliveries", "https://docs.github.com/en/webhooks/using-webhooks/handling-webhook-deliveries", "GitHub", "Official GitHub webhook delivery handling documentation."),
    ("stripe.webhooks", "Webhooks", "https://docs.stripe.com/webhooks", "Stripe", "Official Stripe webhook documentation."),
    ("stripe.webhook_signatures", "Resolve webhook signature verification errors", "https://docs.stripe.com/webhooks/signature", "Stripe", "Official Stripe webhook signature documentation."),
    ("keda.scaling_deployments", "Scaling Deployments, StatefulSets and Custom Resources", "https://keda.sh/docs/2.20/concepts/scaling-deployments/", "KEDA", "Official KEDA scaling deployments/statefulsets documentation."),
    ("keda.scaling_jobs", "Scaling Jobs", "https://keda.sh/docs/2.20/concepts/scaling-jobs/", "KEDA", "Official KEDA ScaledJob documentation."),
    ("knative.eventing", "Knative Eventing overview", "https://knative.dev/docs/eventing/", "Knative", "Official Knative Eventing documentation."),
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
SQS = [URLS["aws.sqs_overview"], URLS["aws.sqs_dead_letter_queues"], URLS["aws.sqs_visibility_timeout"]]
PUBSUB = [URLS["google.pubsub_overview"], URLS["google.pubsub_subscription_properties"], URLS["google.pubsub_ordering"], URLS["google.pubsub_dead_letter_topics"]]
EVENTBRIDGE = [URLS["aws.eventbridge_overview"], URLS["aws.eventbridge_rules"], URLS["aws.eventbridge_patterns"]]
SNS = [URLS["aws.sns_overview"], URLS["aws.sns_delivery_retries"]]
AZURE_BUS = [URLS["azure.service_bus_overview"], URLS["azure.service_bus_dlq"]]
AZURE_EVENTS = [URLS["azure.event_grid_overview"], URLS["azure.event_hubs_overview"]]
EVENT_STANDARD = [URLS["cloudevents.overview"], URLS["cloudevents.spec"], URLS["knative.eventing"]]
RABBITMQ = [URLS["rabbitmq.queues"], URLS["rabbitmq.dead_letter_exchanges"]]
NATS = [URLS["nats.jetstream"], URLS["nats.jetstream_consumers"]]
REDIS_STREAMS = [URLS["redis.streams"], URLS["redis.xreadgroup"]]
CDC = [URLS["debezium.documentation"], URLS["debezium.postgresql"], URLS["debezium.outbox_router"], URLS["cloudevents.overview"]]
WEBHOOKS = [URLS["github.webhook_validation"], URLS["github.webhook_handling"], URLS["stripe.webhooks"], URLS["stripe.webhook_signatures"]]
RUNTIME = [URLS["keda.scaling_deployments"], URLS["keda.scaling_jobs"], URLS["aws.lambda_event_source_mapping"]]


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
    dlq: str = "dead_letter_missing_owner_policy_or_topic_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["queue_worker", "cloud_function", "k8s_job"],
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
        "queue.sqs_visibility_timeout_ack_review",
        "SQS Visibility Timeout Ack Review",
        "devops_sre",
        "Review SQS visibility timeout, in-flight limits, processing duration, heartbeat extension, delete/ack behavior, and idempotency evidence.",
        "Agents need SQS ack and timeout receipts before changing consumers or retry behavior.",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["queue_recorded", "visibility_timeout_recorded", "processing_duration_recorded", "ack_mode_recorded", "idempotency_recorded"],
        ["extend_visibility_without_limit", "ignore_duplicate_delivery", "delete_message_before_durable_side_effect"],
        ["queue_hash", "visibility_timeout_seconds", "inflight_count", "ack_mode", "idempotency_key"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        50,
        SQS,
        "compare_visibility_timeout_processing_duration_ack_mode_and_inflight_metrics",
        "route_timeout_duplicate_or_ack_risk_to_queue_review",
        "queue_hash + consumer_hash + policy_version",
    ),
    action(
        "queue.sqs_dlq_redrive_policy_review",
        "SQS DLQ Redrive Policy Review",
        "workflow_orchestration",
        "Review SQS DLQ target, maxReceiveCount, redrive allow policy, retention period, oldest-message age, and replay plan.",
        "Agents need DLQ receipts before replaying or changing retry budgets.",
        ["cloud_function", "queue_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["source_queue_recorded", "dlq_recorded", "max_receive_count_recorded", "retention_recorded", "replay_plan_recorded"],
        ["redrive_without_root_cause", "set_low_max_receive_count_without_review", "shorten_dlq_retention_without_owner"],
        ["source_queue_hash", "dlq_hash", "max_receive_count", "retention_seconds", "oldest_message_age", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        SQS,
        "collect_redrive_policy_dlq_allow_policy_retention_and_replay_plan",
        "route_replay_or_retention_change_to_human_review",
        "source_queue_hash + dlq_hash + redrive_policy_hash",
    ),
    action(
        "queue.sqs_fifo_dedup_group_ordering_review",
        "SQS FIFO Dedup Group Ordering Review",
        "data_validation",
        "Review FIFO message group IDs, deduplication IDs, ordering assumptions, DLQ order risk, throughput mode, and consumer concurrency.",
        "Agents need ordering evidence before claiming FIFO workloads are safely parallelized.",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["fifo_status_recorded", "message_group_strategy_recorded", "dedup_strategy_recorded", "consumer_concurrency_recorded", "order_risk_recorded"],
        ["use_dlq_when_order_must_not_break", "parallelize_same_group_without_review", "omit_deduplication_key"],
        ["queue_hash", "group_strategy_hash", "dedup_strategy_hash", "concurrency", "order_risk"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        SQS,
        "compare_fifo_group_dedup_throughput_concurrency_and_dlq_ordering_risk",
        "route_order_sensitive_workloads_to_queue_review",
        "queue_hash + group_strategy_hash + consumer_hash",
    ),
    action(
        "queue.pubsub_subscription_ack_deadline_review",
        "Pub/Sub Subscription Ack Deadline Review",
        "devops_sre",
        "Review Pub/Sub subscription ack deadline, lease extension, retry policy, delivery type, backlog, and worker processing duration.",
        "Agents need Pub/Sub subscription evidence before changing worker lease or retry behavior.",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["subscription_recorded", "ack_deadline_recorded", "lease_extension_recorded", "retry_policy_recorded", "backlog_recorded"],
        ["ignore_duplicate_delivery", "set_ack_deadline_without_processing_measurement", "drop_messages_without_dlq"],
        ["topic_hash", "subscription_hash", "ack_deadline_seconds", "retry_policy_hash", "backlog_count"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        50,
        PUBSUB,
        "join_subscription_ack_deadline_retry_policy_backlog_and_processing_metrics",
        "route_large_backlog_or_short_deadline_to_queue_review",
        "topic_hash + subscription_hash + policy_version",
    ),
    action(
        "queue.pubsub_dead_letter_retry_policy_review",
        "Pub/Sub Dead Letter Retry Policy Review",
        "workflow_orchestration",
        "Review Pub/Sub dead-letter topic, max delivery attempts, retry policy, push/pull endpoint, IAM, replay, and purge risk.",
        "Agents need dead-letter and replay evidence before moving or purging failed Pub/Sub messages.",
        ["cloud_function", "queue_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["subscription_recorded", "dead_letter_topic_recorded", "max_delivery_attempts_recorded", "retry_policy_recorded", "replay_plan_recorded"],
        ["purge_without_export", "replay_without_idempotency", "change_dead_letter_topic_without_iam_check"],
        ["topic_hash", "subscription_hash", "dlq_topic_hash", "max_delivery_attempts", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        PUBSUB,
        "collect_dead_letter_topic_retry_policy_iam_and_replay_plan",
        "route_replay_purge_or_iam_gap_to_human_review",
        "topic_hash + subscription_hash + dlq_policy_hash",
    ),
    action(
        "queue.azure_service_bus_session_lock_review",
        "Azure Service Bus Session Lock Review",
        "devops_sre",
        "Review Service Bus session use, lock duration, max delivery count, duplicate detection, transactions, and ordered workflow assumptions.",
        "Agents need broker lock/session evidence before changing ordered Azure Service Bus consumers.",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["entity_recorded", "session_status_recorded", "lock_duration_recorded", "duplicate_detection_recorded", "transaction_scope_recorded"],
        ["break_session_order_without_review", "ignore_lock_expiry", "disable_duplicate_detection_without_owner"],
        ["namespace_hash", "entity_hash", "session_enabled", "lock_duration_seconds", "max_delivery_count"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        AZURE_BUS,
        "compare_session_lock_duplicate_detection_transaction_and_delivery_settings",
        "route_order_lock_or_duplicate_detection_changes_to_queue_review",
        "namespace_hash + entity_hash + policy_version",
    ),
    action(
        "queue.azure_service_bus_dlq_reprocess_plan",
        "Azure Service Bus DLQ Reprocess Plan",
        "workflow_orchestration",
        "Plan Service Bus DLQ inspection, reason grouping, max-delivery failures, TTL expiration, transfer DLQ, resubmission, and corrective action.",
        "Agents need reasoned DLQ plans before resubmitting Azure Service Bus messages.",
        ["cloud_function", "queue_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["dlq_path_recorded", "message_count_recorded", "reason_group_recorded", "resubmit_plan_recorded", "operator_decision_recorded"],
        ["resubmit_without_fix", "drop_dlq_messages_without_export", "store_sensitive_payload_unredacted"],
        ["namespace_hash", "entity_hash", "dlq_count", "top_reason_hash", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        AZURE_BUS,
        "group_dlq_messages_by_reason_ttl_transfer_and_resubmit_eligibility",
        "route_reprocess_or_purge_to_human_review",
        "namespace_hash + entity_hash + dlq_snapshot_hash",
    ),
    action(
        "queue.rabbitmq_queue_dlx_policy_review",
        "RabbitMQ Queue DLX Policy Review",
        "security_compliance",
        "Review RabbitMQ queue durability, arguments, TTL, max length, dead-letter exchange, routing key, permissions, and policy ownership.",
        "Agents need RabbitMQ queue policy evidence before changing DLX or retention behavior.",
        ["k8s_job", "queue_worker", "cloud_function", "local_function"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["queue_recorded", "durability_recorded", "dlx_recorded", "ttl_recorded", "policy_owner_recorded"],
        ["delete_queue_without_export", "change_dlx_without_permission_check", "ignore_queue_argument_policy_precedence"],
        ["vhost_hash", "queue_hash", "durable", "dlx_hash", "ttl_ms", "policy_hash"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        48,
        RABBITMQ,
        "collect_queue_arguments_policy_dlx_ttl_length_and_permission_evidence",
        "route_dlx_ttl_or_destructive_queue_changes_to_review",
        "vhost_hash + queue_hash + policy_hash",
    ),
    action(
        "stream.kafka_topic_retention_compaction_review",
        "Kafka Topic Retention Compaction Review",
        "devops_sre",
        "Review Kafka topic partitions, retention, cleanup policy, compaction, min ISR, replication factor, keying, and consumer assumptions.",
        "Agents need topic-retention evidence before changing stream durability or replay windows.",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["topic_recorded", "partition_count_recorded", "retention_recorded", "cleanup_policy_recorded", "replication_recorded"],
        ["shorten_retention_without_consumer_review", "enable_compaction_without_key_analysis", "reduce_replication_without_owner"],
        ["cluster_hash", "topic_hash", "partitions", "retention_ms", "cleanup_policy", "replication_factor"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["keda.scaling_deployments"], URLS["google.pubsub_overview"], URLS["nats.jetstream"]],
        "compare_topic_retention_cleanup_replication_partition_and_keying_assumptions",
        "route_retention_compaction_or_replication_change_to_stream_review",
        "cluster_hash + topic_hash + policy_version",
        notes="Kafka-specific deployments should attach their platform's authoritative topic config source before promotion.",
    ),
    action(
        "stream.kafka_consumer_group_lag_receipt",
        "Kafka Consumer Group Lag Receipt",
        "context_freshness",
        "Record consumer group offsets, lag, partition assignment, rebalance state, paused partitions, and worker scaling evidence.",
        "Agents need lag receipts before scaling or blaming Kafka consumers.",
        ["cron_worker", "k8s_job", "cloud_function", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["consumer_group_recorded", "partition_lag_recorded", "assignment_recorded", "rebalance_state_recorded", "scale_recommendation_recorded"],
        ["scale_without_lag_source", "reset_offsets_without_review", "ignore_rebalance_loop"],
        ["cluster_hash", "topic_hash", "consumer_group_hash", "max_lag", "partition_count", "decision"],
        ["OpenContextHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        49,
        [URLS["keda.scaling_deployments"], URLS["aws.lambda_event_source_mapping"], URLS["google.pubsub_overview"]],
        "collect_consumer_group_offsets_lag_assignment_rebalance_and_worker_metrics",
        "route_offset_reset_or_rebalance_loop_to_stream_review",
        "cluster_hash + consumer_group_hash + snapshot_window",
        notes="Use concrete Kafka broker metrics or managed-service APIs when implementing this candidate.",
    ),
    action(
        "stream.kinesis_shard_capacity_iterator_lag_snapshot",
        "Kinesis Shard Capacity Iterator Lag Snapshot",
        "context_freshness",
        "Snapshot Kinesis stream shards, retention, iterator age, consumer count, enhanced fan-out, throughput mode, and scaling recommendation.",
        "Agents need shard and iterator-lag evidence before changing Kinesis producers, consumers, or capacity mode.",
        ["cloud_function", "cron_worker", "k8s_job", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["stream_recorded", "shard_count_recorded", "iterator_age_recorded", "consumer_count_recorded", "throughput_mode_recorded"],
        ["split_merge_without_consumer_review", "ignore_iterator_age", "claim_real_time_without_lag"],
        ["stream_hash", "shard_count", "iterator_age_ms", "consumer_count", "throughput_mode", "decision"],
        ["OpenContextHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        49,
        [URLS["aws.kinesis_overview"], URLS["aws.lambda_event_source_mapping"]],
        "collect_shard_retention_iterator_age_consumer_and_throughput_mode_receipts",
        "route_capacity_change_or_high_lag_to_stream_review",
        "stream_hash + consumer_hash + snapshot_window",
    ),
    action(
        "stream.azure_event_hubs_partition_checkpoint_review",
        "Azure Event Hubs Partition Checkpoint Review",
        "devops_sre",
        "Review Event Hubs partitions, consumer groups, checkpoint store, retention, lag, throughput units, and ordered processing assumptions.",
        "Agents need partition/checkpoint evidence before scaling or replaying Event Hubs consumers.",
        ["cloud_function", "k8s_job", "cron_worker", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["event_hub_recorded", "partition_count_recorded", "consumer_group_recorded", "checkpoint_status_recorded", "lag_recorded"],
        ["reset_checkpoint_without_review", "change_partition_count_without_plan", "ignore_consumer_group_isolation"],
        ["namespace_hash", "event_hub_hash", "consumer_group_hash", "partition_count", "lag", "decision"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        AZURE_EVENTS,
        "collect_partition_checkpoint_consumer_group_retention_and_lag_evidence",
        "route_checkpoint_reset_or_partition_change_to_stream_review",
        "namespace_hash + event_hub_hash + consumer_group_hash",
    ),
    action(
        "stream.nats_jetstream_retention_ack_review",
        "NATS JetStream Retention Ack Review",
        "devops_sre",
        "Review JetStream stream retention, limits, discard policy, replicas, storage type, consumer ack policy, replay, and redelivery settings.",
        "Agents need JetStream durability and ack evidence before changing streams or consumers.",
        ["k8s_job", "cron_worker", "cloud_function", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["stream_recorded", "retention_policy_recorded", "replicas_recorded", "consumer_ack_policy_recorded", "redelivery_recorded"],
        ["reduce_replicas_without_review", "change_retention_without_consumer_check", "ignore_ack_wait"],
        ["account_hash", "stream_hash", "retention_policy", "replicas", "ack_policy", "ack_wait"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        NATS,
        "collect_stream_limits_retention_replicas_storage_consumer_ack_and_redelivery",
        "route_durability_retention_or_ack_change_to_stream_review",
        "account_hash + stream_hash + consumer_hash",
    ),
    action(
        "stream.redis_stream_consumer_group_pending_review",
        "Redis Stream Consumer Group Pending Review",
        "context_freshness",
        "Review Redis Stream consumer groups, pending entries, idle duration, delivery count, trimming policy, and claim/retry eligibility.",
        "Agents need pending-entry receipts before claiming or retrying Redis Stream work.",
        ["cron_worker", "k8s_job", "cloud_function", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["stream_recorded", "group_recorded", "pending_count_recorded", "idle_time_recorded", "delivery_count_recorded"],
        ["claim_without_idempotency", "trim_stream_without_checkpoint_review", "ignore_poison_message"],
        ["stream_hash", "group_hash", "pending_count", "max_idle_ms", "max_delivery_count", "decision"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        REDIS_STREAMS,
        "collect_consumer_group_pending_idle_delivery_and_trim_policy_evidence",
        "route_claim_trim_or_poison_message_to_stream_review",
        "stream_hash + group_hash + snapshot_window",
    ),
    action(
        "event.eventbridge_rule_pattern_target_review",
        "EventBridge Rule Pattern Target Review",
        "data_validation",
        "Review EventBridge event patterns, buses, targets, input transformation, permissions, DLQ/retry settings, and managed-rule ownership.",
        "Agents need rule/target receipts before routing events to production targets.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["bus_recorded", "rule_recorded", "pattern_recorded", "target_count_recorded", "permission_recorded"],
        ["route_sensitive_events_without_filter", "delete_managed_rule_without_owner", "ignore_target_permissions"],
        ["event_bus_hash", "rule_hash", "pattern_hash", "target_count", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenHardeningHub"],
        50,
        EVENTBRIDGE,
        "parse_event_pattern_targets_transform_permissions_retry_and_dlq_settings",
        "route_sensitive_target_or_managed_rule_change_to_review",
        "event_bus_hash + rule_hash + pattern_hash",
    ),
    action(
        "event.eventbridge_loop_risk_guard",
        "EventBridge Loop Risk Guard",
        "security_compliance",
        "Check EventBridge rules and targets for recursive event loops, broad patterns, mutation feedback, throttling, retry, and cost risk.",
        "Agents need loop-risk evidence before creating broad remediation or synchronization rules.",
        ["cloud_function", "local_function", "k8s_job", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["rule_recorded", "target_recorded", "mutation_path_recorded", "loop_risk_recorded", "cost_guard_recorded"],
        ["create_recursive_rule_without_guard", "use_broad_pattern_without_budget", "ignore_throttling_or_cost_risk"],
        ["event_bus_hash", "rule_hash", "target_hash", "loop_risk", "budget_guard", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        EVENTBRIDGE,
        "detect_pattern_target_feedback_paths_broad_filters_and_mutation_loops",
        "route_recursive_or_broad_patterns_to_human_review",
        "event_bus_hash + rule_hash + target_hash + policy_version",
    ),
    action(
        "event.sns_subscription_delivery_policy_review",
        "SNS Subscription Delivery Policy Review",
        "notification_alerting",
        "Review SNS topic subscriptions, endpoint protocols, retry/backoff delivery policy, throttle policy, content type, DLQ, and fanout privacy.",
        "Agents need SNS delivery evidence before changing webhook fanout or retry behavior.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["topic_recorded", "subscription_recorded", "endpoint_protocol_recorded", "retry_policy_recorded", "dlq_recorded"],
        ["fanout_production_data_to_test_without_review", "omit_dlq_for_critical_endpoint", "overwhelm_http_endpoint_without_throttle"],
        ["topic_hash", "subscription_hash", "protocol", "retry_attempts", "max_receives_per_second", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        SNS,
        "collect_subscription_endpoint_retry_backoff_throttle_dlq_and_privacy_scope",
        "route_sensitive_fanout_or_http_retry_change_to_review",
        "topic_hash + subscription_hash + delivery_policy_hash",
    ),
    action(
        "event.azure_event_grid_subscription_filter_review",
        "Azure Event Grid Subscription Filter Review",
        "data_validation",
        "Review Event Grid subscriptions, event schema, filters, handlers, delivery retry, dead-letter destination, and endpoint validation.",
        "Agents need event subscription receipts before routing cloud or SaaS events to handlers.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["topic_recorded", "subscription_recorded", "filter_recorded", "handler_recorded", "dead_letter_destination_recorded"],
        ["route_sensitive_events_without_filter", "omit_dead_letter_destination", "ignore_endpoint_validation"],
        ["topic_hash", "subscription_hash", "filter_hash", "handler_hash", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenHardeningHub"],
        48,
        AZURE_EVENTS + EVENT_STANDARD,
        "collect_subscription_schema_filters_handler_delivery_and_dlq_destination",
        "route_sensitive_or_unfiltered_subscription_to_review",
        "topic_hash + subscription_hash + filter_hash",
    ),
    action(
        "event.cloudevents_envelope_conformance_check",
        "CloudEvents Envelope Conformance Check",
        "data_validation",
        "Validate CloudEvents required attributes, id/source/type/specversion, content type, extensions, schema reference, and transport binding.",
        "Agents need portable event envelope validation before normalizing events across providers.",
        ["local_function", "cloud_function", "k8s_job", "queue_worker"],
        ["MCP tool", "HTTP API", "CLI", "event trigger"],
        ["specversion_recorded", "id_recorded", "source_recorded", "type_recorded", "validation_result_recorded"],
        ["drop_event_identity", "rewrite_source_without_receipt", "accept_invalid_event_envelope"],
        ["event_id_hash", "source_hash", "type", "specversion", "validation_status", "schema_hash"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenContextHub", "OpenHarnessHub"],
        50,
        EVENT_STANDARD,
        "validate_cloudevents_required_attributes_extensions_schema_and_binding",
        "route_invalid_or_unknown_schema_events_to_quarantine",
        "event_id_hash + source_hash + specversion + schema_hash",
    ),
    action(
        "webhook.signature_replay_window_validation",
        "Webhook Signature Replay Window Validation",
        "security_compliance",
        "Validate webhook signatures, raw body preservation, timestamp tolerance, replay window, delivery ID, deduplication key, and secret version.",
        "Agents need webhook authenticity and replay receipts before processing external actions.",
        ["cloud_function", "edge_function", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "event trigger", "CLI"],
        ["signature_recorded", "raw_body_hash_recorded", "timestamp_recorded", "delivery_id_recorded", "dedup_key_recorded"],
        ["process_without_signature", "log_secret_or_raw_sensitive_payload", "accept_replay_outside_window"],
        ["provider", "delivery_id_hash", "signature_status", "timestamp_delta_seconds", "dedup_status"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenEndpointHub"],
        50,
        WEBHOOKS,
        "verify_signature_against_raw_body_timestamp_delivery_id_and_secret_version",
        "route_failed_signature_or_replay_to_quarantine",
        "provider + delivery_id_hash + body_hash + secret_version_hash",
    ),
    action(
        "webhook.delivery_retry_dlq_receipt",
        "Webhook Delivery Retry DLQ Receipt",
        "workflow_orchestration",
        "Record webhook delivery status, provider retry policy, response code, processing latency, fast-ack status, DLQ handoff, and redelivery outcome.",
        "Agents need delivery receipts before retrying, redelivering, or declaring webhook processing complete.",
        ["cloud_function", "queue_worker", "k8s_job", "durable_workflow"],
        ["HTTP API", "MCP tool", "event trigger", "dashboard action"],
        ["delivery_id_recorded", "response_status_recorded", "latency_recorded", "retry_status_recorded", "dlq_status_recorded"],
        ["block_provider_timeout", "redeliver_without_idempotency", "drop_failed_delivery_without_receipt"],
        ["provider", "delivery_id_hash", "response_status", "latency_ms", "retry_count", "dlq_status"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        WEBHOOKS + SNS,
        "record_delivery_response_retry_latency_dlq_and_redelivery_receipts",
        "route_repeated_failure_or_redelivery_to_operator_review",
        "provider + delivery_id_hash + attempt_number",
    ),
    action(
        "cdc.debezium_connector_lsn_lag_snapshot",
        "Debezium Connector LSN Lag Snapshot",
        "context_freshness",
        "Snapshot Debezium connector status, snapshot mode, replication slot, publication, LSN offset, WAL lag, topic routing, and failure state.",
        "Agents need CDC offset and lag evidence before restarting, resnapshotting, or changing connector scope.",
        ["k8s_job", "cron_worker", "cloud_function", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["connector_recorded", "snapshot_mode_recorded", "slot_recorded", "lsn_recorded", "lag_recorded"],
        ["drop_replication_slot_without_review", "resnapshot_without_scope", "ignore_wal_disk_growth"],
        ["connector_hash", "slot_hash", "snapshot_mode", "lsn_hash", "lag_bytes", "decision"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        50,
        CDC,
        "collect_connector_status_snapshot_slot_publication_lsn_lag_and_topic_routes",
        "route_resnapshot_slot_drop_or_high_wal_lag_to_cdc_review",
        "connector_hash + slot_hash + snapshot_window",
    ),
    action(
        "cdc.outbox_event_router_contract_review",
        "Outbox Event Router Contract Review",
        "data_validation",
        "Review outbox table schema, aggregate ID/type, event type, payload, route-by-field, CloudEvents mapping, ordering, and publish guarantee.",
        "Agents need outbox contract receipts before treating database commits as emitted domain events.",
        ["local_function", "k8s_job", "cloud_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["outbox_table_recorded", "event_type_recorded", "aggregate_id_recorded", "routing_field_recorded", "cloudevents_mapping_recorded"],
        ["publish_without_transactional_outbox", "drop_ordering_key", "change_event_contract_without_consumers"],
        ["database_hash", "outbox_table_hash", "event_type_hash", "route_field_hash", "schema_hash", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenContextHub"],
        50,
        CDC + EVENT_STANDARD,
        "validate_outbox_schema_routing_contract_cloudevents_mapping_and_consumer_impact",
        "route_contract_change_or_missing_order_key_to_architecture_review",
        "database_hash + outbox_table_hash + schema_hash",
    ),
    action(
        "runtime.keda_event_source_scaling_policy_check",
        "KEDA Event Source Scaling Policy Check",
        "devops_sre",
        "Check KEDA ScaledObject/ScaledJob triggers, polling interval, activation/scaling thresholds, fallback, paused annotations, and HPA behavior.",
        "Agents need autoscaling policy receipts before changing event-driven Kubernetes worker scale behavior.",
        ["k8s_job", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "CLI", "dashboard action"],
        ["scaled_object_recorded", "trigger_recorded", "threshold_recorded", "fallback_recorded", "pause_status_recorded"],
        ["scale_to_zero_without_cold_start_review", "ignore_poison_queue", "change_threshold_without_backlog_history"],
        ["cluster", "namespace", "scale_target_hash", "trigger_count", "threshold_hash", "fallback_status"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        RUNTIME,
        "parse_scaledobject_scaledjob_triggers_thresholds_fallback_annotations_and_hpa_status",
        "route_scale_to_zero_or_threshold_change_to_runtime_review",
        "cluster + namespace + scale_target_hash + policy_version",
    ),
    action(
        "runtime.lambda_event_source_mapping_batch_review",
        "Lambda Event Source Mapping Batch Review",
        "devops_sre",
        "Review Lambda event source mappings for queue/stream source, batch size, batching window, concurrency, retry, partial failure, and idempotency.",
        "Agents need event source mapping receipts before changing serverless queue or stream consumers.",
        ["cloud_function", "local_function", "cron_worker", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["mapping_recorded", "source_recorded", "batch_size_recorded", "concurrency_recorded", "idempotency_recorded"],
        ["increase_batch_without_failure_mode_review", "ignore_duplicate_processing", "disable_retry_without_dlq"],
        ["function_hash", "source_hash", "batch_size", "batching_window", "concurrency", "decision"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["aws.lambda_event_source_mapping"], URLS["aws.sqs_overview"], URLS["aws.kinesis_overview"]],
        "collect_event_source_mapping_batch_concurrency_retry_partial_failure_and_idempotency_evidence",
        "route_batch_concurrency_or_failure_mode_change_to_runtime_review",
        "function_hash + source_hash + mapping_hash",
    ),
]


QUARANTINE = [
    {
        "item": "queue or stream consumer change that adjusts visibility, ack deadline, lock duration, batch size, offset, or retry behavior without idempotency, DLQ, lag, and owner evidence",
        "url": "https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html",
        "reason": "Consumer changes can create duplicate side effects, poison-message loops, delayed recovery, or data loss when acknowledgement and retry semantics are not explicit.",
        "risk": "unsafe",
        "safe_alternative": "Use queue visibility/ack reviews, subscription retry/DLQ reviews, lag receipts, and event source mapping batch reviews.",
    },
    {
        "item": "event bus rule or event pattern that routes broad events or creates recursive remediation loops without pattern tests, target permissions, cost guard, and owner review",
        "url": "https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html",
        "reason": "Broad event patterns and feedback targets can trigger infinite loops, throttling, unexpected charges, and repeated mutations.",
        "risk": "destructive",
        "safe_alternative": "Use EventBridge rule pattern target reviews and loop risk guards.",
    },
    {
        "item": "webhook endpoint that processes external events without signature validation, raw body preservation, replay window, delivery deduplication, fast acknowledgement, and DLQ handoff",
        "url": "https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries",
        "reason": "Unauthenticated or replayable webhooks can trigger unauthorized actions and duplicate side effects.",
        "risk": "privacy",
        "safe_alternative": "Use webhook signature replay validation and delivery retry DLQ receipts.",
    },
    {
        "item": "CDC connector or outbox change that drops slots, changes snapshot mode, changes publications, rewrites event contracts, or resnapshots data without lag, schema, routing, and consumer evidence",
        "url": "https://debezium.io/documentation/reference/stable/connectors/postgresql.html",
        "reason": "CDC and outbox changes can miss database changes, bloat WAL, break consumers, or publish incompatible domain events.",
        "risk": "destructive",
        "safe_alternative": "Use Debezium LSN lag snapshots and outbox event router contract reviews.",
    },
    {
        "item": "event-driven autoscaling change that scales to zero, raises concurrency, or changes thresholds without backlog history, cold-start impact, poison-message risk, fallback, and worker capacity evidence",
        "url": "https://keda.sh/docs/2.20/concepts/scaling-deployments/",
        "reason": "Autoscaling changes can amplify failures, starve workers, overload downstream systems, or trap work behind cold starts.",
        "risk": "unsafe",
        "safe_alternative": "Use KEDA event source scaling policy checks and Lambda event source mapping batch reviews.",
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
    marker = "## Batch 21 - Queues, streams, event buses, CDC, webhooks, and event-driven runtime sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for message queues, pub/sub systems, event buses, stream processors, CDC connectors, webhook verification, KEDA scaling, Knative Eventing, and Lambda event source mappings.\n\n"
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
        "SQS visibility timeout ack review",
        "SQS DLQ redrive policy review",
        "SQS FIFO dedup group ordering review",
        "Pub/Sub subscription ack deadline review",
        "Pub/Sub dead letter retry policy review",
        "Azure Service Bus session lock review",
        "Azure Service Bus DLQ reprocess plan",
        "RabbitMQ queue DLX policy review",
        "Kafka topic retention compaction review",
        "Kafka consumer group lag receipt",
        "Kinesis shard capacity iterator lag snapshot",
        "Azure Event Hubs partition checkpoint review",
        "NATS JetStream retention ack review",
        "Redis Stream consumer group pending review",
        "EventBridge rule pattern target review",
        "EventBridge loop risk guard",
        "SNS subscription delivery policy review",
        "Azure Event Grid subscription filter review",
        "CloudEvents envelope conformance check",
        "webhook signature replay window validation",
        "webhook delivery retry DLQ receipt",
        "Debezium connector LSN lag snapshot",
        "outbox event router contract review",
        "KEDA event source scaling policy check",
        "Lambda event source mapping batch review",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "queue ack retry DLQ review workflow",
            "stream lag and retention review workflow",
            "event bus route and loop guard workflow",
            "webhook verification and redelivery workflow",
            "CDC connector lag and outbox contract workflow",
            "event-driven autoscaling policy workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "webhook signature validation endpoint",
            "event bus rule review endpoint",
            "queue DLQ redrive plan endpoint",
            "Pub/Sub subscription policy endpoint",
            "Lambda event source mapping review endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "KEDA ScaledObject event source review job",
            "Kafka consumer lag snapshot job",
            "Redis Stream pending-entry review job",
            "NATS JetStream retention ack review job",
            "Debezium connector lag snapshot job",
        ],
    )
    write_json(
        ROOT / "catalog" / "event-driven-worker-patterns.json",
        {
            "schema": "common-capability-actions.event_driven_worker_patterns.v1",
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
    (ROOT / "reports" / "event-driven-worker-actions.md").write_text(
        f"""# Queues, Streams, Event Buses, CDC, Webhooks, And Event-Driven Worker Actions

Batch completed: `{NOW}`

This slice catalogs queue visibility/ack/DLQ reviews, Pub/Sub retry and
dead-letter checks, Azure Service Bus sessions and DLQ plans, RabbitMQ DLX
policy reviews, stream retention and lag receipts, EventBridge/SNS/Event Grid
subscription review, CloudEvents conformance, webhook signature/replay
validation, Debezium CDC lag and outbox contracts, KEDA event-source scaling,
and Lambda event source mapping batch reviews.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Event-driven systems need receipts for acknowledgement, retry, DLQ, replay,
  ordering, idempotency, lag, and delivery semantics before agents modify
  workers or routes.
- Webhook endpoints should verify signatures against the raw body, enforce
  replay windows, deduplicate delivery IDs, fast-ack, and move slow work to a
  queue or DLQ.
- Event bus rules need precise pattern tests and loop guards because broad
  remediation targets can cause recursive mutations and cost spikes.
- CDC and outbox tasks need connector offset, WAL/LSN lag, snapshot mode,
  route, schema, CloudEvents, and consumer-impact evidence.
- KEDA and Lambda event-source scaling should be gated by backlog history,
  cold-start behavior, batch size, concurrency, poison-message handling,
  fallback policy, and downstream capacity.

## Honest Gaps

- No cloud provider, queue, stream, broker, event bus, webhook endpoint, CDC
  connector, Kubernetes cluster, Lambda function, paid API, browser, container,
  or runtime was called.
- No queue, topic, subscription, event rule, consumer group, offset, webhook,
  CDC connector, KEDA object, or event source mapping was created, changed,
  replayed, redriven, purged, or deleted.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific event-driven system is configured
  correctly or processing messages safely.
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

Current status: twenty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 21 added message queue, stream, event bus, pub/sub, CDC, webhook, and
event-driven runtime worker actions. The highest-fit additions include SQS
visibility/DLQ reviews, EventBridge route and loop guards, CloudEvents
conformance checks, webhook signature replay validation, Debezium LSN lag
snapshots, outbox event router contract reviews, KEDA scaling policy checks,
and Pub/Sub/EventBridge delivery policy reviews.

Strategic finding:

Teleon should treat event-driven automation as a semantics problem, not just a
trigger problem. Every recurring queue, stream, webhook, CDC, and event-bus
action needs typed evidence for delivery semantics, duplicate handling,
ordering, retry, DLQ, replay, lag, schema, auth, and scaling behavior before
agents are allowed to mutate routes, consumers, offsets, or autoscaling.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, queues, streams, brokers, event buses, webhooks, CDC
connectors, Kubernetes clusters, Lambda functions, or untrusted code were used
by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "message queues, streams, event buses, pub/sub, CDC, webhooks, and event-driven worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 21
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "workflow engines, durable orchestration, sagas, human approvals, scheduled jobs, and long-running process worker actions"
    state["batch_21"] = {
        "slice": state["current_slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/event-driven-worker-actions.md",
        "source_focus": [
            "SQS, Pub/Sub, Service Bus, RabbitMQ, SNS, EventBridge, Event Grid, Event Hubs, Kinesis, NATS JetStream, Redis Streams",
            "CloudEvents, Knative Eventing, Debezium CDC, GitHub and Stripe webhooks",
            "KEDA ScaledObject/ScaledJob and AWS Lambda event source mappings",
        ],
    }
    state["last_batch"] = {
        "batch": 21,
        "completed_at": NOW,
        "slice": state["batch_21"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_21"]["primary_report"],
        "source_focus": state["batch_21"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 21 - Queues, streams, event buses, CDC, webhooks, and event-driven worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: message queues, streams, event buses, pub/sub, CDC, webhooks,
and event-driven worker actions.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/event-driven-worker-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/event-driven-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Queue and stream workers need ack, retry, DLQ, replay, ordering, lag, and
  idempotency receipts before runtime or routing changes.
- Event bus rules need precise filters, target permissions, and loop guards.
- Webhooks need signature validation, replay windows, delivery deduplication,
  fast acknowledgements, and DLQ handoff.
- CDC connectors and outbox routers need offset, snapshot, WAL lag, schema,
  route, CloudEvents, and consumer impact evidence.
- Event-driven autoscaling needs backlog history, fallback, poison-message
  risk, cold-start behavior, batch size, and downstream capacity receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No cloud provider, queue, stream, broker, event bus, webhook endpoint, CDC
  connector, Kubernetes cluster, Lambda function, paid API, browser, container,
  or runtime was called.

Next research slice: workflow engines, durable orchestration, sagas, human
approvals, scheduled jobs, and long-running process worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 21" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 21

Completed message queues, streams, event buses, pub/sub, CDC, webhooks, and
event-driven worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/event-driven-worker-actions.md
```

New high-fit event-driven candidates:

- `queue.sqs_visibility_timeout_ack_review`
- `queue.sqs_dlq_redrive_policy_review`
- `queue.pubsub_subscription_ack_deadline_review`
- `event.eventbridge_rule_pattern_target_review`
- `event.eventbridge_loop_risk_guard`
- `event.cloudevents_envelope_conformance_check`
- `webhook.signature_replay_window_validation`
- `cdc.debezium_connector_lsn_lag_snapshot`
- `cdc.outbox_event_router_contract_review`
- `runtime.keda_event_source_scaling_policy_check`

Next recommended slice:

```text
workflow engines, durable orchestration, sagas, human approvals, scheduled
jobs, and long-running process worker actions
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
                "batch": 21,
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
