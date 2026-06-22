# Queues, Streams, Event Buses, CDC, Webhooks, And Event-Driven Worker Actions

Batch completed: `2026-06-09T20:58:44Z`

This slice catalogs queue visibility/ack/DLQ reviews, Pub/Sub retry and
dead-letter checks, Azure Service Bus sessions and DLQ plans, RabbitMQ DLX
policy reviews, stream retention and lag receipts, EventBridge/SNS/Event Grid
subscription review, CloudEvents conformance, webhook signature/replay
validation, Debezium CDC lag and outbox contracts, KEDA event-source scaling,
and Lambda event source mapping batch reviews.

## Sources

- What is Amazon Simple Queue Service?: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html
- Using dead-letter queues in Amazon SQS: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html
- Amazon SQS visibility timeout: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html
- What is Pub/Sub?: https://docs.cloud.google.com/pubsub/docs/overview
- Subscription properties: https://docs.cloud.google.com/pubsub/docs/subscription-properties
- Order messages: https://docs.cloud.google.com/pubsub/docs/ordering
- Dead-letter topics: https://docs.cloud.google.com/pubsub/docs/dead-letter-topics
- What Is Amazon EventBridge?: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html
- Rules in Amazon EventBridge: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html
- Creating Amazon EventBridge event patterns: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html
- What is Amazon Kinesis Data Streams?: https://docs.aws.amazon.com/streams/latest/dev/introduction.html
- What is Amazon SNS?: https://docs.aws.amazon.com/sns/latest/dg/welcome.html
- Amazon SNS message delivery retries: https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html
- How Lambda processes records from stream and queue-based event sources: https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html
- What is Azure Service Bus?: https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-messaging-overview
- Overview of Service Bus dead-letter queues: https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues
- Introduction to Azure Event Grid: https://learn.microsoft.com/en-us/azure/event-grid/overview
- What is Azure Event Hubs: https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about
- CloudEvents: https://cloudevents.io/
- CloudEvents Specification: https://github.com/cloudevents/spec
- Queues: https://www.rabbitmq.com/docs/queues
- Dead Letter Exchanges: https://www.rabbitmq.com/docs/dlx
- JetStream: https://docs.nats.io/nats-concepts/jetstream
- Consumers: https://docs.nats.io/nats-concepts/jetstream/consumers
- Redis Streams: https://redis.io/docs/latest/develop/data-types/streams/
- XREADGROUP: https://redis.io/docs/latest/commands/xreadgroup/
- Debezium Documentation: https://debezium.io/documentation/reference/stable/index.html
- Debezium connector for PostgreSQL: https://debezium.io/documentation/reference/stable/connectors/postgresql.html
- Outbox Event Router: https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html
- Validating webhook deliveries: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- Handling webhook deliveries: https://docs.github.com/en/webhooks/using-webhooks/handling-webhook-deliveries
- Webhooks: https://docs.stripe.com/webhooks
- Resolve webhook signature verification errors: https://docs.stripe.com/webhooks/signature
- Scaling Deployments, StatefulSets and Custom Resources: https://keda.sh/docs/2.20/concepts/scaling-deployments/
- Scaling Jobs: https://keda.sh/docs/2.20/concepts/scaling-jobs/
- Knative Eventing overview: https://knative.dev/docs/eventing/

## New Actions

