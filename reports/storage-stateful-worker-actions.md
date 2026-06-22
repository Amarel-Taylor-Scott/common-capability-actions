# Storage, Database, Cache, Search, And Stateful Platform Worker Actions

Batch completed: `2026-06-09T20:42:09Z`

This slice catalogs object lifecycle and retention reviews, bucket inventory,
bulk object operation plans, replication drift, Kubernetes PV/PVC and
VolumeSnapshot checks, StatefulSet storage identity, PostgreSQL maintenance and
backup receipts, managed database backup reviews, DynamoDB TTL/PITR/index
reviews, Redis persistence and eviction checks, ElastiCache snapshots,
Elasticsearch/OpenSearch lifecycle and restore plans, and MongoDB index/backup
receipts.

## Sources

- Managing the lifecycle of objects: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
- Cataloging and analyzing your data with S3 Inventory: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html
- Performing object operations in bulk with Batch Operations: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html
- Object Lifecycle Management: https://docs.cloud.google.com/storage/docs/lifecycle
- Azure Blob Storage lifecycle management overview: https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview
- Persistent Volumes: https://kubernetes.io/docs/concepts/storage/persistent-volumes/
- Storage Classes: https://kubernetes.io/docs/concepts/storage/storage-classes/
- Volume Snapshots: https://kubernetes.io/docs/concepts/storage/volume-snapshots/
- StatefulSets: https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/
- Routine Vacuuming: https://www.postgresql.org/docs/current/routine-vacuuming.html
- Backup and Restore: https://www.postgresql.org/docs/current/backup.html
- REINDEX: https://www.postgresql.org/docs/current/sql-reindex.html
- Introduction to backups: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
- Using time to live in DynamoDB: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html
- Enable point-in-time recovery in DynamoDB: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery_Howitworks.html
- Best practices for using secondary indexes in DynamoDB: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.html
- Redis persistence: https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/
- Key eviction: https://redis.io/docs/latest/develop/reference/eviction/
- Snapshot and restore: https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups.html
- Index lifecycle management in Elasticsearch: https://www.elastic.co/docs/manage-data/lifecycle/index-lifecycle-management
- Snapshot and restore: https://www.elastic.co/docs/deploy-manage/tools/snapshot-and-restore
- Index State Management: https://docs.opensearch.org/latest/im-plugin/ism/index/
- Indexes: https://www.mongodb.com/docs/manual/indexes/
- Backup Methods for a Self-Managed Deployment: https://www.mongodb.com/docs/manual/core/backups/

## New Actions

