#!/usr/bin/env python3
"""Append Batch 9 data engineering and analytics worker research artifacts."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T16:41:51Z"


def score(total: int) -> dict[str, int]:
    fields = [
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
    values = [5] * 10
    for i in range(50 - total):
        values[-1 - i] = 4
    return dict(zip(fields, values))


SOURCES = [
    ("airbyte.docs", "Airbyte Docs", "https://docs.airbyte.com/", "Airbyte", "Official Airbyte documentation index for connectors, syncs, API, and SDKs."),
    ("airbyte.replication.modes", "Understanding data replication modes", "https://airbyte.com/blog/understanding-data-replication-modes", "Airbyte", "Airbyte explanation of full refresh, incremental sync, cursors, and primary keys."),
    ("airbyte.cdk.incremental", "Airbyte CDK incremental API", "https://airbytehq.github.io/airbyte-python-cdk/airbyte_cdk/legacy/sources/declarative/incremental.html", "Airbyte", "Airbyte Python CDK incremental cursor documentation."),
    ("dlt.incremental.loading", "Incremental loading", "https://dlthub.com/docs/general-usage/incremental-loading", "dltHub", "Official dlt incremental loading docs for state and write dispositions."),
    ("meltano.singer.docs", "Singer Connector Capabilities", "https://hub.meltano.com/singer/docs/", "Meltano", "Meltano Hub documentation for Singer taps, targets, catalogs, properties, and state files."),
    ("meltano.singer.spec", "Singer Spec", "https://hub.meltano.com/singer/spec", "Meltano", "Meltano Hub interpretation of the Singer specification."),
    ("debezium.architecture", "Debezium Architecture", "https://debezium.io/documentation/reference/architecture.html", "Debezium", "Official Debezium architecture docs for CDC and Kafka Connect."),
    ("debezium.server", "Debezium Server", "https://debezium.io/documentation/reference/stable/operations/debezium-server.html", "Debezium", "Official Debezium Server docs including offset storage configuration."),
    ("delta.change.data.feed", "Change data feed", "https://docs.delta.io/delta-change-data-feed.html", "Delta Lake", "Official Delta Lake change data feed docs."),
    ("databricks.delta.cdf", "Use Delta Lake change data feed on Databricks", "https://docs.databricks.com/aws/en/delta/delta-change-data-feed", "Databricks", "Databricks CDF documentation for row-level change events and commit metadata."),
    ("dbt.docs", "dbt Developer Hub", "https://docs.getdbt.com/", "dbt Labs", "Official dbt documentation index."),
    ("dbt.manifest.artifact", "Manifest JSON file", "https://docs.getdbt.com/reference/artifacts/manifest-json", "dbt Labs", "Official dbt manifest artifact reference."),
    ("dbt.run_results.artifact", "Run results JSON file", "https://docs.getdbt.com/reference/artifacts/run-results-json", "dbt Labs", "Official dbt run_results artifact reference."),
    ("dbt.sources.artifact", "Sources JSON file", "https://docs.getdbt.com/reference/artifacts/sources-json", "dbt Labs", "Official dbt sources/freshness artifact reference."),
    ("dbt.data.tests", "Data tests", "https://docs.getdbt.com/docs/build/data-tests", "dbt Labs", "Official dbt data-test documentation."),
    ("gx.checkpoint", "Checkpoint", "https://docs.greatexpectations.io/docs/reference/api/Checkpoint_class", "Great Expectations", "Official GX Checkpoint API reference."),
    ("gx.validation.workflow", "Data Validation workflow", "https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/", "Great Expectations", "GX validation workflow docs for checkpoints and actions."),
    ("openlineage.spec", "OpenLineage specification", "https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.md", "OpenLineage", "Official OpenLineage spec repository."),
    ("bigquery.information_schema", "BigQuery INFORMATION_SCHEMA", "https://docs.cloud.google.com/bigquery/docs/information-schema-intro", "Google Cloud", "Official BigQuery INFORMATION_SCHEMA documentation."),
    ("snowflake.information_schema", "Snowflake Information Schema", "https://docs.snowflake.com/en/sql-reference/info-schema", "Snowflake", "Official Snowflake Information Schema docs."),
    ("snowflake.access_history", "Snowflake Access History", "https://docs.snowflake.com/en/user-guide/access-history", "Snowflake", "Official Snowflake Access History docs."),
    ("iceberg.spec", "Apache Iceberg Spec", "https://iceberg.apache.org/spec/", "Apache Iceberg", "Official Apache Iceberg table metadata and snapshot spec."),
    ("airflow.backfill", "Backfill", "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html", "Apache Airflow", "Official Airflow backfill docs with dry-run behavior."),
    ("airflow.dag_runs", "Dag Runs", "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html", "Apache Airflow", "Official Airflow DAG run docs for data intervals and status."),
    ("dagster.docs", "Dagster Docs", "https://docs.dagster.io/", "Dagster", "Official Dagster documentation index."),
    ("dagster.partitions", "Partitioning assets", "https://release-1-5-9.dagster.dagster-docs.io/concepts/partitions-schedules-sensors/partitioning-assets", "Dagster", "Dagster asset partitioning docs."),
    ("datahub.docs", "What is DataHub?", "https://docs.datahub.com/", "DataHub", "Official DataHub docs for metadata, lineage, governance, and data contracts."),
    ("openmetadata.lineage", "Data Lineage", "https://docs.open-metadata.org/latest/how-to-guides/data-lineage", "OpenMetadata", "Official OpenMetadata lineage how-to guide."),
    ("census.syncs", "Census syncs overview", "https://docs.getcensus.com/syncs/overview", "Census", "Official Census reverse-ETL sync overview."),
    ("hightouch.reverse_etl", "Hightouch Reverse ETL", "https://hightouch.com/platform/reverse-etl", "Hightouch", "Hightouch platform page describing reverse ETL syncs, API control, logs, approvals, and functions."),
    ("rudderstack.docs", "RudderStack Documentation", "https://www.rudderstack.com/docs/", "RudderStack", "Official RudderStack documentation index including tracking plans and governance."),
    ("rudderstack.tracking.plans.code", "Tracking plans as code", "https://www.rudderstack.com/learn/data-strategy/tracking-plans-as-code/", "RudderStack", "RudderStack guidance for tracking plans and schema validation as code."),
    ("segment.tracking.plan", "The Protocols Tracking Plan", "https://segment-docs.netlify.app/docs/protocols/tracking-plan/create/", "Twilio Segment", "Segment tracking-plan docs for JSON schema validation."),
]


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": pub,
            "source_type": "official_docs" if "github.com" not in url else "github_readme",
            "notes": notes,
        }
        for sid, title, url, pub, notes in SOURCES
    ]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    implementations: list[str],
    problem: str,
    input_contract: str,
    output_contract: str,
    runtime_classes: list[str],
    interfaces: list[str],
    deterministic: str,
    fallback: str,
    success: list[str],
    idempotency: str,
    retry: str,
    dlq: str,
    security: dict[str, object],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    notes: str,
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations,
        "agent_problem_it_solves": problem,
        "input_contract": input_contract,
        "output_contract": output_contract,
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": security,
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
        "data.connector_catalog_snapshot",
        "Connector Catalog Snapshot",
        "data_ingestion",
        "Snapshot available source/sink connectors, stream names, catalog metadata, supported sync modes, and connector capability receipts.",
        ["catalog_worker", "cron_worker", "local_function", "cloud_function"],
        "Agents should select connectors from a current capability catalog instead of guessing from memory.",
        "ConnectorCatalogSnapshotRequest.v1",
        "ConnectorCatalogSnapshotReceipt.v1",
        ["local_function", "cron_worker", "cloud_function", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "read_connector_catalog_and_normalize_supported_streams_modes_and_capabilities",
        "mark_unknown_capabilities_until_connector_docs_or_manifest_confirms_support",
        ["connector_id_present", "supported_modes_recorded", "source_urls_present", "unknowns_not_defaulted_to_supported"],
        "platform + connector_id + catalog_version + retrieved_date",
        "retry_catalog_fetch_with_backoff",
        "dead_letter_connector_entries_with_missing_identity_or_license",
        {"secrets_required": False, "forbidden": ["install_connector", "test_with_production_credentials", "claim_incremental_support_without_source"]},
        ["platform", "connector_id", "catalog_version", "stream_count", "mode_count", "source_hash"],
        ["OpenToolsHub", "OpenEndpointHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        ["https://docs.airbyte.com/", "https://hub.meltano.com/singer/docs/"],
        "Connector catalogs are discovery only until a capability harness validates an adapter.",
    ),
    action(
        "data.incremental_sync_state_receipt",
        "Incremental Sync State Receipt",
        "data_ingestion",
        "Record cursor, state, primary key, write disposition, loaded row counts, and high-water marks for incremental ELT syncs.",
        ["queue_worker", "cloud_function", "cron_worker", "local_job"],
        "Agents need stable sync state and cursor receipts before deciding whether data is fresh or safe to reuse.",
        "IncrementalSyncStateReceiptRequest.v1",
        "IncrementalSyncStateReceipt.v1",
        ["queue_worker", "cloud_function", "cron_worker", "local_job"],
        ["HTTP API", "MCP tool", "schedule", "CLI"],
        "read_sync_state_and_write_disposition_then_emit_high_watermark_receipt",
        "human_review_for_cursor_reset_full_refresh_or_state_loss",
        ["cursor_or_state_present", "write_disposition_recorded", "row_counts_recorded", "state_update_order_preserved"],
        "connector_id + stream_id + destination_id + state_hash",
        "retry_from_last_committed_state_with_backoff",
        "dead_letter_missing_state_or_invalid_cursor_regression",
        {"secrets_required": "depends_on_connector", "forbidden": ["reset_cursor_without_approval", "full_refresh_without_dry_run", "drop_state_message"]},
        ["connector_id", "stream_id", "cursor_field", "old_state_hash", "new_state_hash", "rows_loaded", "write_disposition"],
        ["OpenStateHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenToolsHub"],
        50,
        ["https://airbyte.com/blog/understanding-data-replication-modes", "https://dlthub.com/docs/general-usage/incremental-loading", "https://hub.meltano.com/singer/spec"],
        "A canonical data worker for ELT safety and replayability.",
    ),
    action(
        "data.cdc_offset_lag_monitor",
        "CDC Offset Lag Monitor",
        "context_freshness",
        "Monitor CDC offsets, source commit versions, event timestamps, and downstream lag for change-data pipelines.",
        ["queue_worker", "cron_worker", "k8s_job", "cloud_function"],
        "Agents need CDC freshness and lag evidence before relying on downstream tables or triggering reverse syncs.",
        "CDCOffsetLagMonitorRequest.v1",
        "CDCOffsetLagMonitorReceipt.v1",
        ["cron_worker", "queue_worker", "k8s_job", "cloud_function"],
        ["schedule", "HTTP API", "MCP tool", "dashboard action"],
        "compare_source_change_position_to_last_processed_offset_or_commit_version",
        "alert_human_when_offset_store_or_cdf_retention_gap_is_detected",
        ["source_position_recorded", "processed_position_recorded", "lag_metric_present", "retention_warning_recorded_when_applicable"],
        "source_system + stream_id + offset_store_hash + time_bucket",
        "retry_offset_read_with_backoff_and_previous_good_state",
        "dead_letter_offset_store_unavailable_or_retention_gap",
        {"secrets_required": "depends_on_source", "forbidden": ["reset_offset_without_approval", "ignore_retention_gap", "treat_no_events_as_fresh_without_source_position"]},
        ["source_system", "stream_id", "source_position", "processed_position", "lag_seconds", "lag_rows", "retention_warning"],
        ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        49,
        ["https://debezium.io/documentation/reference/architecture.html", "https://debezium.io/documentation/reference/stable/operations/debezium-server.html", "https://docs.delta.io/delta-change-data-feed.html"],
        "Useful for both log-based CDC and lakehouse change-feed pipelines.",
    ),
    action(
        "data.schema_drift_detect",
        "Schema Drift Detect",
        "data_validation",
        "Compare source, landing, warehouse, and catalog schemas to detect added, removed, renamed, or type-changed fields.",
        ["cron_worker", "local_function", "cloud_function", "ci_job"],
        "Agents should not run migrations or transformations until schema drift is explicit and source-backed.",
        "SchemaDriftDetectRequest.v1",
        "SchemaDriftDetectReceipt.v1",
        ["local_function", "cron_worker", "cloud_function", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI", "schedule"],
        "read_authorized_metadata_views_and_diff_schema_fields_by_version",
        "human_review_for_destructive_or_type-narrowing_changes",
        ["old_schema_hash_present", "new_schema_hash_present", "drift_count_recorded", "breaking_change_flag_present"],
        "dataset_id + old_schema_hash + new_schema_hash + drift_policy_version",
        "retry_metadata_fetch_with_backoff",
        "dead_letter_missing_schema_snapshot_or_unsupported_type_mapping",
        {"secrets_required": "depends_on_metadata_source", "forbidden": ["auto_alter_production_table", "drop_column_without_review", "hide_breaking_change"]},
        ["dataset_id", "old_schema_hash", "new_schema_hash", "added_count", "removed_count", "changed_count", "breaking_change"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"],
        50,
        ["https://docs.cloud.google.com/bigquery/docs/information-schema-intro", "https://docs.snowflake.com/en/sql-reference/info-schema", "https://docs.getdbt.com/reference/artifacts/manifest-json"],
        "High-fit gate for data agents and generated transformations.",
    ),
    action(
        "data.raw_landing_partition_manifest",
        "Raw Landing Partition Manifest",
        "data_ingestion",
        "Write manifests for raw landing partitions with file counts, byte counts, row counts, snapshot IDs, and content hashes.",
        ["local_job", "k8s_job", "queue_worker", "cloud_function"],
        "Agents need deterministic landing-zone receipts before downstream parsing, indexing, or warehouse loads.",
        "RawLandingPartitionManifestRequest.v1",
        "RawLandingPartitionManifestReceipt.v1",
        ["local_job", "queue_worker", "k8s_job", "cloud_function"],
        ["CLI", "HTTP API", "MCP tool", "schedule"],
        "scan_landing_partition_or_table_metadata_and_emit_manifest_hash",
        "quarantine_partition_when_counts_or_schema_do_not_match_expected_contract",
        ["partition_key_present", "file_or_snapshot_count_recorded", "content_hash_present", "manifest_version_recorded"],
        "dataset_id + partition_key + manifest_hash",
        "retry_idempotent_manifest_scan_with_size_limits",
        "dead_letter_missing_partition_or_manifest_integrity_failure",
        {"secrets_required": "depends_on_storage_source", "forbidden": ["delete_landing_files", "rewrite_raw_data_without_approval", "skip_hashing_large_files_without_warning"]},
        ["dataset_id", "partition_key", "file_count", "byte_count", "row_count", "snapshot_id", "manifest_hash"],
        ["OpenReceiptHub", "OpenStateHub", "OpenVerificationHub", "OpenContextHub"],
        47,
        ["https://iceberg.apache.org/spec/", "https://docs.delta.io/delta-change-data-feed.html"],
        "The receipt becomes the handoff boundary from ingestion to transform.",
    ),
    action(
        "data.table_freshness_sla_monitor",
        "Table Freshness SLA Monitor",
        "context_freshness",
        "Check source freshness and table update timestamps against freshness SLAs and data interval expectations.",
        ["cron_worker", "cloud_function", "queue_worker", "dashboard_worker"],
        "Agents need freshness receipts before answering business questions or triggering downstream actions.",
        "TableFreshnessSLAMonitorRequest.v1",
        "TableFreshnessSLAMonitorReceipt.v1",
        ["cron_worker", "local_function", "cloud_function", "queue_worker"],
        ["schedule", "HTTP API", "MCP tool", "dashboard action"],
        "compare_source_freshness_artifacts_and_metadata_timestamps_to_sla_policy",
        "alert_or_hold_downstream_tasks_when_freshness_status_is_stale",
        ["dataset_id_present", "freshness_threshold_recorded", "observed_timestamp_recorded", "sla_decision_present"],
        "dataset_id + freshness_policy_version + time_bucket",
        "retry_metadata_fetch_with_backoff_and_previous_status",
        "dead_letter_missing_loaded_at_or_ambiguous_timezone",
        {"secrets_required": "depends_on_metadata_source", "forbidden": ["claim_freshness_without_loaded_at", "ignore_timezone", "run_stale_downstream_sync_without_policy"]},
        ["dataset_id", "observed_at", "loaded_at", "threshold", "freshness_status", "policy_version"],
        ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub"],
        49,
        ["https://docs.getdbt.com/reference/artifacts/sources-json", "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html", "https://docs.cloud.google.com/bigquery/docs/information-schema-intro"],
        "Freshness should be a capability, not a repeated manual check.",
    ),
    action(
        "data.dbt_artifact_run_receipt",
        "dbt Artifact Run Receipt",
        "data_validation",
        "Parse dbt manifest, run_results, and sources artifacts into model, test, freshness, lineage, and timing receipts.",
        ["local_job", "ci_job", "cloud_function", "queue_worker"],
        "Agents need dbt run evidence without loading entire artifact blobs into context.",
        "DbtArtifactRunReceiptRequest.v1",
        "DbtArtifactRunReceipt.v1",
        ["local_function", "local_job", "cloud_function", "queue_worker"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "parse_dbt_artifacts_and_join_nodes_results_sources_by_unique_id",
        "quarantine_artifacts_when_schema_version_or_invocation_id_conflicts",
        ["manifest_hash_present", "run_results_hash_present", "invocation_id_recorded", "node_result_counts_recorded"],
        "project_id + invocation_id + artifact_hash_set",
        "retry_parse_with_artifact_schema_version_selection",
        "dead_letter_missing_invocation_id_or_unsupported_artifact_version",
        {"secrets_required": False, "forbidden": ["execute_dbt_commands", "rewrite_artifacts", "ignore_failed_nodes"]},
        ["project_id", "invocation_id", "manifest_hash", "run_results_hash", "node_count", "failed_count", "freshness_count"],
        ["OpenReceiptHub", "OpenContextHub", "OpenVerificationHub", "OpenToolsHub"],
        49,
        ["https://docs.getdbt.com/reference/artifacts/manifest-json", "https://docs.getdbt.com/reference/artifacts/run-results-json", "https://docs.getdbt.com/reference/artifacts/sources-json"],
        "A high-value local quick demo using fixture artifacts.",
    ),
    action(
        "data.dbt_test_failure_triage",
        "dbt Test Failure Triage",
        "data_validation",
        "Normalize dbt test failures by model, column, severity, failure count, owner, and downstream impact.",
        ["local_function", "ci_job", "queue_worker", "cloud_function"],
        "Agents should triage test failures from artifacts and lineage rather than reading noisy build logs.",
        "DbtTestFailureTriageRequest.v1",
        "DbtTestFailureTriageReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "extract_failed_tests_from_run_results_and_join_manifest_metadata",
        "human_review_for_ignore_or_severity_override",
        ["failed_test_ids_present", "severity_recorded", "owner_or_tag_recorded_when_available", "ignore_not_auto_applied"],
        "project_id + invocation_id + failed_test_set_hash",
        "retry_artifact_parse_without_rerunning_tests",
        "dead_letter_missing_manifest_for_failed_tests",
        {"secrets_required": False, "forbidden": ["ignore_test_without_review", "rerun_destructive_build", "hide_failure_count"]},
        ["project_id", "invocation_id", "failed_test_count", "severity_counts", "owner_count", "impact_count"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        ["https://docs.getdbt.com/docs/build/data-tests", "https://docs.getdbt.com/reference/artifacts/run-results-json", "https://docs.getdbt.com/reference/artifacts/manifest-json"],
        "Pairs naturally with automated PR repair and downstream impact workers.",
    ),
    action(
        "data.quality_checkpoint_run_receipt",
        "Quality Checkpoint Run Receipt",
        "data_validation",
        "Run or ingest data-quality checkpoint results and normalize expectation, batch, success, and action outputs.",
        ["local_job", "queue_worker", "cloud_function", "cron_worker"],
        "Agents need checkpoint results and failure context before trusting a dataset or notifying owners.",
        "QualityCheckpointRunReceiptRequest.v1",
        "QualityCheckpointRunReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "cron_worker"],
        ["CLI", "HTTP API", "MCP tool", "schedule"],
        "run_or_parse_checkpoint_and_normalize_validation_results",
        "human_review_for_action_side_effects_such_as_notifications_or_ticket_creation",
        ["checkpoint_name_present", "validation_result_count_recorded", "success_status_recorded", "failed_expectations_recorded"],
        "checkpoint_name + batch_id + run_id + expectation_suite_hash",
        "retry_checkpoint_under_retry_budget_or_parse_existing_results",
        "dead_letter_missing_batch_or_checkpoint_not_fresh",
        {"secrets_required": "depends_on_datasource", "forbidden": ["notify_external_users_without_policy", "mutate_data_on_validation_failure", "ignore_checkpoint_staleness"]},
        ["checkpoint_name", "batch_id", "run_id", "success", "expectation_count", "failed_count", "actions_count"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenToolsHub"],
        49,
        ["https://docs.greatexpectations.io/docs/reference/api/Checkpoint_class", "https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview/"],
        "Useful for fixture-based local demos and production validation workers.",
    ),
    action(
        "data.lineage_event_capture",
        "Lineage Event Capture",
        "context_verification",
        "Capture OpenLineage-style run, job, input dataset, output dataset, and facet events into a lineage receipt.",
        ["webhook_handler", "queue_worker", "cloud_function", "local_function"],
        "Agents need lineage evidence for impact analysis instead of re-inferring dependencies from code every time.",
        "LineageEventCaptureRequest.v1",
        "LineageEventCaptureReceipt.v1",
        ["cloud_function", "queue_worker", "local_function", "k8s_job"],
        ["HTTP API", "MCP tool", "webhook", "SDK"],
        "validate_lineage_event_schema_and_store_run_job_dataset_facets",
        "quarantine_custom_facets_until_schema_or_policy_is_known",
        ["run_id_present", "job_namespace_and_name_present", "input_or_output_dataset_recorded", "event_type_present"],
        "producer + run_id + job_namespace + job_name + event_time",
        "retry_event_ingest_with_duplicate_suppression",
        "dead_letter_invalid_lineage_schema_or_missing_dataset_identity",
        {"secrets_required": False, "forbidden": ["trust_custom_facet_without_schema", "drop_dataset_namespace", "mutate_catalog_without_receipt"]},
        ["producer", "run_id", "job_namespace", "job_name", "event_type", "input_count", "output_count", "facet_count"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenContextHub", "OpenVerificationHub"],
        50,
        ["https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.md", "https://docs.open-metadata.org/latest/how-to-guides/data-lineage"],
        "Lineage capture is a core Teleon capability for impact-aware agents.",
    ),
    action(
        "data.catalog_metadata_sync",
        "Catalog Metadata Sync",
        "data_ingestion",
        "Sync datasets, owners, tags, descriptions, lineage, contracts, and quality metadata into a catalog receipt.",
        ["cron_worker", "queue_worker", "cloud_function", "local_job"],
        "Agents need source-backed metadata context without crawling every warehouse and BI system directly.",
        "CatalogMetadataSyncRequest.v1",
        "CatalogMetadataSyncReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "local_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "read_catalog_metadata_source_and_emit_normalized_asset_records",
        "human_review_for_owner_tag_or_pii_classification_changes",
        ["asset_identity_present", "owner_or_unknown_recorded", "source_system_recorded", "sync_receipt_written"],
        "catalog + source_system + asset_id + metadata_version",
        "retry_paged_metadata_fetch_with_checkpoint",
        "dead_letter_missing_asset_identity_or_ambiguous_owner_mapping",
        {"secrets_required": "depends_on_catalog_source", "forbidden": ["overwrite_owner_without_review", "hide_pii_tag", "invent_descriptions"]},
        ["catalog", "source_system", "asset_count", "owner_count", "tag_count", "lineage_edge_count", "sync_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenEnrichmentHub"],
        48,
        ["https://docs.datahub.com/", "https://docs.open-metadata.org/latest/how-to-guides/data-lineage"],
        "Metadata sync feeds the action catalog with governed context.",
    ),
    action(
        "data.pii_column_classification_review",
        "PII Column Classification Review",
        "security_compliance",
        "Detect or ingest PII classifications for columns and route uncertain or high-risk classifications to review.",
        ["local_function", "queue_worker", "cron_worker", "cloud_function"],
        "Agents should not expose or sync sensitive columns without classification receipts and review gates.",
        "PIIColumnClassificationReviewRequest.v1",
        "PIIColumnClassificationReviewReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "compare_catalog_tags_column_names_and_sample_policy_to_classification_rules",
        "human_review_for_sensitive_or_uncertain_columns",
        ["column_identity_present", "classification_recorded", "confidence_or_source_recorded", "review_required_for_sensitive_fields"],
        "dataset_id + column_name_hash + classification_policy_version",
        "retry_metadata_only_classification_without_sampling_when_scope_denied",
        "dead_letter_unapproved_sampling_or_conflicting_classifications",
        {"secrets_required": "depends_on_sampling_policy", "forbidden": ["sample_sensitive_data_without_approval", "sync_pii_without_policy", "drop_classification_source"]},
        ["dataset_id", "column_hash", "classification", "confidence", "source", "review_required"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        47,
        ["https://docs.datahub.com/", "https://docs.open-metadata.org/latest/how-to-guides/data-lineage"],
        "Classification is a gate for reverse ETL, analytics events, and agent context.",
    ),
    action(
        "data.warehouse_query_cost_guard",
        "Warehouse Query Cost Guard",
        "devops_sre",
        "Estimate or observe warehouse query cost, bytes scanned, warehouse usage, and query history before allowing expensive agent-generated SQL.",
        ["local_function", "cloud_function", "query_proxy", "cron_worker"],
        "Agents need a cost/freshness guard before generating or running large warehouse queries.",
        "WarehouseQueryCostGuardRequest.v1",
        "WarehouseQueryCostGuardReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "human_review"],
        ["HTTP API", "MCP tool", "SDK", "dashboard action"],
        "read_query_plan_or_history_metadata_and_apply_cost_budget_policy",
        "human_review_for_queries_exceeding_budget_or_missing_partition_filter",
        ["query_hash_present", "budget_policy_recorded", "cost_or_bytes_estimate_recorded", "decision_present"],
        "warehouse + query_hash + budget_policy_version",
        "no_retry_for_budget_denial_without_query_change",
        "dead_letter_missing_query_identity_or_unknown_cost_units",
        {"secrets_required": "depends_on_warehouse", "forbidden": ["execute_unbounded_query_without_budget", "hide_cost_estimate", "bypass_partition_filter_policy"]},
        ["warehouse", "query_hash", "estimated_bytes", "estimated_cost", "budget", "decision", "policy_version"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"],
        49,
        ["https://docs.cloud.google.com/bigquery/docs/information-schema-intro", "https://docs.snowflake.com/en/sql-reference/info-schema"],
        "Important once agents start writing SQL against real warehouses.",
    ),
    action(
        "data.backfill_plan_dry_run",
        "Backfill Plan Dry Run",
        "workflow_orchestration",
        "Generate a dry-run plan for backfills including intervals, existing run states, concurrency, ordering, and reprocessing behavior.",
        ["local_function", "workflow_worker", "cloud_function", "human_review"],
        "Agents must not launch backfills without showing the exact intervals, states, cost, and concurrency consequences.",
        "BackfillPlanDryRunRequest.v1",
        "BackfillPlanDryRunReceipt.v1",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "compute_backfill_intervals_and_existing_run_state_without_creating_runs",
        "human_review_before_creating_or_clearing_runs",
        ["dag_or_job_id_present", "interval_count_recorded", "reprocessing_behavior_recorded", "dry_run_only_flag_present"],
        "orchestrator + dag_or_job_id + interval_range + reprocessing_policy",
        "retry_metadata_fetch_without_creating_runs",
        "dead_letter_missing_schedule_or_overlapping_active_runs",
        {"secrets_required": "depends_on_orchestrator", "forbidden": ["create_backfill_without_dry_run", "clear_successful_runs_without_review", "ignore_max_active_runs"]},
        ["orchestrator", "job_id", "interval_start", "interval_end", "interval_count", "reprocessing_behavior", "max_active_runs"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenToolsHub"],
        50,
        ["https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html", "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html"],
        "A clean example of Teleon separating plan/evidence from mutation.",
    ),
    action(
        "data.partition_materialization_receipt",
        "Partition Materialization Receipt",
        "workflow_orchestration",
        "Record asset partition materializations, partition keys, run IDs, upstream partitions, and freshness status.",
        ["orchestrator_worker", "queue_worker", "cloud_function", "local_job"],
        "Agents need partition-level materialization evidence before deciding what to rebuild or query.",
        "PartitionMaterializationReceiptRequest.v1",
        "PartitionMaterializationReceipt.v1",
        ["queue_worker", "local_function", "cloud_function", "durable_workflow"],
        ["HTTP API", "MCP tool", "CLI", "schedule"],
        "read_asset_partition_materialization_events_and_normalize_partition_state",
        "route_missing_or_failed_partitions_to_review_or_backfill_plan",
        ["asset_id_present", "partition_key_present", "run_id_recorded", "materialization_status_present"],
        "orchestrator + asset_id + partition_key + run_id",
        "retry_event_read_with_duplicate_suppression",
        "dead_letter_missing_partition_key_or_conflicting_materialization_state",
        {"secrets_required": "depends_on_orchestrator", "forbidden": ["materialize_partition_without_policy", "hide_failed_partition", "rewrite_partition_state"]},
        ["orchestrator", "asset_id", "partition_key", "run_id", "status", "upstream_partition_count", "freshness_status"],
        ["OpenStateHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenToolsHub"],
        48,
        ["https://docs.dagster.io/", "https://release-1-5-9.dagster.dagster-docs.io/concepts/partitions-schedules-sensors/partitioning-assets"],
        "Partition receipts are a natural bridge between orchestration and data freshness.",
    ),
    action(
        "data.reverse_etl_sync_gate",
        "Reverse ETL Sync Gate",
        "data_validation",
        "Gate warehouse-to-SaaS syncs by source freshness, row counts, destination mode, PII policy, approval state, and error budget.",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        "Agents should not push warehouse data into operational tools without a policy and quality gate.",
        "ReverseETLSyncGateRequest.v1",
        "ReverseETLSyncGateReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["HTTP API", "MCP tool", "dashboard action", "webhook"],
        "validate_source_model_freshness_mapping_destination_mode_and_approval_status",
        "human_review_for_new_destination_pii_fields_or_destructive_sync_mode",
        ["source_model_present", "destination_present", "sync_mode_recorded", "pii_policy_checked", "gate_decision_present"],
        "reverse_etl_platform + sync_id + source_model_hash + policy_version",
        "retry_gate_metadata_fetch_without_triggering_sync",
        "dead_letter_missing_destination_mapping_or_pii_policy_conflict",
        {"secrets_required": True, "forbidden": ["trigger_sync_without_gate", "sync_pii_without_approval", "delete_destination_records_without_review"]},
        ["platform", "sync_id", "source_model_hash", "destination", "sync_mode", "row_count", "decision", "review_required"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenToolsHub"],
        47,
        ["https://docs.getcensus.com/syncs/overview", "https://hightouch.com/platform/reverse-etl"],
        "Reverse ETL is high-value and high-risk because it mutates operational systems.",
    ),
    action(
        "data.analytics_tracking_plan_validate",
        "Analytics Tracking Plan Validate",
        "data_validation",
        "Validate analytics events against tracking-plan schemas and record invalid event names, properties, types, and versions.",
        ["edge_function", "queue_worker", "cloud_function", "local_function"],
        "Agents need event-schema receipts before trusting product analytics or modifying instrumentation.",
        "AnalyticsTrackingPlanValidateRequest.v1",
        "AnalyticsTrackingPlanValidateReceipt.v1",
        ["local_function", "edge_function", "cloud_function", "queue_worker"],
        ["HTTP API", "MCP tool", "SDK", "webhook"],
        "validate_event_payload_against_tracking_plan_json_schema_or_spec",
        "quarantine_unknown_events_or_route_breaking_schema_changes_to_review",
        ["event_name_present", "tracking_plan_version_recorded", "validation_result_present", "invalid_properties_recorded_when_failed"],
        "source_id + event_name + tracking_plan_version + event_hash",
        "retry_schema_fetch_with_cached_tracking_plan",
        "dead_letter_missing_event_name_or_unknown_tracking_plan_version",
        {"secrets_required": False, "forbidden": ["silently_accept_unknown_event", "send_pii_property_without_policy", "auto_change_tracking_plan_without_review"]},
        ["source_id", "event_name", "tracking_plan_version", "valid", "invalid_property_count", "event_hash"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenToolsHub"],
        49,
        ["https://www.rudderstack.com/docs/", "https://www.rudderstack.com/learn/data-strategy/tracking-plans-as-code/", "https://segment-docs.netlify.app/docs/protocols/tracking-plan/create/"],
        "A good quick-demo candidate using fixture schemas and event payloads.",
    ),
    action(
        "data.metric_semantic_contract_check",
        "Metric Semantic Contract Check",
        "data_validation",
        "Validate metrics, dimensions, grains, filters, owners, and semantic-layer references against declared analytics contracts.",
        ["local_function", "ci_job", "cloud_function", "catalog_worker"],
        "Agents need metric contracts before generating dashboards, reports, or business recommendations.",
        "MetricSemanticContractCheckRequest.v1",
        "MetricSemanticContractCheckReceipt.v1",
        ["local_function", "ci_job", "cloud_function", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "compare_metric_definitions_to_model_catalog_and_semantic_contract_rules",
        "human_review_for_metric_definition_change_or_owner_conflict",
        ["metric_id_present", "owner_or_unknown_recorded", "grain_recorded", "contract_decision_present"],
        "semantic_layer + metric_id + contract_hash + model_manifest_hash",
        "retry_metadata_parse_without_query_execution",
        "dead_letter_missing_metric_identity_or_conflicting_definition",
        {"secrets_required": False, "forbidden": ["change_metric_definition_without_review", "invent_owner", "execute_unbounded_metric_query"]},
        ["semantic_layer", "metric_id", "contract_hash", "owner", "grain", "dimension_count", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenContextHub", "OpenReviewHub"],
        46,
        ["https://docs.getdbt.com/", "https://docs.datahub.com/"],
        "This keeps agent-generated BI from drifting away from governed metrics.",
    ),
    action(
        "data.dashboard_lineage_impact_pack",
        "Dashboard Lineage Impact Pack",
        "context_verification",
        "Package downstream dashboards, owners, usage, lineage edges, and freshness/test status for a proposed data change.",
        ["catalog_worker", "queue_worker", "cloud_function", "local_job"],
        "Agents need impact evidence before editing models, dropping columns, or changing metrics.",
        "DashboardLineageImpactPackRequest.v1",
        "DashboardLineageImpactPackReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "traverse_catalog_lineage_from_changed_asset_to_downstream_dashboards_and_owners",
        "human_review_for_high_usage_or_executive_dashboard_impact",
        ["changed_asset_present", "downstream_asset_count_recorded", "owner_count_recorded", "high_impact_flag_present"],
        "catalog + changed_asset_id + lineage_snapshot_hash + impact_policy_version",
        "retry_lineage_traversal_with_depth_limit",
        "dead_letter_lineage_cycle_or_missing_owner_for_high_impact_asset",
        {"secrets_required": "depends_on_catalog_source", "forbidden": ["drop_or_rename_column_without_impact_review", "hide_high_usage_dashboard", "invent_lineage_edge"]},
        ["catalog", "changed_asset_id", "downstream_count", "dashboard_count", "owner_count", "high_impact", "lineage_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub"],
        47,
        ["https://docs.open-metadata.org/latest/how-to-guides/data-lineage", "https://docs.datahub.com/"],
        "This is a practical guard before agent-authored model or schema changes.",
    ),
    action(
        "data.table_snapshot_manifest_compare",
        "Table Snapshot Manifest Compare",
        "context_verification",
        "Compare lakehouse table snapshots, manifests, commit versions, and row/file statistics to explain changed data.",
        ["local_job", "k8s_job", "queue_worker", "cloud_function"],
        "Agents need table snapshot receipts before explaining deltas, audit trails, or backfill scope.",
        "TableSnapshotManifestCompareRequest.v1",
        "TableSnapshotManifestCompareReceipt.v1",
        ["local_job", "k8s_job", "queue_worker", "cloud_function"],
        ["CLI", "HTTP API", "MCP tool", "schedule"],
        "read_table_metadata_snapshots_and_compare_manifest_or_commit_versions",
        "human_review_for_snapshot_expiration_time_travel_or_destructive_rewrite",
        ["old_snapshot_present", "new_snapshot_present", "changed_files_or_versions_recorded", "table_format_recorded"],
        "table_id + old_snapshot_id + new_snapshot_id + parser_version",
        "retry_metadata_read_with_snapshot_retention_warning",
        "dead_letter_snapshot_expired_or_manifest_integrity_failure",
        {"secrets_required": "depends_on_storage_source", "forbidden": ["expire_snapshots_without_review", "rewrite_table_history", "ignore_retention_warning"]},
        ["table_id", "table_format", "old_snapshot", "new_snapshot", "changed_file_count", "commit_version", "retention_warning"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenStateHub", "OpenOptimizationHub"],
        48,
        ["https://iceberg.apache.org/spec/", "https://docs.delta.io/delta-change-data-feed.html", "https://docs.databricks.com/aws/en/delta/delta-change-data-feed"],
        "Snapshot comparison gives agents a bounded way to reason about data movement.",
    ),
]


QUARANTINE = [
    {
        "item": "full refresh, backfill, cursor reset, or state rewrite without dry-run and approval",
        "url": "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html",
        "reason": "Backfills and state resets can overwrite, duplicate, or replay large volumes of data.",
        "risk": "destructive",
        "safe_alternative": "Generate dry-run interval/state receipts, estimate impact, and require human approval before execution.",
    },
    {
        "item": "production schema auto-alter or column drop from drift detection alone",
        "url": "https://docs.cloud.google.com/bigquery/docs/information-schema-intro",
        "reason": "Metadata drift detection is evidence, not authorization to mutate production tables.",
        "risk": "destructive",
        "safe_alternative": "Emit schema-drift receipts and route breaking changes through review and migration plans.",
    },
    {
        "item": "reverse ETL sync to operational SaaS without freshness, PII, and approval gates",
        "url": "https://docs.getcensus.com/syncs/overview",
        "reason": "Reverse ETL mutates customer-facing or revenue-facing systems and can leak sensitive data.",
        "risk": "privacy",
        "safe_alternative": "Use source freshness, PII classification, destination-mode, row-count, and approval gates before sync.",
    },
    {
        "item": "unbounded agent-generated warehouse query without cost guard",
        "url": "https://docs.cloud.google.com/bigquery/docs/information-schema-intro",
        "reason": "Generated SQL can scan large tables, leak sensitive data, or exceed budget.",
        "risk": "destructive",
        "safe_alternative": "Require query cost estimates, partition-filter checks, and budget receipts before execution.",
    },
    {
        "item": "analytics event or tracking-plan change that silently accepts unknown PII fields",
        "url": "https://www.rudderstack.com/learn/data-strategy/tracking-plans-as-code/",
        "reason": "Event-schema drift can pollute analytics and leak sensitive fields into downstream tools.",
        "risk": "privacy",
        "safe_alternative": "Validate events against versioned tracking plans and quarantine unknown events or sensitive properties.",
    },
]


NEW_PATTERNS = [
    "connector catalog snapshot",
    "incremental sync state receipt",
    "CDC offset lag monitor",
    "schema drift detect",
    "raw landing partition manifest",
    "table freshness SLA monitor",
    "dbt artifact run receipt",
    "dbt test failure triage",
    "quality checkpoint run receipt",
    "lineage event capture",
    "catalog metadata sync",
    "PII column classification review",
    "warehouse query cost guard",
    "backfill plan dry run",
    "partition materialization receipt",
    "reverse ETL sync gate",
    "analytics tracking plan validate",
    "metric semantic contract check",
    "dashboard lineage impact pack",
    "table snapshot manifest compare",
]


def read_json(path: Path) -> object:
    with path.open() as fh:
        return json.load(fh)


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n")


def read_jsonl(path: Path) -> list[dict[str, object]]:
    entries = []
    with path.open() as fh:
        for line in fh:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def write_jsonl(path: Path, entries: list[dict[str, object]]) -> None:
    path.write_text("".join(json.dumps(entry, separators=(",", ":")) + "\n" for entry in entries))


def update_sources() -> list[dict[str, object]]:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path)
    existing = {item["source_id"] for item in data["sources"]}
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
    write_json(path, data)
    return data["sources"]


def update_catalog() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    entries = read_jsonl(path)
    existing = {entry["action_id"] for entry in entries}
    for entry in ACTIONS:
        if entry["action_id"] not in existing:
            entries.append(entry)
            existing.add(entry["action_id"])
    write_jsonl(path, entries)
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for entry in entries:
            writer.writerow(
                {
                    "action_id": entry["action_id"],
                    "display_name": entry["display_name"],
                    "category": entry["category"],
                    "teleon_fit_score": entry["teleon_fit_score"],
                    "primary_runtime": entry["runtime_classes"][0] if entry.get("runtime_classes") else "",
                    "source_count": len(entry.get("source_urls", [])),
                }
            )
    return entries


def update_quarantine() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path)
    existing = {item["item"] for item in data["items"]}
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
    write_json(path, data)
    return data["items"]


def update_patterns() -> None:
    path = ROOT / "catalog" / "agent-tool-patterns.json"
    data = read_json(path)
    seen = set(data["patterns"])
    for pattern in NEW_PATTERNS:
        if pattern not in seen:
            data["patterns"].append(pattern)
            seen.add(pattern)
    write_json(path, data)


def markdown_table(entries: list[dict[str, object]]) -> str:
    lines = ["| Action | Score | Category | Runtime | Why |", "| --- | --- | --- | --- | --- |"]
    for entry in entries:
        lines.append(f"| `{entry['action_id']}` | {entry['teleon_fit_score']} | {entry['category']} | {entry['runtime_classes'][0]} | {entry['one_liner']} |")
    return "\n".join(lines)


def write_ranked_reports(entries: list[dict[str, object]]) -> None:
    ranked = sorted(entries, key=lambda e: (-int(e["teleon_fit_score"]), -int(e.get("scores", {}).get("demoability", 0)), str(e["action_id"])))
    (ROOT / "reports" / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\nRanked from the full append-only catalog by `TeleonFitScore`, then demoability.\n\n"
        + markdown_table(ranked[:50])
        + "\n"
    )
    agent_candidates = [
        e
        for e in ranked
        if "MCP tool" in e.get("agent_interfaces", [])
        or "HTTP API" in e.get("agent_interfaces", [])
        or "SDK" in e.get("agent_interfaces", [])
    ]
    (ROOT / "reports" / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\nAgent-facing candidates that should become stable tools instead of being re-solved with tokens.\n\n"
        + markdown_table(agent_candidates[:20])
        + "\n"
    )
    quick = [
        e
        for e in ranked
        if e.get("security_policy", {}).get("secrets_required") in (False, "false")
        and e.get("runtime_classes", [""])[0] != "human_review"
    ]
    (ROOT / "reports" / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\nCandidates that can plausibly be demonstrated locally with fixtures, public sources, or no production secrets.\n\n"
        + markdown_table(quick[:20])
        + "\n"
    )


def write_batch_report(entries: list[dict[str, object]]) -> None:
    batch_ids = {entry["action_id"] for entry in ACTIONS}
    batch = [entry for entry in entries if entry["action_id"] in batch_ids]
    text = f"""# Data Engineering Analytics Worker Actions

