#!/usr/bin/env python3
"""Append Batch 20 storage, database, cache, search, and stateful actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T20:42:09Z"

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
    ("aws.s3_lifecycle", "Managing the lifecycle of objects", "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html", "AWS", "Official S3 Lifecycle documentation for transition and expiration rules."),
    ("aws.s3_inventory", "Cataloging and analyzing your data with S3 Inventory", "https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html", "AWS", "Official S3 Inventory documentation for object metadata reports."),
    ("aws.s3_batch_operations", "Performing object operations in bulk with Batch Operations", "https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html", "AWS", "Official S3 Batch Operations documentation for bulk object jobs."),
    ("google.storage_lifecycle", "Object Lifecycle Management", "https://docs.cloud.google.com/storage/docs/lifecycle", "Google Cloud", "Official Cloud Storage object lifecycle documentation."),
    ("azure.blob_lifecycle", "Azure Blob Storage lifecycle management overview", "https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview", "Microsoft", "Official Azure Blob lifecycle management documentation."),
    ("kubernetes.persistent_volumes", "Persistent Volumes", "https://kubernetes.io/docs/concepts/storage/persistent-volumes/", "Kubernetes", "Official Kubernetes PersistentVolume and PersistentVolumeClaim documentation."),
    ("kubernetes.storage_classes", "Storage Classes", "https://kubernetes.io/docs/concepts/storage/storage-classes/", "Kubernetes", "Official Kubernetes StorageClass documentation."),
    ("kubernetes.volume_snapshots", "Volume Snapshots", "https://kubernetes.io/docs/concepts/storage/volume-snapshots/", "Kubernetes", "Official Kubernetes VolumeSnapshot documentation."),
    ("kubernetes.statefulsets", "StatefulSets", "https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/", "Kubernetes", "Official Kubernetes StatefulSet documentation."),
    ("postgres.routine_vacuuming", "Routine Vacuuming", "https://www.postgresql.org/docs/current/routine-vacuuming.html", "PostgreSQL", "Official PostgreSQL routine vacuuming, analyze, and wraparound maintenance documentation."),
    ("postgres.backup_restore", "Backup and Restore", "https://www.postgresql.org/docs/current/backup.html", "PostgreSQL", "Official PostgreSQL backup and restore documentation."),
    ("postgres.reindex", "REINDEX", "https://www.postgresql.org/docs/current/sql-reindex.html", "PostgreSQL", "Official PostgreSQL REINDEX command documentation."),
    ("aws.rds_automated_backups", "Introduction to backups", "https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html", "AWS", "Official Amazon RDS automated backup documentation."),
    ("aws.dynamodb_ttl", "Using time to live in DynamoDB", "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html", "AWS", "Official DynamoDB TTL documentation."),
    ("aws.dynamodb_pitr", "Enable point-in-time recovery in DynamoDB", "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery_Howitworks.html", "AWS", "Official DynamoDB point-in-time recovery documentation."),
    ("aws.dynamodb_indexes", "Best practices for using secondary indexes in DynamoDB", "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.html", "AWS", "Official DynamoDB secondary index best practices documentation."),
    ("redis.persistence", "Redis persistence", "https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/", "Redis", "Official Redis persistence documentation for RDB and AOF."),
    ("redis.eviction", "Key eviction", "https://redis.io/docs/latest/develop/reference/eviction/", "Redis", "Official Redis key eviction and maxmemory policy documentation."),
    ("aws.elasticache_backups", "Snapshot and restore", "https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups.html", "AWS", "Official Amazon ElastiCache snapshot and restore documentation."),
    ("elastic.ilm", "Index lifecycle management in Elasticsearch", "https://www.elastic.co/docs/manage-data/lifecycle/index-lifecycle-management", "Elastic", "Official Elasticsearch index lifecycle management documentation."),
    ("elastic.snapshot_restore", "Snapshot and restore", "https://www.elastic.co/docs/deploy-manage/tools/snapshot-and-restore", "Elastic", "Official Elasticsearch snapshot and restore documentation."),
    ("opensearch.ism", "Index State Management", "https://docs.opensearch.org/latest/im-plugin/ism/index/", "OpenSearch", "Official OpenSearch Index State Management documentation."),
    ("mongodb.indexes", "Indexes", "https://www.mongodb.com/docs/manual/indexes/", "MongoDB", "Official MongoDB indexes documentation."),
    ("mongodb.backup_methods", "Backup Methods for a Self-Managed Deployment", "https://www.mongodb.com/docs/manual/core/backups/", "MongoDB", "Official MongoDB backup method documentation."),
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
OBJECT_STORAGE = [URLS["aws.s3_lifecycle"], URLS["aws.s3_inventory"], URLS["aws.s3_batch_operations"], URLS["google.storage_lifecycle"], URLS["azure.blob_lifecycle"]]
K8S_STORAGE = [URLS["kubernetes.persistent_volumes"], URLS["kubernetes.storage_classes"], URLS["kubernetes.volume_snapshots"], URLS["kubernetes.statefulsets"]]
POSTGRES = [URLS["postgres.routine_vacuuming"], URLS["postgres.backup_restore"], URLS["postgres.reindex"]]
DYNAMODB = [URLS["aws.dynamodb_ttl"], URLS["aws.dynamodb_pitr"], URLS["aws.dynamodb_indexes"]]
CACHE = [URLS["redis.persistence"], URLS["redis.eviction"], URLS["aws.elasticache_backups"]]
SEARCH = [URLS["elastic.ilm"], URLS["elastic.snapshot_restore"], URLS["opensearch.ism"]]
MONGO = [URLS["mongodb.indexes"], URLS["mongodb.backup_methods"]]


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
    dlq: str = "dead_letter_missing_owner_policy_or_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["cloud_function", "cron_worker", "k8s_job"],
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
        "storage.object_lifecycle_policy_review",
        "Object Lifecycle Policy Review",
        "security_compliance",
        "Review object lifecycle transition and expiration rules with prefixes, tags, retention, versioning, cost, and deletion impact evidence.",
        "Agents need object lifecycle evidence before recommending archival, expiry, or deletion policies.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["bucket_recorded", "rule_count_recorded", "transition_recorded", "expiration_recorded", "deletion_impact_recorded"],
        ["enable_unapproved_deletion", "ignore_regulatory_retention", "change_lifecycle_without_owner"],
        ["provider", "bucket_hash", "rule_count", "transition_count", "expiration_count", "owner", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        OBJECT_STORAGE,
        "parse_lifecycle_rules_prefixes_tags_transitions_expiration_and_retention_context",
        "route_deletion_or_retention_conflict_to_human_review",
        "provider + bucket_hash + lifecycle_hash + policy_version",
    ),
    action(
        "storage.bucket_inventory_snapshot",
        "Bucket Inventory Snapshot",
        "context_freshness",
        "Snapshot bucket inventory configuration, object metadata fields, encryption, versioning, storage class, replication, and report cadence.",
        "Agents need object inventory receipts before estimating storage cost, stale data, replication drift, or migration scope.",
        ["cron_worker", "cloud_function", "local_job", "k8s_job"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["bucket_recorded", "inventory_config_recorded", "field_list_recorded", "cadence_recorded", "output_location_recorded"],
        ["publish_object_keys_without_redaction", "scan_unapproved_bucket", "store_sensitive_metadata_unredacted"],
        ["provider", "bucket_hash", "inventory_status", "field_count", "cadence", "report_target_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"],
        49,
        [URLS["aws.s3_inventory"], URLS["google.storage_lifecycle"], URLS["azure.blob_lifecycle"]],
        "collect_inventory_configuration_and_redacted_metadata_field_manifest",
        "route_unapproved_bucket_or_sensitive_metadata_to_review",
        "provider + bucket_hash + inventory_config_hash + snapshot_window",
    ),
    action(
        "storage.object_batch_operation_plan",
        "Object Batch Operation Plan",
        "workflow_orchestration",
        "Plan bulk object copy, tagging, restore, retention, legal hold, metadata, or Lambda-style operations with manifest, scope, dry-run, and rollback evidence.",
        "Agents need batch-operation plans before changing many objects at once.",
        ["cloud_run_job", "queue_worker", "k8s_job", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "queue command"],
        ["manifest_recorded", "operation_recorded", "object_count_recorded", "dry_run_recorded", "rollback_plan_recorded"],
        ["mutate_objects_without_manifest", "run_bulk_delete_without_approval", "ignore_object_lock"],
        ["provider", "bucket_hash", "operation", "object_count", "manifest_hash", "dry_run_status", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenHardeningHub"],
        50,
        [URLS["aws.s3_batch_operations"], URLS["aws.s3_inventory"], URLS["aws.s3_lifecycle"]],
        "validate_manifest_scope_operation_permissions_and_dry_run_receipts",
        "route_destructive_or_large_scope_operations_to_human_review",
        "provider + manifest_hash + operation + requested_at",
    ),
    action(
        "storage.object_versioning_retention_check",
        "Object Versioning Retention Check",
        "security_compliance",
        "Check object versioning, soft delete, holds, retention, bucket lock, and recovery settings before lifecycle or delete workflows.",
        "Agents need retention and recoverability evidence before they classify object cleanup as safe.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["versioning_recorded", "retention_recorded", "hold_status_recorded", "soft_delete_recorded", "recovery_status_recorded"],
        ["delete_without_recovery_window", "bypass_legal_hold", "ignore_bucket_lock"],
        ["provider", "bucket_hash", "versioning_status", "retention_days", "hold_count", "soft_delete_status"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["google.storage_lifecycle"], URLS["aws.s3_lifecycle"], URLS["azure.blob_lifecycle"]],
        "join_versioning_retention_hold_soft_delete_and_lifecycle_evidence",
        "route_missing_recovery_or_hold_conflict_to_human_review",
        "provider + bucket_hash + retention_policy_hash",
    ),
    action(
        "storage.bucket_replication_drift_review",
        "Bucket Replication Drift Review",
        "context_freshness",
        "Compare source and destination bucket replication settings, filters, storage classes, encryption, ownership, lag, and exception counts.",
        "Agents need replication receipts before claiming backups, DR copies, or cross-region data parity are healthy.",
        ["cron_worker", "cloud_function", "k8s_job", "local_job"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["source_recorded", "destination_recorded", "replication_rule_recorded", "lag_recorded", "exception_count_recorded"],
        ["claim_replication_without_lag_evidence", "replicate_private_data_without_policy", "ignore_encryption_mismatch"],
        ["provider", "source_bucket_hash", "destination_bucket_hash", "rule_count", "lag_seconds", "exception_count"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        48,
        [URLS["google.storage_lifecycle"], URLS["aws.s3_lifecycle"], URLS["azure.blob_lifecycle"]],
        "compare_replication_rules_destinations_encryption_and_lag_receipts",
        "route_lag_encryption_or_scope_mismatch_to_storage_review",
        "provider + source_hash + destination_hash + snapshot_window",
    ),
    action(
        "storage.k8s_pvc_binding_health_snapshot",
        "K8s PVC Binding Health Snapshot",
        "context_freshness",
        "Snapshot PersistentVolumes, PersistentVolumeClaims, StorageClasses, access modes, reclaim policies, capacity, phase, and attached workloads.",
        "Agents need PVC/PV evidence before debugging stateful workloads or resizing storage.",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["pvc_recorded", "pv_recorded", "storage_class_recorded", "capacity_recorded", "phase_recorded"],
        ["resize_without_owner", "delete_bound_volume_without_review", "ignore_reclaim_policy"],
        ["cluster", "namespace", "pvc", "pv_hash", "storage_class", "capacity", "phase"],
        ["OpenContextHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"],
        50,
        [URLS["kubernetes.persistent_volumes"], URLS["kubernetes.storage_classes"]],
        "collect_pv_pvc_storageclass_access_modes_reclaim_policy_capacity_and_phase",
        "route_reclaim_delete_resize_or_unbound_volume_to_storage_review",
        "cluster + namespace + pvc + snapshot_window",
    ),
    action(
        "storage.k8s_volume_snapshot_readiness_check",
        "K8s Volume Snapshot Readiness Check",
        "benchmark_eval_harness",
        "Check VolumeSnapshotClass, VolumeSnapshotContent, readyToUse status, source PVC, restore target, deletion policy, and owner evidence.",
        "Agents need snapshot readiness receipts before backup, clone, restore, or migration workflows.",
        ["k8s_job", "cron_worker", "local_function", "human_review"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        ["snapshot_recorded", "ready_status_recorded", "source_pvc_recorded", "class_recorded", "deletion_policy_recorded"],
        ["restore_without_snapshot_ready", "delete_snapshot_without_owner", "ignore_snapshotclass_policy"],
        ["cluster", "namespace", "snapshot", "ready_status", "source_pvc_hash", "snapshot_class", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["kubernetes.volume_snapshots"], URLS["kubernetes.persistent_volumes"]],
        "collect_snapshot_class_content_ready_source_and_deletion_policy_state",
        "route_unready_cross_namespace_or_delete_policy_risk_to_review",
        "cluster + namespace + snapshot + source_pvc_hash",
    ),
    action(
        "storage.statefulset_storage_identity_audit",
        "StatefulSet Storage Identity Audit",
        "context_freshness",
        "Audit StatefulSet ordinals, stable identities, volumeClaimTemplates, pod readiness, update strategy, partition, and storage ownership.",
        "Agents need StatefulSet identity and storage evidence before rollout, migration, or scale changes.",
        ["k8s_job", "cron_worker", "local_function", "human_review"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        ["statefulset_recorded", "ordinal_count_recorded", "volume_claim_template_recorded", "ready_replicas_recorded", "update_strategy_recorded"],
        ["scale_down_without_data_plan", "change_identity_without_review", "ignore_unready_ordinal"],
        ["cluster", "namespace", "statefulset", "replicas", "ready_replicas", "volume_claim_template_hash"],
        ["OpenContextHub", "OpenStateHub", "OpenReceiptHub", "OpenReviewHub"],
        50,
        [URLS["kubernetes.statefulsets"], URLS["kubernetes.persistent_volumes"], URLS["kubernetes.storage_classes"]],
        "join_statefulset_ordinals_pods_volume_claim_templates_and_readiness",
        "route_identity_storage_or_scale_risk_to_stateful_review",
        "cluster + namespace + statefulset + spec_hash",
    ),
    action(
        "database.postgres_vacuum_analyze_candidate",
        "Postgres Vacuum Analyze Candidate",
        "devops_sre",
        "Select PostgreSQL tables for VACUUM and ANALYZE based on dead tuples, planner statistics age, autovacuum status, size, and lock risk.",
        "Agents need PostgreSQL maintenance evidence before issuing or recommending vacuum/analyze operations.",
        ["cron_worker", "local_job", "k8s_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["table_recorded", "dead_tuple_metric_recorded", "statistics_age_recorded", "autovacuum_status_recorded", "lock_risk_recorded"],
        ["run_vacuum_full_without_review", "ignore_lock_risk", "claim_bloat_without_metrics"],
        ["database_hash", "schema", "table_hash", "dead_tuple_ratio", "stats_age", "recommended_action"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        [URLS["postgres.routine_vacuuming"]],
        "rank_tables_by_dead_tuples_statistics_age_autovacuum_state_and_lock_risk",
        "route_vacuum_full_or_high_lock_risk_to_dba_review",
        "database_hash + table_hash + snapshot_window",
    ),
    action(
        "database.postgres_xid_wraparound_risk_check",
        "Postgres XID Wraparound Risk Check",
        "security_compliance",
        "Check PostgreSQL transaction ID and multixact age, frozen horizon, anti-wraparound risk, autovacuum settings, and emergency action thresholds.",
        "Agents need wraparound receipts because failure can make old row versions inaccessible and cause severe data incidents.",
        ["cron_worker", "local_job", "k8s_job", "human_review"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        ["database_recorded", "oldest_xid_age_recorded", "threshold_recorded", "autovacuum_setting_recorded", "risk_level_recorded"],
        ["disable_autovacuum_without_review", "ignore_wraparound_threshold", "run_blocking_maintenance_without_owner"],
        ["database_hash", "oldest_xid_age", "oldest_mxid_age", "threshold", "risk_level", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        [URLS["postgres.routine_vacuuming"]],
        "collect_pg_class_pg_database_age_metrics_and_autovacuum_thresholds",
        "route_high_wraparound_or_blocking_maintenance_to_dba_review",
        "database_hash + snapshot_window + threshold_version",
    ),
    action(
        "database.postgres_reindex_plan",
        "Postgres Reindex Plan",
        "workflow_orchestration",
        "Plan PostgreSQL index rebuilds with index size, invalid/corrupt status, bloat evidence, lock mode, concurrency option, and rollback plan.",
        "Agents need reindex evidence before recommending index rebuilds that can take locks or consume disk.",
        ["local_job", "k8s_job", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["index_recorded", "size_recorded", "reason_recorded", "lock_mode_recorded", "rollback_plan_recorded"],
        ["reindex_production_without_review", "ignore_disk_headroom", "ignore_lock_mode"],
        ["database_hash", "schema", "index_hash", "index_size", "lock_mode", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenHardeningHub"],
        48,
        [URLS["postgres.reindex"], URLS["postgres.routine_vacuuming"]],
        "compare_index_health_size_bloat_and_lock_options_before_rebuild",
        "route_large_blocking_or_low_disk_headroom_reindex_to_dba_review",
        "database_hash + index_hash + plan_hash",
    ),
    action(
        "database.postgres_backup_restore_receipt",
        "Postgres Backup Restore Receipt",
        "benchmark_eval_harness",
        "Record PostgreSQL backup method, base backup or dump metadata, WAL coverage, restore test result, RPO/RTO, and checksum evidence.",
        "Agents need restore-tested backup receipts before claiming PostgreSQL recoverability.",
        ["cron_worker", "local_job", "k8s_job", "durable_workflow"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["backup_method_recorded", "wal_coverage_recorded", "restore_test_recorded", "rpo_recorded", "checksum_recorded"],
        ["claim_backup_without_restore_test", "store_backup_secrets", "restore_over_existing_database_without_review"],
        ["database_hash", "backup_method", "backup_window", "wal_coverage", "restore_status", "rpo_seconds"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        [URLS["postgres.backup_restore"]],
        "collect_backup_metadata_wal_range_restore_test_and_checksum_receipts",
        "route_missing_restore_test_or_rpo_gap_to_dba_review",
        "database_hash + backup_id_hash + restore_test_window",
    ),
    action(
        "database.rds_automated_backup_retention_review",
        "RDS Automated Backup Retention Review",
        "security_compliance",
        "Review RDS automated backup retention, backup window, transaction log coverage, snapshot copy, restore target, and deletion behavior.",
        "Agents need managed database backup receipts before claiming RDS recoverability or reducing retention.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["instance_recorded", "retention_recorded", "window_recorded", "latest_restorable_recorded", "decision_recorded"],
        ["reduce_retention_without_approval", "delete_final_snapshot_without_review", "claim_recoverability_without_latest_restore_point"],
        ["instance_hash", "retention_days", "backup_window", "latest_restorable_time_hash", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["aws.rds_automated_backups"]],
        "collect_rds_backup_retention_window_latest_restore_point_and_snapshot_policy",
        "route_retention_reduction_or_missing_restore_point_to_review",
        "provider + instance_hash + snapshot_window",
    ),
    action(
        "database.dynamodb_ttl_policy_review",
        "DynamoDB TTL Policy Review",
        "data_validation",
        "Review DynamoDB TTL attributes, enabled status, item expiration expectations, stream/delete effects, and retention policy conflicts.",
        "Agents need TTL policy evidence before recommending automatic item expiry.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["table_recorded", "ttl_status_recorded", "ttl_attribute_recorded", "retention_conflict_recorded", "decision_recorded"],
        ["enable_ttl_on_wrong_attribute", "expire_regulated_records", "ignore_stream_delete_effects"],
        ["table_hash", "ttl_status", "ttl_attribute_hash", "estimated_expiring_count", "retention_conflict", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["aws.dynamodb_ttl"]],
        "compare_ttl_attribute_status_item_shape_and_retention_policy",
        "route_wrong_attribute_or_retention_conflict_to_data_review",
        "table_hash + ttl_attribute_hash + policy_version",
    ),
    action(
        "database.dynamodb_pitr_status_receipt",
        "DynamoDB PITR Status Receipt",
        "context_freshness",
        "Record DynamoDB point-in-time recovery status, recovery period, earliest and latest restorable timestamps, table size, and cost warning.",
        "Agents need PITR receipts before claiming a DynamoDB table can be recovered.",
        ["cron_worker", "cloud_function", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["table_recorded", "pitr_status_recorded", "recovery_period_recorded", "latest_restorable_recorded", "cost_note_recorded"],
        ["disable_pitr_without_review", "claim_restore_to_existing_table", "ignore_recovery_window"],
        ["table_hash", "pitr_status", "recovery_period_days", "earliest_restore_hash", "latest_restore_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["aws.dynamodb_pitr"]],
        "collect_continuous_backup_status_recovery_window_and_restore_bounds",
        "route_disabled_pitr_or_window_reduction_to_review",
        "table_hash + backup_status_hash + snapshot_window",
    ),
    action(
        "database.dynamodb_secondary_index_capacity_review",
        "DynamoDB Secondary Index Capacity Review",
        "devops_sre",
        "Review DynamoDB secondary index key design, projected attributes, write amplification, hot partitions, capacity mode, and backfill risk.",
        "Agents need index capacity evidence before suggesting GSIs, LSIs, or projection changes.",
        ["cloud_function", "local_function", "k8s_job", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["index_recorded", "key_schema_recorded", "projection_recorded", "capacity_recorded", "backfill_risk_recorded"],
        ["create_hot_index_without_analysis", "ignore_write_amplification", "change_index_without_owner"],
        ["table_hash", "index_hash", "projection_type", "capacity_mode", "hot_partition_risk", "decision"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        47,
        [URLS["aws.dynamodb_indexes"]],
        "analyze_index_key_projection_capacity_and_backfill_risk_against_query_patterns",
        "route_hot_partition_or_backfill_risk_to_database_review",
        "table_hash + index_hash + query_pattern_hash",
    ),
    action(
        "cache.redis_persistence_mode_review",
        "Redis Persistence Mode Review",
        "security_compliance",
        "Review Redis RDB, AOF, hybrid persistence, fsync policy, durability target, disk headroom, and recovery expectation evidence.",
        "Agents need persistence receipts before treating Redis as cache-only, durable state, or recoverable queue state.",
        ["cron_worker", "local_job", "k8s_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["persistence_mode_recorded", "fsync_policy_recorded", "disk_headroom_recorded", "durability_target_recorded", "risk_level_recorded"],
        ["claim_durability_without_persistence", "change_fsync_without_review", "ignore_disk_full_risk"],
        ["instance_hash", "persistence_mode", "aof_status", "rdb_status", "fsync_policy", "disk_headroom_percent"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        [URLS["redis.persistence"], URLS["aws.elasticache_backups"]],
        "collect_redis_persistence_configuration_disk_headroom_and_recovery_expectation",
        "route_durability_mismatch_or_low_disk_headroom_to_review",
        "instance_hash + persistence_config_hash + snapshot_window",
    ),
    action(
        "cache.redis_eviction_policy_tuning_receipt",
        "Redis Eviction Policy Tuning Receipt",
        "devops_sre",
        "Review Redis maxmemory, eviction policy, hit/miss ratio, evicted keys, expired keys, replication buffer, and workload access pattern.",
        "Agents need eviction and cache performance evidence before suggesting maxmemory or policy changes.",
        ["cron_worker", "local_job", "k8s_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["maxmemory_recorded", "eviction_policy_recorded", "hit_rate_recorded", "evicted_keys_recorded", "recommendation_recorded"],
        ["set_noeviction_without_review", "ignore_replication_buffer", "claim_cache_issue_without_info_metrics"],
        ["instance_hash", "maxmemory", "policy", "hit_rate", "evicted_keys", "expired_keys", "recommendation"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        50,
        [URLS["redis.eviction"], URLS["redis.persistence"]],
        "analyze_info_memory_stats_eviction_policy_hit_rate_and_workload_shape",
        "route_policy_change_or_memory_limit_risk_to_cache_review",
        "instance_hash + policy_hash + snapshot_window",
    ),
    action(
        "cache.elasticache_snapshot_retention_review",
        "ElastiCache Snapshot Retention Review",
        "security_compliance",
        "Review ElastiCache snapshot schedule, retention, restore target, engine mode, encryption, maintenance window, and deletion behavior.",
        "Agents need managed cache snapshot receipts before claiming Redis/Valkey/Memcached-like recoverability.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["cluster_recorded", "snapshot_schedule_recorded", "retention_recorded", "restore_target_recorded", "decision_recorded"],
        ["delete_snapshot_without_review", "claim_recoverability_without_snapshot", "ignore_encryption_or_engine_mode"],
        ["cluster_hash", "snapshot_retention_days", "snapshot_window", "latest_snapshot_hash", "restore_target", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        47,
        [URLS["aws.elasticache_backups"], URLS["redis.persistence"]],
        "collect_snapshot_schedule_retention_engine_encryption_and_restore_target",
        "route_missing_snapshot_or_retention_reduction_to_review",
        "cluster_hash + snapshot_policy_hash + snapshot_window",
    ),
    action(
        "search.elasticsearch_ilm_policy_review",
        "Elasticsearch ILM Policy Review",
        "devops_sre",
        "Review Elasticsearch ILM phases, rollover, shard sizing, retention, delete action, node version compatibility, and alias/data stream bindings.",
        "Agents need ILM evidence before changing log, metrics, or search retention policies.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["policy_recorded", "phase_recorded", "rollover_recorded", "retention_recorded", "binding_recorded"],
        ["delete_indices_without_review", "ignore_mixed_version_cluster", "change_rollover_without_alias_check"],
        ["cluster_hash", "policy_hash", "phase_count", "rollover_condition_count", "retention_days", "binding_count"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        [URLS["elastic.ilm"], URLS["elastic.snapshot_restore"]],
        "parse_ilm_policy_phases_rollover_retention_bindings_and_cluster_version_state",
        "route_delete_phase_or_version_mismatch_to_search_review",
        "cluster_hash + policy_hash + snapshot_window",
    ),
    action(
        "search.elasticsearch_snapshot_restore_plan",
        "Elasticsearch Snapshot Restore Plan",
        "benchmark_eval_harness",
        "Plan Elasticsearch snapshot repository, policy, index selection, feature states, restore target, version compatibility, and recovery receipt.",
        "Agents need snapshot restore plans before treating search clusters as recoverable or migrating indices.",
        ["durable_workflow", "cron_worker", "local_job", "human_review"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        ["repository_recorded", "snapshot_recorded", "index_selection_recorded", "compatibility_recorded", "restore_target_recorded"],
        ["restore_over_existing_cluster_without_review", "ignore_version_compatibility", "claim_backup_without_snapshot"],
        ["cluster_hash", "repository_hash", "snapshot_hash", "index_count", "compatibility_status", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["elastic.snapshot_restore"], URLS["elastic.ilm"]],
        "collect_snapshot_repository_policy_index_selection_and_compatibility_receipts",
        "route_restore_overwrite_version_or_feature_state_risk_to_review",
        "cluster_hash + repository_hash + snapshot_hash",
    ),
    action(
        "search.opensearch_ism_policy_review",
        "OpenSearch ISM Policy Review",
        "devops_sre",
        "Review OpenSearch ISM states, actions, transitions, rollovers, delete steps, managed indexes, templates, and notification hooks.",
        "Agents need OpenSearch ISM evidence before changing search retention or rollover automation.",
        ["cloud_function", "cron_worker", "local_function", "human_review"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        ["policy_recorded", "state_count_recorded", "transition_recorded", "managed_index_count_recorded", "delete_action_recorded"],
        ["delete_indices_without_review", "ignore_failed_managed_index", "change_policy_without_owner"],
        ["cluster_hash", "policy_hash", "state_count", "managed_index_count", "failed_index_count", "decision"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        [URLS["opensearch.ism"]],
        "parse_ism_policy_states_actions_transitions_and_managed_index_status",
        "route_delete_action_failed_index_or_transition_gap_to_search_review",
        "cluster_hash + policy_hash + snapshot_window",
    ),
    action(
        "search.opensearch_index_rollover_template_check",
        "OpenSearch Index Rollover Template Check",
        "data_validation",
        "Check OpenSearch index templates, aliases, rollover conditions, shard settings, mapping compatibility, and managed-index attachment.",
        "Agents need template and rollover evidence before suggesting index lifecycle changes.",
        ["local_function", "cloud_function", "cron_worker", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["template_recorded", "alias_recorded", "rollover_condition_recorded", "mapping_compatibility_recorded", "decision_recorded"],
        ["rollover_without_write_alias", "ignore_mapping_incompatibility", "create_high_shard_count_template_without_review"],
        ["cluster_hash", "template_hash", "alias_hash", "rollover_conditions", "shard_count", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenOptimizationHub"],
        48,
        [URLS["opensearch.ism"], URLS["elastic.ilm"]],
        "compare_template_alias_rollover_mapping_and_shard_settings",
        "route_missing_alias_mapping_mismatch_or_shard_excess_to_search_review",
        "cluster_hash + template_hash + alias_hash",
    ),
    action(
        "database.mongodb_index_plan_review",
        "MongoDB Index Plan Review",
        "devops_sre",
        "Review MongoDB index candidates, compound key order, unique constraints, query coverage, build impact, storage cost, and rollback notes.",
        "Agents need index evidence before recommending MongoDB indexes that affect writes and storage.",
        ["local_job", "cloud_function", "k8s_job", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["collection_recorded", "query_shape_recorded", "index_spec_recorded", "build_impact_recorded", "rollback_note_recorded"],
        ["create_unique_index_without_data_check", "ignore_write_amplification", "ignore_collection_lock_or_build_impact"],
        ["database_hash", "collection_hash", "index_spec_hash", "query_shape_hash", "estimated_cost", "decision"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["mongodb.indexes"]],
        "compare_query_shapes_index_specs_constraints_and_build_cost",
        "route_unique_index_or_large_build_impact_to_database_review",
        "database_hash + collection_hash + index_spec_hash",
    ),
    action(
        "database.mongodb_backup_method_receipt",
        "MongoDB Backup Method Receipt",
        "benchmark_eval_harness",
        "Record MongoDB backup method, oplog coverage, filesystem or mongodump scope, consistency assumptions, restore test, and RPO/RTO.",
        "Agents need backup method receipts before claiming self-managed MongoDB recoverability.",
        ["cron_worker", "local_job", "k8s_job", "durable_workflow"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["backup_method_recorded", "oplog_coverage_recorded", "consistency_assumption_recorded", "restore_test_recorded", "rpo_recorded"],
        ["claim_backup_without_restore_test", "backup_without_consistency_scope", "restore_over_existing_database_without_review"],
        ["deployment_hash", "backup_method", "oplog_coverage", "restore_status", "rpo_seconds", "rto_seconds"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["mongodb.backup_methods"], URLS["mongodb.indexes"]],
        "collect_backup_method_oplog_scope_consistency_and_restore_test_receipts",
        "route_missing_restore_test_or_consistency_gap_to_database_review",
        "deployment_hash + backup_id_hash + restore_test_window",
    ),
]


QUARANTINE = [
    {
        "item": "object lifecycle or TTL automation that deletes, expires, archives, or transitions data without owner, retention, legal hold, versioning, cost, and restore evidence",
        "url": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html",
        "reason": "Lifecycle and TTL policies can permanently remove or make data inaccessible when retention, versioning, and restore assumptions are wrong.",
        "risk": "destructive",
        "safe_alternative": "Use object lifecycle policy review, versioning retention checks, and DynamoDB TTL policy review with human approval for deletion paths.",
    },
    {
        "item": "bulk object operation that mutates or deletes many objects without manifest, dry-run, scope, owner, rollback, and object-lock evidence",
        "url": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html",
        "reason": "Bulk object jobs can amplify a bad selector into large-scale data loss or compliance violations.",
        "risk": "destructive",
        "safe_alternative": "Use object batch operation plans backed by inventory manifests, dry-runs, and approval gates.",
    },
    {
        "item": "database maintenance that runs VACUUM FULL, REINDEX, restore, backup retention reduction, or index build against production without lock, disk, restore, owner, and rollback evidence",
        "url": "https://www.postgresql.org/docs/current/routine-vacuuming.html",
        "reason": "Database maintenance can take blocking locks, consume disk, reduce recovery windows, or break query/write performance.",
        "risk": "destructive",
        "safe_alternative": "Use PostgreSQL maintenance candidates, reindex plans, backup restore receipts, and managed backup retention reviews.",
    },
    {
        "item": "stateful Kubernetes rollout, PVC deletion, snapshot restore, scale-down, or StorageClass change without PV/PVC binding, reclaim policy, snapshot readiness, identity, and owner evidence",
        "url": "https://kubernetes.io/docs/concepts/storage/persistent-volumes/",
        "reason": "Stateful workload changes can orphan volumes, lose stable identity, or restore stale data when storage evidence is missing.",
        "risk": "destructive",
        "safe_alternative": "Use PVC binding snapshots, VolumeSnapshot readiness checks, and StatefulSet storage identity audits.",
    },
    {
        "item": "cache or search lifecycle change that changes Redis persistence/eviction, snapshots, ILM/ISM delete phases, rollover, or restore targets without workload, durability, compatibility, and owner evidence",
        "url": "https://redis.io/docs/latest/develop/reference/eviction/",
        "reason": "Cache and search lifecycle changes can cause data loss, bad hit rates, cluster instability, or stale retention assumptions.",
        "risk": "unsafe",
        "safe_alternative": "Use Redis persistence and eviction receipts, ElastiCache snapshot reviews, ILM/ISM policy reviews, and search snapshot restore plans.",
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
    marker = "## Batch 20 - Storage, database, cache, search, and stateful platform sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for object lifecycle, inventory, batch operations, Kubernetes persistent storage and StatefulSets, PostgreSQL maintenance, managed database backups, DynamoDB TTL/PITR/indexes, Redis persistence/eviction, ElastiCache snapshots, Elasticsearch/OpenSearch lifecycle, and MongoDB index/backup methods.\n\n"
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
        "object lifecycle policy review",
        "bucket inventory snapshot",
        "object batch operation plan",
        "object versioning retention check",
        "bucket replication drift review",
        "K8s PVC binding health snapshot",
        "K8s VolumeSnapshot readiness check",
        "StatefulSet storage identity audit",
        "Postgres vacuum analyze candidate",
        "Postgres XID wraparound risk check",
        "Postgres reindex plan",
        "Postgres backup restore receipt",
        "RDS automated backup retention review",
        "DynamoDB TTL policy review",
        "DynamoDB PITR status receipt",
        "DynamoDB secondary index capacity review",
        "Redis persistence mode review",
        "Redis eviction policy tuning receipt",
        "ElastiCache snapshot retention review",
        "Elasticsearch ILM policy review",
        "Elasticsearch snapshot restore plan",
        "OpenSearch ISM policy review",
        "OpenSearch index rollover template check",
        "MongoDB index plan review",
        "MongoDB backup method receipt",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "object lifecycle approval workflow",
            "bulk object operation dry-run workflow",
            "stateful workload storage review workflow",
            "database maintenance evidence workflow",
            "managed backup retention review workflow",
            "search index lifecycle policy workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "object lifecycle policy review endpoint",
            "bucket inventory snapshot endpoint",
            "managed backup retention review endpoint",
            "DynamoDB TTL and PITR review endpoint",
            "Redis eviction policy receipt endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "PVC binding health snapshot job",
            "VolumeSnapshot readiness check job",
            "StatefulSet storage identity audit job",
            "Postgres maintenance candidate job",
            "search lifecycle review job",
        ],
    )
    write_json(
        ROOT / "catalog" / "storage-stateful-patterns.json",
        {
            "schema": "common-capability-actions.storage_stateful_patterns.v1",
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
    (ROOT / "reports" / "storage-stateful-worker-actions.md").write_text(
        f"""# Storage, Database, Cache, Search, And Stateful Platform Worker Actions

