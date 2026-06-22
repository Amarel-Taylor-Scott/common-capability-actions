# Data Engineering Analytics Worker Actions

Batch completed: `2026-06-09T16:41:51Z`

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

| Action | Score | Category | Runtime | Why |
| --- | --- | --- | --- | --- |
| `data.connector_catalog_snapshot` | 48 | data_ingestion | local_function | Snapshot available source/sink connectors, stream names, catalog metadata, supported sync modes, and connector capability receipts. |
| `data.incremental_sync_state_receipt` | 50 | data_ingestion | queue_worker | Record cursor, state, primary key, write disposition, loaded row counts, and high-water marks for incremental ELT syncs. |
| `data.cdc_offset_lag_monitor` | 49 | context_freshness | cron_worker | Monitor CDC offsets, source commit versions, event timestamps, and downstream lag for change-data pipelines. |
| `data.schema_drift_detect` | 50 | data_validation | local_function | Compare source, landing, warehouse, and catalog schemas to detect added, removed, renamed, or type-changed fields. |
| `data.raw_landing_partition_manifest` | 47 | data_ingestion | local_job | Write manifests for raw landing partitions with file counts, byte counts, row counts, snapshot IDs, and content hashes. |
| `data.table_freshness_sla_monitor` | 49 | context_freshness | cron_worker | Check source freshness and table update timestamps against freshness SLAs and data interval expectations. |
| `data.dbt_artifact_run_receipt` | 49 | data_validation | local_function | Parse dbt manifest, run_results, and sources artifacts into model, test, freshness, lineage, and timing receipts. |
| `data.dbt_test_failure_triage` | 48 | data_validation | local_function | Normalize dbt test failures by model, column, severity, failure count, owner, and downstream impact. |
| `data.quality_checkpoint_run_receipt` | 49 | data_validation | local_job | Run or ingest data-quality checkpoint results and normalize expectation, batch, success, and action outputs. |
| `data.lineage_event_capture` | 50 | context_verification | cloud_function | Capture OpenLineage-style run, job, input dataset, output dataset, and facet events into a lineage receipt. |
| `data.catalog_metadata_sync` | 48 | data_ingestion | cron_worker | Sync datasets, owners, tags, descriptions, lineage, contracts, and quality metadata into a catalog receipt. |
| `data.pii_column_classification_review` | 47 | security_compliance | local_function | Detect or ingest PII classifications for columns and route uncertain or high-risk classifications to review. |
| `data.warehouse_query_cost_guard` | 49 | devops_sre | local_function | Estimate or observe warehouse query cost, bytes scanned, warehouse usage, and query history before allowing expensive agent-generated SQL. |
| `data.backfill_plan_dry_run` | 50 | workflow_orchestration | local_function | Generate a dry-run plan for backfills including intervals, existing run states, concurrency, ordering, and reprocessing behavior. |
| `data.partition_materialization_receipt` | 48 | workflow_orchestration | queue_worker | Record asset partition materializations, partition keys, run IDs, upstream partitions, and freshness status. |
| `data.reverse_etl_sync_gate` | 47 | data_validation | queue_worker | Gate warehouse-to-SaaS syncs by source freshness, row counts, destination mode, PII policy, approval state, and error budget. |
| `data.analytics_tracking_plan_validate` | 49 | data_validation | local_function | Validate analytics events against tracking-plan schemas and record invalid event names, properties, types, and versions. |
| `data.metric_semantic_contract_check` | 46 | data_validation | local_function | Validate metrics, dimensions, grains, filters, owners, and semantic-layer references against declared analytics contracts. |
| `data.dashboard_lineage_impact_pack` | 47 | context_verification | local_function | Package downstream dashboards, owners, usage, lineage edges, and freshness/test status for a proposed data change. |
| `data.table_snapshot_manifest_compare` | 48 | context_verification | local_job | Compare lakehouse table snapshots, manifests, commit versions, and row/file statistics to explain changed data. |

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
