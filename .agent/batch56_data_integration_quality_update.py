#!/usr/bin/env python3
"""Append Batch 56 data integration, ETL/ELT, reverse ETL, CDC, sync reliability, and data quality actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:57:51Z"
BATCH = 56
SLICE = "data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows"
NEXT_SLICE = "knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows"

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

SOURCES = [
    ("airbyte.connector_development", "Airbyte Connector Development", "https://docs.airbyte.com/platform/connector-development/", "Airbyte", "Official Airbyte context for connector development, specs, streams, sync modes, state, sources, destinations, and connector behavior."),
    ("airbyte.sync_modes", "Airbyte Sync Modes", "https://docs.airbyte.com/platform/operator-guides/connection-sync-modes", "Airbyte", "Official Airbyte context for full refresh, incremental syncs, append, deduped history, cursor fields, primary keys, and destination behavior."),
    ("airbyte.refreshes", "Airbyte Refreshes and Clear", "https://docs.airbyte.com/platform/operator-guides/clear", "Airbyte", "Official Airbyte context for clearing data, refresh behavior, reset-like operations, and resync/backfill implications."),
    ("dlt.incremental_loading", "dlt Incremental Loading", "https://dlthub.com/docs/general-usage/incremental-loading", "dlt", "Official dlt context for incremental loading, cursors, state, lag windows, initial values, and deduplication behavior."),
    ("dlt.destinations", "dlt Destinations", "https://dlthub.com/docs/dlt-ecosystem/destinations/", "dlt", "Official dlt context for destination configuration, write dispositions, schema handling, and data loading behavior."),
    ("meltano.el", "Meltano EL", "https://docs.meltano.com/concepts/el", "Meltano", "Official Meltano context for extract/load concepts, taps, targets, Singer messages, state, catalogs, and pipelines."),
    ("singer.spec", "Singer Specification", "https://hub.meltano.com/singer/spec", "Meltano Hub", "Official Singer context for SCHEMA, RECORD, STATE messages, catalogs, bookmarks, taps, and targets."),
    ("n8n.error_handling", "n8n Error Handling", "https://docs.n8n.io/flow-logic/error-handling/", "n8n", "Official n8n error-handling context for error workflows, stop-and-error behavior, retries, workflow failures, and execution diagnostics."),
    ("zapier.platform_build", "Zapier Platform Build", "https://docs.zapier.com/platform/build", "Zapier", "Official Zapier Platform context for app integrations, triggers, creates/actions, searches, authentication, input fields, and testing."),
    ("dbt.sources", "dbt Sources", "https://docs.getdbt.com/docs/build/sources", "dbt Labs", "Official dbt context for source definitions, freshness, source tests, source selection, and lineage from raw data."),
    ("dbt.snapshots", "dbt Snapshots", "https://docs.getdbt.com/docs/build/snapshots", "dbt Labs", "Official dbt context for slowly changing dimensions, snapshot strategies, unique keys, updated_at/check strategies, and historical records."),
    ("dbt.data_tests", "dbt Data Tests", "https://docs.getdbt.com/docs/build/data-tests", "dbt Labs", "Official dbt context for data tests, generic/singular tests, accepted values, uniqueness, relationships, and data quality assertions."),
    ("dagster.assets", "Dagster Assets", "https://docs.dagster.io/concepts/assets/software-defined-assets", "Dagster", "Official Dagster context for software-defined assets, dependencies, materialization, metadata, freshness, and asset lineage."),
    ("dagster.partitions", "Dagster Partitions", "https://docs.dagster.io/concepts/partitions-schedules-sensors/partitioning-assets", "Dagster", "Official Dagster context for partitioned assets, backfills, time windows, partition mappings, and orchestrated data refresh."),
    ("prefect.flows", "Prefect Flows", "https://docs.prefect.io/v3/concepts/flows", "Prefect", "Official Prefect context for flows, tasks, states, retries, deployments, schedules, and orchestration semantics."),
    ("airflow.datasets", "Airflow Datasets", "https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/datasets.html", "Apache Airflow", "Official Airflow context for datasets, data-aware scheduling, producer/consumer DAGs, and dataset events."),
    ("debezium.tutorial", "Debezium Tutorial", "https://debezium.io/documentation/reference/stable/tutorial.html", "Debezium", "Official Debezium context for change data capture, database log monitoring, snapshots, connectors, topics, and change events."),
    ("kafka.connect", "Kafka Connect", "https://kafka.apache.org/documentation/#connect", "Apache Kafka", "Official Kafka Connect context for source/sink connectors, connector configuration, tasks, offsets, workers, and distributed data integration."),
    ("nifi.user_guide", "Apache NiFi User Guide", "https://nifi.apache.org/documentation/nifi-latest/html/user-guide.html", "Apache NiFi", "Official NiFi context for processors, connections, flowfiles, provenance, queues, back pressure, prioritizers, and flow management."),
    ("openlineage.object_model", "OpenLineage Object Model", "https://openlineage.io/docs/spec/object-model/", "OpenLineage", "Official OpenLineage object model context for jobs, runs, datasets, facets, events, namespaces, producers, and data-lineage observability."),
    ("datahub.ingestion", "DataHub Metadata Ingestion", "https://docs.datahub.com/docs/metadata-ingestion/", "DataHub", "Official DataHub context for metadata ingestion sources, recipes, ingestion runs, connectors, stateful ingestion, and lineage metadata."),
    ("openmetadata.ingestion", "OpenMetadata Ingestion Framework", "https://docs.open-metadata.org/latest/connectors/ingestion/workflows", "OpenMetadata", "Official OpenMetadata context for ingestion workflows, connectors, metadata extraction, profiler, lineage, and workflow configuration."),
    ("openmetadata.quality", "OpenMetadata Data Quality", "https://docs.open-metadata.org/latest/how-to-guides/data-quality-observability/quality", "OpenMetadata", "Official OpenMetadata context for data quality tests, test suites, test cases, incidents, monitors, and observability."),
    ("gx.core", "Great Expectations Core", "https://docs.greatexpectations.io/docs/core/introduction/try_gx/", "Great Expectations", "Official Great Expectations context for expectations, validation definitions, checkpoints, validation results, data assets, and quality workflows."),
    ("hightouch.syncs", "Hightouch Syncs", "https://hightouch.com/docs/syncs/overview", "Hightouch", "Official Hightouch context for reverse ETL syncs, models, audiences, destinations, schedules, and sync runs."),
    ("census.syncs", "Census Syncs", "https://docs.getcensus.com/basics/core-concepts/syncs", "Census", "Official Census context for reverse ETL syncs, sources, models, destinations, segments, mappings, and operational sync behavior."),
    ("soda.checks", "Soda Checks", "https://docs.soda.io/soda-cl/overview.html", "Soda", "Official Soda context for SodaCL checks, scans, data quality rules, failed rows, thresholds, and quality monitoring."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "CLI", "schedule", "event trigger"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_data_integration_quality_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_connector_pipeline_sync_or_quality_change_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "connector_pipeline_dataset_or_quality_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + connector_pipeline_dataset_or_quality_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_data_integration_quality_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["run_connector_without_scope_and_schema_receipt", "overwrite_destination_without_merge_or_backfill_plan", "ignore_quality_or_lineage_failure"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "connector_pipeline_dataset_or_quality_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenToolsHub", "OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "data.connector_catalog_manifest_packet", "name": "Connector Catalog Manifest Packet", "cat": "api_connector", "score": 50, "sources": ["airbyte.connector_development", "zapier.platform_build", "datahub.ingestion"], "one": "Snapshot connector capabilities by source/destination type, streams, auth modes, supported sync modes, state support, schema discovery, rate limits, and owner.", "problem": "Agents need connector manifests before selecting or standardizing data integration capabilities.", "receipts": ["connector_ref", "stream_count", "sync_mode_set", "auth_mode_set", "decision"], "forbidden": ["treat_connector_listing_as_trusted_manifest", "hide_unsupported_sync_mode_or_state", "run_connector_without_owner_or_schema"]},
    {"id": "data.source_stream_schema_selection_packet", "name": "Source Stream Schema Selection Packet", "cat": "data_ingestion", "score": 49, "sources": ["airbyte.connector_development", "singer.spec"], "one": "Select source streams with discovered schemas, selected fields, primary keys, cursor fields, data types, sampling evidence, and excluded sensitive columns.", "problem": "Agents need stream-selection receipts before pulling data into warehouses or lakes.", "receipts": ["source_ref", "stream_count", "schema_hash", "excluded_field_count", "decision"], "forbidden": ["sync_unselected_or_sensitive_fields_without_review", "ignore_primary_key_or_cursor_gap", "treat_sample_schema_as_complete"]},
    {"id": "data.incremental_cursor_state_packet", "name": "Incremental Cursor State Packet", "cat": "context_freshness", "score": 50, "sources": ["airbyte.sync_modes", "dlt.incremental_loading", "singer.spec"], "one": "Track incremental cursor state with cursor field, initial value, last value, lag window, state message/bookmark, dedupe policy, and replay boundary.", "problem": "Agents need cursor receipts before claiming data freshness or resuming syncs.", "receipts": ["stream_ref", "cursor_field", "last_cursor_value_hash", "lag_window", "decision"], "forbidden": ["resume_incremental_sync_without_state_receipt", "advance_cursor_past_failed_records", "ignore_lag_window_or_clock_skew"]},
    {"id": "data.full_refresh_backfill_plan_packet", "name": "Full Refresh Backfill Plan Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["airbyte.refreshes", "dagster.partitions", "prefect.flows"], "one": "Plan full refreshes and backfills with scope, partition/time window, destination behavior, expected volume, dependency impact, rollback, and approval.", "problem": "Agents need backfill receipts before deleting, overwriting, or recomputing destination data.", "receipts": ["pipeline_ref", "scope_hash", "partition_window", "expected_row_count", "decision"], "forbidden": ["run_full_refresh_without_destination_and_dependency_review", "delete_or_overwrite_without_rollback", "hide_volume_or_cost_impact"]},
    {"id": "data.sync_mode_policy_packet", "name": "Sync Mode Policy Packet", "cat": "data_validation", "score": 48, "sources": ["airbyte.sync_modes", "dlt.destinations"], "one": "Choose sync/write disposition by stream, primary key, cursor, append/update/replace behavior, dedupe policy, destination table, and downstream consumer impact.", "problem": "Agents need sync-mode receipts before configuring ETL or ELT jobs.", "receipts": ["stream_ref", "sync_mode", "write_disposition", "primary_key_status", "decision"], "forbidden": ["switch_sync_mode_without_consumer_review", "append_duplicates_without_dedupe_plan", "replace_table_without_backfill_approval"]},
    {"id": "data.tap_target_contract_packet", "name": "Tap Target Contract Packet", "cat": "api_connector", "score": 48, "sources": ["meltano.el", "singer.spec"], "one": "Validate Singer-style tap/target contracts with schema, record, state messages, catalog, bookmarks, stream maps, target load mode, and run receipt.", "problem": "Agents need tap-target contracts before composing extract/load jobs.", "receipts": ["tap_ref", "target_ref", "catalog_hash", "state_status", "decision"], "forbidden": ["wire_tap_to_target_without_schema_state_contract", "drop_state_or_bookmark_messages", "hide_target_load_mode"]},
    {"id": "data.pipeline_secret_config_packet", "name": "Pipeline Secret Config Packet", "cat": "security_compliance", "score": 49, "sources": ["meltano.el", "airbyte.connector_development", "dlt.destinations"], "one": "Review pipeline secrets and configs by source/destination credential, scopes, environment, redaction, rotation, connector parameters, and run-time exposure.", "problem": "Agents need config receipts before data jobs touch credentials or protected datasets.", "receipts": ["pipeline_ref", "credential_count", "scope_status", "redaction_status", "decision"], "forbidden": ["log_or_export_pipeline_secret", "share_source_destination_credential_without_scope_review", "run_pipeline_with_unredacted_config"]},
    {"id": "data.schema_drift_detection_packet", "name": "Schema Drift Detection Packet", "cat": "data_validation", "score": 50, "sources": ["airbyte.connector_development", "dbt.data_tests", "openmetadata.quality"], "one": "Detect schema drift with field additions/removals/type changes, nullable changes, contract tests, downstream impact, owner, allowed evolution, and migration decision.", "problem": "Agents need drift receipts before accepting source changes or breaking downstream models.", "receipts": ["dataset_ref", "old_schema_hash", "new_schema_hash", "breaking_change_count", "decision"], "forbidden": ["accept_breaking_schema_change_without_owner", "hide_removed_or_type_changed_fields", "skip_downstream_impact_review"]},
    {"id": "data.cdc_snapshot_log_position_packet", "name": "CDC Snapshot Log Position Packet", "cat": "data_ingestion", "score": 50, "sources": ["debezium.tutorial", "kafka.connect"], "one": "Record CDC snapshots and log positions with connector, source database, snapshot status, offset/log sequence, topic mapping, table selection, and consistency boundary.", "problem": "Agents need CDC position receipts before claiming change streams are complete or resumable.", "receipts": ["connector_ref", "database_ref", "snapshot_status", "offset_ref", "decision"], "forbidden": ["resume_cdc_without_snapshot_or_offset_receipt", "mix_snapshot_and_stream_changes_without_boundary", "ignore_table_selection_or_topic_mapping"]},
    {"id": "data.kafka_connect_connector_config_packet", "name": "Kafka Connect Connector Config Packet", "cat": "api_connector", "score": 49, "sources": ["kafka.connect", "debezium.tutorial"], "one": "Validate Kafka Connect connector configs by class, tasks, topics, transforms, converters, offsets, error tolerance, DLQ config, credentials, and worker mode.", "problem": "Agents need connector config receipts before deploying source/sink connectors.", "receipts": ["connector_ref", "task_count", "topic_set_hash", "dlq_status", "decision"], "forbidden": ["deploy_connector_without_offset_and_error_policy", "hide_transform_or_converter_behavior", "run_sink_with_unreviewed_credentials"]},
    {"id": "data.cdc_topic_offset_lag_packet", "name": "CDC Topic Offset Lag Packet", "cat": "context_freshness", "score": 48, "sources": ["kafka.connect", "debezium.tutorial"], "one": "Measure CDC stream health with topic offsets, connector task state, consumer lag, heartbeat, snapshot phase, schema changes, tombstones, and alert decision.", "problem": "Agents need CDC lag receipts before reporting freshness or triggering downstream loads.", "receipts": ["topic_ref", "connector_ref", "lag_status", "heartbeat_status", "decision"], "forbidden": ["claim_cdc_freshness_without_lag_and_heartbeat", "ignore_failed_connector_task", "drop_schema_change_or_tombstone_context"]},
    {"id": "data.reverse_etl_audience_sync_packet", "name": "Reverse ETL Audience Sync Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["hightouch.syncs", "census.syncs", "dbt.sources"], "one": "Sync audiences or modeled records from warehouse to SaaS destinations with model/source, segment criteria, field mappings, destination mode, schedule, suppression, and consent.", "problem": "Agents need reverse ETL receipts before pushing warehouse data into operational tools.", "receipts": ["sync_ref", "model_ref", "destination_ref", "field_mapping_hash", "decision"], "forbidden": ["sync_audience_without_consent_or_suppression_review", "push_unmapped_or_sensitive_fields", "overwrite_destination_without_match_key"]},
    {"id": "data.destination_upsert_merge_key_packet", "name": "Destination Upsert Merge Key Packet", "cat": "data_validation", "score": 49, "sources": ["airbyte.sync_modes", "dlt.destinations", "census.syncs"], "one": "Validate destination upsert and merge keys with uniqueness, null handling, conflict behavior, delete semantics, mapping coverage, and duplicate prevention.", "problem": "Agents need merge-key receipts before writing data into destinations.", "receipts": ["destination_ref", "merge_key_ref", "uniqueness_status", "conflict_strategy", "decision"], "forbidden": ["upsert_without_unique_and_nonnull_key", "overwrite_records_without_conflict_policy", "hide_delete_or_tombstone_behavior"]},
    {"id": "data.scd2_snapshot_history_packet", "name": "SCD2 Snapshot History Packet", "cat": "data_validation", "score": 48, "sources": ["dbt.snapshots", "airbyte.sync_modes"], "one": "Review slowly changing dimension snapshots by unique key, timestamp/check strategy, valid_from/valid_to fields, hard deletes, backfill scope, and history integrity.", "problem": "Agents need history receipts before using snapshots for audit, segmentation, or metrics.", "receipts": ["snapshot_ref", "unique_key_status", "strategy", "history_row_count", "decision"], "forbidden": ["build_history_without_unique_key_or_strategy", "hide_hard_delete_behavior", "backfill_history_without_scope_review"]},
    {"id": "data.dbt_source_freshness_sla_packet", "name": "dbt Source Freshness SLA Packet", "cat": "context_freshness", "score": 49, "sources": ["dbt.sources", "airflow.datasets"], "one": "Evaluate source freshness with loaded_at field, freshness thresholds, last successful load, producer dataset event, downstream consumers, and SLA decision.", "problem": "Agents need source freshness receipts before running downstream models or reports.", "receipts": ["source_ref", "loaded_at_field", "last_loaded_at", "freshness_status", "decision"], "forbidden": ["run_downstream_models_on_stale_source_without_override", "hide_missing_loaded_at_or_threshold", "claim_sla_met_without_producer_event"]},
    {"id": "data.dbt_data_test_result_packet", "name": "dbt Data Test Result Packet", "cat": "data_validation", "score": 49, "sources": ["dbt.data_tests", "dbt.sources"], "one": "Record dbt data test results with model/source, test type, severity, failed rows, accepted values, uniqueness, relationships, and release/block decision.", "problem": "Agents need test receipts before promoting data models or syncing outputs.", "receipts": ["test_ref", "dataset_ref", "severity", "failed_row_count", "decision"], "forbidden": ["promote_dataset_with_failed_blocking_tests", "hide_failed_rows_or_severity", "downgrade_test_without_owner_review"]},
    {"id": "data.gx_expectation_validation_packet", "name": "Great Expectations Validation Packet", "cat": "data_validation", "score": 49, "sources": ["gx.core", "soda.checks"], "one": "Run expectation/check validation with data asset, batch, expectation/check suite, threshold, failed rows, validation result, and quality gate decision.", "problem": "Agents need portable quality receipts before trusting datasets.", "receipts": ["asset_ref", "suite_ref", "validation_result_ref", "failed_row_count", "decision"], "forbidden": ["trust_dataset_without_quality_result", "hide_failed_rows_or_threshold", "skip_validation_after_schema_or_source_change"]},
    {"id": "data.openmetadata_quality_incident_packet", "name": "OpenMetadata Quality Incident Packet", "cat": "notification_alerting", "score": 48, "sources": ["openmetadata.quality", "gx.core"], "one": "Create quality incidents from failed tests with test suite, owner, severity, affected asset, lineage impact, notification, remediation, and closure evidence.", "problem": "Agents need incident receipts when data quality failures affect business outputs.", "receipts": ["incident_ref", "test_suite_ref", "severity", "owner_ref", "decision"], "forbidden": ["close_quality_incident_without_remediation_evidence", "hide_lineage_or_consumer_impact", "ignore_test_failure_severity"]},
    {"id": "data.lineage_event_emission_packet", "name": "Lineage Event Emission Packet", "cat": "context_verification", "score": 49, "sources": ["openlineage.object_model", "dagster.assets", "datahub.ingestion"], "one": "Emit lineage events with job, run, input/output datasets, facets, producer, namespace, asset dependency, and event-time receipt.", "problem": "Agents need lineage receipts before reasoning about downstream impact.", "receipts": ["job_ref", "run_ref", "input_dataset_count", "output_dataset_count", "decision"], "forbidden": ["claim_lineage_without_input_output_dataset_receipts", "hide_namespace_or_producer", "drop_run_or_event_time"]},
    {"id": "data.metadata_ingestion_recipe_packet", "name": "Metadata Ingestion Recipe Packet", "cat": "data_ingestion", "score": 48, "sources": ["datahub.ingestion", "openmetadata.ingestion"], "one": "Review metadata ingestion recipes by source connector, scope, filters, schedules, stateful ingestion, lineage/profiling options, owners, and dry-run output.", "problem": "Agents need metadata ingestion receipts before indexing enterprise data catalogs.", "receipts": ["recipe_ref", "source_connector_ref", "scope_hash", "dry_run_status", "decision"], "forbidden": ["ingest_catalog_without_scope_and_filter_review", "hide_stateful_ingestion_or_deletion_behavior", "scan_sensitive_metadata_without_policy"]},
    {"id": "data.asset_materialization_freshness_packet", "name": "Asset Materialization Freshness Packet", "cat": "context_freshness", "score": 48, "sources": ["dagster.assets", "dagster.partitions", "airflow.datasets"], "one": "Track asset materialization freshness with asset key, partition, upstream dataset events, materialization time, freshness policy, stale reason, and consumer impact.", "problem": "Agents need asset-level freshness receipts before triggering dependent work.", "receipts": ["asset_ref", "partition_ref", "materialized_at", "freshness_status", "decision"], "forbidden": ["trigger_dependent_asset_from_stale_or_missing_materialization", "hide_partition_gap", "ignore_upstream_dataset_event"]},
    {"id": "data.orchestrated_pipeline_retry_backfill_packet", "name": "Orchestrated Pipeline Retry Backfill Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["prefect.flows", "dagster.partitions", "airflow.datasets"], "one": "Control retries and backfills with failed task/asset, retry policy, idempotency, partition scope, upstream/downstream impact, concurrency, and approval.", "problem": "Agents need orchestration receipts before retrying or backfilling data pipelines.", "receipts": ["run_ref", "failed_step_ref", "retry_policy_ref", "backfill_scope", "decision"], "forbidden": ["retry_non_idempotent_pipeline_without_guard", "backfill_unbounded_partitions", "ignore_downstream_consumer_impact"]},
    {"id": "data.nifi_flowfile_provenance_packet", "name": "NiFi FlowFile Provenance Packet", "cat": "context_verification", "score": 48, "sources": ["nifi.user_guide", "openlineage.object_model"], "one": "Record FlowFile provenance with processor path, queues, attributes, content claims, back pressure, prioritizers, event history, and dataflow lineage.", "problem": "Agents need provenance receipts before explaining data movement through flow-based systems.", "receipts": ["flowfile_ref", "processor_path_hash", "queue_status", "provenance_event_count", "decision"], "forbidden": ["claim_dataflow_complete_without_provenance", "ignore_back_pressure_or_queue_drops", "expose_sensitive_flowfile_attributes"]},
    {"id": "data.sync_failure_replay_dlq_packet", "name": "Sync Failure Replay DLQ Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["kafka.connect", "n8n.error_handling", "prefect.flows"], "one": "Manage sync failures with failed record/partition, retry count, idempotency key, DLQ payload, poison record classification, replay policy, and owner approval.", "problem": "Agents need DLQ receipts before replaying or discarding failed data sync records.", "receipts": ["sync_ref", "failed_record_count", "dlq_ref", "replay_policy", "decision"], "forbidden": ["drop_failed_records_without_dlq_receipt", "replay_poison_records_without_fix", "retry_without_idempotency_or_owner"]},
    {"id": "data.pii_field_mapping_policy_packet", "name": "PII Field Mapping Policy Packet", "cat": "security_compliance", "score": 50, "sources": ["airbyte.connector_development", "hightouch.syncs", "openmetadata.ingestion"], "one": "Review PII fields across source, transform, warehouse, and destination mappings with data class, consent, masking, minimization, retention, and destination policy.", "problem": "Agents need privacy receipts before moving personal data through pipelines or reverse ETL syncs.", "receipts": ["dataset_ref", "field_mapping_hash", "pii_field_count", "policy_status", "decision"], "forbidden": ["sync_pii_without_consent_or_destination_policy", "hide_sensitive_field_mapping", "retain_or_export_more_fields_than_task_requires"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "connector, tap, target, source stream, or metadata recipe run without schema, stream selection, credential scope, sync mode, owner, and state receipts", "url": URLS["airbyte.connector_development"], "reason": "Connector discovery alone does not prove a data integration is safe, complete, or resumable.", "risk": "unsafe", "safe_alternative": "Use connector manifests, stream schema selection, credential config, sync mode, and tap-target contract packets."},
    {"item": "incremental sync or CDC stream resumed, backfilled, or declared fresh without cursor state, snapshot/log position, lag, heartbeat, and failed-record evidence", "url": URLS["debezium.tutorial"], "reason": "Missing state or offsets can silently skip, duplicate, or reorder data changes.", "risk": "unsafe", "safe_alternative": "Use incremental cursor state, CDC snapshot/log position, topic offset lag, and sync failure replay/DLQ packets."},
    {"item": "destination upsert, reverse ETL, full refresh, or backfill executed without merge key, destination behavior, consent/suppression, downstream impact, rollback, and approval review", "url": URLS["hightouch.syncs"], "reason": "Operational destinations can be overwritten or contacted incorrectly from bad sync policy.", "risk": "destructive", "safe_alternative": "Use reverse ETL, destination merge key, full refresh/backfill, and PII field mapping policy packets."},
    {"item": "dataset promoted or used by agents after schema drift, stale source freshness, failed dbt/GX/Soda/OpenMetadata tests, or unresolved data quality incident", "url": URLS["dbt.data_tests"], "reason": "Unverified data quality creates false confidence in downstream automation and analytics.", "risk": "unsafe", "safe_alternative": "Use schema drift, dbt freshness/test, GX validation, OpenMetadata incident, and quality gate packets."},
    {"item": "lineage, metadata catalog, or flow provenance treated as complete without run/dataset facets, producer namespace, ingestion scope, partition/materialization freshness, and provenance events", "url": URLS["openlineage.object_model"], "reason": "Weak lineage hides downstream blast radius and breaks impact analysis.", "risk": "unsafe", "safe_alternative": "Use lineage event, metadata ingestion, asset materialization freshness, and NiFi provenance packets."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 56 - Data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Airbyte connectors and sync modes, dlt incremental loading and destinations, Meltano/Singer taps and targets, dbt sources/snapshots/tests, Dagster assets/partitions, Prefect flows, Airflow datasets, Debezium CDC, Kafka Connect, NiFi provenance, OpenLineage events, DataHub/OpenMetadata ingestion, Great Expectations and Soda quality checks, and Hightouch/Census reverse ETL syncs.\n\n{rows}\n")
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
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["incremental data sync workflow", "CDC reliability workflow", "reverse ETL governance workflow", "data quality incident workflow", "lineage metadata ingestion workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["connector manifest receipt endpoint", "incremental cursor state endpoint", "schema drift detection endpoint", "quality validation receipt endpoint", "sync failure DLQ replay endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["CDC offset lag worker", "full refresh backfill worker", "metadata ingestion worker", "asset freshness monitor worker", "data quality scan worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["connector manifest reviewer", "schema drift impact explainer", "data quality incident summarizer", "CDC lag analyst", "reverse ETL PII mapping reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["data connector manifest MCP tool", "schema drift MCP tool", "lineage event MCP tool", "data quality validation MCP tool", "CDC replay MCP tool"])
    write_json(ROOT / "catalog" / "data-integration-quality-patterns.json", {"schema": "common-capability-actions.data_integration_quality_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "data-integration-quality-worker-actions.md").write_text(f"""# Data Integration Connectors, ETL/ELT Pipelines, Reverse ETL, CDC, Sync Reliability, And Data Quality Worker Actions

