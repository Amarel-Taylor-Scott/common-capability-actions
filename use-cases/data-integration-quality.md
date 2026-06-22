# Data Integration / ETL / Reverse ETL / CDC / Data Quality Use Cases

## Batch 56 Expansion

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

- `data.connector_catalog_manifest_packet`
- `data.source_stream_schema_selection_packet`
- `data.incremental_cursor_state_packet`
- `data.full_refresh_backfill_plan_packet`
- `data.sync_mode_policy_packet`
- `data.tap_target_contract_packet`
- `data.pipeline_secret_config_packet`
- `data.schema_drift_detection_packet`
- `data.cdc_snapshot_log_position_packet`
- `data.kafka_connect_connector_config_packet`
- `data.cdc_topic_offset_lag_packet`
- `data.reverse_etl_audience_sync_packet`
- `data.destination_upsert_merge_key_packet`
- `data.scd2_snapshot_history_packet`
- `data.dbt_source_freshness_sla_packet`
- `data.dbt_data_test_result_packet`
- `data.gx_expectation_validation_packet`
- `data.openmetadata_quality_incident_packet`
- `data.lineage_event_emission_packet`
- `data.metadata_ingestion_recipe_packet`
- `data.asset_materialization_freshness_packet`
- `data.orchestrated_pipeline_retry_backfill_packet`
- `data.nifi_flowfile_provenance_packet`
- `data.sync_failure_replay_dlq_packet`
- `data.pii_field_mapping_policy_packet`

Primary Batch 56 report:

```text
/home/username/code_projects/common-capability-actions/reports/data-integration-quality-worker-actions.md
```