Batch completed: `{NOW}`

This slice catalogs object lifecycle and retention reviews, bucket inventory,
bulk object operation plans, replication drift, Kubernetes PV/PVC and
VolumeSnapshot checks, StatefulSet storage identity, PostgreSQL maintenance and
backup receipts, managed database backup reviews, DynamoDB TTL/PITR/index
reviews, Redis persistence and eviction checks, ElastiCache snapshots,
Elasticsearch/OpenSearch lifecycle and restore plans, and MongoDB index/backup
receipts.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Storage and database actions should be evidence-first because retention,
  lifecycle, restore, and state identity mistakes become durable failures.
- Lifecycle, TTL, and bulk object jobs need owner, manifest, dry-run,
  retention, versioning, and recovery receipts before mutation.
- Stateful Kubernetes changes need PV/PVC binding, reclaim policy, snapshot
  readiness, ordinal identity, and rollout evidence.
- PostgreSQL, MongoDB, DynamoDB, Redis, and search maintenance tasks need
  lock, disk, durability, recovery, index, and workload receipts before agents
  recommend or execute changes.
- Search lifecycle and snapshot actions should include policy, version,
  feature-state, template, alias, rollover, and restore-target evidence.

## Honest Gaps

- No cloud provider, object store, Kubernetes cluster, database, cache, search
  cluster, paid API, browser, container, or runtime was called.