Batch completed: `{NOW}`

This slice adds connector manifests, source stream selection, incremental
cursor state, full-refresh/backfill plans, sync mode policy, tap-target
contracts, secret/config review, schema drift detection, CDC snapshot and log
positions, Kafka Connect configs, CDC lag, reverse ETL, merge keys, SCD2
snapshots, dbt freshness/tests, Great Expectations/Soda validation,
OpenMetadata quality incidents, OpenLineage/DataHub/OpenMetadata metadata
ingestion, asset freshness, pipeline retry/backfill, NiFi provenance, DLQ
replay, and PII field mapping policy actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "data-integration-quality.md"
    marker = "## Batch 56 Expansion"
    text = path.read_text() if path.exists() else "# Data Integration / ETL / Reverse ETL / CDC / Data Quality Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Connector governance: manifests, stream selection, credential scope, sync
  modes, tap-target contracts, destination behavior, and state receipts.
- Reliability: incremental cursors, CDC snapshots/offsets/lag, retries,
  backfills, DLQs, poison records, and replay policy.
- Data trust: schema drift, dbt freshness/tests, GX/Soda checks, OpenMetadata
  incidents, lineage events, metadata ingestion, and asset materialization.
- Operational activation: reverse ETL syncs, merge keys, PII field mapping,
  consent/suppression, and destination overwrite policy.