Batch completed: `{NOW}`

This batch expands the catalog into ELT, CDC, data quality, lineage, catalog,
warehouse, orchestration, reverse-ETL, and analytics-event worker actions.

## Sources Searched

- Airbyte, dlt, Singer/Meltano, Debezium, Delta Lake, and Databricks CDF docs.
- dbt manifest, run_results, sources, freshness, and data-test docs.
- Great Expectations checkpoint and validation workflow docs.
- OpenLineage spec, DataHub docs, and OpenMetadata lineage docs.
- BigQuery INFORMATION_SCHEMA, Snowflake Information Schema, and Snowflake Access History docs.
- Apache Iceberg spec and lakehouse snapshot/change-feed docs.
- Airflow backfill/DAG-run docs and Dagster partition docs.
- Census and Hightouch reverse-ETL sources.
- RudderStack and Segment tracking-plan/schema validation sources.

## New Actions Added

{markdown_table(batch)}

## Top Teleon Candidates

- `data.incremental_sync_state_receipt`
- `data.schema_drift_detect`
- `data.lineage_event_capture`
- `data.backfill_plan_dry_run`
- `data.cdc_offset_lag_monitor`
- `data.table_freshness_sla_monitor`
- `data.dbt_artifact_run_receipt`
- `data.quality_checkpoint_run_receipt`
- `data.warehouse_query_cost_guard`
- `data.analytics_tracking_plan_validate`

