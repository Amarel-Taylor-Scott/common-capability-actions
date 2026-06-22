# Data Integration Connectors, ETL/ELT Pipelines, Reverse ETL, CDC, Sync Reliability, And Data Quality Worker Actions

Batch completed: `2026-06-10T01:57:51Z`

This slice adds connector manifests, source stream selection, incremental
cursor state, full-refresh/backfill plans, sync mode policy, tap-target
contracts, secret/config review, schema drift detection, CDC snapshot and log
positions, Kafka Connect configs, CDC lag, reverse ETL, merge keys, SCD2
snapshots, dbt freshness/tests, Great Expectations/Soda validation,
OpenMetadata quality incidents, OpenLineage/DataHub/OpenMetadata metadata
ingestion, asset freshness, pipeline retry/backfill, NiFi provenance, DLQ
replay, and PII field mapping policy actions.

## Sources

- Airbyte Connector Development: https://docs.airbyte.com/platform/connector-development/
- Airbyte Sync Modes: https://docs.airbyte.com/platform/operator-guides/connection-sync-modes
- Airbyte Refreshes and Clear: https://docs.airbyte.com/platform/operator-guides/clear
- dlt Incremental Loading: https://dlthub.com/docs/general-usage/incremental-loading
- dlt Destinations: https://dlthub.com/docs/dlt-ecosystem/destinations/
- Meltano EL: https://docs.meltano.com/concepts/el
- Singer Specification: https://hub.meltano.com/singer/spec
- n8n Error Handling: https://docs.n8n.io/flow-logic/error-handling/
- Zapier Platform Build: https://docs.zapier.com/platform/build
- dbt Sources: https://docs.getdbt.com/docs/build/sources
- dbt Snapshots: https://docs.getdbt.com/docs/build/snapshots
- dbt Data Tests: https://docs.getdbt.com/docs/build/data-tests
- Dagster Assets: https://docs.dagster.io/concepts/assets/software-defined-assets
- Dagster Partitions: https://docs.dagster.io/concepts/partitions-schedules-sensors/partitioning-assets
- Prefect Flows: https://docs.prefect.io/v3/concepts/flows
- Airflow Datasets: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/datasets.html
- Debezium Tutorial: https://debezium.io/documentation/reference/stable/tutorial.html
- Kafka Connect: https://kafka.apache.org/documentation/#connect
- Apache NiFi User Guide: https://nifi.apache.org/documentation/nifi-latest/html/user-guide.html
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- DataHub Metadata Ingestion: https://docs.datahub.com/docs/metadata-ingestion/
- OpenMetadata Ingestion Framework: https://docs.open-metadata.org/latest/connectors/ingestion/workflows
- OpenMetadata Data Quality: https://docs.open-metadata.org/latest/how-to-guides/data-quality-observability/quality
- Great Expectations Core: https://docs.greatexpectations.io/docs/core/introduction/try_gx/
- Hightouch Syncs: https://hightouch.com/docs/syncs/overview
- Census Syncs: https://docs.getcensus.com/basics/core-concepts/syncs
- Soda Checks: https://docs.soda.io/soda-cl/overview.html

## New Actions