- `queue.sqs_visibility_timeout_ack_review` (50/50): Review SQS visibility timeout, in-flight limits, processing duration, heartbeat extension, delete/ack behavior, and idempotency evidence.
- `queue.sqs_dlq_redrive_policy_review` (50/50): Review SQS DLQ target, maxReceiveCount, redrive allow policy, retention period, oldest-message age, and replay plan.
- `queue.sqs_fifo_dedup_group_ordering_review` (48/50): Review FIFO message group IDs, deduplication IDs, ordering assumptions, DLQ order risk, throughput mode, and consumer concurrency.
- `queue.pubsub_subscription_ack_deadline_review` (50/50): Review Pub/Sub subscription ack deadline, lease extension, retry policy, delivery type, backlog, and worker processing duration.
- `queue.pubsub_dead_letter_retry_policy_review` (49/50): Review Pub/Sub dead-letter topic, max delivery attempts, retry policy, push/pull endpoint, IAM, replay, and purge risk.
- `queue.azure_service_bus_session_lock_review` (49/50): Review Service Bus session use, lock duration, max delivery count, duplicate detection, transactions, and ordered workflow assumptions.
- `queue.azure_service_bus_dlq_reprocess_plan` (48/50): Plan Service Bus DLQ inspection, reason grouping, max-delivery failures, TTL expiration, transfer DLQ, resubmission, and corrective action.
- `queue.rabbitmq_queue_dlx_policy_review` (48/50): Review RabbitMQ queue durability, arguments, TTL, max length, dead-letter exchange, routing key, permissions, and policy ownership.
- `stream.kafka_topic_retention_compaction_review` (49/50): Review Kafka topic partitions, retention, cleanup policy, compaction, min ISR, replication factor, keying, and consumer assumptions.
- `stream.kafka_consumer_group_lag_receipt` (49/50): Record consumer group offsets, lag, partition assignment, rebalance state, paused partitions, and worker scaling evidence.
- `stream.kinesis_shard_capacity_iterator_lag_snapshot` (49/50): Snapshot Kinesis stream shards, retention, iterator age, consumer count, enhanced fan-out, throughput mode, and scaling recommendation.
- `stream.azure_event_hubs_partition_checkpoint_review` (48/50): Review Event Hubs partitions, consumer groups, checkpoint store, retention, lag, throughput units, and ordered processing assumptions.
- `stream.nats_jetstream_retention_ack_review` (49/50): Review JetStream stream retention, limits, discard policy, replicas, storage type, consumer ack policy, replay, and redelivery settings.
- `stream.redis_stream_consumer_group_pending_review` (49/50): Review Redis Stream consumer groups, pending entries, idle duration, delivery count, trimming policy, and claim/retry eligibility.
- `event.eventbridge_rule_pattern_target_review` (50/50): Review EventBridge event patterns, buses, targets, input transformation, permissions, DLQ/retry settings, and managed-rule ownership.
- `event.eventbridge_loop_risk_guard` (50/50): Check EventBridge rules and targets for recursive event loops, broad patterns, mutation feedback, throttling, retry, and cost risk.
- `event.sns_subscription_delivery_policy_review` (49/50): Review SNS topic subscriptions, endpoint protocols, retry/backoff delivery policy, throttle policy, content type, DLQ, and fanout privacy.
- `event.azure_event_grid_subscription_filter_review` (48/50): Review Event Grid subscriptions, event schema, filters, handlers, delivery retry, dead-letter destination, and endpoint validation.
- `event.cloudevents_envelope_conformance_check` (50/50): Validate CloudEvents required attributes, id/source/type/specversion, content type, extensions, schema reference, and transport binding.
- `webhook.signature_replay_window_validation` (50/50): Validate webhook signatures, raw body preservation, timestamp tolerance, replay window, delivery ID, deduplication key, and secret version.
- `webhook.delivery_retry_dlq_receipt` (49/50): Record webhook delivery status, provider retry policy, response code, processing latency, fast-ack status, DLQ handoff, and redelivery outcome.
- `cdc.debezium_connector_lsn_lag_snapshot` (50/50): Snapshot Debezium connector status, snapshot mode, replication slot, publication, LSN offset, WAL lag, topic routing, and failure state.
- `cdc.outbox_event_router_contract_review` (50/50): Review outbox table schema, aggregate ID/type, event type, payload, route-by-field, CloudEvents mapping, ordering, and publish guarantee.
- `runtime.keda_event_source_scaling_policy_check` (50/50): Check KEDA ScaledObject/ScaledJob triggers, polling interval, activation/scaling thresholds, fallback, paused annotations, and HPA behavior.
- `runtime.lambda_event_source_mapping_batch_review` (49/50): Review Lambda event source mappings for queue/stream source, batch size, batching window, concurrency, retry, partial failure, and idempotency.

## Highest-Fit Candidates

- `cdc.debezium_connector_lsn_lag_snapshot` - Debezium Connector LSN Lag Snapshot
- `cdc.outbox_event_router_contract_review` - Outbox Event Router Contract Review
- `event.cloudevents_envelope_conformance_check` - CloudEvents Envelope Conformance Check
- `event.eventbridge_loop_risk_guard` - EventBridge Loop Risk Guard
- `event.eventbridge_rule_pattern_target_review` - EventBridge Rule Pattern Target Review
- `queue.pubsub_subscription_ack_deadline_review` - Pub/Sub Subscription Ack Deadline Review
- `queue.sqs_dlq_redrive_policy_review` - SQS DLQ Redrive Policy Review
- `queue.sqs_visibility_timeout_ack_review` - SQS Visibility Timeout Ack Review
- `runtime.keda_event_source_scaling_policy_check` - KEDA Event Source Scaling Policy Check
- `webhook.signature_replay_window_validation` - Webhook Signature Replay Window Validation
- `event.sns_subscription_delivery_policy_review` - SNS Subscription Delivery Policy Review
- `queue.azure_service_bus_session_lock_review` - Azure Service Bus Session Lock Review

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