## Runtime Decomposition

- `local_function` / `local_job`: dbt artifact parsing, SARIF-like data result parsing, schema diffing, metric contract checks.
- `cron_worker`: freshness checks, catalog syncs, connector catalog snapshots, warehouse cost summaries.
- `queue_worker`: incremental sync receipts, CDC lag, lineage event capture, quality result routing.
- `cloud_function`: webhook/API intake for syncs, tracking events, reverse-ETL gates, metadata updates.
- `durable_workflow`: backfill planning, reverse-ETL approval, large sync orchestration.
- `human_review`: cursor reset, full refresh, schema mutation, PII sync, destructive destination updates.

## Quarantine Items Added

- full refresh, backfill, cursor reset, or state rewrite without dry-run and approval
- production schema auto-alter or column drop from drift detection alone
- reverse ETL sync to operational SaaS without freshness, PII, and approval gates
- unbounded agent-generated warehouse query without cost guard
- analytics event or tracking-plan change that silently accepts unknown PII fields

## Honest Gaps

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No connector, warehouse, orchestrator, catalog, data-quality engine, or reverse-ETL tool was installed or run.
- Entries are source-backed candidate actions; live adapters and harnesses need separate implementation and approval.

Next research slice: AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions.
"""
    (ROOT / "reports" / "data-engineering-analytics-worker-actions.md").write_text(text)


def write_executive_summary(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: nine bounded research batches complete.

Completed slices:

1. cloud functions and Kubernetes workers
2. MCP Registry and read-only agent-facing worker wrappers
3. n8n/Zapier workflow templates and common business automation patterns
4. schema-bound agent and tool ecosystems
5. document processing and RAG ingestion repos
6. official free/limited LLM endpoint due diligence with quarantine
7. domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations
8. DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture
9. data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions

The catalog now contains {len(entries)} source-backed `CapabilityAction`
candidates, {len(quarantine)} quarantine exclusions, and {len(sources)} source
registry entries.

The strongest Teleon candidates now include incremental sync state receipts,
schema drift detection, lineage event capture, backfill dry-run planning, CDC
lag monitoring, table freshness SLA checks, dbt artifact run receipts, quality
checkpoint receipts, warehouse query cost guards, analytics tracking-plan
validation, artifact attestation verification, secret-scanning alert routing,
OSV vulnerability batch checks, workflow-run snapshots, IAM policy diff review,
cloud audit evidence packs, sanctions source refresh, SMART/FHIR scope gates,
MCP tool visibility policy, structured-output validation, and source-handle
checks.

Strategic finding:

Repeatable worker actions are a better unit of standardization than individual
provider examples. Cloud functions, K8s jobs, queues, durable workflows, MCP
tools, schema-bound skills, document/RAG systems, LLM endpoint routers, domain
SaaS APIs, CI/CD systems, data pipelines, data catalogs, warehouses, lakehouse
tables, orchestration systems, and analytics event systems all expose recurring
action shapes: webhook intake, scheduled refresh, source snapshot, evidence
packing, dry-run planning, state receipts, lineage capture, policy gating,
idempotent queue work, and approval-gated execution.

The data-engineering batch reinforces the same boundary: agents can collect
sync state, validate schemas, read artifacts, inspect lineage, and prepare
backfill/reverse-ETL plans, but must not autonomously reset cursors, full
refresh tables, alter schemas, sync PII into operational tools, or run
unbounded warehouse queries without policy and review.

No packages were installed. No containers, cloud resources, secrets, paid APIs,
or untrusted code were used. No provider API, connector, warehouse, catalog,
orchestrator, data-quality engine, reverse-ETL tool, cloud account, scanner,
cluster, incident tool, healthcare API, financial API, CRM API, support API,
shipping API, or LLM provider API was called.
"""
    )