- `data.connector_catalog_manifest_packet` (50/50): Snapshot connector capabilities by source/destination type, streams, auth modes, supported sync modes, state support, schema discovery, rate limits, and owner.
- `data.source_stream_schema_selection_packet` (49/50): Select source streams with discovered schemas, selected fields, primary keys, cursor fields, data types, sampling evidence, and excluded sensitive columns.
- `data.incremental_cursor_state_packet` (50/50): Track incremental cursor state with cursor field, initial value, last value, lag window, state message/bookmark, dedupe policy, and replay boundary.
- `data.full_refresh_backfill_plan_packet` (49/50): Plan full refreshes and backfills with scope, partition/time window, destination behavior, expected volume, dependency impact, rollback, and approval.
- `data.sync_mode_policy_packet` (48/50): Choose sync/write disposition by stream, primary key, cursor, append/update/replace behavior, dedupe policy, destination table, and downstream consumer impact.
- `data.tap_target_contract_packet` (48/50): Validate Singer-style tap/target contracts with schema, record, state messages, catalog, bookmarks, stream maps, target load mode, and run receipt.
- `data.pipeline_secret_config_packet` (49/50): Review pipeline secrets and configs by source/destination credential, scopes, environment, redaction, rotation, connector parameters, and run-time exposure.
- `data.schema_drift_detection_packet` (50/50): Detect schema drift with field additions/removals/type changes, nullable changes, contract tests, downstream impact, owner, allowed evolution, and migration decision.
- `data.cdc_snapshot_log_position_packet` (50/50): Record CDC snapshots and log positions with connector, source database, snapshot status, offset/log sequence, topic mapping, table selection, and consistency boundary.
- `data.kafka_connect_connector_config_packet` (49/50): Validate Kafka Connect connector configs by class, tasks, topics, transforms, converters, offsets, error tolerance, DLQ config, credentials, and worker mode.
- `data.cdc_topic_offset_lag_packet` (48/50): Measure CDC stream health with topic offsets, connector task state, consumer lag, heartbeat, snapshot phase, schema changes, tombstones, and alert decision.
- `data.reverse_etl_audience_sync_packet` (48/50): Sync audiences or modeled records from warehouse to SaaS destinations with model/source, segment criteria, field mappings, destination mode, schedule, suppression, and consent.
- `data.destination_upsert_merge_key_packet` (49/50): Validate destination upsert and merge keys with uniqueness, null handling, conflict behavior, delete semantics, mapping coverage, and duplicate prevention.
- `data.scd2_snapshot_history_packet` (48/50): Review slowly changing dimension snapshots by unique key, timestamp/check strategy, valid_from/valid_to fields, hard deletes, backfill scope, and history integrity.
- `data.dbt_source_freshness_sla_packet` (49/50): Evaluate source freshness with loaded_at field, freshness thresholds, last successful load, producer dataset event, downstream consumers, and SLA decision.
- `data.dbt_data_test_result_packet` (49/50): Record dbt data test results with model/source, test type, severity, failed rows, accepted values, uniqueness, relationships, and release/block decision.
- `data.gx_expectation_validation_packet` (49/50): Run expectation/check validation with data asset, batch, expectation/check suite, threshold, failed rows, validation result, and quality gate decision.
- `data.openmetadata_quality_incident_packet` (48/50): Create quality incidents from failed tests with test suite, owner, severity, affected asset, lineage impact, notification, remediation, and closure evidence.
- `data.lineage_event_emission_packet` (49/50): Emit lineage events with job, run, input/output datasets, facets, producer, namespace, asset dependency, and event-time receipt.
- `data.metadata_ingestion_recipe_packet` (48/50): Review metadata ingestion recipes by source connector, scope, filters, schedules, stateful ingestion, lineage/profiling options, owners, and dry-run output.
- `data.asset_materialization_freshness_packet` (48/50): Track asset materialization freshness with asset key, partition, upstream dataset events, materialization time, freshness policy, stale reason, and consumer impact.
- `data.orchestrated_pipeline_retry_backfill_packet` (49/50): Control retries and backfills with failed task/asset, retry policy, idempotency, partition scope, upstream/downstream impact, concurrency, and approval.
- `data.nifi_flowfile_provenance_packet` (48/50): Record FlowFile provenance with processor path, queues, attributes, content claims, back pressure, prioritizers, event history, and dataflow lineage.
- `data.sync_failure_replay_dlq_packet` (50/50): Manage sync failures with failed record/partition, retry count, idempotency key, DLQ payload, poison record classification, replay policy, and owner approval.
- `data.pii_field_mapping_policy_packet` (50/50): Review PII fields across source, transform, warehouse, and destination mappings with data class, consent, masking, minimization, retention, and destination policy.

## Highest-Fit Candidates

- `data.cdc_snapshot_log_position_packet` - CDC Snapshot Log Position Packet
- `data.connector_catalog_manifest_packet` - Connector Catalog Manifest Packet
- `data.incremental_cursor_state_packet` - Incremental Cursor State Packet
- `data.pii_field_mapping_policy_packet` - PII Field Mapping Policy Packet
- `data.schema_drift_detection_packet` - Schema Drift Detection Packet
- `data.sync_failure_replay_dlq_packet` - Sync Failure Replay DLQ Packet
- `data.dbt_data_test_result_packet` - dbt Data Test Result Packet
- `data.dbt_source_freshness_sla_packet` - dbt Source Freshness SLA Packet
- `data.destination_upsert_merge_key_packet` - Destination Upsert Merge Key Packet
- `data.full_refresh_backfill_plan_packet` - Full Refresh Backfill Plan Packet
- `data.gx_expectation_validation_packet` - Great Expectations Validation Packet
- `data.kafka_connect_connector_config_packet` - Kafka Connect Connector Config Packet

## Teleon Takeaways

- Connector use should be governed by manifests, schema selection, credential
  scope, sync mode, and state receipts.
- Incremental syncs and CDC pipelines need cursor, snapshot, offset, heartbeat,
  lag, and replay receipts before agents trust freshness.
- Reverse ETL is an external action surface: merge keys, consent, suppression,
  PII mapping, and destination overwrite behavior need approval boundaries.
- Data quality and lineage should emit receipts before datasets become inputs
  to agent workflows or business automations.

## Honest Gaps

- No package was installed and no Airbyte, dlt, Meltano, dbt, Dagster, Prefect,
  Airflow, Debezium, Kafka Connect, NiFi, OpenLineage, DataHub, OpenMetadata,
  Great Expectations, Hightouch, Census, Soda, cloud resource, paid API,
  secret, container, browser, or production data system was executed or called
  by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local data integration, CDC, reverse ETL, or
  data quality integration is configured or healthy.