Representative Batch 56 action IDs:

{action_ids}

Primary Batch 56 report:

```text
/home/username/code_projects/common-capability-actions/reports/data-integration-quality-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 56 added data integration connector, ETL/ELT, reverse ETL, CDC, sync
reliability, and data quality workflow actions. High-fit additions include
connector manifests, stream schema selection, incremental cursor state, full
refresh/backfill plans, sync mode policy, tap-target contracts, pipeline secret
config, schema drift, CDC snapshot/log positions, Kafka Connect configs, lag
packets, reverse ETL syncs, merge keys, SCD2 snapshots, dbt freshness and tests,
GX/Soda validation, OpenMetadata incidents, lineage events, metadata ingestion,
asset freshness, orchestration retry/backfill, NiFi provenance, DLQ replay, and
PII field mapping policy.

Strategic finding:

Teleon should treat data movement as governed capability execution. Connectors,
state, schema, merge keys, CDC offsets, quality checks, lineage events, and
reverse ETL destinations need receipts before agents can safely rely on or
activate data.

No packages were installed. No Airbyte, dlt, Meltano, dbt, Dagster, Prefect,
Airflow, Debezium, Kafka Connect, NiFi, OpenLineage, DataHub, OpenMetadata,
Great Expectations, Hightouch, Census, Soda, cloud resource, paid API, secret,
container, browser, or production data system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "Airbyte, dlt, Meltano, Singer, dbt, Dagster, Prefect, and Airflow docs for connector, incremental, backfill, source freshness, data test, and orchestration workflow patterns",
        "Debezium, Kafka Connect, and NiFi docs for CDC, connector config, offsets, lag, provenance, queues, and replay behavior",
        "OpenLineage, DataHub, OpenMetadata, Great Expectations, Soda, Hightouch, and Census docs for lineage, metadata ingestion, quality incidents, validation checks, and reverse ETL workflows",
    ]
    state["batch_56"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/data-integration-quality-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_56"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 56 - Data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/data-integration-quality-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/data-integration-quality-worker-actions.md`.