- `storage.object_lifecycle_policy_review` (50/50): Review object lifecycle transition and expiration rules with prefixes, tags, retention, versioning, cost, and deletion impact evidence.
- `storage.bucket_inventory_snapshot` (49/50): Snapshot bucket inventory configuration, object metadata fields, encryption, versioning, storage class, replication, and report cadence.
- `storage.object_batch_operation_plan` (50/50): Plan bulk object copy, tagging, restore, retention, legal hold, metadata, or Lambda-style operations with manifest, scope, dry-run, and rollback evidence.
- `storage.object_versioning_retention_check` (49/50): Check object versioning, soft delete, holds, retention, bucket lock, and recovery settings before lifecycle or delete workflows.
- `storage.bucket_replication_drift_review` (48/50): Compare source and destination bucket replication settings, filters, storage classes, encryption, ownership, lag, and exception counts.
- `storage.k8s_pvc_binding_health_snapshot` (50/50): Snapshot PersistentVolumes, PersistentVolumeClaims, StorageClasses, access modes, reclaim policies, capacity, phase, and attached workloads.
- `storage.k8s_volume_snapshot_readiness_check` (49/50): Check VolumeSnapshotClass, VolumeSnapshotContent, readyToUse status, source PVC, restore target, deletion policy, and owner evidence.
- `storage.statefulset_storage_identity_audit` (50/50): Audit StatefulSet ordinals, stable identities, volumeClaimTemplates, pod readiness, update strategy, partition, and storage ownership.
- `database.postgres_vacuum_analyze_candidate` (50/50): Select PostgreSQL tables for VACUUM and ANALYZE based on dead tuples, planner statistics age, autovacuum status, size, and lock risk.
- `database.postgres_xid_wraparound_risk_check` (50/50): Check PostgreSQL transaction ID and multixact age, frozen horizon, anti-wraparound risk, autovacuum settings, and emergency action thresholds.
- `database.postgres_reindex_plan` (48/50): Plan PostgreSQL index rebuilds with index size, invalid/corrupt status, bloat evidence, lock mode, concurrency option, and rollback plan.
- `database.postgres_backup_restore_receipt` (50/50): Record PostgreSQL backup method, base backup or dump metadata, WAL coverage, restore test result, RPO/RTO, and checksum evidence.
- `database.rds_automated_backup_retention_review` (49/50): Review RDS automated backup retention, backup window, transaction log coverage, snapshot copy, restore target, and deletion behavior.
- `database.dynamodb_ttl_policy_review` (48/50): Review DynamoDB TTL attributes, enabled status, item expiration expectations, stream/delete effects, and retention policy conflicts.
- `database.dynamodb_pitr_status_receipt` (49/50): Record DynamoDB point-in-time recovery status, recovery period, earliest and latest restorable timestamps, table size, and cost warning.
- `database.dynamodb_secondary_index_capacity_review` (47/50): Review DynamoDB secondary index key design, projected attributes, write amplification, hot partitions, capacity mode, and backfill risk.
- `cache.redis_persistence_mode_review` (49/50): Review Redis RDB, AOF, hybrid persistence, fsync policy, durability target, disk headroom, and recovery expectation evidence.
- `cache.redis_eviction_policy_tuning_receipt` (50/50): Review Redis maxmemory, eviction policy, hit/miss ratio, evicted keys, expired keys, replication buffer, and workload access pattern.
- `cache.elasticache_snapshot_retention_review` (47/50): Review ElastiCache snapshot schedule, retention, restore target, engine mode, encryption, maintenance window, and deletion behavior.
- `search.elasticsearch_ilm_policy_review` (50/50): Review Elasticsearch ILM phases, rollover, shard sizing, retention, delete action, node version compatibility, and alias/data stream bindings.
- `search.elasticsearch_snapshot_restore_plan` (49/50): Plan Elasticsearch snapshot repository, policy, index selection, feature states, restore target, version compatibility, and recovery receipt.
- `search.opensearch_ism_policy_review` (49/50): Review OpenSearch ISM states, actions, transitions, rollovers, delete steps, managed indexes, templates, and notification hooks.
- `search.opensearch_index_rollover_template_check` (48/50): Check OpenSearch index templates, aliases, rollover conditions, shard settings, mapping compatibility, and managed-index attachment.
- `database.mongodb_index_plan_review` (48/50): Review MongoDB index candidates, compound key order, unique constraints, query coverage, build impact, storage cost, and rollback notes.
- `database.mongodb_backup_method_receipt` (48/50): Record MongoDB backup method, oplog coverage, filesystem or mongodump scope, consistency assumptions, restore test, and RPO/RTO.

## Highest-Fit Candidates

- `cache.redis_eviction_policy_tuning_receipt` - Redis Eviction Policy Tuning Receipt
- `database.postgres_backup_restore_receipt` - Postgres Backup Restore Receipt
- `database.postgres_vacuum_analyze_candidate` - Postgres Vacuum Analyze Candidate
- `database.postgres_xid_wraparound_risk_check` - Postgres XID Wraparound Risk Check
- `search.elasticsearch_ilm_policy_review` - Elasticsearch ILM Policy Review
- `storage.k8s_pvc_binding_health_snapshot` - K8s PVC Binding Health Snapshot
- `storage.object_batch_operation_plan` - Object Batch Operation Plan
- `storage.object_lifecycle_policy_review` - Object Lifecycle Policy Review
- `storage.statefulset_storage_identity_audit` - StatefulSet Storage Identity Audit
- `cache.redis_persistence_mode_review` - Redis Persistence Mode Review
- `database.dynamodb_pitr_status_receipt` - DynamoDB PITR Status Receipt
- `database.rds_automated_backup_retention_review` - RDS Automated Backup Retention Review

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