- No bucket, object, lifecycle rule, retention setting, PV/PVC, snapshot,
  StatefulSet, database table, index, backup, cache, search policy, or restore
  target was created, changed, probed, deleted, or restored.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific storage or database system is
  correctly configured or recoverable.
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

Current status: twenty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 20 added storage, object lifecycle, database maintenance, cache
operations, search indexes, replication, and stateful platform worker actions.
The highest-fit additions include object lifecycle reviews, object batch
operation plans, PVC binding health snapshots, StatefulSet storage identity
audits, PostgreSQL vacuum/analyze candidates, PostgreSQL wraparound risk
checks, PostgreSQL backup restore receipts, Redis eviction tuning receipts,
Elasticsearch ILM policy reviews, and stateful restore/snapshot checks.

Strategic finding:

Teleon should treat stateful automation as receipt-gated by default. Agents
should not mutate lifecycle policies, TTL, backups, indexes, persistent
volumes, snapshots, search retention, or cache durability settings without
typed evidence for owner, scope, recoverability, retention, lock/disk risk,
and rollback or restore path.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, object stores, Kubernetes clusters, databases, caches,
search clusters, or untrusted code were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "storage, object lifecycle, database maintenance, cache operations, search indexes, replication, and stateful platform worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 20
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "message queues, streams, event buses, pub/sub, CDC, webhooks, and event-driven worker actions"
    state["batch_20"] = {
        "slice": state["current_slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/storage-stateful-worker-actions.md",
        "source_focus": [
            "S3, Google Cloud Storage, Azure Blob Storage, S3 Inventory, and S3 Batch Operations",
            "Kubernetes PersistentVolumes, StorageClasses, VolumeSnapshots, and StatefulSets",
            "PostgreSQL vacuum/analyze/backup/reindex, RDS backups, DynamoDB TTL/PITR/indexes, Redis, ElastiCache, Elastic, OpenSearch, and MongoDB",
        ],
    }
    state["last_batch"] = {
        "batch": 20,
        "completed_at": NOW,
        "slice": state["batch_20"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_20"]["primary_report"],
        "source_focus": state["batch_20"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 20 - Storage, database, cache, search, and stateful platform worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: storage, object lifecycle, database maintenance, cache
operations, search indexes, replication, and stateful platform worker actions.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/storage-stateful-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/storage-stateful-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Lifecycle, TTL, and bulk object operations need owner, manifest, dry-run,
  retention, versioning, legal hold, and restore evidence.
- Stateful Kubernetes changes need PV/PVC binding, reclaim policy,
  VolumeSnapshot readiness, StatefulSet ordinal identity, and rollout evidence.
- Database maintenance should be gated by lock, disk, backup, restore,
  wraparound, index, and workload receipts.
- Cache and search lifecycle changes need durability, eviction, snapshot,
  version compatibility, rollover, delete phase, and restore-target receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No cloud provider, object store, Kubernetes cluster, database, cache, search
  cluster, paid API, browser, container, or runtime was called.

Next research slice: message queues, streams, event buses, pub/sub, CDC,
webhooks, and event-driven worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 20" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 20

Completed storage, object lifecycle, database maintenance, cache operations,
search indexes, replication, and stateful platform worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/storage-stateful-worker-actions.md
```

New high-fit storage/stateful candidates:

- `storage.object_lifecycle_policy_review`
- `storage.object_batch_operation_plan`
- `storage.k8s_pvc_binding_health_snapshot`
- `storage.statefulset_storage_identity_audit`
- `database.postgres_vacuum_analyze_candidate`
- `database.postgres_xid_wraparound_risk_check`
- `database.postgres_backup_restore_receipt`
- `cache.redis_eviction_policy_tuning_receipt`
- `search.elasticsearch_ilm_policy_review`
- `storage.k8s_volume_snapshot_readiness_check`

Next recommended slice:

```text
message queues, streams, event buses, pub/sub, CDC, webhooks, and event-driven
worker actions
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
                "batch": 20,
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