- Added `use-cases/data-integration-quality.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Connector manifests, selected schemas, credentials, sync modes, and state are
  the basic evidence layer for data movement.
- Incremental sync and CDC reliability hinges on cursor, snapshot, offset,
  heartbeat, lag, and replay receipts.
- Reverse ETL needs merge keys, consent/suppression, PII mapping, and
  destination overwrite policy before it becomes an agent action.
- Data quality, freshness, lineage, and metadata ingestion receipts should gate
  downstream agent and workflow use of datasets.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No data platform, connector, warehouse, stream, cloud resource, paid API,
  secret, browser, container, or production data system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 56" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 56

Completed data integration connectors, ETL and ELT pipelines, reverse ETL,
CDC, sync reliability, and data quality workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/data-integration-quality-worker-actions.md
```

New high-fit data integration candidates:

- `data.connector_catalog_manifest_packet`
- `data.incremental_cursor_state_packet`
- `data.full_refresh_backfill_plan_packet`
- `data.schema_drift_detection_packet`
- `data.cdc_snapshot_log_position_packet`
- `data.kafka_connect_connector_config_packet`
- `data.reverse_etl_audience_sync_packet`
- `data.dbt_source_freshness_sla_packet`
- `data.gx_expectation_validation_packet`
- `data.sync_failure_replay_dlq_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