def write_quarantine_report(quarantine: list[dict[str, object]]) -> None:
    (ROOT / "reports" / "quarantine-report.md").write_text(
        f"""# Quarantine Report

Current quarantine items: `{len(quarantine)}`.

## Existing Exclusions

- shared-key LLM endpoints
- paywall or private scraping workers
- destructive infrastructure automation without approval
- secret-logging demos

## MCP-Specific Exclusions

- auto-install unreviewed MCP server
- unrestricted stdio MCP server with shell or filesystem access
- remote MCP server without auth or Origin validation
- MCP token passthrough or token logging
- MCP prompt or tool description injection normalized as a skill

## LLM Endpoint Exclusions

- curated free-LLM list entry without official provider verification
- shared or community LLM API key for free inference
- unlimited free LLM proxy or bypass endpoint
- paid-required endpoint mislabeled as free

## Domain-Specific Business Exclusions

- automatic collections, refunds, payment retries, or subscription changes without approval
- PHI or claims data movement without authorization, consent, or BAA review
- sanctions match auto-clear or auto-block without human review
- legal advice, filing, or signature routing without attorney or customer approval
- tariff classification or customs filing without broker or human review

## DevOps, Security, And Compliance Exclusions

- auto-merge, deploy, rollback, or rerun based on partial CI status
- raw secret export or agent-visible secret scanning payload
- IAM privilege expansion or cloud remediation without review
- Kubernetes admission enforcement or fail-open policy changes without dry-run evidence
- incident auto-resolve, suppress, or page-external action without routing policy

## Data Engineering And Analytics Exclusions

- full refresh, backfill, cursor reset, or state rewrite without dry-run and approval
- production schema auto-alter or column drop from drift detection alone
- reverse ETL sync to operational SaaS without freshness, PII, and approval gates
- unbounded agent-generated warehouse query without cost guard
- analytics event or tracking-plan change that silently accepts unknown PII fields

The side agent should preserve unsafe discoveries in quarantine instead of
normalizing them into usable catalog entries.
"""
    )


