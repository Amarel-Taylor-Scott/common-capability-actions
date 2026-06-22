# Knowledge Management / Enterprise Search / RAG / Semantic Retrieval Use Cases

## Batch 57 Expansion

High-fit CapabilityAction families:

- Repository ingestion: connector manifests, ACL inheritance, delta syncs,
  tombstones, source freshness, and deletion propagation.
- Semantic indexing: document partitioning, OCR, chunking, embedding version,
  vector index schema, reindex backfills, cache invalidation, and redaction.
- Retrieval quality: hybrid retrieval, filters, query rewrite, rerank policy,
  relevance judgments, eval datasets, Ragas metrics, and retrieval SLOs.
- RAG verification: context packs, citation coverage, source visibility,
  unsupported claim detection, feedback review, and knowledge graph linking.

Representative Batch 57 action IDs:

- `knowledge.repository_connector_manifest_packet`
- `knowledge.document_acl_inheritance_packet`
- `knowledge.delta_sync_tombstone_packet`
- `knowledge.document_partition_extraction_packet`
- `knowledge.ocr_multimodal_ingest_packet`
- `knowledge.chunking_strategy_receipt`
- `knowledge.embedding_model_version_packet`
- `knowledge.vector_index_schema_packet`
- `knowledge.hybrid_retrieval_policy_packet`
- `knowledge.metadata_filter_acl_gate`
- `knowledge.reindex_backfill_plan_packet`
- `knowledge.search_relevance_judgment_packet`
- `knowledge.query_rewrite_expansion_packet`
- `knowledge.rerank_policy_packet`
- `knowledge.rag_context_pack_receipt`
- `knowledge.citation_coverage_grounding_packet`
- `knowledge.retrieval_eval_dataset_packet`
- `knowledge.ragas_metric_report_packet`
- `knowledge.semantic_cache_invalidation_packet`
- `knowledge.dedup_canonical_doc_packet`
- `knowledge.pii_secret_redaction_index_gate`
- `knowledge.knowledge_graph_entity_link_packet`
- `knowledge.document_deletion_tombstone_packet`
- `knowledge.retrieval_latency_cost_slo_packet`
- `knowledge.rag_feedback_review_packet`

Primary Batch 57 report:

```text
/home/username/code_projects/common-capability-actions/reports/knowledge-rag-retrieval-worker-actions.md
```