def append_once(path: Path, marker: str, text: str) -> None:
    current = path.read_text() if path.exists() else ""
    if marker not in current:
        path.write_text(current.rstrip() + "\n\n" + text.strip() + "\n")


def update_notes_logs_state(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    append_once(
        ROOT / "sources" / "source-notes.md",
        "## Batch 9 - Data engineering analytics worker actions",
        """## Batch 9 - Data engineering analytics worker actions

Primary-source sweep for data engineering and analytics worker actions:

- Airbyte, dlt, Singer/Meltano, Debezium, Delta Lake, and Databricks CDF.
- dbt artifacts, tests, and freshness docs.
- Great Expectations checkpoints and validation workflows.
- OpenLineage, DataHub, and OpenMetadata.
- BigQuery, Snowflake, Iceberg, Airflow, Dagster, Census, Hightouch, RudderStack, and Segment.

No live connector, warehouse, catalog, orchestrator, quality engine, reverse-ETL,
analytics, or provider API was called. Sources were used as public
documentation and candidate-contract evidence only.""",
    )
    append_once(
        ROOT / ".agent" / "research-log.md",
        "## Batch 9 - Data engineering analytics worker actions",
        f"""## Batch 9 - Data engineering analytics worker actions

Completed: `{NOW}`

Research slice: data engineering, warehouse, ELT, reverse-ETL, data quality,
lineage, and analytics worker actions.

New actions added: 20.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/data-engineering-analytics-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Data pipelines repeat the same worker shapes: catalog snapshot, incremental
  state receipt, CDC lag monitor, schema-drift detector, artifact parser,
  checkpoint runner, lineage capture, cost guard, dry-run planner, and
  reverse-ETL gate.
- The key boundary is stateful/destructive data movement: cursor reset, full
  refresh, schema alter/drop, PII sync, destination deletion, and unbounded
  warehouse queries require policy and review.

Current counts:

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No connector, warehouse, orchestrator, catalog, data-quality engine, reverse-ETL
  tool, or analytics tool was installed, executed, or queried.

Next research slice: AI operations, model evaluation, prompt/version
management, human review, labeling, feedback, and agent-eval worker actions.""",
    )

    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path)
    state["current_slice"] = "data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions"
    state["last_batch_completed_at"] = NOW
    state["catalog_entries"] = len(entries)
    state["quarantine_items"] = len(quarantine)
    state["batch_9"] = {
        "slice": "data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions",
        "new_actions": 20,
        "new_quarantine_items": 5,
        "primary_report": "reports/data-engineering-analytics-worker-actions.md",
        "source_focus": [
            "Airbyte, dlt, Singer/Meltano, Debezium, Delta Lake, and Databricks CDF",
            "dbt artifacts, data tests, and source freshness",
            "Great Expectations checkpoints and validation workflows",
            "OpenLineage, DataHub, and OpenMetadata",
            "BigQuery, Snowflake, Apache Iceberg, Airflow, and Dagster",
            "Census, Hightouch, RudderStack, and Segment tracking plans",
        ],
    }
    state["next_slice"] = "AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions"
    if "AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions" not in state.get("recommended_batch_order", []):
        state["recommended_batch_order"].append("AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions")
    write_json(state_path, state)

    append_once(
        WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md",
        "## Batch 9",
        f"""## Batch 9

Completed data engineering, warehouse, ELT, reverse-ETL, data quality, lineage,
and analytics worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/data-engineering-analytics-worker-actions.md
```

New high-fit data candidates:

- `data.incremental_sync_state_receipt`
- `data.schema_drift_detect`
- `data.lineage_event_capture`
- `data.backfill_plan_dry_run`
- `data.cdc_offset_lag_monitor`
- `data.table_freshness_sla_monitor`
- `data.dbt_artifact_run_receipt`
- `data.quality_checkpoint_run_receipt`
- `data.warehouse_query_cost_guard`
- `data.analytics_tracking_plan_validate`

New quarantine exclusions:

- full refresh, backfill, cursor reset, or state rewrite without dry-run and approval
- production schema auto-alter or column drop from drift detection alone
- reverse ETL sync to operational SaaS without freshness, PII, and approval gates
- unbounded agent-generated warehouse query without cost guard
- analytics event or tracking-plan change that silently accepts unknown PII fields

Next recommended slice:

```text
AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions
```""",
    )


def main() -> None:
    sources = update_sources()
    entries = update_catalog()
    quarantine = update_quarantine()
    update_patterns()
    write_ranked_reports(entries)
    write_batch_report(entries)
    write_executive_summary(entries, quarantine, sources)
    write_quarantine_report(quarantine)
    update_notes_logs_state(entries, quarantine, sources)
    print(
        json.dumps(
            {
                "batch": 9,
                "entries": len(entries),
                "sources": len(sources),
                "quarantine": len(quarantine),
                "new_actions": len(ACTIONS),
                "new_sources": len(SOURCES),
                "new_quarantine": len(QUARANTINE),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
